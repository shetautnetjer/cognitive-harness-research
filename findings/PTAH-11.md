# PTAH-11 — Blood, Rattle and C++ peer comparison

2026-12-23 UTC. Research owner Aya; acceptance maintainer. Isolated evaluation of [Blood v0.0.19](https://github.com/anomalyco/blood/releases/tag/v0.0.19), declared release source 2d107f137191b2c89b36998034017627a48fbf34; Rattle prior source3237c1496 ANTT predicate and native C++ PTAH-07/09/10 comparators. No production installation, account/credential access by the tested binary, external native package activation, SDK promotion or language superiority claim.

## Safety and feasibility

Downloaded official Linux x86-64 archive without running installer; verified published SHA-256 1ed9c1a22f26a5de04901a0cd2ac4e5dc86fc74dc1151231d30cc01f88a1b9c8. Extracted with safe tar data filter. Tested compiler and generated executables inside Bubblewrap separate user/mount/network/PID namespaces: read-only /usr and release, disposable writable test directory, empty environment except scoped HOME/PATH/locale, no real home or session credentials mounted, no external network, no installation or privilege expansion. This bounds this experiment, not an independent security audit. Release binaries are privately built and not reproducible byte-for-byte per release notes. Reported compiler version 0.0.19. Source security policy documents ownership gaps, unaudited crypto/TLS, trusted native FFI and runtime-checked contracts.

Default native dev hello test failed at Clang 23.1.7 linker TLS/non-TLS mismatch in __blood_heap_allocs; explicit dev and libllvm selection reproduced. VM hello test and explicit native release hello test passed; native release executable compiled. First authored gate required syntax correction (removed old let-mut syntax); second static check/native release test and build passed. User-facing claim below covers release mode, not master/dev robustness.

## Matched gate — one million packed observations

Same 1,048,576 five-byte evidence/requirement flags from PTAH-07, independent Python byte-by-byte expected output (96,195 accepted), exact stdout including line delimiters, same sandbox launch for all executables. Native Blood pure predicate has an exhaustive 4^5 canonical flag test, which passed. A changed always-true predicate correctly failed that test (native release exit 1). Rattle predicate has earlier ANTT total proof; input/output wrapper is unconfined. Blood and C++ runtime fixture parity does not confer equivalent formal proof.

7 randomized measured repetitions per arm after warm-up. Entire process and stdin/stdout/sandbox startup included. Initial four-arm run Blood8.834219ms, Rattle81.20887ms, C++ stream18.940332ms, C++ buffered string11.914956ms. Added a direct fread/fwrite C++ bulk baseline and reran all arms rather than comparing different runs:

| Native implementation | Median ms |
|---|---:|
| Blood release buffered | 9.076829 |
| Rattle stream wrapper | 80.675095 |
| C++ stream | 18.942371 |
| C++ buffered string | 11.217254 |
| C++ fread/fwrite bulk | 9.670220 |

All outputs exactly equal. Blood was competitive with tuned C++ bulk in this bounded wrapper; no general language throughput inference, and the earlier Rattle proof cannot be equated with sampled runtime checking. Process launch and I/O matter greatly; native and kernel-only measurements are distinct.

## Checked parallel replay — fixed arithmetic specialization

Same PTAH-09 clean/mixed binary snapshots and independent expected 48-stage checked result. Blood implements a **fixed specialized** guarded loop (not a general compiled graph) with explicit signed arithmetic bounds, all three current/coverage/conflict flags, required consent; emits the same 16-byte result, no release on stale/conflicting/overflow/invalid state. Blood native release test passed. Separate generic serial entry build refused unsupported generics even though check passed; pool width1 successfully executed one-worker version instead. Parallel release built and exact outputs verified at widths 1,4,16,32; separate width probe returned matching native runtime widths. C++ direct specialization uses checked builtins and actual SDK draft ordered batch primitive (standard threads and optional OpenMP). No GPU Blood comparison or Rattle general arithmetic backend tested. Prior graph interpreter timings are not comparable to this fixed specialization.

2 input mixes × 3 sizes × 11 arms, five randomized measurements after warm-up, entire sandbox process/stdin/stdout/result serialization plus compute included; every output compared to prior Python oracle. 131,072 clean/mixed records per largest run, same data reused across arms. Report selected medians, not statistically universal wins:

| Workload | Blood best observed | C++ best observed |
|---|---:|---:|
| 128 mixed | pool 1: 2.8471ms | serial: 3.0769ms |
| 4,096 clean | pool 1: 3.1106ms | threads 4: 3.2072ms |
| 131,072 mixed | pool 32: 6.8132ms | OpenMP 16: 6.6256ms |
| 131,072 clean | pool 16: 7.0948ms | OpenMP 16: 6.7545ms |

Largest clean serial baselines: Blood pool1 8.8731ms, C++ serial11.4586ms (I/O and process included); scaling depends on implementation and workload. C++ still slightly faster at largest sizes in this comparison. The relative small differences cannot establish inherent language superiority. Measurement addresses agent CLI-style execution overhead, not isolated kernel throughput. No equal comparison to GPU.

## Recommended design transfers

Source inspection of [BIR verifier](https://github.com/anomalyco/blood/blob/2d107f137191b2c89b36998034017627a48fbf34/compiler/prove/README.md), [model/verification](https://github.com/anomalyco/blood/blob/2d107f137191b2c89b36998034017627a48fbf34/pkg/verify/README.md), [concurrency](https://github.com/anomalyco/blood/blob/2d107f137191b2c89b36998034017627a48fbf34/docs/guide/concurrency.md), [effects](https://github.com/anomalyco/blood/blob/2d107f137191b2c89b36998034017627a48fbf34/docs/guide/effects.md) and [security](https://github.com/anomalyco/blood/blob/2d107f137191b2c89b36998034017627a48fbf34/.github/SECURITY.md) suggests typed effects and explicit failure types, compact deterministic proof replay, mutation gates, bound vs sampled vs proof verdicts, deterministic scheduling and persistent bounded pools. Keep native C++/CUDA and source-bound evidence receipts as the distinguishing Ptah layer; Blood can be a peer implementation/backend or independent test oracle, with explicit C ABI isolation if ever authorized. Never infer external action authority from an effect declaration. Dedicated Ptah repo not created or assumed; at check time cognitive-sdk owns native Ptah with drafts #6/#7, LANG-01 remains separate experimental replay repo.

Private checkpoint preserves source, exact logs, output and timings. Public report is not the full runnable harness or release endorsement.
