# PTAH-09 — Compile once, verify fresh snapshots on CPU and CUDA

Date: 2026-12-23 UTC. Owner Aya; maintainer owns acceptance. Follows [PTAH-08 PR #20](https://github.com/shetautnetjer/cognitive-harness-research/pull/20) head 1768d85b2d7ec41289c43871bc63eece6b9bec4f and [SDK draft #6](https://github.com/shetautnetjer/cognitive-sdk/pull/6) head f46536614e3ca285a7c58807fb5163f95c7f38ee. Isolated native research, not merged production code.

## Contract and operations

Compile a bounded typed, ordered DAG independently bound to exact host contract bytes once. Reject wrong type, invalid edges, unknown operation, detached nodes or different contract bytes. Only i64/bool source and checked arithmetic/comparison/conjunction; no unchecked arithmetic or effects. CSE deduplicates structurally identical nodes during compilation, preserving source identity and operand order. Replay allocates fresh evaluation state for each snapshot; no values cached across snapshots. Missing current/coverage flags, conflict, revoked consent, arithmetic faults or false mandatory gate result in no yield. The source-state flags are trusted host assertions, not cryptographically authenticated; byte equality is deliberately stricter than semantic equivalence. This prototype models a fixed three-source scope, not a general permission/state system.

## Matched replay

Independent Python arbitrary-precision direct formula, native C++20 GCC Release, Clang ASan/UBSan, native CUDA on an RTX 5070 Ti. Three fixed graphs (15, 71, 199 nodes, structural CSE reduces to 13, 55, 151). Two sets of 131,072 snapshots per graph: mixed boundary/stale/incomplete/contradictory/revoked inputs and all-current ordinary inputs. Six 131,072-record evaluations = 786,432 graph/snapshot cases across repeated input sets, not unique independent world states. Each mixed set releases 24,576 and defers 106,496; each clean set releases all 131,072. Plain and compiled-CSE outputs agree with Python and each other, including CUDA and sanitizers. Additional independent arithmetic boundary/random tests: 5,289 operand pairs × four checked arithmetic operations = 21,156 cases, all exact CPU/sanitizer/CUDA; 4,179/4,259/1,111/5,275 released for add/subtract/multiply/divide. Native legacy Ptah verified 24,576 sampled comparison receipts (4,096 each of six graph/mix combinations), not a formal proof of sources or compiler. The test-first stub was red. Mutated contract was rejected but initially aborted due to unhandled exception; fixed to an explicit nonzero rejection and retested. Neither initial abort nor failed mutation is counted as a release.

## Measured performance

Seven alternating native CPU timing repetitions (compile and compute separately; excludes input parsing of binary snapshots, file I/O, process and result compare); eleven warm CUDA repetitions (resident kernel event and transfer-inclusive wall time, already allocated device buffers/pinned host memory, compiled plan transferred once). No claim of equal end-to-end application latency; CPU timing uses one thread.

| Depth / mix / snapshots | CPU compile CSE ms | CPU plain replay ms | CPU CSE replay ms | Recompile per snapshot ms | GPU CSE resident ms | GPU CSE transfers included ms |
|---|---:|---:|---:|---:|---:|---:|
| 48 clean 128 | 0.02617 | 0.04096 | 0.03226 | 1.08536 | 0.038688 | 0.04985 |
| 48 clean 4,096 | 0.02589 | 1.27925 | 0.995471 | 35.1663 | 0.038752 | 0.06647 |
| 48 clean 131,072 | 0.02604 | 40.8444 | 32.3267 | not run | 0.233984 | 0.761771 |
| 48 mixed 131,072 | 0.02792 | 10.8004 | 8.54476 | not run | 0.400864 | 0.928632 |
| 16 clean 131,072 | 0.01617 | 13.8951 | 15.576 | not run | 0.078784 | 0.606401 |
| 2 clean 131,072 | 0.00851 | 2.818 | 2.60112 | not run | 0.016864 | 0.553121 |

For depth48 clean 4,096, compile-once CSE compile+replay ~1.0214ms vs repeated compile/replay ~35.1663ms (~34.4× on this workload); plain compile-once also much faster than recompile. For depth48 clean 131,072, CSE compute ~20.9% faster than plain and GPU transfer-inclusive ~42.4× relative to CSE single-thread compute (resident ~138×; unequal timing scopes noted). Depth16 CSE was slower despite fewer nodes; small batches favor CPU when GPU launch/transfer dominates. Depth48 clean 128 CPU CSE execution alone 0.03226ms vs GPU transfer 0.04985ms; compilation and residency change crossover. Keep plain fallback and measured crossover policy. Do not promote blanket CSE or blanket GPU. Preserve mixed and clean workloads separately.

## Actual state replay exercise

Isolated real synthetic code file + SQLite memory ledger revisions with read-only actual GPU capacity observation (not device allocation). Host records code digest, revision and capture time interval; computes trusted test flags and combined reserve/request. A fixed compiled budget-minus-request graph with nonnegative and consent conditions was tested at nine state transitions: initial, stale after file/ledger revision, fresh, same-revision contradictory request, missing coverage, same-value changed file digest stale, fresh digest, consent revoked, and restored. Four release, five defer, all expected and native GCC/Clang/CUDA parity. No real project file or memory changes, GPU writes, or screen capture. No atomic cross-source snapshot, live daemon, new kernel or claim that observer flags independently establish actual authorization.

## Next work

Use immutable compiled contract identity plus source-owned signed epochs/high-water and coverage; bind snapshot and outputs into native receipts. Test realistic larger heterogeneous graph shapes, snapshot-to-receipt latency, parallel CPU/SIMD and GPU residency, and optimize only per measured regime. Verify cross-revision invalidation, malformed graph rejection, independent reference and effects before integrating. Source, fixtures, native comparison receipts, logs and SHA-256 manifest retained in private research checkpoint; public report is not full runnable reproduction.
