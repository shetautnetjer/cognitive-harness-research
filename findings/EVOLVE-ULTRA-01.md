# EVOLVE-ULTRA-01 — real source dependency transfer, rejection and guarded evolution
Date: 2026-12-23 UTC. Isolated CPU research candidate. This is Evolve-style protected evaluation; the installed aya-evolve CLI exposes work/skill proposals and replays, not a model-training command. No global Evolve daemon, production model or live graph was modified.

## What changed
Move beyond BSL-09's authored graph motifs. Extract a conservative direct dependency predicate from immutable local Git source snapshots, train actual ULTRA-50g orthogonal adapter candidates and use Boros to propose later settings. A validation gain is not permission to deploy. Reject any selected update that introduces loss on protected fresh queries; preserve the earlier checkpoint and use a new untouched evaluation source for any revised guard.

Sources are Git-tracked C/C++ includes resolving uniquely under explicit roots, Python AST local import references resolving uniquely, and conservative Rust single-line module declarations. Exclude unresolved/ambiguous edges, oversized/non-UTF8/syntax-failing files; this is a parser-scoped syntactic predicate, not a compiler/call graph or all real dependencies. For each of three masks per repo, hide a partition of observed positive direct edges and rank the known target among four same-language existing candidates; alternatives are not extracted direct edges at that snapshot, not proven semantically unrelated. Directory, language, visible dependencies and inverse edges form the graph. Sample hard alternatives by directory; no source text, path-name token or hidden query edge is given to the neural ranker. A full-source exact parser is the target oracle and would answer these cases when the source evidence is available. No claim that ranking replaces it.

A first extraction found too few Python dependencies; an attempted Rust regex version did not admit new edges due to an escaping error, preserved locally. The corrected extractor resolves the stated predicate. Historical HEAD~3 comparisons found no removed edges with existing endpoints in these snapshots, so no natural stale-removal test was established.

## Generation 1 — independent transfer failure
Train on cognitive-sdk 832569af and Swan 249f7cb7 (73 unique queries); validation cognitive-harness f5292dcb (33). Test whole previously unused repository identities: cognitive-harness-research 42403708, greed f646342b and spread-wings 78510a06 (28); exclude test query endpoints whose Git blob hash occurred in train/validation. These are pinned local historical commits, not a claim that local tracking refs equal current remote main. Twelve actual ULTRA-50g adapter candidates, initializing from frozen, prior pooled synthetic A/B or prior C adapter; eight predefined, four later Boros proposals. Native fit verification and Boros checkpoint reload checked. Each uses 1–12 gradient updates and one or two trainable final linear blocks. Validation selection requires no lost frozen-correct cases and improved ranking, then accuracy/MRR/compute. Selected candidate 8 (prior C adapter, LR .03, four updates, two trainable blocks) was frozen before the final test.

| Set | Frozen ULTRA | Selected candidate |
| --- | ---: | ---: |
| Validation (33) | 13 | 22 |
| First heldout projects (28) | 23 | 13 |

Candidate 8 lost **11** formerly correct and gained one on the first independent project holdout. Reject raw adaptation; no promotion. Frozen and structural heuristic each got 23/28 and MRR .892857. Failure is strong evidence against using one-repository validation alone. It is not a general claim about ULTRA or tuning.

## Generation 2 — constrained correction, fresh evaluation after exposure
Move the exposed first test to **development only**. Evaluate all 12 candidates on 61 combined development questions; no unguarded candidate can preserve every former success while learning something new. A conservative review policy chooses a changed adaptive prediction only when it agrees with the independently computed structural heuristic (visible graph two-hop/reverse and directory cues); otherwise retain frozen rank. Candidate 8 under that fixed rule gains 3 with zero losses on the 61 development questions. Freeze candidate and guard before any new evaluation. This is not an assertion that heuristic agreement means truth or independence of evidence.

Two named additional local projects (ADI-SWE and evolve) had zero eligible edges under this extractor; preserve that coverage limitation. Use two other untouched existing public source snapshots as the fresh graph holdout: [ULTRA upstream](https://github.com/DeepGraphLearning/ULTRA/tree/427966ad8ed60420eef034063d44f3153addff90), 50 extracted edges, and [Boros upstream](https://github.com/RattleSolana/boros/tree/7dd8012d1d838d85ed5815150e64df8882b7c8b2), 176 extracted edges; 218 eligible four-choice queries after filtering. These repositories' code is used in our local evaluation stack, but their dependency graph labels were not used in candidate generation or development selection. Exclude query endpoints sharing exact content with all previous development sources.

| Policy | Fresh correct (/218) | MRR | Former successes lost | Earlier misses corrected |
| --- | ---: | ---: | ---: | ---: |
| Frozen ULTRA | 120 | .735474 | — | — |
| Structural heuristic | 98 | .669725 | — | — |
| Raw adapted candidate | 147 | .810398 | 14 | 41 |
| Guarded candidate | **134** | **.771024** | **0** | **14** |

Guarded gains: +5 on ULTRA upstream, +9 on Boros upstream, zero paired losses on either. It sacrifices some raw gains to retain observed prior correctness. Fresh validated gate passes; accept only as a **research candidate** for additional independent project testing. No runtime promotion or automatic graph writes. Two source projects and 218 correlated queries do not establish a retention guarantee, statistical significance or universal transfer. Exact parsing remains superior to speculative predictions for known direct imports/modules. A guard requiring the structural heuristic entails extra compute; neither latency nor production utility measured.

## Verification
A separate same-session scorer rechecked 2,844 individual prediction rows, 152 unique source blobs from pinned Git revisions, all recorded candidate truth indices, MRR, paired flips, the guarded decision rule and content-disjoint query endpoints. Ptah actual SDK CLI replayed 2,847 typed receipts including stale, wrong and conflict controls (defer/refuted/defer). This validates recorded prediction labels, not real semantic dependency truth or source authorization. Exact byte-for-byte float replay failed initially; diagnostic found identical source/candidate metadata and all predicted labels, with max absolute score variation below 4.77e-7 (raw) and 3.58e-7 (frozen). Recheck under 1e-6 numerical tolerance and exact label/rank agreement passed; original failure is preserved. Do not claim bitwise floating point determinism.

## Decision and next test
Archive the rejected raw promotion; preserve frozen ULTRA and original synthetic adapters. Store guarded candidate 8 and the exact rule as an isolated qualification result. Next independently authored varied graph family with missing *semantic/runtime* dependencies and true changed revisions, compare exact native/structural lookup plus candidate suggestion on matched compute. Real source extraction remains incomplete (unresolved requests are not false links), and no natural removed-edge control occurred. Measure end-to-end verification cost, not just four-choice ranking. Evolve must be able to reject a superficially successful update and then design a more discriminating guard without reusing the same test as proof.

