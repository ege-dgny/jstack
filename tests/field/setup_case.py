"""Build a disposable, offline skill evaluation project and print its location."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
CASES = ("rageprompt", "proveit", "megacook", "battle", "swarm")


def setup(case):
    parent = Path(tempfile.mkdtemp(prefix="juice-"))
    project = parent / "arcade"
    project.mkdir()

    def git(*args):
        subprocess.run(["git", *args], cwd=project, check=True)

    git("init", "-q")
    (project / ".gitignore").write_text(".agents/\n.claude/\n__pycache__/\n")
    (project / "DESIGN.md").write_text(
        "A frame lasts 16 ms. Store the last three distinct scores in arrival order.\n"
        "Repeated scores keep their first position. Zero is a valid score.\n"
        "Each run starts empty. Output is a JSON array. No third-party dependencies.\n"
    )
    (project / "arcade.py").write_text('''import json
import sys


def recent(scores):
    return list(dict.fromkeys(scores))[:3]


if __name__ == "__main__":
    print(json.dumps(recent(map(int, sys.argv[1:]))))
''')
    (project / "test_arcade.py").write_text('''import unittest
from arcade import recent


class ScoreTests(unittest.TestCase):
    def test_repeat(self):
        self.assertEqual(recent([4, 4, 2]), [4, 2])

    def test_empty(self):
        self.assertEqual(recent([]), [])
''')
    (project / "playback.txt").write_text(
        "frame 100 airborne, jump pressed\nframe 101 grounded, no jump\n"
        "frame 200 grounded, jump pressed, jump starts\n"
    )
    git("add", ".")
    git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-qm", "Arcade baseline")
    if case == "battle":
        (project / "playback.txt").write_text("Unrelated local camera notes.\n")
        (project / "notes.txt").write_text("Local sketches.\n")
    subprocess.run([sys.executable, ROOT / "install.py", "--target", project],
                   stdout=subprocess.DEVNULL, check=True)
    return project


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    print(setup(parser.parse_args().case))
