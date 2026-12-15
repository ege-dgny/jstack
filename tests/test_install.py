import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}


class InstallTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project = Path(folder.name).resolve()
        self.codex = self.project / ".agents/skills"
        self.claude = self.project / ".claude/skills"

    def run_install(self, *args, success=True):
        result = subprocess.run([sys.executable, ROOT / "install.py", *args],
                                cwd=self.project, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def test_catalog_and_round_trip(self):
        self.assertTrue(NAMES)
        catalog = (ROOT / "docs/commands.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"^\| `/([a-z0-9-]+)", catalog, re.M), NAMES)
        guide = (ROOT / "docs/codex/README.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"^\| `\$([a-z0-9-]+)", guide, re.M), NAMES)
        self.run_install("--dry-run")
        self.assertFalse(list(self.project.iterdir()))
        self.run_install()
        for base in (self.codex, self.claude):
            self.assertEqual({p.name for p in base.iterdir()}, NAMES)
            for name in NAMES:
                path = Path(name) / "SKILL.md"
                source = (ROOT / "skills" / path).read_text()
                self.assertTrue((base / path).read_text().startswith(source))
        self.assertEqual(self.run_install().strip(), "0 changes")
        extra = self.codex / "pause/notes.txt"
        extra.write_text("mine")
        self.run_install("--uninstall")
        self.assertEqual(extra.read_text(), "mine")
        self.assertFalse(list(self.project.rglob("SKILL.md")))

    def test_custom_spell_survives_updates_and_removal(self):
        self.run_install()
        paths = [base / "inbox-rollup/SKILL.md" for base in (self.codex, self.claude)]
        body = "---\nname: inbox-rollup\ndescription: Summarize tickets.\n---\nCount open tickets.\n"
        for path in paths:
            path.parent.mkdir()
            path.write_text(body)
        self.run_install()
        self.run_install("--uninstall")
        for path in paths:
            self.assertEqual(path.read_text(), body)

    def test_collision_and_prefix(self):
        other = self.claude / "swarm/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("existing")
        self.run_install(success=False)
        self.assertFalse(self.codex.exists())
        self.run_install("--host", "claude", "--prefix", "jstack-")
        self.assertFalse(self.codex.exists())
        self.assertIn("name: jstack-swarm\n", (self.claude / "jstack-swarm/SKILL.md").read_text())
        self.run_install("--prefix", "jstack-", "--uninstall")
        self.assertEqual(other.read_text(), "existing")

    def test_retired_skill_cleanup(self):
        import hashlib
        body = b"---\nname: jstack-studio\n---\n"
        data = body + b"\n<!-- jstack sha256 " + hashlib.sha256(body).hexdigest().encode() + b" -->\n"
        old = self.codex / "jstack-studio/SKILL.md"
        edited = self.claude / "jstack-studio/SKILL.md"
        for path in (old, edited):
            path.parent.mkdir(parents=True)
            path.write_bytes(data)
        edited.write_bytes(data + b"local edits")
        self.run_install("--prefix", "jstack-", "--dry-run")
        self.assertTrue(old.exists())
        self.run_install("--prefix", "jstack-")
        self.assertFalse(old.exists())
        self.assertEqual(edited.read_bytes(), data + b"local edits")

    def test_legacy_command(self):
        command = self.project / ".claude/commands/gitthis.md"
        command.parent.mkdir(parents=True)
        command.write_text("existing command")
        self.run_install(success=False)
        self.assertFalse(self.codex.exists())
        self.assertEqual(command.read_text(), "existing command")

    def test_edited_copy(self):
        self.run_install()
        edited = self.claude / "swarm/SKILL.md"
        edited.write_text("local edits\n" + edited.read_text())
        self.run_install(success=False)
        self.run_install("--uninstall", success=False)
        self.assertTrue(edited.read_text().startswith("local edits"))
        self.assertTrue((self.codex / "swarm/SKILL.md").exists())

    def test_update(self):
        import shutil
        checkout = self.project / "source"
        checkout.mkdir()
        shutil.copy(ROOT / "install.py", checkout)
        shutil.copytree(ROOT / "skills", checkout / "skills")
        self.run_install()
        source = checkout / "skills/swarm/SKILL.md"
        source.write_text(source.read_text() + "\nNew behavior.\n")
        subprocess.run([sys.executable, checkout / "install.py"], cwd=self.project,
                       check=True, stdout=subprocess.PIPE)
        for host in (self.codex, self.claude):
            self.assertIn("New behavior.", (host / "swarm/SKILL.md").read_text())

    def test_paths(self):
        self.run_install("--prefix", "../", success=False)
        redirect = self.project / "elsewhere"
        redirect.mkdir()
        self.claude.parent.symlink_to(redirect, target_is_directory=True)
        self.run_install(success=False)
        self.assertFalse(list(redirect.iterdir()))
        self.assertFalse(self.codex.exists())

    @unittest.skipUnless(os.getenv("JSTACK_HOST_TESTS"), "optional installed CLI checks")
    def test_discovery(self):
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        self.run_install()
        with tempfile.TemporaryDirectory() as config:
            env = dict(os.environ, CODEX_HOME=config, CLAUDE_CONFIG_DIR=config,
                       CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1")

            def query(cmd, messages, match):
                with subprocess.Popen(cmd, env=env, cwd=self.project, stdin=subprocess.PIPE,
                                      stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                      text=True) as proc:
                    from threading import Timer
                    timer = Timer(60, proc.kill)
                    timer.start()
                    try:
                        for message in messages:
                            print(json.dumps(message), file=proc.stdin, flush=True)
                        for line in proc.stdout:
                            response = json.loads(line)
                            if match(response):
                                return response
                        self.fail(f"No discovery response from {cmd[0]}")
                    finally:
                        timer.cancel()
                        proc.kill()

            codex = query(["codex", "app-server"], [
                dict(id=1, method="initialize", params=dict(clientInfo=dict(name="test", version="1"))),
                dict(method="initialized"),
                dict(id=2, method="skills/list", params=dict(cwds=[str(self.project)], forceReload=True))
            ], lambda r: r.get("id") == 2)
            found = codex["result"]["data"][0]["skills"]
            self.assertFalse(NAMES - {s["name"] for s in found if s["enabled"] and s["scope"] == "repo"})
            claude = query(["claude", "-p", "--input-format", "stream-json",
                            "--output-format", "stream-json", "--verbose"], [
                dict(type="control_request", request_id="1", request=dict(subtype="initialize"))
            ], lambda r: r.get("type") == "control_response")
            commands = claude["response"]["response"]["commands"]
            self.assertFalse(NAMES - {c["name"] for c in commands if "(project)" in c["description"]})


if __name__ == "__main__":
    unittest.main()
