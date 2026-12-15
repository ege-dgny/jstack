# jstack 🧃

32 skills for Claude Code and Codex, inspired by xQc’s megacook streams.

## install

Run from your project directory with Git and Python 3.9+.

```sh
git clone --depth 1 https://github.com/ege-dgny/jstack.git "$HOME/jstack" &&
  python3 "$HOME/jstack/install.py" --host both
```

For just Claude Code or Codex, replace `--host both` with `--host claude` or `--host codex`.

## usage

Start a fresh session in your project. Try `/megacook fix the CSV export and add a regression test` in Claude Code or `$megacook fix the CSV export and add a regression test` in Codex.

| Claude Code | Codex | What it does |
| --- | --- | --- |
| `/megacook` | `$megacook` | Investigate, implement and verify a change. |
| `/swarm` | `$swarm` | Split independent tasks across available workers. |
| `/dictionary` | `$dictionary` | Translate rough feedback into precise technical terms. |
| `/spells` | `$spells` | Discover skills or create your own. |
| `/juice` | `$juice` | Run an extra check within your budget. |

[All 32 skills](docs/commands.md) · [Demos](docs/codex/results.md) · [Optional CLI](docs/engine.md) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)
