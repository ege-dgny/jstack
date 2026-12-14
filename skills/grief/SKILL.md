---
name: grief
description: "Exercise boundary cases, interrupted operations and repeated inputs in an isolated local workflow."
---

# grief

Input — `<local scenario>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Choose a disposable fixture with a verified reset path. State the expected invariant, starting state, limits and observable failure. Stay local. Stop if the target is shared, contains live data or cannot be isolated.

Use ordinary inputs and controls. Choose cases relevant to the project, such as empty CSV rows, repeated form submissions, resuming a cancelled import or moving at the edge of a game map. Change one condition at a time. Check the persistent outcome as well as the visible response.

Reset and replay the smallest failing sequence. Report inputs, build, expected and observed state, counts, reproducibility and untested boundaries. Keep diagnosis separate from an edit pass.
