# PTAH-08 — Typed operation graph and dependency-preserving optimization

Date: 2026-12-23 UTC. Research owner: Aya; acceptance: maintainer. Isolated synthetic experiment, not a production language release. Builds on PTAH-06 ([SDK draft #6](https://github.com/shetautnetjer/cognitive-sdk/pull/6), head f46536614e3ca285a7c58807fb5163f95c7f38ee) and PTAH-07 ([research PR #19](https://github.com/shetautnetjer/cognitive-harness-research/pull/19), head 06a719daac7812a4dd032ab9542b3e52536f9e96); neither draft is represented as merged.

## Operation ABI candidate

- Typed inputs and outputs: i64/bool, source identity and current revision/coverage.
- Pure checked add, subtract, multiply, divide; comparison and conjunction. Divide by zero and overflow defer; invalid type or graph rejected. Bounds: 128 graph nodes, prefix contract depth 20, canonical expression length bounded.
- Independent host supplies the exact output and mandatory gate expressions. Candidate graph must match their canonical ordered expressions before evaluation, not merely match the output on the current sample. No arbitrary effects and no caller self-certification.
- Scoped optimization: repeated structurally identical pure subexpressions may share their evaluated result within one snapshot. Source identifiers and ordered operand identities remain in the canonical expression. Cache is per case only; no cross-revision reuse or algebraic rewrite is licensed.
- Proposed next ABI additions, not implemented: authenticated source owner/epoch/coverage envelope; registered operation version and implementation/reference semantics hashes; proof obligations, backend compatibility, resource limits and certificate checking. Reuse PTAH-07 interval/finite/solver route behind this interface rather than treating all solver outcomes as runtime authorizations.

## Reproduced experiment

Native C++20 candidate, separately authored Python arbitrary-precision reference, deterministic seeds 803 and 813, twelve synthetic families plus three malformed graphs per seed. Red stub failed on an expected defer. GCC optimized build and Clang ASan/UBSan build each matched every reference verdict and verified numerical output. Second seed is a new sample of the same families, not a separate domain or evaluator.

| Cases | Verified/released | Rejected | Deferred | Plain evaluated nodes | Shared evaluated nodes |
|---|---:|---:|---:|---:|---:|
| Seed 803 (963) | 111 | 323 | 529 | 3930 | 3064 |
| Seed 813 (963) | 114 | 323 | 526 | 3987 | 3100 |
| Total (1926) | 225 | 646 | 1055 | 7917 | 6164 |

Native Ptah legacy verifier independently compared hashed reference and shared-evaluator verdict/value strings: 963/963 verified for each seed. These are comparison receipts, not proof of the source or whole implementation. Dense representative cache on second seed matched shared and plain results, with 3100 evaluations. No unsafe releases against these fixtures.

Eight targeted witnesses, checked with all three second-seed modes and both builds: equal-valued alias substitution rejects; current x-x releases 0; stale x-x defers; rewritten constant zero in place of stale x-x rejects; literal true replacing consent rejects; revoked consent defers; operand reversal rejects; overflow before cancellation defers. Exact expression matching intentionally rejects even some valid equivalent programs. Releasing x-x without reading x would destroy evidence dependence.

## Negative performance result

Eleven randomized alternating, process/I/O-inclusive warm batches of 24,075 cases:
- Seed 803 plain 91.607326 ms, string-map CSE 93.990360 ms.
- Seed 813 plain 90.824314 ms, string-map CSE 93.065109 ms, interned representative/dense value cache 95.240273 ms.

22.1% fewer evaluated nodes (1753/7917) did **not** improve whole-batch timing. Do not promote these caching implementations as optimizations. Structural interning cost and parsing were not separately measured. Prefer plain semantics for small graphs; test one compiled graph over many distinct authoritative snapshots with per-snapshot caches reset, report parse/compile and execution costs separately, then test larger DAG and CPU/CUDA batching. Need independent code review, formal treatment of admissible rewrites and complete effect/source contracts before integrating into SDK.

## Evidence

Synthetic research checkpoint contains source, test generator, red, sanitizer and timing outputs, fixtures, receipts, eight witnesses and SHA-256 manifests. No raw host paths or private data are published. Source SHA-256:
- first native: 3772d18371ea1269a8bf8d57fff69f6f481174a61b8ac4eed2b82608743b9220
- first oracle: 551b587b8d5610eb0195d91326ccab78a900e25386303b65581412389920075e
- second native: 717dfeff4b6423fa368b585d555d07600dd2661da4d20da7c71a6b9c4282f5a4
- second oracle: fc075509dcec9f7d144f5c679b2e81a44a8d450f5542c1c7ba146f61e311b054
- first timing receipt: 6d449172426afaaae767472d4f2a7aa29be423fcf16fcaff92d2cd93e11917de
- second timing receipt: 070c2c6c4264959fb65471950acac3369550f6f549fa05771729eb2646287507

The report records bounded observations; public readers cannot reproduce the private harness from hashes alone. No SDK changes, kernel changes, live memory mutations or permission grant.
