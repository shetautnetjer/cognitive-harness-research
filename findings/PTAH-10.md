# PTAH-10 — Multicore ordered replay

2026-12-23 UTC. Research owner Aya; maintainer acceptance. Follow-up to PTAH-09. Actual reusable C++20 library is proposed in [SDK draft PR #7](https://github.com/shetautnetjer/cognitive-sdk/pull/7), initial benchmarked head d1f7025990c00a888674d8d797b21e25d7836931, reviewed follow-up e8126dfe955f4368edc0561353355db17ebccd10 (same library, clarified docs and stronger tests). No library merge, installed production change, or action authority.

## Native qualification

AMD Ryzen 9 9950X3D, 16 physical cores and 32 logical threads. Standard jthread backend and optional OpenMP compile-time backend implement deterministic ordered independent batches, explicit 1–32 worker bound, no partial returned batch on callback/result-assignment exceptions or standard-thread creation exceptions, immutable input and callable responsibilities. No cross-job dependency scheduling, external effects, thread pool, arbitrary memory safety, or automatic authorization. OpenMP must be enabled consistently by consumers; its runtime may terminate on resource exhaustion, not throw a C++ exception. Independent review identified the distinction; corrected documentation and added joining/sentinel/no-partial-result tests across both backends. GCC and Clang suites reran green. No-OpenMP rejects an explicit OpenMP request.

Actual GCC Release full SDK CTest 5/5 including OpenMP; Clang Debug ASan/UBSan 4/4 without OpenMP; installed old CLI 43 TSV + 12 corroboration + 6 LANG adapter; separately installed CMake consumer `CognitiveSDK::parallel` passed. Red test on worker-bound behavior before implementation. Synthetic fault/callback exception, empty/one-element/non-divisible ranges, exactly-once instrumentation, native Ptah verified/refuted/deferred/conflict and dependency receipt parity. No ThreadSanitizer or formal concurrency proof.

## Measured CPU batching

Matched prior PTAH-09 CSE graph and binary oracle, three depths × two input mixes × three batch sizes; 18 workloads, 11 serial/threads/OpenMP count arms, five measured repetitions after one warm-up, randomized arm order. Every ordered output checked against reference. Times include vector allocation and worker launch/join, exclude input preparation and result comparison. Requested worker counts 2,4,8,16,32; OpenMP may use fewer due runtime constraints, not pinned affinity.

| Workload | Serial ms | Best observed backend | Best ms | Speedup |
|---|---:|---|---:|---:|
| Depth 2 mixed 128 | 0.0018 | serial | 0.0018 | 1× |
| Depth 16 clean 131,072 | 15.2649 | std threads 32 | 1.10617 | 13.80× |
| Depth 48 mixed 131,072 | 8.44798 | OpenMP 32 | 0.633261 | 13.34× |
| Depth 48 clean 4,096 | 0.994692 | OpenMP 16 | 0.12509 | 7.95× |
| Depth 48 clean 131,072 | 31.5466 | OpenMP 32 | 1.62782 | 19.38× |

Native existing SDK verifier, two claims (one dependency) per independent job, same ordinal compare of verdict, reason and receipt, 128/4096/16384 jobs. Serial 16,384 jobs 20.0953ms, std threads 32 1.73945ms (11.55×), OpenMP 16 2.05399ms, OpenMP 32 2.24096ms; more threads do not universally help. The runnable native verifier benchmark is included in SDK draft #7; the typed-DAG fixture remains in the private research checkpoint and is not fully reconstructible from this report alone.

Prior PTAH-09 same large clean graph CUDA transfer-inclusive 0.761771ms; a different run and timing boundary, not a matched simultaneous CPU/GPU comparison. Multi-core CPU narrows the gap and avoids transfers for host-resident small workloads. Select backend and worker budget using measured workload, not general speed claims. No automatic backend promotion.

Next test warm persistent pool, chunk/resource caps, CPU affinity/SIMD and mixed graph shapes, latency and contention, parallel dependency-wave verification only with independent source-owned evidence contracts. Preserve a serial fallback and exact receipt parity. Source, logs, raw timings and checkpoint retained privately; report is sanitized.
