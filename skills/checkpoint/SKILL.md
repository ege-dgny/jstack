---
name: checkpoint
description: "Capture a resumable handoff for a work session or reconcile one on resume."
---

# checkpoint

Input — `[run]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Record goal, timestamp, workspace, revision, dirty paths, task IDs, owners, completed checks, evidence and outstanding decisions. Include the next safe action and omit secrets. Use the run's existing notes or return a portable Markdown handoff.

On resume compare revision, working changes and worker state against the handoff. Mark stale checks, reconcile completed work and avoid duplicating active tasks. A paused run needs an explicit resume.

When the user selects a Megacook engine run and the CLI is available, use its project directory. Save a short, non-sensitive handoff with `jstack checkpoint RUN "note"`. On explicit resume inspect `jstack status RUN`, verify the starting revision against HEAD and reconcile running tasks before `jstack resume RUN`. Run approved commands separately. Substitute `python3 -m jstack` for `jstack` in a source checkout.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
