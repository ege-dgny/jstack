from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
import json
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

from jstack.engine import Store, validate
from jstack.__main__ import run_commands
from jstack.studio import server


def task(key, **kw):
    return dict(id=key, title=key, **kw)


class EngineTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.db = Store(temp.name)

    def create(self, *rows, **kw):
        plan = dict(goal="test", tasks=list(rows), **kw)
        self.db.create("test", plan)
        return plan

    def test_invalid_graph(self):
        for tasks in ([task("a"), task("a")], [task("a", needs=["b"])],
                      [task("a", needs=["a"])], [task("../")], [task("a", command="echo")]):
            with self.assertRaises(ValueError):
                validate(dict(goal="test", tasks=tasks))

    def test_atomic_claims_and_shared_group(self):
        self.create(task("a", group="src"), task("b", group="src"), task("c"),
                    task("d"), task("e"), workers=3)
        with ThreadPoolExecutor(8) as pool:
            claims = list(pool.map(lambda i: self.db.claim("test", f"user{i}"), range(8)))
        keys = [t["id"] for t in claims if t]
        self.assertCountEqual(keys, ["a", "c", "d"])

    def test_resume_with_evidence_and_ticket(self):
        self.create(task("a"), task("b", needs=["a"]))
        a = self.db.claim("test", "codex")
        self.db.control("test", "pause")
        self.db.control("test", "checkpoint", "review diff")
        db = Store(self.db.folder)
        self.assertNotIn(a["ticket"], json.dumps(db.read("test")))
        db.finish("test", "a", a["ticket"], True, "diff")
        self.assertIsNone(db.claim("test", "claude"))
        db.control("test", "resume")
        self.assertEqual(db.claim("test", "claude")["id"], "b")
        self.assertIn("review diff", str(db.read("test")["events"]))

    def test_recovery_invalidates_ticket(self):
        self.create(task("a"), task("b", needs=["a"]))
        old = self.db.claim("test", "worker")
        self.db.finish("test", "a", None, False, "dead", recover=True)
        self.assertEqual(self.db.read("test")["state"], "blocked")
        self.db.control("test", "retry", "a")
        current = self.db.claim("test", "other")
        with self.assertRaises(ValueError):
            self.db.finish("test", "a", old["ticket"], True, "late")
        self.assertNotEqual(old["ticket"], current["ticket"])

    def test_reservations_and_overrun(self):
        self.create(task("a"), task("b"), workers=2, seconds=5)
        with patch("jstack.engine.time.time", return_value=10):
            t = self.db.claim("test", "worker")
            self.assertEqual(t["reserved"], 5)
            self.assertIsNone(self.db.claim("test", "other"))
        with patch("jstack.engine.time.time", return_value=16):
            self.assertTrue(self.db.read("test")["tasks"]["a"]["overdue"])
            self.db.finish("test", "a", t["ticket"], True, "late")
        self.assertEqual(self.db.read("test")["state"], "budget exhausted")
        self.db.control("test", "extend", "60")
        self.assertEqual(self.db.read("test")["available"], 59)

    def test_dispatch_after_dependency(self):
        cmd = [sys.executable, "-c", "pass"]
        plan = self.create(task("start", command=cmd),
                           *(task(k, command=cmd, needs=["start"]) for k in "abc"), workers=3)
        barrier = threading.Barrier(3, timeout=5)

        def complete(store, name, t, command):
            if t["id"] != "start":
                barrier.wait()
            store.finish(name, t["id"], t["ticket"], True, "ok")

        with patch("jstack.__main__.execute", complete):
            run_commands(self.db, "test", plan)
        self.assertEqual(self.db.read("test")["state"], "complete")

    def test_command_failure_and_log(self):
        plan = self.create(task("a", command=[sys.executable, "-c", "import sys; print(42); sys.exit(1)"]),
                           task("b", needs=["a"]))
        with self.assertRaises(ValueError):
            run_commands(self.db, "test", dict(plan, workers=2))
        run_commands(self.db, "test", plan)
        self.assertEqual(self.db.read("test")["state"], "blocked")
        self.assertEqual((self.db.folder / "test.a.1.log").read_text().strip(), "42")

    def test_timeout(self):
        plan = self.create(task("a", timeout=1, command=[sys.executable, "-c", "import time; time.sleep(5)"]))
        run_commands(self.db, "test", plan)
        self.assertIn("timeout", self.db.read("test")["tasks"]["a"]["evidence"])

    def test_studio(self):
        self.create(task("a"))
        worker = self.db.claim("test", "codex")
        with server(self.db, "test", 0) as http:
            thread = threading.Thread(target=http.serve_forever, daemon=True)
            thread.start()
            try:
                for method, path, headers, expected in [
                    ("GET", "/", {}, 200), ("GET", "/run.json", {}, 200),
                    ("GET", "/runs.db", {}, 404), ("POST", "/", {}, 501),
                    ("GET", "/", {"Host": "invalid"}, 403)
                ]:
                    conn = HTTPConnection("127.0.0.1", http.server_port, timeout=3)
                    conn.request(method, path, headers=headers)
                    response = conn.getresponse()
                    self.assertEqual(response.status, expected)
                    self.assertNotIn(worker["ticket"], response.read().decode())
                    conn.close()
            finally:
                http.shutdown()
                thread.join()
