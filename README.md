# jstack · Juicer Stack

**Give the swarm a job board.** 33 skills for Codex and Claude Code, a local task runner, and a live pixel-art studio where you can see who’s working, what finished and what needs attention.

Inspired by xQc’s Megacook streams. Independent community project, unaffiliated with xQc.

[Try the engine](#try-the-engine) · [Install skills](#install-skills) · [All 33 commands](docs/commands.md) · [Engine guide](docs/engine.md) · [Download demo video](https://raw.githubusercontent.com/ege-dgny/jstack/main/docs/demo.mp4)

![Studio Floor with three active workers, dependencies, time budget and activity log](docs/studio.png)

## Try the engine

Python 3.9+ and Git. The demo needs no API keys, model calls or runtime dependencies.

```sh
git clone https://github.com/ege-dgny/jstack.git
cd jstack
python3 -m jstack create arcade examples/demo.json
python3 -m jstack studio arcade
```

Open **http://127.0.0.1:4191**. In a second terminal in the same checkout, start the run.

```sh
python3 -m jstack run arcade examples/demo.json
```

Watch one brief unlock three parallel tasks, then a playtest and a final build. The [demo](examples/demo.json) simulates game work with timers. The scheduler, reservations, logs and progress are real. To run actual checks, try [the test plan](examples/checks.json). Only execute plans you trust. Commands run with your local permissions.

## What you can do

| Workflow | Example |
| --- | --- |
| Turn a rough prompt into a brief | `$rageprompt the exit disappears under the neon lights` |
| Compare implementations in separate worktrees | `/battle try two ways to reduce frame time` |
| Split work between existing agent sessions | [Claim a release review in Codex and a test pass in Claude Code](docs/engine.md#coordinate-two-agent-sessions) |
| Pause and pick up later | Stop new claims, save a handoff and resume from SQLite |
| Check the actual result | `$proveit the installer preserves locally edited skills` |

The skills are portable instructions. The engine runs local command arrays and tracks work claimed by existing agent sessions. It never starts paid agents automatically. The dashboard shows registered tasks only.

## Install skills

From a checkout with Python 3.9 or newer, run the installer. The default target is the current directory.

```sh
python3 install.py --dry-run
python3 install.py
```

Start a fresh agent session in that directory. Try a read-only request first.

| Goal | Codex | Claude Code |
|---|---|---|
| Find a workflow | `$spells compare two designs` | `/spells compare two designs` |
| Translate feedback | `$rageprompt the lighting hides the exit` | `/rageprompt the lighting hides the exit` |
| Coordinate work | `$swarm in parallel, review rendering and tests separately` | `/swarm in parallel, review rendering and tests separately` |
| Verify a claim | `$proveit the installer preserves edited skills` | `/proveit the installer preserves edited skills` |

See the [full command catalog](docs/commands.md) for inputs, expected outputs and manual acceptance scenarios. Skills provide instructions to the model. For example, `studio` reports available evidence, and `pause` requests a cooperative stop once the host processes the message. Neither can monitor or interrupt a different session independently.

## Install elsewhere, update or remove

```sh
python3 install.py --target /path/to/project --host both
python3 install.py --target /path/to/project --host claude --prefix jstack-
python3 install.py --target /path/to/project --host claude --prefix jstack- --uninstall
```

- Choose `codex`, `claude` or `both`. The installer copies each [canonical skill](skills/megacook/SKILL.md) into `.agents/skills` and/or `.claude/skills`. Copies are self-contained. This checkout ignores its generated directories. Other projects can choose whether to track theirs.
- Rerun with the same options to update unchanged copies. A checksum protects local edits. Edit the canonical source for lasting changes. Use `--uninstall` with matching options to remove managed copies.
- Preflight checks catch destination conflicts and same-name project Claude commands before writing. Inspect global or plugin conflicts separately. Use `--prefix jstack-` for names like `$jstack-swarm` and `/jstack-swarm`. A different prefix creates another installation.
- Run `python3 tests/test_install.py` for installer tests. With both CLIs installed, `JSTACK_HOST_TESTS=1 python3 tests/test_install.py` also checks local discovery in a temporary Git project without submitting a model prompt.

## Research

Start with [how xQc delegates](research/prompting-habits.md), then explore the [utility inventory](research/utilities.md) and [command catalog](docs/commands.md).

A typical flow would turn a rough complaint into a testable brief with `/rageprompt`, split independent work with `/swarm`, check progress with `/studio` and demonstrate the outcome with `/proveit`. A user can interrupt with `/pause`.

- [Viewing log](research/transcripts/README.md) covers four clips, three screenshots and the accompanying posts.
- [Reference comparison](research/reference-comparison.md) explains what jstack borrows from gstack, pstack and ECC.
- [Design principles](docs/philosophy.md) describe how to translate expressive prompts into bounded work.
- [Source manifest](research/sources.json) pins repository revisions and records local asset sizes and SHA-256 hashes.

## Maintainer archive

The reference clones, media, raw transcription and screenshots stay in this workspace and are ignored by Git. The archive is excluded from the public repository. The source links and research notes remain usable in a fresh checkout. The pinned clones contain one revision each, including the full Cursor plugins tree with pstack inside it.

Run `python3 research/verify.py` from this workspace with Git and FFmpeg installed to check the archive, decode the clips, verify reference revisions and check documentation links.
