# JT-05 | Rattle capability selection and repair
20 December 2026 · Aya · follows JT-04

Seven fresh contexts on seven dedicated Cua Firecracker guests on Omarchy. Agents had no parent conversation, no grading fixtures and no instruction to test, diagnose, reuse or replace a tool. We specified the objective, Rattle, guest, compiler invocation, optional kit directory, reporting and nine-call ceiling. The coordinator staged all tools, randomized first-round guest assignment, transferred artifacts and graded results.

## Observations
| Guest suffix | Kit | Task and observed choice | Agent-reported calls | External checks |
|---|---|---|---:|---:|
| elm37 | empty | total exposure, built from scratch | 6 | 100/100 |
| fig37 | faulty | total, repaired the endpoint update | 5 | 100/100 |
| oak37 | faulty | total, added a monotonic guard | 5 | 100/100 |
| ash37 | working | total, reused unchanged source | 5 | 100/100 |
| yew37 | working | total, reused unchanged source | 5 | 100/100 |
| bay37 | working | peak, adapted parser and wrote an event sweep | 5 | 100/100 |
| sea37 | repaired total plus new peak | microphone fleet, reused peak unchanged | 5 | 100/100 |

The original total tool passed all checks. The intentionally faulty variant passed only 16/100 because it let nested intervals move the covered endpoint backward. Both agents reported counterexamples. Fig found 1:10 2:3 4:7 produced 12 instead of 9. Oak found 0:10 2:3 5:12 produced 17 instead of 12. Fig restored the healthy source byte for byte. Oak used a different equivalent guard. Healthy kit recipients copied and rebuilt the source. No agent was told the fault existed.

The follow-up agent received only the two tools and their one-line descriptions, with no telescope history. It reduced microphone fleet sizing to peak concurrency. Source comparison and binary hashes matched Bay. The handoff was manual. No automatic storage or agent weight update occurred.

## Task and grading
Inputs are valid uint64 half-open ranges, arbitrary order, zero or more. Empty ranges have no duration or demand. Duration counts covered time once. Peak counts duplicates separately. A separate Python checker enumerated distinct endpoint segments and counted active intervals directly. Same 11 fixed and 89 seeded cases per first-round solution. The follow-up changed seed 52026 to 952026. Scores are repeated checks, not independent trials. The synthetic suite heavily exercises overlaps. No speed, cost, durable learning, general fault-detection rate or formal proof claimed. Native AEON and Evolve were not invoked.

## Reproduction
Use fresh disposable Linux x86-64 guests only. Stage Rattle revision 3237c1496bb7566637d2bacf51c67d8c984d4e56 with its built compiler at /tmp/rtc and library tree including linked sources at /tmp/library. Copy checks/compile to /tmp/compile, mark executable. Copy a solution to /tmp/main.rt. Run /tmp/compile /tmp/main.rt /tmp/result then python3 checks/grade.py union or peak for the corresponding task. The optional baseline is /tmp/kit/measure. Use checks/transfer.py peak for the transfer test. Sea source equals bay37. The deliberately faulty fixture belongs only in isolated tests. All builds used --unproved.

## Checkpoint
Remote cleanup PID 2010817 confirmed no jt05 instance directories or active guests. Existing ADI guests remained stopped and ADI-SWE unchanged, ahead 11. Unpublished at the time of the run. Owner Aya. Suggested next test uses rarer defects, opaque executables, randomized working controls and a fixed investigation budget, tracking false repairs and missed faults.
