"""Command line for the Megacook engine."""
import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import json
import os
from pathlib import Path
import signal
import sqlite3
import subprocess
import sys

from .engine import Store, digest, require, validate


def execute(store, name, task, command):
    log = store.folder / f"{name}.{task['id']}.{task['attempts']}.log"
    ok = False
    try:
        with log.open("xb") as output:
            proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=output,
                                    stderr=subprocess.STDOUT, start_new_session=os.name == "posix")
            try:
                code = proc.wait(timeout=task["reserved"])
                message = f"exit {code}"
                ok = code == 0
            except subprocess.TimeoutExpired:
                if os.name == "posix":
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                else:
                    proc.kill()
                proc.wait()
                message = "timeout"
        message += f" · {log}"
    except OSError as exc:
        message = str(exc)
    store.finish(name, task["id"], task["ticket"], ok, message)


def run_commands(store, name, plan):
    run = store.read(name)
    require(digest(validate(plan)) == run["digest"], "Use the original plan for this run")
    commands = {t["id"]: t["command"] for t in plan["tasks"] if "command" in t}

    pool = ThreadPoolExecutor(run["workers"])
    active = {}
    try:
        while True:
            for index in range(1, run["workers"] + 1):
                if index in active.values():
                    continue
                task = store.claim(name, f"slot-{index}", "command")
                if not task:
                    break
                job = pool.submit(execute, store, name, task, commands[task["id"]])
                active[job] = index
            if not active:
                break
            finished, _ = wait(active, return_when=FIRST_COMPLETED)
            for job in finished:
                del active[job]
                job.result()
    except (KeyboardInterrupt, Exception):
        store.control(name, "pause", "dispatch interrupted")
        raise
    finally:
        pool.shutdown()


def parser():
    p = argparse.ArgumentParser(prog="jstack", description="Megacook • local run coordinator")
    subs = p.add_subparsers(dest="action", required=True)
    for action, help_text in {
        "create": "Register a JSON plan without executing commands",
        "run": "Run ready local commands from a trusted plan",
        "status": "Print run state as JSON",
        "claim": "Take a manual task and print its ticket",
        "finish": "Report manual work with its claim ticket",
        "pause": "Stop new dispatch and let active work drain",
        "resume": "Allow dispatch again",
        "retry": "Requeue one failed task",
        "recover": "Fail a stranded claim after confirming its worker stopped",
        "extend": "Add worker-seconds to the run",
        "checkpoint": "Save a handoff note and print a state snapshot",
        "studio": "Open a read-only localhost dashboard",
    }.items():
        sub = subs.add_parser(action, help=help_text)
        sub.add_argument("run_id")
        if action in ("create", "run"):
            sub.add_argument("plan", type=Path)
        if action == "claim":
            sub.add_argument("owner")
            sub.add_argument("--task")
        if action in ("finish", "retry", "recover"):
            sub.add_argument("task")
        if action == "finish":
            sub.add_argument("ticket")
            sub.add_argument("evidence")
            sub.add_argument("--failed", action="store_true")
        if action == "recover":
            sub.add_argument("--worker-stopped", action="store_true", required=True)
        if action == "checkpoint":
            sub.add_argument("note")
        if action == "extend":
            sub.add_argument("seconds")
        if action == "studio":
            sub.add_argument("--port", type=int, default=4191)
    return p


def main():
    args = parser().parse_args()
    name, action = args.run_id, args.action
    try:
        db = Store()
        if action in ("create", "run"):
            plan = json.loads(args.plan.read_text(encoding="utf-8"))
            if action == "create":
                db.create(name, plan)
            else:
                run_commands(db, name, plan)
        elif action == "studio":
            from .studio import serve
            serve(db, name, args.port)
            return 0
        elif action == "claim":
            task = db.claim(name, args.owner, key=args.task)
            require(task, "No eligible manual task or capacity")
            print(json.dumps(task, indent=2))
            return 0
        elif action == "finish":
            db.finish(name, args.task, args.ticket, not args.failed, args.evidence)
        elif action == "recover":
            db.finish(name, args.task, None, False, "Worker stopped by operator", recover=True)
        elif action != "status":
            detail = vars(args).get("task") or vars(args).get("note") or vars(args).get("seconds", "")
            db.control(name, action, detail)
        run = db.read(name)
        if action in ("checkpoint", "status"):
            print(json.dumps(run, indent=2))
        else:
            done = sum(t["state"] == "done" for t in run["tasks"].values())
            print(f"{name} · {run['state']} · {done}/{len(run['tasks'])} done · {run['available']}s free")
        if action == "run" and run["state"] != "complete":
            return 1
        if action == "finish" and run["tasks"][args.task]["state"] != "done":
            return 1
        return 0
    except (ValueError, OSError, sqlite3.Error, OverflowError) as exc:
        print(f"jstack: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
