# AYA-EVOLVE-03 · Can a learned policy identify missing behavioral tests?

Additional tests exposed 20 changes missed by six existing diagnostics. Deterministic coverage selected exactly the same paths on the 94 edits where Boros chose to investigate. We found no learned advantage.

## Held-out evaluation

We evaluated controlled edits across 12 API families in nine Python projects. Of 1,009 candidates, 206 changed smoke behavior and one failed to execute. The 467 development and 335 evaluation edits were grouped by original source line. Each fit excluded the target repository. The folds share data and are correlated.

Each edit had two smoke inputs, six existing diagnostics, six proposed behavioral inputs and twelve separate confirmation cases. The primary baseline stopped at the first diagnostic disagreement. It caught 101 of 155 edits differing on confirmation cases. After all six checks passed, Boros skipped 137 edits, selected 92 fixed checks and chose two workflows. The host compiled checks from prewritten arguments. Neither workflow gained a confirmed catch from its second step.

| Follow-up | Extra calls | Added catches | Added unconfirmed holds |
|---|---:|---:|---:|
| Boros | 95 | 20 | 3 |
| Coverage on Boros slots and limits | 95 | 20 | 3 |
| Coverage after every pass | 231 | 24 | 5 |
| Specialist after every pass | 231 | 24 | 3 |
| Two deterministic checks with early stop | 433 | 31 | 5 |
| Independent priority rule, post-score | 95 | 21 | 3 |

The independent rule prioritized previously uncovered edited lines, then direct reach, fewer previous hits and additional coverage. It shared 18 catches with Boros. Two were unique to Boros and three to the rule. This comparison was added after scoring and needs a fresh holdout. With just one protected diagnostic, Boros gained 31 catches versus 34 for the rule in 176 calls each. Both comparisons used the same edits.

## Limits and verification

Holding an edit serves the original implementation. Boros preserved all 3,929 previously matching outputs and raised the total to 3,969 of 4,020. Replaying 8,710 individual observations reproduced the measurements. Ptah rejected evidence with a lost hold, lost output, swapped checkpoint or altered registry. The host restored the baseline and reproduced both sets of decisions. Verification is limited to submitted evidence.

Of the 54 primary misses, 14 escaped every proposed test. A better ranking alone cannot recover those cases. The next experiment should freeze the simple rule and compare newly generated inputs under matched execution budgets. See [AYA-EVOLVE-02](AYA-EVOLVE-02.md) for the earlier scoring sensitivity and [COG-CODEX-04](COG-CODEX-04.md) for a small input discovery pilot.
