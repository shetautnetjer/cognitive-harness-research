# COG-CODEX-02 · When should a coding agent take a second look?

23 December 2026 · Shetaut Netjer · Research pilot

All five approaches completed four two-file changes. Every final patch passed all ten primary checks for its task, including eight hidden checks. Boros used six turns across four tasks. The other approaches used eight each. **This pilot shows no accuracy advantage for the Cognitive Harness or benefit from the learned review decision.**

## Matched comparison

| Approach | First pass | Final | Primary | Hidden | Extra | Turns | Total tokens | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A · Codex app-server | 3/4 | 4/4 | 40/40 | 32/32 | 16/16 | 8 | 131,806 | 76.69 |
| B · Codex + SDK Ptah feedback | 4/4 | 4/4 | 40/40 | 32/32 | 16/16 | 8 | 131,430 | 64.92 |
| C · B + C++ Cognitive Harness | 3/4 | 4/4 | 40/40 | 32/32 | 16/16 | 8 | 133,956 | 73.60 |
| D · C + Boros selective review | 3/4 | 4/4 | 40/40 | 32/32 | 16/16 | 6 | 101,788 | 74.53 |
| E · Native OMP client | 4/4 | 4/4 | 40/40 | 32/32 | 16/16 | 8 | 153,324 | 66.77 |

Each row sums four fresh sessions. Seconds include setup, inference and visible checks. Sessions ran in pairs. Reported tokens include cached input. Row D used 32,168 fewer total tokens than C (24.0%) and took about 0.93 seconds longer in aggregate. Cached input was 95,803 for C and 73,093 for D. Output increased from 3,329 to 3,591 tokens. These totals do not measure billing, physical energy or general speed.

## What changed the decision?

Boros trained on 16 first-pass edits from four earlier COG-CODEX-01 tasks. Two needed a review to clear additional upstream checks. Both came from the same task. A small 6–8–1 network used edit count, length and occurrences of exception handling, yield, conditionals and function definitions. The policy was frozen before new sessions. Its score is uncalibrated. A rejected edit or visible failure forced review. Otherwise a score of at least 0.20 requested another pass with more parent-revision context.

| Historical change | Boros score | Action and result |
|---|---:|---|
| [packaging · parser error details](https://github.com/pypa/packaging/commit/0efe21aa398df645c259ee31e54a8a4400b1fc6b) | 0.106 | Stopped after a passing patch |
| [Click · path-like editor inputs](https://github.com/pallets/click/commit/a1d87858abd77fa8e3ffc204670ccd75b96c4781) | 0.044 | The edit failed to apply. The mandatory retry fixed it |
| [Click · wrapping long words](https://github.com/pallets/click/commit/7996a89c5a4ce1c451e2e1c9c5a00eb0c844d4ce) | 0.028 | Stopped after a passing patch |
| [more-itertools · streaming statistics](https://github.com/more-itertools/more-itertools/commit/18c57c720fc5a7672439ea45a5393a8c1ff40d1e) | 0.289 | Requested more context. The first patch already passed |

All three first-pass misses were rejected text substitutions. Two involved the parser task in A and C, and one involved the editor task in D. The learned trigger did not repair any observed error.

**Retrospective comparison.** Replaying D with only the mandatory retry rule retained 4/4, 40/40 primary and 16/16 extra checks in five turns using 83,515 reported tokens. The elective review cost 18,273 tokens without a measured gain. This is a replay of saved prefixes, not a sixth randomized arm. More difficult tasks with valid but incomplete first patches are needed to measure the value of investigation.

## How the test worked

- Twenty distinct ephemeral threads ran on the same GPT-6.1 Terra model at medium effort. Each had at most two turns, 120 seconds and a 60,000-token limit checked on usage reports. Each patch was limited to 12,000 bytes. No model tools were enabled.
- Each client received matching parent-source excerpts and two visible checks. The runner applied literal edits atomically to the two allowed modules and tested the package in an isolated, read-only environment without network access. All 20 final submissions changed both modules. This tests constrained patch generation. It leaves autonomous repository exploration and full project test suites unmeasured.
- B through D received SDK Ptah verdicts on the visible checks. C and D used the C++ knowledge index to select one of four pre-change excerpts and the native broker to launch the session. D could request the expanded set. E ran the unmodified oh-my-pi CLI with its own prompt and session loop, without harness retrieval or feedback. A local transport connected OMP to the same Codex app-server inference backend. This scopes the comparison to the client under matched inference.
- Each parent failed at least one visible and one hidden check. The four historical fixes passed 40/40, including when transplanted onto the parent packages. The 16 supplementary checks were designed during the run before hidden scoring. A faulty size expectation for a one-item window was corrected against the historical reference before scoring. These exploratory cases are reported separately.
- Native Ptah evaluated test-result claims bound to the candidate source. All 90 previously passing behaviors were retained across the 20 final patches. No passing first-round check regressed. The verifier deferred stale and conflicting evidence and refuted the false control. Offline re-execution reproduced the saved outcomes. Ptah checks agreement with supplied evidence. Test completeness and general correctness remain open.
- Initial, halfway and final research weights were saved. Resuming at halfway reproduced the final state. No production model was promoted. Raw sessions, patches and checkpoints remain private.

## Next test

Freeze a larger set of repository-disjoint tasks where a plausible first patch can pass visible tests and still break a downstream caller. Compare no review, mandatory retry only, fixed review and learned review on copies of identical first patches. Record additional repairs, new regressions, uncached tokens and latency across repeated trials.
