---
name: battle
description: "Build and compare distinct solutions to the same problem in isolated trials. Use for competing designs or scrappy prototypes when a single approach would hide a meaningful tradeoff."
---

# Battle

Default to two variants. Honor an explicit count such as five within budget. Compare requested existing candidates as supplied. For a concept-only request compare sketches and label implementation untested.

## Set the rules before seeing results

- Write a short common brief with representative inputs, protected behaviors, mandatory checks, primary objective and tie rule. Record a baseline result and keep the evaluator outside candidate control. Include a boundary case absent from the happy path. Treat the user's priorities as binding.
- Specify what each candidate bets on and what might disprove it. Vary a consequential decision such as a streaming algorithm versus batch processing. Keep unrelated factors fixed. For a game compare one playable decision per rough prototype before visual polish.
- Choose the smallest equal budget that tests each bet. Use one attempt per candidate unless authorized otherwise. Run sequentially by default. For requested parallel work use at most three permitted workers, queue the rest and state any fallback. No paid provisioning. Stop dispatch on pause or exhausted limits.

## Keep trials comparable

1. Inspect the repository root, HEAD, status including untracked files and any required ignored inputs. Record the starting state. Exclude unrelated local edits explicitly. If required dirty inputs cannot be safely reproduced identically without copying secrets, report the blocker. Never stash or reset the user's work.
2. For implementation trials create a fresh parent outside the checkout. For each candidate use `git worktree add --detach <new-path> <base-sha>` from the same commit. Verify its HEAD and inputs. Use separate output directories, caches that affect results, ports and test state. Never substitute edits in the primary checkout when isolation fails.
3. Implement each approach. Give each worker only the common brief, its approach and its assigned directory. Record the actual diff including new files. Run identical independent checks against each candidate. A changed test or missing fixture cannot earn a pass.
4. Compare the same inputs, units, warmup and repeated samples for performance claims. Gate on correctness before speed. For taste questions provide matched artifacts for the user to choose.

## Decide and preserve

Return a compact table with approach, worktree path, hard checks, measured outcomes, risks and decision. Link each result to its command or artifact. Exclude failed or unverified candidates. If none qualify, say so. If evidence cannot distinguish them, declare a tie unless a predetermined tie breaker applies. State what would reverse the choice.

Keep trial worktrees and the original checkout intact. Verify its final status. Only integrate on request, check for overlapping edits first and rerun the same gates on the combined result. Cleanup needs explicit authorization.
