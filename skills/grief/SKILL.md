---
name: grief
description: "Exercise game edge cases in a disposable local play session."
---

# grief

Input — `<local scenario>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Use a local game fixture with resettable state. Define gameplay invariants, seed and limits. Try boundary movement, interrupted pickups and repeated input around transitions through normal game controls. Stop if the environment is shared or lacks isolation.

Log starting state, action sequence and first broken invariant. Reset and replay the shortest failing trace. Report reproducibility, scenario counts and untested areas. Leave fixes for an authorized edit pass.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
