# Megacook engine

The coordinator runs in your project directory. Use `python3 -m jstack` from this checkout, or install the CLI in a virtual environment with `python3 -m pip install /path/to/jstack` and use `jstack` anywhere. Skill installation is separate.

## Run local commands

Read [the checks plan](../examples/checks.json) first. Treat a plan as executable code. Children inherit your working directory, environment, permissions and network access. Only run trusted plans and reviewed project code. Commands use argument arrays and receive no interactive input.

```sh
python3 -m jstack create checks examples/checks.json
python3 -m jstack run checks examples/checks.json
python3 -m jstack status checks
```

Creation registers a plan and its digest without running it. The runner verifies the supplied JSON against that digest, selects ready tasks and collects exit codes in the event history. Logs live under `.jstack/`. A second invocation of the same completed run skips completed work. Use a new ID for a new run or a changed plan.

| Plan field | Meaning |
| --- | --- |
| `goal`, `tasks` | Required title and nonempty list of tasks |
| `workers` | Concurrent claims per run, 1 by default, maximum 3 |
| `seconds` | Total worker-seconds including retries, default 300, maximum 86400 |
| `id`, `title` | Unique task identifier and human-readable label |
| `needs` | Task IDs that must finish successfully first |
| `group` | One active claim per group within a run. Give overlapping writers the same group. Defaults to task ID. |
| `timeout` | Per-attempt limit in seconds, default 60 |
| `command` | Argument array for local execution. Omit to require a manual claim. |

Identifiers use 1–64 ASCII letters, digits, hyphens or underscores, starting with a letter or digit. The engine rejects cycles and missing dependencies. Groups coordinate declared conflicts only. Use isolated worktrees for competing implementations.

## Coordinate two agent sessions

Start from [the team plan](../examples/team.json). Keep sessions in the same trusted project directory on a local disk. In a shell run the following.

```sh
python3 -m jstack create release examples/team.json
python3 -m jstack studio release
```

In the Codex session ask for `$swarm claim audit in engine run release and review the diff`. In Claude Code ask for `/swarm claim checks in engine run release and run the tests`. Each session uses its own ticket. The equivalent CLI operations for one worker are below.

```sh
python3 -m jstack claim release codex --task audit
# Do the work. Replace TICKET with the returned value and supply real evidence.
python3 -m jstack finish release audit TICKET "review notes in review.md"
```

Use `--failed` when reporting a failed attempt. When both tasks succeed, one session can claim `report`. The engine tracks the claims you issue. It does not launch model sessions, read private chats or measure token spend. For mixed plans, invoke `run` again when a manual step unlocks more commands.

## Pause, recover and resume

```sh
python3 -m jstack pause release
python3 -m jstack checkpoint release "Check pending reviewers before resuming"
python3 -m jstack status release
python3 -m jstack resume release
```

- Every transition persists in SQLite. Checkpoint adds a handoff note and prints the current snapshot. Check the recorded starting revision against your current tree before resuming. Code and working files are never rolled back.
- Pause blocks new claims while existing workers drain. Resume permits claims again. Restart the command runner if it already exited.
- A claim reserves the smaller of its timeout and the remaining whole seconds. Remaining budget excludes reservations. Unused seconds return on completion. Wall time includes startup and scheduling overhead. Time limits apply to worker occupancy, not billing.
- Local commands time out automatically. POSIX timeout handling terminates the child process group. Avoid detached or background jobs. Manual claims are cooperative. Overdue work stays visible, retains its slot and fails if reported late.
- After a crash, check for live workers and reconcile their files. Only after confirming the worker stopped, use `jstack recover release audit --worker-stopped`. This records failure and invalidates its ticket. Use `jstack retry release audit` to requeue it. Add time explicitly with `jstack extend release 300`. Recovery charges the elapsed interval, including downtime.
- Exit codes are 0 for success, 1 for incomplete command runs or failed task reports, 2 for invalid operations and 130 for keyboard interruption.

## Studio Floor

`jstack studio release --port 4191` serves a read-only board at http://127.0.0.1:4191 with one-second polling and a stale-data indicator. Stop with Ctrl+C. The view includes task titles, evidence, events and notes. Anyone with access to that loopback address can read the view. Keep it local. Tickets and log contents are excluded from the status endpoint.

Use a private local directory for `.jstack/`. Add it to the target project's Git ignore rules before running. The database and command logs can contain sensitive information. SQLite transactions coordinate multiple local processes. Distributed coordination and shared network filesystems are outside the supported configuration.
