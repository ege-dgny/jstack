"""Check the local jstack research snapshot without fetching or changing files."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
research = root / "research"
manifest = json.loads((research / "sources.json").read_text())


def check(condition, message):
    if not condition:
        raise SystemExit(message)


sources = manifest["sources"]
check(len({s["id"] for s in sources}) == len(sources) == 7, "Expected seven sources")
files = [f for source in sources for f in source["files"]] + manifest["derived"]
clips = 0
for entry in files:
    path = research / entry["path"]
    check(path.stat().st_size == entry["bytes"], f"Size mismatch in {path}")
    check(hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"],
          f"Digest mismatch in {path}")
    if path.suffix == ".mp4":
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", path,
                        "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"], check=True)
        clips += 1
check(clips == 5, "Expected five clips")
check(len(manifest["references"]) == 3, "Expected three reference repositories")
for repo in manifest["references"]:
    def git(*args):
        return subprocess.check_output(["git", "-C", root / repo["path"], *args],
                                       text=True).strip()
    check(git("rev-parse", "HEAD") == repo["commit"], f"Revision changed in {repo['path']}")
    check(git("remote", "get-url", "origin") == repo["url"], f"Origin changed in {repo['path']}")
check((root / "references/cursor-plugins/pstack/README.md").is_file(), "Missing pstack")

docs = [root / "README.md", *research.rglob("*.md"), *(root / "docs").rglob("*.md")]
for doc in docs:
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        if link.startswith("https://"):
            continue
        name, _, fragment = link.partition("#")
        target = doc.parent / name if name else doc
        check(target.is_file(), f"Broken link in {doc}: {link}")
        if fragment:
            headings = re.findall(r'^#+ (.*)$', target.read_text(), re.M)
            headings = [re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', h) for h in headings]
            anchors = [re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings]
            check(fragment in anchors, f"Missing heading in {target}: {fragment}")
commands = re.findall(r'^\| `/([a-z0-9-]+)', (root / "docs/commands.md").read_text(), re.M)
skill_names = sorted(path.parent.name for path in (root / "skills").glob("*/SKILL.md"))
check(skill_names and sorted(commands) == skill_names, "Catalog and skill folders differ")
print(f"Verified {len(sources)} sources, {len(files)} files, {clips} playable clips, "
      f"3 repositories, {len(docs)} documents and {len(commands)} command names.")
