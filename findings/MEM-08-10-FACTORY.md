# MEM-08–10 · Harness orchestration and independent software-factory checks

A proposed separation: the cognitive harness coordinates agent work; the factory verifies commits, test results and the integrated tree independently. These controlled experiments do not authorize production merges.

## MEM-08: local repair loop

Two isolated runs each used four Codex sessions through the C++ harness. The first produced 15 regression checks, six failing initially; the repeat produced 16, eight failing. Both finished with zero authored test failures and matched all 65,536 integrated finite input combinations. The first integration alone disagreed on 855 combinations before correction. An AND-to-OR mutation passed both component suites but failed 6,350 joint outcomes. The experimental watcher invalidated stale evidence, withheld acceptance and restored the allowlisted mutation. The second run completed the controlled repair/callback loop automatically. Routing was host-coded, not learned; two integer predicates with finite oracle, no general correctness proof.

## MEM-09: real source, supervised integration

Two scoped agent turns proposed Rust edits to Swan. A controlled merge conflict and dependency-version change were handled in isolated worktrees. For two Cargo metadata resolutions, all 104 exact package IDs and 214 directed edges were checked with independent forward and reverse graph calculations (598 reachable pairs each). Old IDs were rejected against the new snapshot. The original lockfile was retained. CodeScene scores are maintainability signals, not correctness evidence. A narrow Rattle predicate passed 16 Boolean rows; proof applies only to four input flags, not build provenance. The [draft #104](https://github.com/shetautnetjer/Swan/pull/104) hosted [Cargo check](https://github.com/shetautnetjer/Swan/actions/runs/51597535887) passed after correcting a missing pinned grammar submodule. Full multi-language suite remains required. This is a draft, not a merged feature.

## MEM-10: missing references and selective expansion

The earlier Rust map found two of eleven inspected direct uses. A proposed syntax supplement reported the nine missing macro sites as tentative name matches and identified three inline test callers. Local Rust suite passed 67 with three ignored; selected Rattle controls passed. [Stacked draft #105](https://github.com/shetautnetjer/Swan/pull/105) [Cargo check](https://github.com/shetautnetjer/Swan/actions/runs/51603270776) passed; not merged or installed. Syntax hints do not establish symbol identity or coverage, and stale or partial evidence requires broader investigation.

Across two agents and eight bounded migration tasks per agent:

| Condition | Pilot migrations /16 | Reported tokens |
|---|---:|---:|
| Original sparse index | 8 | 57,024 |
| Repaired candidates | 14 | 58,740 |
| Full source | 16 | 63,191 |
| Selective expansion (post-hoc) | 16 | 61,278 |

On a subsequently authored three-file crate, a frozen selective rule matched full-source 8/8, versus 1/8 for the sparse index. Reported tokens: selective 28,911; full 29,319; sparse 28,401. The 1.39% reduction relative to full source is small; the sparse condition consumed fewer tokens but solved substantially fewer tasks. Counts include cached input and provider overhead; they are not billed token cost. No live Astra call or measured escalation charge. These are bounded migration tasks, not a general coding benchmark.

## Factory qualification

A separate local event-intake prototype passed 20 tests, including immutable commit receipts, interrupted-event replay and duplicate-driver exclusion. Independent reviewer findings revealed a lost transition after interruption and a race across driver state; both corrected and re-reviewed. Its enabled intake is read-only shadow observation, not unattended repair/merge. The MEM-08 and MEM-09 repair loops ran separately in supervised or controlled fixtures. A review-procedure pilot scored 8/9 vs 8/9 initially; a corrected candidate scored 9/9 vs 8/9 on a fresh synthetic set, resolving a classification mistake rather than proving higher defect recall. No paid hosted agent activation or promoted reviewer skill is established.

Next: a matched evaluation of independently sourced real bugs, actual escalation costs, cold-start latency, skill retention and full integrated verification. Aggregates are reconciled from integrity-checked records, not raw logs; no private operational infrastructure is distributed.
