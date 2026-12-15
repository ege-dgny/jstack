# Using jstack inside Codex

[Demo prompts, full answers and evaluations](results.md) · [All skill contracts](../commands.md) · [Optional task runner](../engine.md)

## First session

1. Open the project you want to work on in Codex. For a first trial use a disposable copy or a clean branch. Review any project instructions and keep normal permission checks enabled.
2. In a fresh session type `$` and select a skill, or paste a full prompt such as `$spells I need to validate a data export. Which skills fit?`. If you installed with a prefix, include it, for example `$jstack-proveit`.
3. Give the skill an artifact, a concrete outcome and a boundary. For example, `$proveit Check that replaying migration.sql leaves the same rows. Use only in-memory SQLite. No edits.`
4. Review the answer, actual diff and reproduction steps. A diagnosis can be useful even if it disproves your claim. To request a change explicitly follow up with `$megacook Fix the repeated inserts and add a regression test. Preserve existing labels.`

If the skill is missing, check that the correct project is open and restart the session. Project installations live under `.agents/skills`. User installations live under `$CODEX_HOME/skills` (usually `~/.codex/skills`). Avoid multiple versions of the same name. For a project without jstack, run `python3 install.py --target /path/to/project --host codex --dry-run` from the jstack checkout, then repeat without `--dry-run` after review. The installer defaults to project scope. The optional Python engine is separate.

Inside the interactive Codex prompt type the dollar sign as shown. From a POSIX shell quote the entire request so the shell does not expand the skill name.

```sh
codex exec --ephemeral --sandbox read-only '$proveit Check the quickstart command against the local CLI. No edits.'
```

A skill is an instruction set. It runs with the tools, permissions and costs of the selected Codex session. Review unfamiliar scripts or plans first. Use synthetic inputs and a sandbox for trials. A read-only assignment may still execute project code. The engine is unnecessary for the examples below.

## Discover and create spells

Start with the outcome. No special command grammar is required. For Claude Code swap the leading dollar sign for a slash.

- **Find an existing skill.** `$spells find a way to compare two approaches to caching` ranks available matches and shows their actual invocation names.
- **Discover missing workflows.** `$spells discover two new spells from our contributor guide and repeated review comments. Stay local.` returns proposals and explains what each adds. It leaves files alone.
- **Search outside the project.** `$spells discover spreadsheet skills in the public Codex catalog. Include sources and required access.` asks for verified options where a catalog is accessible. Review candidates separately before installing.
- **Preview a custom skill.** `$spells draft inbox-rollup for Friday ticket triage` returns Markdown in chat.
- **Create one.** `$spells create inbox-rollup from README.md. Count open tickets by area, flag missing owners by row number and never modify the input CSV.` writes a new project skill when permitted. Add “for both Codex and Claude Code” to target both hosts.
- **Teach a correction.** `$spells save this as a spell called release-proof. When I ask for release evidence, show the tested revision and skipped checks. Never publish.`

By default the new file belongs to the current project and host. Check `.agents/skills/inbox-rollup/SKILL.md` for Codex or `.claude/skills/inbox-rollup/SKILL.md` for Claude Code. Review the file before sharing it. Custom skills are separate from the 32 bundled ones. The jstack installer leaves them in place on upgrade and removal.

If a host blocks skill installation, creation can still save a review copy at `spells/inbox-rollup/SKILL.md` or return the draft inline. Review it before placing it at the intended path through an authorized editor. A review copy is inactive. Start a fresh session if necessary. Check that the new skill is listed before calling `$inbox-rollup reports.csv`. For a conflicting name, supply a new name instead of overwriting an existing skill.

## Pick a skill by the outcome

These are example prompts for your own project. Substitute real paths and constraints. See the [results](results.md) for the subset actually run.

### Understand a request

| Codex prompt | Look for |
|---|---|
| `$spells discover missing workflows for our nightly import` | Existing matches and proposed skills |
| `$rageprompt Our search forgets filters on Back. Keep the sort. Draft only.` | A brief with protected behavior |
| `$dictionary The report doubles orders after a join. Explain likely terms and a test.` | A way to distinguish causes |
| `$reference Compare the attached onboarding examples for keyboard access.` | Observable criteria tied to each source |
| `$workspace Check local prerequisites for running this notebook. No installs.` | Missing tools and reproducible setup |
| `$storyboard Map the first export from signup through error recovery.` | Steps, visible feedback and recovery |
| `$promptvengers Review our caching decision from product, engineering and QA perspectives.` | Tradeoffs and a decisive experiment |

### Deliver and coordinate

| Codex prompt | Look for |
|---|---|
| `$megacook Fix the CSV exporter, preserve quoted newlines and test the CLI.` | Working change and replay evidence |
| `$swarm Audit docs and examples against the API schema. Only edit docs.` | Ownership, independent tasks and reconciliation |
| `$matrix Coordinate migration, SDK and docs owners around one API contract.` | Handoffs and dependency order |
| `$battle Compare two indexing strategies on the same local fixture. Keep both.` | Comparable trials and a decision or tie |
| `$lockin Get the flaky date test reproducible. Stop after two attempts.` | A bounded investigation |
| `$juice Use one extra local check to challenge the timezone assumption.` | What additional effort established |
| `$framework Build a minimal file-in, JSON-out converter with one test.` | A runnable first path |
| `$prototype Test whether a keyboard-only filter could work in a disposable page.` | A small demonstration of one hypothesis |
| `$adminpanel Add dev-only controls for resetting the local queue fixture.` | Verified exclusion from production |

### Evaluate a result

| Codex prompt | Look for |
|---|---|
| `$proveit Is this SQLite migration safe to repeat? Check in memory.` | Evidence or a counterexample |
| `$playtest Follow QUICKSTART.md exactly and report the first failure.` | A walkthrough of the actual interface |
| `$grief Try empty, repeated and interrupted imports on a disposable local fixture.` | A minimal failure sequence |
| `$ratcheck Compare FIFO and shortest-job-first for mean and worst wait.` | Incentives and distributional tradeoffs |
| `$isitfun Does the tutorial get people to a useful result? Use the supplied session notes.` | Observations separated from opinions |
| `$gamefeel Compare time to first progress and completion for both CLI builds.` | Matched responsiveness measurements |
| `$simulate Replay 20 seeded demand scenarios with the local capacity model.` | Trial totals and failing seeds |
| `$scuffed Rank friction in the mobile invoice flow using these recordings.` | Impact and reproducible steps |
| `$neveragain Turn this failing import into a regression test. Show red and green.` | Proof the test catches the original problem |
| `$crank Profile the local batch job and target 2 seconds on this fixture.` | Comparable performance data |
| `$unslop Simplify duplicated validation without changing error messages.` | Smaller implementation and preserved behavior |

### Save and hand off

| Codex prompt | Look for |
|---|---|
| `$pause Pause dispatch for engine run audit and list active work.` | Confirmed state and remaining workers |
| `$checkpoint Record a handoff for the next session including unverified claims.` | Revision, decisions and next steps |
| `$cookbook Draft a reusable release checklist skill from this verified session.` | A sanitized draft for review |
| `$gitthis Inspect the changes and suggest commit groups. Do not stage or commit.` | Scoped changes and messages |
| `$shipit Assess release readiness locally. No push or publication.` | Release checks, risks and blockers |

For persistent tracking, create a [named run](../engine.md#coordinate-two-agent-sessions) before claiming work. A plain Codex session can work without a run. Neither the skill name nor the CLI starts paid agent sessions by itself.
