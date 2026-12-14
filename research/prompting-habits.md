# How xQc delegates

The clearest pattern is **define a cue once, reuse it aggressively, then check on the workers**. In the [biome clip](transcripts/README.md#s--jasonrink--27-s-video) he defines the size of the assignments and names a team that appears idle. In the [montage](transcripts/README.md#c--motion_vizofficial--60-s-montage) he also asks for a pause. A useful swarm therefore needs a way to tell who owns each task and who can still be stopped.

Evidence codes refer to the [viewing log](transcripts/README.md). Each engineering response is a jstack proposal. Repeated material across edits counts as one pattern.

| Evidence | Habit | Engineering response |
|---|---|---|
| S 00–06, C 00–04 | Gives a familiar word a local meaning | Show the expansion of a cue before running it. See `/spells` and `/swarm`. |
| S 07–15 | Uses a movie analogy to specify scale | Give each worker the same brief format and a distinct area via `/matrix`. |
| S 15–17, C 03–07 | Checks understanding and protects his speaking turn | Let dictation finish, then restate intent once in `/rageprompt`. |
| S 17–27 | Names a stalled team and asks a coordinator to intervene | Inspect the last artifact, dependency and owner before `/swarm` retries or reassigns. |
| C 08–17 | Strings together terse verbs to steer work in progress | In `/megacook`, identify the changed priority, preserve finished work and update remaining assignments. |
| C 17–23, A 00–23 | Treats extra budget as room for more effort | `/juice` proposes the next useful experiment and reports cost limits. |
| C 24–30 | Separates rough intent from code execution | `/rageprompt` extracts acceptance criteria. `/megacook` carries them through a run. |
| C 30–44 | Checks progress and jokes about firing workers | `jstack status RUN` lists task evidence. Confirm that playtesting was outside the brief before flagging drift. |
| C 44–53 | Repeats intensifiers to demand persistence | `/lockin` follows an objective through retries while tracking progress. |
| C 53–60 | Reverses course when the host lags | `/pause` takes priority over any persistence cue. |
| G 00–02, R narrative | Delegates Git by intent | `/gitthis` starts with status and diff. Request a specific operation when intent remains ambiguous. |
| G 02–13 | Mixes personal address with blunt aesthetic judgment | Preserve the complaint in `/scuffed` and identify which output triggered it. |
| G 13–16 | Moves from overall dissatisfaction to one visual property | Use a fixed scene and matched exposures in `/gamefeel` to compare lighting. |
| G 16–20 | Uses firing language to reject a result | Mark the attempt rejected and keep its comparison artifacts in `/battle`. |
| A 24–49 | Consults chat on where to run expensive work | `/workspace` compares local and persistent remote options against the actual workload. |
| R narrative and photo 3 | Captures advice in a short checklist and questions the core experience | `/storyboard` and `/prototype` lead to a human `/isitfun` check. |

## Example translation

Given a complaint about lighting and a request to swarm, first pin the scene, camera and current build. Assign one person to reproduce the visibility problem and one to check lighting settings. Give a single owner the scene edit. Compare captures at the same camera position, report frame time and ask the player which objects became easier to see. If both workers need to edit the same file, serialize those edits. This example combines two clips into an original workflow.
