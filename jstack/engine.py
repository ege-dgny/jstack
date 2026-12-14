"""Atomic run transitions. Only the coordinator writes the run record."""
from contextlib import contextmanager, closing
from datetime import datetime, timezone
from graphlib import TopologicalSorter
import hashlib
import json
import math
from pathlib import Path
import re
import secrets
import sqlite3
import subprocess
import time


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def revision():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unversioned"


def require(test, message):
    if not test:
        raise ValueError(message)


def identifier(value):
    require(isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", value),
            f"Invalid identifier {value!r}")
    return value


def positive(value, limit):
    return type(value) is int and 1 <= value <= limit


def validate(plan):
    require(isinstance(plan, dict) and set(plan) <= {"goal", "tasks", "workers", "seconds"},
            "Expected goal, tasks and optional workers and seconds")
    require(isinstance(plan.get("goal"), str) and plan["goal"].strip(), "Missing goal")
    require(positive(plan.get("workers", 1), 3), "Workers must be 1–3")
    require(positive(plan.get("seconds", 300), 86400), "Invalid worker-second budget")
    rows = plan.get("tasks")
    require(isinstance(rows, list) and rows, "Expected a nonempty tasks array")
    graph = {}
    for t in rows:
        require(isinstance(t, dict) and set(t) <= {"id", "title", "needs", "command", "timeout", "group"},
                "Unknown task field")
        key = identifier(t.get("id"))
        require(key not in graph, f"Duplicate task {key}")
        require(isinstance(t.get("title"), str) and t["title"].strip(), f"Missing title for {key}")
        needs = t.get("needs", [])
        require(isinstance(needs, list), "Expected needs array")
        graph[key] = [identifier(n) for n in needs]
        identifier(t.get("group", key))
        require(positive(t.get("timeout", 60), 86400), "Invalid timeout")
        if "command" in t:
            cmd = t["command"]
            require(isinstance(cmd, list) and cmd and all(isinstance(v, str) and v and "\0" not in v for v in cmd),
                    "Commands must be arrays of nonempty strings")
    require(all(n in graph for deps in graph.values() for n in deps), "Unknown dependency")
    list(TopologicalSorter(graph).static_order())
    return plan


def digest(plan):
    return hashlib.sha256(json.dumps(plan, sort_keys=True).encode()).hexdigest()


def event(run, message):
    run["updated"] = stamp()
    run["events"].append({"at": run["updated"], "message": message})


def remaining(run):
    used = sum(t["elapsed"] for t in run["tasks"].values())
    reserved = sum(t["reserved"] for t in run["tasks"].values())
    return max(0, round(run["seconds"] - used - reserved, 3))


def ready(run, task):
    return all(run["tasks"][k]["state"] == "done" for k in task["needs"])


def snapshot(run):
    now = time.time()
    for t in run["tasks"].values():
        t.pop("ticket", None)
        if t["state"] == "running":
            t["overdue"] = now > t["start"] + t["reserved"]
        elif t["state"] == "queued" and not ready(run, t):
            t["state"] = "waiting"
    run["available"] = remaining(run)
    states = {t["state"] for t in run["tasks"].values()}
    if states == {"done"}:
        state = "complete"
    elif run["paused"]:
        state = "paused"
    elif "running" in states:
        state = "running"
    elif run["available"] < 1:
        state = "budget exhausted"
    elif "queued" in states:
        state = "ready"
    else:
        state = "blocked"
    run["state"] = state
    return run


class Store:
    def __init__(self, folder=".jstack"):
        self.folder = Path(folder)
        require(not self.folder.is_symlink(), "Refusing redirected store")
        self.folder.mkdir(mode=0o700, exist_ok=True)
        self.path = self.folder / "runs.db"
        require(not self.path.is_symlink(), "Refusing redirected database")
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, body TEXT NOT NULL)")

    @contextmanager
    def edit(self, name, create=False):
        with closing(sqlite3.connect(self.path, timeout=10)) as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT body FROM runs WHERE id=?", (identifier(name),)).fetchone()
            require(bool(row) != create, "Run already exists" if create else "Unknown run")
            data = json.loads(row[0]) if row else {}
            yield data
            db.execute("INSERT OR REPLACE INTO runs VALUES (?,?)", (name, json.dumps(data)))
            db.commit()

    def read(self, name):
        with closing(sqlite3.connect(self.path)) as db:
            row = db.execute("SELECT body FROM runs WHERE id=?", (identifier(name),)).fetchone()
        require(row, "Unknown run")
        return snapshot(json.loads(row[0]))

    def create(self, name, plan):
        validate(plan)
        tasks = {}
        for t in plan["tasks"]:
            key = t["id"]
            tasks[key] = dict(id=key, title=t["title"], group=t.get("group", key),
                              needs=t.get("needs", []), timeout=t.get("timeout", 60),
                              mode="command" if "command" in t else "manual", state="queued",
                              owner="", evidence="", elapsed=0, reserved=0, attempts=0)
        with self.edit(name, True) as r:
            r.update(id=name, goal=plan["goal"], revision=revision(), digest=digest(plan),
                     workers=plan.get("workers", 1), seconds=plan.get("seconds", 300),
                     paused=False, tasks=tasks, events=[])
            event(r, "Plan loaded")

    def claim(self, name, owner, mode="manual", key=None):
        with self.edit(name) as r:
            busy = [t for t in r["tasks"].values() if t["state"] == "running"]
            if r["paused"] or len(busy) >= r["workers"] or remaining(r) < 1:
                return None
            for k, t in r["tasks"].items():
                if key is not None and k != key:
                    continue
                if t["mode"] != mode or t["state"] != "queued" or not ready(r, t):
                    continue
                if any(w["group"] == t["group"] for w in busy):
                    continue
                t.update(owner=identifier(owner), state="running", start=time.time(),
                         reserved=min(t["timeout"], math.floor(remaining(r))),
                         attempts=t["attempts"] + 1, ticket=secrets.token_hex(12))
                event(r, f"{owner} started {k}")
                return t.copy()
        return None

    def finish(self, name, key, ticket, ok, evidence, recover=False):
        require(evidence.strip(), "Evidence or reason required")
        with self.edit(name) as r:
            t = r["tasks"].get(key)
            require(t and t["state"] == "running", "Task is not running")
            require(recover or t["ticket"] == ticket, "Stale or invalid claim")
            elapsed = max(0, time.time() - t["start"])
            if elapsed > t["reserved"]:
                ok = False
                evidence = "Over time limit. " + evidence
            t.update(elapsed=round(t["elapsed"] + elapsed, 3), reserved=0,
                     state="done" if ok else "failed", evidence=evidence)
            del t["ticket"]
            event(r, f"{key} {t['state']} · {evidence}")

    def control(self, name, action, detail=""):
        with self.edit(name) as r:
            if action == "retry":
                t = r["tasks"].get(detail)
                require(t and t["state"] == "failed", "Only failed tasks can be retried")
                t.update(state="queued", owner="", evidence="")
            elif action in ("pause", "resume"):
                r["paused"] = action == "pause"
            elif action == "extend":
                amount = int(detail)
                require(positive(amount, 86400 - r["seconds"]), "Invalid budget extension")
                r["seconds"] += amount
            elif action != "checkpoint":
                raise ValueError("Unknown action")
            event(r, f"{action} {detail}".strip())
