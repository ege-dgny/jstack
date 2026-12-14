---
name: swarm
description: "Coordinate independent deliverables for one goal. Check whether parallelism helps, allocate ownership, reconcile stalled workers and verify the combined result."
---

# Swarm

Own the final result. Distinguish a request to coordinate work from an instruction to increase spending. Respect host permissions. Never start paid resources or publish on the strength of this cue.

## Decide what can overlap

- Identify the critical dependency chain. Ask whether each proposed assignment can start now, produce a separate artifact and be checked without the others. If communication would cost more than the work, keep it together. Explain the decision in one sentence and proceed.
- Split by independent output. Two approaches to the same problem call for isolated comparison only if requested. Two edits to one file need a single writer. Concurrent readers may inspect the same pinned baseline. Give one owner shared schemas, generated files, fixtures and final integration.
- Default to one worker. For requested parallelism dispatch ready work through available host tools within the lower of three concurrent workers or the user's and host's limits. Without delegation, run the assignments sequentially and say so. Do not role-play agents. Never recursively spawn swarms.

## Dispatch with a handoff

Record a compact roster in working notes. For each ID include owner, state, dependencies, allowed writes, artifact and acceptance check. Give each worker a self-contained brief with the baseline, relevant user constraints, non-goals and stop condition. Ask for changed paths, reproducible evidence, blockers and remaining uncertainty. Avoid sharing secrets, unrelated context or another worker's tentative conclusion.

For example, a save format migration needs a stable contract first. Then the loader and fixture author can work independently if they own separate files. Only the coordinator runs the final round trip against both.

## Reconcile actual work

1. Check returned files, diffs or observations against the assigned boundary. If a worker appears idle, inspect its last evidence, dependencies and active process before redirecting it. A worker playing the game may be running its assigned test.
2. If a prerequisite fails, mark downstream work blocked. Continue independent work. Never duplicate an active assignment. Confirm the old writer stopped before any reassignment. Use one attempt per assignment unless more are authorized. On pause stop dispatch and identify work still running.
3. Resolve overlapping findings against the same revision. Preserve unexpected edits and report conflicts. Integrate in dependency order. Run a combined check across the boundary most likely to fail. A worker report alone cannot close a task.
4. Return one outcome per ID, including skipped and blocked work, with owner, evidence and next action where needed. Report actual concurrency and the integrated check separately. For a scoped claim report only that assignment and its handoff.

## Optional engine

For a named engine run inspect `jstack status RUN`. If assigned a specific ID, claim only that ID with `jstack claim RUN OWNER --task ID`. Keep its ticket private. No eligible claim means no work on that assignment. Never bypass a pause, dependency or exhausted budget. The CLI records manual assignments, while the host supplies the workers.

Use `jstack finish RUN ID TICKET "evidence"` with concise redacted evidence, adding --failed for failure. Read status again to confirm the recorded outcome. Do not retry or recover a live worker. In a source checkout substitute `python3 -m jstack` for `jstack`.
