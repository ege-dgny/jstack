# jstack · Juicer Stack

**Run your swarm from the terminal.** jstack combines 32 skills for Codex and Claude Code with a local CLI for parallel tasks, worker budgets and resumable runs.

Inspired by xQc’s Megacook streams. Independent community project, unaffiliated with xQc.

[Try the engine](#try-the-engine) · [Install skills](#install-skills) · [All 32 commands](docs/commands.md) · [Engine guide](docs/engine.md)

## Try the engine

Python 3.9+ and Git. The demo needs no API keys, model calls or runtime dependencies.

```sh
git clone https://github.com/ege-dgny/jstack.git
cd jstack
python3 -m jstack create arcade examples/demo.json
python3 -m jstack run arcade examples/demo.json
python3 -m jstack status arcade
```

One brief unlocks three parallel tasks, then a playtest and a final build. The [demo](examples/demo.json) simulates game work with timers. The scheduler, reservations, logs and progress are real. To run actual checks, try [the test plan](examples/checks.json). Only execute plans you trust. Commands run with your local permissions.

## Five workflows to start with

| Intent | Claude Code | Codex | What comes back |
| --- | --- | --- | --- |
| Turn a rant into a brief | `/rageprompt` | `$rageprompt` | One prompt that preserves examples, taste and boundaries |
| Deliver a working change | `/megacook` | `$megacook` | Integrated work with a replayable check for each requirement |
| Divide independent work | `/swarm` | `$swarm` | An owner and result per task, plus the combined check |
| Compare approaches | `/battle` | `$battle` | Isolated trials, common tests and a reasoned decision or tie |
| Challenge a claim | `/proveit` | `$proveit` | A counterexample, bounded verification or an explicit gap |

Try `/rageprompt I hit jump BEFORE landing and it eats my press. Leave the height alone.` A useful rewrite identifies **jump buffering**, preserves the normal jump and asks for a replay that distinguishes an early tap from a late one. [Run the five practice cases](tests/field/README.md) or [read the coaching notes](research/transcripts/README.md#coaching-lesson).

## What you can do

| Workflow | Example |
| --- | --- |
| Turn a rough prompt into a brief | `$rageprompt the exit disappears under the neon lights` |
| Compare implementations in separate worktrees | `/battle try two ways to reduce frame time` |
| Split work between existing agent sessions | [Claim a release review in Codex and a test pass in Claude Code](docs/engine.md#coordinate-two-agent-sessions) |
| Pause and pick up later | Stop new claims, save a handoff and resume from SQLite |
| Check the actual result | `$proveit the installer preserves locally edited skills` |

The skills are portable instructions. The engine runs local command arrays and tracks work claimed by existing agent sessions. It never starts paid agents automatically.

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

See the [full command catalog](docs/commands.md) for inputs, expected outputs and manual acceptance scenarios.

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

A typical flow would turn a rough complaint into a testable brief with `/rageprompt`, split independent work with `/swarm`, check progress with `jstack status RUN` and demonstrate the outcome with `/proveit`. A user can interrupt with `/pause`.

- [Viewing log](research/transcripts/README.md) covers five clips, three screenshots and the accompanying posts.
- [Reference comparison](research/reference-comparison.md) explains what jstack borrows from gstack, pstack and ECC.
- [Design principles](docs/philosophy.md) describe how to translate expressive prompts into bounded work.
- [Source manifest](research/sources.json) pins repository revisions and records local asset sizes and SHA-256 hashes.

## Maintainer archive

The reference clones, media, raw transcription and screenshots stay in this workspace and are ignored by Git. The archive is excluded from the public repository. The source links and research notes remain usable in a fresh checkout. The pinned clones contain one revision each, including the full Cursor plugins tree with pstack inside it.

Run `python3 research/verify.py` from this workspace with Git and FFmpeg installed to check the archive, decode the clips, verify reference revisions and check documentation links.
