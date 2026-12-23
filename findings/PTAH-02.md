# PTAH-02 — native evidence indexing, CUDA checks and ADI observation

## Verified starting point
Cognitive SDK main 911d597a80200547acb2dbdc88bb0f66d3dc1ad3 has a C++20 typed verifier (src/ptah.cpp blob 8388604b308e44ce7091e6ff00e0f2be2d9e2053, identical to local 832569a), SHA-256 receipts and prerequisite receipts, exact variant/unit/precision and scoped source/head/run/attempt/epoch checks. It accepts dependency-ordered claims and direct or verified-effect observations; returns verified/refuted/deferred. Caller authenticates sources and pins heads. No persistent index/cache or general parser. LANG-01 main 63dcb7e6 is separate, experimental CPU aya language and proof tooling; its LANG-12 bridge replays typed results, not arbitrary source verification. ZeroLang, Rattle, Lean/Z3/TLA+ and AnTT can supply separate proof/check adapters, not replace evidence ownership.

ADI private project has reported G0–G5 37/37 Gate 2 with isolated guest, host broker, native SDK and harness separation. Phase 4 still waits on perception-v0 reconciliation (local dirty worktree left untouched). Agent Board daemon and socket live at check; dispatch remains sole existing Agent Board owner. No separate ADE implementation verified. Existing Notion ADI and Digital Nervous System documents support structured event adapters and Linux preservation; not a new privileged kernel. No service installation, deployment or host access expansion.

## Actual CPU candidate
Isolated copy of exact Ptah source; group observation pointers by (subject, scope, source), preserving input order within group. Keep original inspection, validation, SHA-256 framing, claim order and dependency semantics. No persistent shared cache. Built GCC C++20 release against existing SDK library; official Ptah suite 54 checks passed using candidate entry point. Synthetic distinct-key workloads, seven permutations each, exact verdict/reason/receipt parity for every claim (36,736).

| Claims / observations | Scalar median ms | Indexed median ms | Ratio |
|---|---:|---:|---:|
|128 / 160|0.110750|0.112161|0.99x|
|1024 / 1280|2.065650|0.985002|2.10x|
|4096 / 5120|17.206400|4.175800|4.12x|

Index build included; distribution favors distinct keys, all-same-key case will not gain equivalently. Need mixed/skewed/empty workloads, malformed dependency and sanitizers against exact latest SDK build before PR promotion; no live repo/code changes. This is a concrete improvement candidate, not full parser or formal proof.

## Native CUDA scoped predicate
RTX 5070 Ti, CUDA 13.1 NVCC sm_120, C++17 separate integer kernel. Compare four uint64 digest words (precomputed), positive exact head/revision and caller-supplied normalized scope/settlement/coverage flags. Eight deterministic fixture families: match, mismatch, old, future, wrong scope, pending, incomplete, unknown. Not full Ptah: no hashing, authentication, dependency closure, multi-source conflict, schema parser or provenance verification in GPU kernel. CPU scalar, separate host oracle and GPU agreed on all 1,115,136 inputs and every repeated run. 11 warmed median rounds; preallocated device arrays, normal host transfer; no allocations in measured path.

| Batch | CPU ms | CUDA resident kernel ms | CUDA H2D + kernel + D2H ms |
|---|---:|---:|---:|
|1,024|0.001170|0.003904|0.027270|
|65,536|0.046270|0.004480|0.519971|
|1,048,576|1.715475|0.071296|7.485181|

At largest batch GPU-resident predicate about 24x faster, transfer-inclusive about 4.36x slower. CPU wins for sporadic file/memory changes and transfer-inclusive benchmark; consider CUDA for persistent authorized batch snapshots or graph frontiers after profiling. See NVIDIA https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/ . Combined CUDA/host compile initially failed on OpenSSL include (NVCC uses separate GCC sysroot); preserved failure, split native host C++ and GPU units, no new packages.

## File observation edge cases
Actual native Linux inotify directory watch isolated synthetic file (not real projects): edit observed, same-byte write no new digest, atomic replacement observed, deletion observed, disconnected-change recovered by full rescan. Independent SHA256 replay 4/4. Queue overflow not injected; Linux documents event coalescing, overflow, nonrecursive watch and rename races: https://man7.org/linux/man-pages/man7/inotify.7.html . Rescan and explicitly mark coverage unknown on disconnect/overflow, not treat notifications as complete history.
Actual existing native Ptah binary replay (six cases): coordinated stale head + stale observation VERIFIED; fresh head + old observation DEFER; fresh observation refutes old digest REFUTED; fresh observation verifies current digest VERIFIED; wrong scope or conflicting observations DEFER. This is a documented trust-boundary weakness, not a newly discovered hash failure. Need head ownership and acceptance-time check outside Ptah.

## Proposed language and ADI roadmap (not implemented)
Ptah should be an executable evidence/verification DSL built on the Cognitive SDK's typed IR, with explicit source scope, current head, immutable snapshot, dependencies, defined exact comparison/units, resource bounds and verdict/receipt. Distinguish knowledge claim, program behavior, observed effects, model prediction and permission. Parser/type checker + deterministic CPU reference, optional CUDA backend for bounded batched operations, proof adapters for solver obligations, no arbitrary code execution from memory claims. Treat Rattle/AnTT/Z3/Lean, TLA-py and ZeroLang as independent tools; optional calls produce evidence and separate assumptions. Sample use: a build receipt binds Git tree, dirty inputs, actual toolchain/config/dependency identities, tests and protected outputs; file edit or branch/flag change invalidates reverse dependencies; issue minimal recheck plan; no automatic permission or merge grant.

User-space ADI evidence kernel (logical coordination, NOT Linux kernel rewrite): existing Observer/native adapters watch project roots under explicit scope; append typed events with source, stable ID, revision, content hash, coverage, effective/known time; SQLite exact index/dependency graph and transactionally compare head on acceptance; Ptah CPU or GPU read-only check; Agent Board owns dispatch; existing harnesses execute; AEON logs; Evolve independently verifies and gates promotion; Brain/MemoryD retains admitted lessons, never raw private streams. ADE, if used as development workspace layer, consumes these same interfaces; do not infer a deployed ADE. Use ADI-perception-v0 isolated worktree reconciliation rather than modify current dirty checkout. Next: test permission/path races, rename/delete/recreate, symlinks, lost events, branch/flags/dependency-set changes, multiple agents competing for a revision, recheck before accepting effects, independent damaged evidence and CPU/GPU parity. No new scheduler, host kernel, global watcher or GPU sharing boundary until qualified.
