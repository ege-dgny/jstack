---
name: neveragain
description: "Convert a reproduced bug into a permanent regression test."
---

# neveragain

Input — `<reproduction>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Minimize inputs while preserving the failure. Identify the violated public behavior. Use an existing test harness and encode a deterministic example or a seeded property with a saved failing case.

Demonstrate the test fails for the intended reason on the buggy version. Use an isolated baseline if already fixed. Apply the scoped fix if requested and rerun the focused and neighboring tests. Label any missing red or green evidence.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
