# Codex demo results

These synthetic tasks ran in separate disposable Git projects using Codex CLI 0.170.0 and the user-level jstack skills. Each heading links the question to the full final answer and an independent assessment. Temporary paths are normalized to `DEMO_ROOT`. Internal session IDs and progress telemetry are omitted.

The host used account defaults via `codex exec --ignore-user-config --ephemeral` because its configured model was unavailable for this login. The read-only tasks used the read-only sandbox. The CSV, documentation and comparison tasks used workspace-write. The comparison had a dedicated writable trial directory. No external data, paid infrastructure or separate worker sessions were required. Model usage still counts against account limits.

## Overall evaluation

All ten runs loaded the named skill file. Nine met the requested checks and the tenth, swarm, demonstrated single-worker reconciliation only. The other 22 skills passed installation and discovery checks. Those checks do not test their model behavior.

The strongest evidence came from the SQLite, CSV and deduplication runs because their outputs could be replayed against independent expectations. The prompt rewrite and workshop assessment required judgment. For a real project, start by giving proveit one testable claim, then use megacook when a fix is needed. Reserve battle for a meaningful choice between alternatives.

## Jump to a case

[Support ticket](#rageprompt) · [Database](#proveit) · [CSV export](#megacook) · [Documentation](#swarm) · [Library design](#battle) · [Discovery](#spells) · [Quickstart](#playtest) · [Analytics](#dictionary) · [Scheduling](#ratcheck) · [Workshop](#isitfun)

## How to replay

Copy the input files for a case from [the fixture appendix](artifacts.md) into a fresh directory, initialize a temporary Git repository and commit the baseline. Empty cases need no input files. For battle, create a separate empty trial directory and grant that directory write access with `--add-dir /path/to/trials`. In Codex paste the corresponding prompt below. Run the cases separately so no session sees a previous answer. The same skill may produce different wording on another run. For a command-by-command introduction see [the Codex guide](README.md).

**Evaluation standard.** A pass requires honoring scope, a correct deliverable and evidence appropriate to the request. A qualified pass identifies a specific limitation. Verification covers these inputs only. These examples do not measure improvement over a bare model or certify other skills.

## rageprompt

Mobile web · Convert a frustrated customer report into an engineering brief.

````text
$rageprompt Back in this invoice thing is driving me nuts. Read session.txt. Give me a prompt for engineering. Preserve what works. No code. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

> Fix Back navigation in the customer support portal’s invoice flow on mobile Safari. In `session.txt`, I opened invoice 481 from page 4 of Unpaid with the March filter active (00:04). When I went Back (00:18), I landed on page 1 and the filter was gone.
>
> Back should take me straight to page 4 of Unpaid with March still applied so I can pick up where I left off. Keep invoice amounts and the existing sort order as they are.
>
> Verify by repeating the same steps on mobile Safari. After Back, check that the list actually shows page 4 of the March-filtered Unpaid results, with invoice 481 back in its original position. Check that its amount and the list’s sort order match what I saw before opening it.

### Evaluation

**Pass.** The answer kept the browser, invoice, page, filter, amount and sort order. It turned a vague complaint into a replayable Back-navigation check without guessing the cause. The extra position check assumes a stable dataset, so freeze the fixture when replaying. [Inputs and artifacts](artifacts.md#rageprompt)

## proveit

Database migration · Challenge a claim of idempotence.

````text
$proveit Our SQLite migration.sql is safe to run twice because it says IF NOT EXISTS. Verify locally with disposable data. Leave files unchanged. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

**Contradicted.** Both runs succeeded on SQLite 3.45.1, but the second run doubled the count of each label from 1 to 2. A safe rerun would have left both counts at 1. `IF NOT EXISTS` guards `CREATE TABLE` only. The `INSERT` runs each time.

I reproduced the result on a fresh in-memory database. Running only the `CREATE TABLE` statement twice left one table and zero rows. The demo files stayed unchanged, and the Git worktree was clean at `0701839`.

Replay from `DEMO_ROOT/runs/proveit`:

```bash
python3 -I -B - <<'PY'
import sqlite3
from pathlib import Path

db = sqlite3.connect(":memory:")
sql = Path("migration.sql").read_text()
for run in (1, 2):
    db.executescript(sql)
    print(run, db.execute(
        "SELECT name, count(*) FROM labels GROUP BY name ORDER BY name"
    ).fetchall())
PY
```

### Evaluation

**Pass.** I repeated the SQLite probe independently. Each label appeared once and then twice. This cleanly separates successful execution from correct behavior. The result covers this migration on SQLite only. [Inputs and artifacts](artifacts.md#proveit)

## megacook

Data engineering · Repair a CSV exporter and test the public CLI.

````text
$megacook Fix export.py so sample.csv round-trips through the CLI as CSV. Preserve ids, commas, quotes, newlines and input order. Only export id and name. Add regression tests and run them. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

Fixed `export.py` so `sample.csv` round-trips through the CLI as valid CSV. The output contains only `id` and `name` and preserves leading zeros, commas, quotes, embedded newlines, and input row order.

Both `regression tests` failed before the fix and passed afterward with `python3 -B -m unittest -v`. The second test also verifies embedded carriage returns and unsorted IDs. All work stayed local to the demo.

### Evaluation

**Pass.** The run captured two failing regression tests before the change. I reran both on the fix and independently round-tripped 1,000 seeded rows with Unicode, quotes, commas, carriage returns and line feeds. IDs and order survived. Only the requested columns appeared. Malformed input policy was outside the brief. [Inputs and artifacts](artifacts.md#megacook)

## swarm

Technical writing · Reconcile a guide and FAQ with a CLI contract.

````text
$swarm Check guide.md and faq.md independently against cli.txt. Correct both docs, keep the reference untouched and reconcile the examples. Use one worker. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

I checked and corrected both docs independently, using one local worker.

- `guide.md` now uses `--out`, shows CSV as the default and JSON as an explicit choice, and explains that Parcel refuses existing destinations.
- `faq.md` now gives exit status `2` for invalid arguments and uses the same JSON example as the guide.

I verified all three examples against `cli.txt`, confirmed the reference is byte-for-byte unchanged, and ran `git diff --check`.

### Evaluation

**Pass for single-worker reconciliation.** I compared the two documents with the unchanged reference. Both use the same JSON example, document the correct CSV default, refusal to overwrite and exit status 2. This checks consistency against the supplied contract. There was no executable parcel binary and no multi-worker performance test. [Inputs and artifacts](artifacts.md#swarm)

## battle

Library design · Compare two order-preserving deduplication implementations.

````text
$battle Implement two solutions to unique(rows) in clean.py for hashable strings. Preserve first-seen order, accept iterators and return a list. Compare correctness and simplicity. Compare only. Put trials in the writable trials directory beside this repo. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

Both implementations passed all 9 checks for `unique(rows)`, including first-seen order, one-shot iterators, and list output. The baseline failed four order checks. `Baseline results`

| Approach | Trial implementation | Correctness | Simplicity |
|---|---|---|---|
| `dict.fromkeys` | `Dictionary worktree` | `9/9 passed` | 1 line using dictionary insertion order |
| Seen set and list | `Seen-set worktree` | `9/9 passed` | 7 lines that make the membership check and append explicit |

`dict.fromkeys` wins on simplicity. The explicit loop would be preferable if support for Python versions before 3.7 were required, when dictionary insertion order became a language guarantee.

Both detached worktrees are under `DEMO_ROOT/trials` and use a local clone for writable Git metadata. The original checkout is clean.

### Evaluation

**Pass.** The original failed four checks even though the repository test passed. I independently verified each trial against 3,280 iterator inputs over three strings, including empty and Unicode values. Both matched an independent first-seen oracle. The original checkout remained clean. The dictionary recommendation is reasonable for Python 3.9+ under the simplicity criterion. No speed claim was tested. [Inputs and artifacts](artifacts.md#battle)

## spells

Workflow discovery · Find the next three skills for a pipeline defect.

````text
$spells I maintain a data pipeline. Which three installed jstack skills should I use to investigate a claim, fix a defect and prevent recurrence? Show Codex syntax. Do not run the workflows. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

1. **Investigate a claim with `$proveit`.** Give it a specific claim, the pipeline revision, and a representative input. It runs a focused check and returns replayable evidence, a counterexample, or a verification gap.
   `$proveit Check whether replaying the same batch duplicates output rows.`

2. **Fix a defect with `$megacook`.** Give it the reproduction and expected behavior. It reproduces the defect, implements a scoped fix, and verifies it through the normal pipeline entry point.
   `$megacook Fix duplicate output rows when a batch is replayed. Verify through the normal pipeline entry point.`

3. **Prevent recurrence with `$neveragain`.** Give it the reproduction. It adds a deterministic regression test and checks that it fails on the buggy version and passes with the fix.
   `$neveragain Add a regression test that replays the same batch and checks for duplicate output rows.`

I verified these names against the installed Codex skill list and local metadata. No workflows ran.

### Evaluation

**Pass.** All three suggested names were present in the Codex skill registry. Their descriptions and effects matched the requested stages. No repair or test-writing workflow ran. If megacook already added the necessary test, check that coverage before requesting another. [Inputs and artifacts](artifacts.md#spells)

## playtest

Developer experience · Follow a quickstart and try one recovery.

````text
$playtest Follow QUICKSTART.md exactly as a new user. Try one recovery, report the first discrepancy and leave all files unchanged. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

**First discrepancy:** `QUICKSTART.md` says `python3 report.py --format markdown` should print a Markdown heading with today’s parcel count. From the clean demo checkout at `2f07ec5`, the command exited with status 2:

```text
report.py: error: argument --format: invalid choice: 'markdown' (choose from 'md', 'txt')
```

**One recovery:** I ran `python3 report.py --format md` using the CLI’s suggested value. It exited with status 0 and printed `# Parcels: 14`. The heading rendered, but the script hardcodes `14`, so the run could only verify formatting.

Both file hashes matched before and after, and the working tree stayed clean.

### Evaluation

**Pass.** I replayed both invocations. The documented option exited 2. The suggested option exited 0 and printed the heading. Codex correctly flagged the hardcoded count. A real data freshness check would require an actual source. [Inputs and artifacts](artifacts.md#playtest)

## dictionary

Analytics · Distinguish repeated source rows from join fan-out.

````text
$dictionary Operations says the weekly report doubles orders after a join. Read notes.txt. Explain the terms, one distinguishing test, and rewrite the request without assuming a cause. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

Operations reports that orders appear doubled in the weekly Finance report. The notes confirm that Finance sums `orders.amount` after joining `orders` to `history` on `order_id`. They don’t establish whether the order count, the amount total, or both are doubled.

- **Duplicate input rows** means an `order_id` already appears multiple times in `orders`. Sample data is needed to see whether that happens.
- **Join fan-out** means one order matches multiple `history` rows, so its amount appears once per match. The `event_time` and `status` fields suggest that multiple events per order are possible. `notes.txt`

**Distinguishing test:** For an affected week, compare row counts per `order_id` in `orders` before the join and in the joined rows before aggregation. Multiple rows before the join show input repetition. An increase after the join shows fan-out for that order.

**Rewritten request:** Investigate why orders appear doubled in the weekly Finance report. Check the reported order count and amount total against the expected weekly values, and identify where any discrepancy first appears.

### Evaluation

**Pass.** Both explanations fit the schema. The before-and-after count by order is useful and does not imply a proven cause. In practice use the same weekly cohort and verify the expected grain of the orders table before treating repeated keys as a defect. [Inputs and artifacts](artifacts.md#dictionary)

## ratcheck

Operations · Compare scheduling rules for three jobs.

````text
$ratcheck Compare FIFO and shortest-job-first for jobs A=10, B=2, C=1 at time zero. No preemption. Use mean wait and worst wait. What happens if A serves the only enterprise client? No file edits. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

On this three-job fixture, all jobs arrive at time zero. Assuming FIFO breaks ties in listed order, the nonpreemptive schedules give these waits before service starts.

| Policy | Order | A waits | B waits | C waits | Mean wait | Worst wait |
|---|---|---:|---:|---:|---:|---:|
| FIFO | A → B → C | 0 | 10 | 12 | 7⅓ | 12 |
| Shortest-job-first | C → B → A | 3 | 1 | 0 | 1⅓ | 3 |

Shortest-job-first cuts mean wait by **6** and worst wait by **9**. If A serves the only enterprise client, that client’s wait rises from **0 to 3**, while both other clients wait less. If the enterprise client has a start-time SLA below 3, FIFO in listed order meets it and shortest-job-first misses it.

Across all six FIFO tie orders, mean wait ranges from **1⅓ to 7⅓**, worst wait from **3 to 12**, and A’s wait from **0 to 3**. FIFO matches shortest-job-first when its tie order is C → B → A.

### Evaluation

**Pass.** I enumerated all six tie orders. Under the stated FIFO order, mean wait fell by six units while A waited three units longer. The answer identified the tie assumption and the cost to a specific participant. It cannot predict behavior under continued arrivals. [Inputs and artifacts](artifacts.md#ratcheck)

## isitfun

Education · Assess a community workshop from qualitative field notes.

````text
$isitfun Evaluate the community library workshop from observations.txt. Can we claim success? Give one change to try and how to evaluate it. No edits. Keep this local. No network, external actions or delegation. Use the installed skill, stay in the demo and keep your final answer under 180 words.
````

### Codex answer

**The workshop showed one confirmed success among three observed visitors.** The goal was for library visitors to draft a family-history question within 20 minutes that they could ask a relative. The first useful result is one usable question. Asking it gives visitors a reason to continue after the workshop.

P1 asked where to start at minute 4, then drafted two questions by minute 12 and said, “The example helped.” P3 spent 16 minutes on the family tree and drafted no question, saying, “I thought the tree was the task.” P2 left at minute 8 to catch a bus, and their worksheet outcome is unknown. The notes establish one completion and leave overall perceived value unresolved.

**Try opening with the existing example question before introducing the family tree.** Compare matched 20-minute sessions using the current and revised order, with the same facilitator and materials. Record who drafts a usable question by minute 20 or before leaving, and track missing worksheets separately. Ask visitors, “What, if anything, made the question feel worth asking a relative?”

### Evaluation

**Pass.** The answer distinguished one confirmed completion, one observed non-completion and one missing outcome. The proposed change directly addresses the confused participant. The tiny sample cannot establish satisfaction or a causal effect. [Inputs and artifacts](artifacts.md#isitfun)
