# Utility inventory

[Viewing log and source key](transcripts/README.md) · [Command specifications](../docs/commands.md)

## Visible tools

| Evidence | Utility | Function and proposed use |
|---|---|---|
| A 15 s | HQ coordinator and dashboard chat | A parent chat assigns a reporting role to a separate thread. Keep reporting separate from workers that change code. |
| A 15–45 s | Studio Floor | A local read-only page shows a department map, roster, activity, completed work, outside review and items needing attention. The counters change from 8 active and 38 done to 6 and 40. Use timestamps so stale reports are obvious. |
| A 45 s | Art review, sound and gameplay | Model thumbnails, a sound control and captured gameplay let reviewers inspect outputs alongside progress. Link the artifact to the producing task. |
| A 45 s | Source desk | Department filters, watched files, line counts and a diff pane connect work to changes. Give each task a path and revision. |
| A 15 and 45 s | Build and QA | Editor status, logs, reports and a wave-overlap retest item distinguish an earlier failure from a verified fix. Require evidence from the current build. |
| A 15 s | Spend overlay | Per-provider totals appear beside the workspace. Label observed usage, estimates and unknown amounts separately. The display cannot establish actual billing terms. |
| A 15 s | USB pedal and dictation | Sidebar titles suggest hands-free input experiments. Hardware operation is unconfirmed. Support completed dictated text as an ordinary brief. |
| A 15 s | Build comparison and project threads | Sidebar titles mention Roblox, cart mechanics, economy and a Claude build comparison. Treat these as examples of separate workstreams. |
| A 24–49 s | Persistent compute | Spoken proposal only. Compare persistence, setup time, transfer time and local responsiveness before provisioning anything. |
| R photo 3 | Notepad | A compact checklist records eight concepts. The table below translates them into proposed capabilities. |

## The Notepad checklist

| Concept | Proposed functionality |
|---|---|
| Workspace | Inventory tools, project roots, runtimes and available execution environments. |
| Admin panel | Expose development-only state inspection, scenario controls and reset. |
| Build the framework | Establish the smallest runnable loop, inputs, state and test seam. |
| Reference | Extract specific desirable traits from examples and attach comparison criteria. |
| Storyboard | Sketch the sequence of user actions, feedback, failure and recovery. |
| Prototyping | Build a disposable slice to test the riskiest assumption. |
| Spells | Search reusable skills by intent and expose what each will do. |
| Is it fun? | Ask a player what they would repeat voluntarily and why. |

## Lauren's playbook

[L](https://x.com/poteto/status/2131783153215766591) supplies these exercises. The numbers are illustrative targets from the post. Actual runs need a workload budget and a working test environment.

| Post order | Suggested exercise | jstack output |
|---|---|---|
| 1 | Compare five distinct game versions | `/battle` produces a common scorecard, retains candidates and identifies tradeoffs. |
| 2 | Exercise map boundaries and loot with 10,000 simulated players | `/grief` records the seed, build, action sequence and failure for each local reproduction. |
| 3 | Search 1,000 matches for dominant strategies | `/ratcheck` ranks strategies by frequency, outcomes and available counters. Ask players whether the result is boring. |
| 4 | Examine implicit loot and extraction rules | `/proveit` states properties such as item conservation and reachable exits. Distinguish a proof from bounded checks. |
| 5 | Preserve every bug as a property test | `/neveragain` saves the smallest failing case and verifies the fix. |
| 6 | Profile a 200-car effects scene at a 120 fps target and simplify code | `/crank` records frame times on named hardware. `/unslop` removes demonstrably redundant work and repeats the benchmark. |
| 7 | Boot the game and check the actual outcome | `/playtest` records steps, captures and the current revision. Route failures back to owners. |

### Vocabulary index

Use these paraphrased groups to turn vague feedback into a question for a playtest.

| Area | Concepts from L | Question |
|---|---|---|
| Aim and feedback | Attacker-side resolution, aim assistance, impact cues | Can a player tell why an action registered? |
| Sound | Obstruction, event priority, lowering competing sounds | Can the important cue be heard behind a door? |
| Movement | Midair steering, retained speed, late jumps, queued inputs | What happens one frame before landing or after leaving a ledge? |
| Navigation | Recognizable outlines, encounter spacing, landmarks, clear views | Can a new player find the next point of interest? |
| Physics | Load shifts, forgiving slides, reactive bodies, interacting systems | Can players predict and recover from a slide? |
| Interface | In-world indicators, learning through play | Can someone complete the first action without instructions? |
| Economy | Reward distribution, unpredictable payouts, bad-luck limits, currency drains, carrying costs | When is it worth returning with loot? |
| Difficulty | Catch-up mechanics, protection from instant defeat, adaptive encounter pacing | Does a setback leave a meaningful next choice? |
