# jstack · Juicer Stack

**Run your swarm from the terminal.** jstack combines 32 skills for Codex and Claude Code with a local CLI for parallel tasks, worker budgets and resumable runs.

Inspired by xQc’s Megacook streams. Independent community project, unaffiliated with xQc.

[Codex guide](docs/codex/README.md) · [Demo results](docs/codex/results.md) · [Try the engine](#try-the-engine) · [Install skills](#install-skills) · [All 32 commands](docs/commands.md) · [Engine guide](docs/engine.md)

## Five skills to start with

Use `/name` in Claude Code or `$name` in Codex. Give the skill a goal, the relevant files and any limits.

| Claude Code | Codex | What it does |
| --- | --- | --- |
| `/megacook` | `$megacook` | Takes a goal from investigation through implementation. Reproduces the problem, makes the change and checks the result through the real user workflow. |
| `/swarm` | `$swarm` | Splits independent tasks among available workers, gives each a clear owner and checks the combined result. Keeps tightly coupled edits together. |
| `/dictionary` | `$dictionary` | Turns a vague symptom into precise terms. Explains each in plain language and gives you a test to tell the possible causes apart. |
| `/spells` | `$spells` | Finds existing skills, suggests missing workflows and creates reusable project skills from your own instructions or corrections. |
| `/juice` | `$juice` | Spends a bounded amount of extra effort on the weakest part of an answer. Runs another check or comparison and reports what changed. |

### Example workflow

Suppose a weekly report sometimes counts orders twice. Start with the symptom and move toward a verified fix.

```text
$dictionary Why might joining orders to status history double the total?
$swarm In parallel, check the query and the test fixtures. Report findings only.
$megacook Fix the confirmed cause and add a regression test. Keep the CSV format.
$juice Use one extra local check to test an order with no status history.
$spells create report-check to repeat these checks on future reports without editing data.
```

Parallel execution depends on the host and its permissions. Juice works within existing limits and cannot increase your subscription or token quota.

## Discover and create spells

A spell is a skill you can reuse. Ask Codex to find a match, suggest a missing workflow or create one directly. In Claude Code use `/spells` instead of `$spells`.

```text
$spells find a way to check whether a migration is safe to repeat
$spells discover three missing workflows from our project docs
$spells create inbox-rollup to summarize open tickets by area and flag missing owners. Never edit the CSV.
```

After Codex confirms the new skill is available, try `$inbox-rollup reports.csv`. Use `draft` for a preview without file changes. [See scope, catalog search and examples](docs/codex/README.md#discover-and-create-spells).

## What you can do

| Workflow | Example |
| --- | --- |
| Turn a rough prompt into a brief | `$rageprompt the filter resets when I go back to invoices` |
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
| Translate feedback | `$rageprompt the report doubles some orders` | `/rageprompt the report doubles some orders` |
| Coordinate work | `$swarm in parallel, review documentation and tests separately` | `/swarm in parallel, review documentation and tests separately` |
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

## Try the engine

The optional local runner works independently of the skills. With Git and Python 3.9+, review [the checks plan](examples/checks.json) and run the following in a fresh checkout.

```sh
git clone https://github.com/ege-dgny/jstack.git
cd jstack
python3 -m jstack create verify examples/checks.json
python3 -m jstack run verify examples/checks.json
python3 -m jstack status verify
```

The plan runs the engine and installer tests before previewing local skill changes. It needs no model calls. Only execute trusted plans. Commands run with your local permissions.

## Contributing

Built by [Ege Doğanay](https://github.com/ege-dgny) and released under the [MIT License](LICENSE). Contributions are welcome. [Report a bug or propose a skill](https://github.com/ege-dgny/jstack/issues/new/choose), [fork the repository](https://github.com/ege-dgny/jstack/fork) or [open a pull request](https://github.com/ege-dgny/jstack/compare).

Read [CONTRIBUTING.md](CONTRIBUTING.md) for setup and tests. Use [private security reporting](SECURITY.md) for sensitive issues.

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
