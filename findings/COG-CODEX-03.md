# COG-CODEX-03 · Which downstream test should an agent run?

**December 23, 2026 · Local research pilot**

**Recommendation** — Use execution coverage to narrow the choices. Test a Boros specialist as a tie-breaker in shadow mode. Keep the deterministic decision available for comparison. Do not promote the learned policy from these results.

The earlier Boros model learned from 16 first patches and two review wins in one workflow. It requested zero investigations across 101 new controlled edits. The evidence supports a transfer problem. That result alone cannot tell us whether the cause was the old features, the training distribution, the threshold or the new edit format.

## Choosing one diagnostic

On a fresh set of 202 edits from three repositories, 81 broke at least one of nine final caller checks. All edits had passed two visible checks. The first four approaches each got exactly one candidate diagnostic per edit. The parent program had already been traced on all six available diagnostic inputs. This preprocessing is shared and would have to be paid for in practice.

| Selection policy | Caught / 81 | Missed | Unconfirmed alerts | Retained / 1,818 | Candidate calls |
|---|---:|---:|---:|---:|---:|
| Fixed first input | 13 | 68 | 0 | 1,730 | 202 |
| Frozen Boros trace score | 12 | 69 | 0 | 1,723 | 202 |
| Deterministic coverage | 57 | 24 | 4 | 1,791 | 202 |
| Coverage with Boros breaking ties | **59** | **22** | 4 | **1,794** | 202 |
| Fixed probe then specialist | 61 | 20 | 4 | 1,798 | 1,007 |
| All six diagnostics | 62 | 19 | 4 | 1,799 | 1,212 |

The coverage rule prefers an input that executed the edited line in the original package, then the enclosing function, then the most additional lines. The hybrid replaces only that last ranking criterion with the frozen trace model. The model had trained to decide whether investigation would pay off. Using it to rank individual inputs is an additional transfer test.

| Repository | Edits | Regressions | Coverage catches | Hybrid catches |
|---|---:|---:|---:|---:|
| tomli | 32 | 20 | 15 | 15 |
| PyYAML | 76 | 27 | 18 | 20 |
| Mistune | 94 | 34 | 24 | 24 |

The two approaches caught 55 of the same regressions. Boros added four catches and lost two. All four unconfirmed alerts were shared. Four PyYAML edits interrupted the batch runner. Their inputs were rerun in isolation and execution failures counted as failed checks. Excluding all four edits leaves 55/77 catches for the hybrid and 53/77 for coverage. The net improvement came from one repository. Neither model ranking nor general superiority is established.

Even six diagnostics missed 19 regressions. The next bottleneck is the available test set. A router cannot choose a revealing test if the suite lacks one.

## Deciding when to investigate

Boros trained on 168 controlled edits from Click and packaging. A first evaluation used 101 distinct edits on three held-out projects. The 36 regressions were split across python-dotenv (24/43), urllib3 (12/28) and humanize (0/30). The latter measured unnecessary investigation only. The one-test comparison above was designed after this first evaluation and used three additional projects without retraining.

| Policy | Deep investigations | Caught / 36 | Unconfirmed | Final checks retained / 909 | Diagnostic calls | Utility |
|---|---:|---:|---:|---:|---:|---:|
| No review or frozen COG-CODEX-02 | 0 | 0 | 0 | 829 | 0 | 0.00 |
| Review every patch with five tests | 101 | 19 | 2 | 887 | 505 | 2.85 |
| Static edit model | 92 | 17 | 2 | 880 | 460 | 2.20 |
| Model with caller traces | 57 | 14 | 2 | 871 | 285 | 4.45 |
| Specialist with cheap probe outcome | 46 | 15 | 2 | 882 | 331 | 7.10 |
| Hold on cheap disagreement alone | 0 | 13 | 0 | 878 | 101 | **13.00** |
| Hold on cheap disagreement, then ask specialist | 33 | 18 | 2 | 885 | 266 | 12.05 |

One candidate call means one test input. Deep review costs five calls. The last two policies may hold on a single disagreement. The other policies require a disagreement in the five deeper checks. The cost function awards one point for a detected regression, subtracts 0.5 for an unconfirmed alert and 0.15 per deep investigation. It excludes the initial probe, training and parent tracing. This represents an assumed tradeoff, not measured billing or elapsed time. Capping deeper checks at one third per repository gave the last policy 17 catches, two unconfirmed alerts and 12.70 points. The specialist's extra catches came at a cost.

## What retention means here

The first patches are controlled changes to Python expressions in actual package source, including changed conditions, literals, method calls and return values. They are not a random sample of developer bugs. Each policy saw identical edits for its comparison. The runner compared outputs from a different module against the pinned parent package in isolated, read-only, network-disabled processes. A final failure means the patch diverged from its parent on a held-out input. This assumes the original behavior should remain compatible. A diagnostic disagreement without a final failure is called unconfirmed because the final suite can miss real changes.

On a hold, the evaluation uses the original behavior and preserves the candidate separately. Retention counts passing final checks after that choice. A held patch is not a repaired patch. Ptah checked the supplied per-case claims, refuted negative controls and deferred stale or conflicting evidence. Its verdicts cannot certify the completeness of the tests.

## Live Codex repair comparison

The first two patches by frozen hash order with deeper disagreements in each eligible repository yielded four cases, two from python-dotenv and two from urllib3. Humanize had no eligible cases. Each was reviewed twice in fresh GPT-6.1 Terra medium sessions, once with visible checks alone and once with the additional failure evidence. Each session got the same source and caller excerpts, one turn, 90 seconds, a reported-token ceiling of 60,000 and a 12,000-byte patch cap. Tools were disabled.

Both arms repaired 4/4. Each went from 48/68 to 68/68 checks, retaining every previously passing check. Eight distinct ephemeral threads used 65,981 reported tokens for visible-only review and 66,406 for review with evidence. There was no measured repair advantage on this subset. The large routing comparisons above were offline replays.

## Checkpoints and reproduction

The three 12-hidden-unit Boros networks used 18 static inputs, 25 inputs with parent traces, or 26 including candidate probe disagreement. They learned the incremental value of the five deeper checks, with a 0.15 investigation threshold. Training used seed 703, 60 epochs, batches of eight, shuffle seed 303 and SGD with learning rate 0.006 and momentum 0.5. Initial, halfway and final checkpoints are preserved. Reload and replay matched from both starting points. All three deliberately corrupted copies were rejected. The legacy model remained unchanged.

The saved offline replay rechecked the prior manifest, model updates, decisions, hidden cases, Ptah verdicts and saved repairs without new model calls. Original test inputs, frozen routing choices, patch receipts and checkpoints remain private; this public report gives aggregate methods, outcomes and pinned source references, not a runnable benchmark. No production model was promoted.

| Split | Pinned repositories |
|---|---|
| Development | Click 656c391b60 · packaging 51b50e70b5 |
| First evaluation | python-dotenv 4fbc6ff072 · urllib3 2cb4be9eff · humanize 5455ef8478 |
| Fresh comparison | tomli 43a86ade8b · PyYAML a93e028b5f · Mistune f7ec702edf |

**Next test** — Hold the one-test budget fixed on naturally occurring patches from new repositories. Let the specialist propose an additional caller input only when the existing diagnostics fail to cover a changed path. Compare it with deterministic boundary-value generation. Require no extra missed regressions and report results per repository.
