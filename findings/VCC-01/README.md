# VCC-01 · Synthetic dispatch pilot · 2026-12-20

Can a small model turn a decision rule into a reusable function, and which mistakes survive a proof check? This is one exploratory, scaffolded trial. No actual actions were authorized. The host supplies the current grant and freshness flags. No live revocation, native policy equivalence or autonomous tool installation was tested.

| Arm | Correct / 32 | Additional false approvals / 327,646 | Median ms per fresh 32-row streaming process |
|---|---:|---:|---:|
| Direct OMP | 31 | Unmeasured | Unmeasured |
| Python | 32 | 0 | 5.483 |
| C++20 | 31 | 99 | 1.922 |
| Rattle | 32 | 0 | 1.617 |

Direct OMP and C++ approved row 5, where cost was zero. The generated C++ expression checked positive budget and omitted positive cost. All 99 additional errors are the same defect. These dependent rows do not establish language rankings.

## Inspect the data offline

Run these from this directory with Python 3 and GNU coreutils.

    sha256sum -c SHA256SUMS
    python3 audit.py

- Original records include policy.txt, cases.json, prompts, measured responses, batch outputs, elapsed nanoseconds and exit statuses. score.json contains the original fixed-case decisions. control.json contains separately authored controls. reuse.json contains original streaming counts, examples and timing medians over 11 fresh processes including isolation and I/O. Individual timing samples were not retained.
- replay/rows.csv.gz is a subsequent capture with the same streaming programs. The original run saved aggregates. replay_capture.py reconstructs the sorted sweep. It covers all budget and cost bytes at binary flags plus every pair of flag bytes at budget 5 and cost 4. Duplicates and primary rows were removed. audit.py checks membership, completeness, the reference decision and the original error counts.
- OMP 19.4.11 used the installed profile with tools, session saving, context files, extensions, rules and skills disabled. This was not a clean-install baseline. All scored arms used hosted openrouter/liquid/lfm-3-1.7b:free. The full direct prompt timed out twice. Four prompts of eight rows succeeded in 35.50 seconds combined, excluding retries. One expression was requested per language. The Rattle prompt specified eager comparisons. The experimenter supplied wrappers, contract, default proof tactic and oracle.
- liquid/ and batches/ record scored-provider attempts. neon/ records timeouts, qwen/ connection failures and retry/ a launcher error followed by a timeout. Provider diagnostics, personal paths, executables and private infrastructure are omitted. Log paths are normalized. Original binary digests are in original-binaries.sha256.

## Proof scope and reproduction

Rattle revision 3237c1496bb7566637d2bacf51c67d8c984d4e56, Bazel 9.3.1, Linux x86-64. In a disposable copy, place that checkout of https://github.com/anthropics/rattle at third_party/rattle. Run bazel build --jobs=2 //:dispatch and compare bazel-bin/dispatch with bazel-bin/dispatch.verdict using cmp. The checked total function is gate. The I/O wrapper is unconfined. The toolchain is experimental.

- stale.log and zero.log show rejected attempts to omit freshness and positive cost respectively. cpp-mutant.rt records the latter. ref.rt and weak.rt are fixed-input controls. Weakening both freshness checks in code and specification passed the build but incorrectly approved rows 2, 10, 13, 18 and 23. restored.log records restoration.
- To regenerate the sweep in that copy, install bazel-bin/dispatch as stream/rattle, compile stream/gate.cpp with g++ -std=c++20 -O2 -o stream/cpp stream/gate.cpp, then run python3 replay_capture.py followed by python3 audit.py. Requires bubblewrap and a compatible Linux layout. Rebuilds can differ across environments.
- The original scripts are archival. Some replace data or call hosted providers. The fixed-input scorer expects separately built payload binaries. Use audit.py for read-only analysis. Published rows are unsuitable as future blind holdouts. This experiment is separate from JT-06 and JT-07.
