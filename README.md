# jstack 🧃

**the juicer stack. 32 skills for Claude Code and Codex.**

i'm [ege](https://github.com/ege-dgny). i watched xQc explain what he meant by “swarm” and, in the same breath, tell his agent to get the biome guys back to work. [that clip](https://www.instagram.com/reel/Dg2qE-uI4lN/) is basically the spec for `/swarm`.

my favorite part of the [prompting lesson](https://x.com/alexmichael/status/2132289701050532012) was when xQc realized he could turn the stuff he kept telling his agent into his own spells.

so i built jstack. you can rant at it for five minutes, ask it what the hell the thing you're describing is called, then tell it to megacook. and when it says “fixed”, you get to say `/proveit`.

[download zip](https://github.com/ege-dgny/jstack/archive/refs/heads/main.zip) · [install](#install) · [all 32 skills](docs/commands.md) · [real prompts and outputs](docs/codex/results.md)

## install

open a terminal **in the project you want to work on**. you'll need Python 3.9+ and either Claude Code or Codex. the skills don't need any pip packages. the commands below use a macOS or Linux shell.

### download with git

```sh
git clone https://github.com/ege-dgny/jstack.git "$HOME/jstack"
```

no git? [download the zip](https://github.com/ege-dgny/jstack/archive/refs/heads/main.zip), unzip it and move the extracted folder to your home directory. rename it from `jstack-main` to `jstack`.

### pick your agent

stay in your project directory. run **one** of these.

```sh
# Claude Code — /megacook, /swarm, /spells
python3 "$HOME/jstack/install.py" --host claude

# Codex — $megacook, $swarm, $spells
python3 "$HOME/jstack/install.py" --host codex

# both
python3 "$HOME/jstack/install.py" --host both
```

add `--dry-run` to preview the files first. the installer copies Markdown skills into `.claude/skills/` or `.agents/skills/` in the current project. open a fresh session there.

## just megacook it

give it the annoying thing you were about to fix yourself. here's one you can adapt.

**Claude Code**

```text
/megacook our csv export is cooked. "Doe, Jane" turns into two columns
and 001 comes back as 1. reproduce it, fix it and show me the exported file.
```

**Codex**

```text
$megacook our csv export is cooked. "Doe, Jane" turns into two columns
and 001 comes back as 1. reproduce it, fix it and show me the exported file.
```

megacook follows the bug from the input to the file the user actually gets. if the exporter wrote `001` and your spreadsheet ate the zeros, that's a pretty good thing to know **before** rewriting the exporter.

want to try something read-only first? type `/spells what can you help me with in this repo?` in Claude Code or `$spells what can you help me with in this repo?` in Codex.

## five spells i'd start with

| Claude Code | Codex | when to use it |
| --- | --- | --- |
| `/megacook` | `$megacook` | you know what should happen. let the agent trace it, build it and show you how to check it. |
| `/swarm` | `$swarm` | you've got work that can happen at the same time. give each piece an owner and check that it all works together. |
| `/dictionary` | `$dictionary` | you can describe the problem but don't know the words. learn the terms and how to tell them apart. |
| `/spells` | `$spells` | you've explained the same thing three times. find a skill that does it or make your own. |
| `/juice` | `$juice` | you've got time for one more check. spend it on the part of the answer most likely to be wrong. |

## what i'd actually type

**Claude Code**

```text
/dictionary why does the revenue number double when i join orders to status history?
/swarm check the query and the test data in parallel. tell me where the extra rows come from.
/megacook fix the double counting. keep the report format exactly the same.
/juice give it one more pass. what happens to orders with no status history?
/proveit run it on a tiny dataset where we can add up the total by hand.
```

**Codex**

```text
$dictionary why does the revenue number double when i join orders to status history?
$swarm check the query and the test data in parallel. tell me where the extra rows come from.
$megacook fix the double counting. keep the report format exactly the same.
$juice give it one more pass. what happens to orders with no status history?
$proveit run it on a tiny dataset where we can add up the total by hand.
```

send these one at a time. let the answer change what you ask next.

one thing i took from the stream was **don't swarm everything**. if three agents need to edit the same six lines, congratulations, you just invented a merge conflict. swarm keeps coupled work together. parallel execution depends on your host and permissions. juice works within your existing budget.

## make your own spells

say you spend every friday counting open support tickets and chasing people who forgot to assign an owner. teach the agent once.

| | Claude Code | Codex |
| --- | --- | --- |
| discover | `/spells discover repeated work in our support docs` | `$spells discover repeated work in our support docs` |
| create | `/spells create inbox-rollup to count open tickets by area and flag missing owners. never edit the csv.` | `$spells create inbox-rollup to count open tickets by area and flag missing owners. never edit the csv.` |
| use it | `/inbox-rollup reports.csv` | `$inbox-rollup reports.csv` |

`inbox-rollup` is yours to create. it isn't bundled. use `draft` if you want to read the instructions first. if your agent can't write to its skills folder, you'll get a draft to review and install. [how custom spells work](docs/codex/README.md#discover-and-create-spells)

## does it work?

i ran [ten demos in Codex](docs/codex/results.md). my favorite was a SQLite migration that ran twice without a single error.

| after | ready | done |
| --- | ---: | ---: |
| first run | 1 | 1 |
| second run | 2 | 2 |

`IF NOT EXISTS` protected the table. the inserts ran every time. [here's the exact prompt, answer and reproduction](docs/codex/results.md#proveit).

the [CSV fix](docs/codex/results.md#megacook) also passed a separate check with 1,000 generated rows. the [swarm demo](docs/codex/results.md#swarm) used one worker, so it tells you nothing about parallel speedups. these are small, reproducible examples. i haven't benchmarked jstack against a plain agent.

[inputs and generated files](docs/codex/artifacts.md) · [practice cases](tests/field/README.md) · [Codex guide](docs/codex/README.md)

<details>
<summary>update, remove or avoid a name collision</summary>

from your project directory, update the download and rerun the installer with the same host and prefix. for a zip install, replace the download with a freshly extracted copy instead of running git pull.

```sh
# update a git download
git -C "$HOME/jstack" pull --ff-only

# update Claude Code skills
python3 "$HOME/jstack/install.py" --host claude

# update Codex skills
python3 "$HOME/jstack/install.py" --host codex
```

if another stack already owns a name, add `--prefix jstack-` on the first install. that gives you `/jstack-swarm` in Claude Code and `$jstack-swarm` in Codex. changing the prefix creates a separate installation.

```sh
# remove the unprefixed Claude Code and Codex copies from this project
python3 "$HOME/jstack/install.py" --host both --uninstall
```

use the same prefix when uninstalling. the installer checks for local edits and leaves your custom spells alone.

</details>

<details>
<summary>optional CLI for runs that need a checkpoint</summary>

the skills work without the engine. if you want a persistent queue, task claims and worker budgets, try the [checks plan](examples/checks.json) from the jstack download. the checks need Git and run locally without calling a model.

```sh
cd "$HOME/jstack"
python3 -m jstack create verify examples/checks.json
python3 -m jstack run verify examples/checks.json
python3 -m jstack status verify
```

use a fresh run ID to start over. review plans first. commands inherit your local permissions and environment. the runner tracks work claimed by existing agent sessions. it doesn't start paid agents for you.

[engine guide](docs/engine.md) · [security](SECURITY.md)

</details>

## make it yours

if you've got a spell so good you get annoyed when you open a repo without it, [send a PR](CONTRIBUTING.md). include the prompt you used and what happened. [bug reports](https://github.com/ege-dgny/jstack/issues/new/choose) are welcome too.

i borrowed ideas from [gstack](https://github.com/garrytan/gstack), [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [ECC](https://github.com/affaan-m/ECC). [here's what stuck](research/reference-comparison.md). the [stream notes](research/transcripts/README.md) are here if you want to see where the spells came from.

[MIT](LICENSE) · [Ege Doğanay](https://github.com/ege-dgny) · independent project, unaffiliated with xQc.
