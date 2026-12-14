"""Install project-local copies of jstack skills using only the standard library."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

SOURCE = Path(__file__).resolve().parent / "skills"
HOSTS = {"codex": ".agents", "claude": ".claude"}
MARKER = b"\n<!-- jstack sha256 "


def render(folder, name):
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith(f"---\nname: {folder.name}\ndescription: "):
        raise ValueError(f"Unexpected frontmatter in {folder}")
    description = json.loads(text.splitlines()[2].removeprefix("description: "))
    if not description or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        raise ValueError(f"Invalid skill definition for {name}")
    body = text.replace(f"name: {folder.name}\n", f"name: {name}\n", 1)
    body = body.replace(f"\n# {folder.name}\n", f"\n# {name}\n", 1).encode()
    return body + MARKER + hashlib.sha256(body).hexdigest().encode() + b" -->\n"


def managed(data):
    body, sep, digest = data.rpartition(MARKER)
    return sep and digest == hashlib.sha256(body).hexdigest().encode() + b" -->\n"


def plan(root, hosts, prefix, remove):
    jobs = []
    conflicts = []
    for host in hosts:
        base = root / HOSTS[host]
        # Retire only unchanged installer-owned copies on upgrade.
        if not re.fullmatch(r"[a-z0-9-]*", prefix):
            raise ValueError("Invalid skill prefix")
        retired = base / "skills" / (prefix + "studio") / "SKILL.md"
        if not any(p.is_symlink() for p in (base, base / "skills", retired.parent, retired)):
            if retired.is_file():
                old = retired.read_bytes()
                if managed(old):
                    jobs.append(("remove", retired, old, None))
        for folder in sorted(SOURCE.iterdir()):
            if not folder.is_dir():
                continue
            name = prefix + folder.name
            data = render(folder, name)
            directory = base / "skills" / name
            path = directory / "SKILL.md"
            for parent in (base, base / "skills", directory):
                if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                    raise ValueError(f"Refusing redirected or non-directory path {parent}")
            if host == "claude" and not remove:
                legacy = base / "commands" / f"{name}.md"
                if legacy.exists() or legacy.is_symlink():
                    conflicts.append(legacy)
                    continue
            if path.is_symlink() or (path.exists() and not path.is_file()):
                conflicts.append(path)
                continue
            if not path.exists():
                if not remove:
                    if directory.exists():
                        conflicts.append(directory)
                    else:
                        jobs.append(("install", path, None, data))
                continue
            old = path.read_bytes()
            if not managed(old):
                if not remove or MARKER in old:
                    conflicts.append(path)
                continue
            if remove or old != data:
                jobs.append(("remove" if remove else "update", path, old, data))
    if conflicts:
        raise ValueError("Existing or edited skills preserved. Resolve conflicts or use "
                         "--prefix jstack- before installing.\n" + "\n".join(map(str, conflicts)))
    return jobs


def apply(job):
    action, path, old, data = job
    if action == "install":
        path.parent.mkdir(parents=True)
        with path.open("xb") as output:
            output.write(data)
        return
    if path.is_symlink() or path.read_bytes() != old:
        raise ValueError(f"Changed during installation {path}")
    if action == "remove":
        path.unlink()
        if not any(path.parent.iterdir()):
            path.parent.rmdir()
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp.write(data)
    try:
        os.replace(temp.name, path)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.cwd(), help="Existing project root")
    parser.add_argument("--host", choices=[*HOSTS, "both"], default="both")
    parser.add_argument("--prefix", default="", help="Optional command prefix, e.g. jstack-")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    args = parser.parse_args()
    root = args.target.resolve(strict=True)
    if not root.is_dir():
        parser.error("Target must be a directory")
    hosts = HOSTS if args.host == "both" else [args.host]
    jobs = plan(root, hosts, args.prefix, args.uninstall)
    for job in jobs:
        print(job[0], job[1])
        if not args.dry_run:
            apply(job)
    print(len(jobs), "planned changes" if args.dry_run else "changes")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
