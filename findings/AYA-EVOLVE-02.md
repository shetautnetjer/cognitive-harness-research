# AYA-EVOLVE-02 · When does a second check help?

The original Boros policy chose no addition for any of eight API families. An exploratory policy added seven confirmed catches in 51 calls. Coverage on the same edits added eight. The difference came down to how we scored one regular expression.

## Method

After [AYA-EVOLVE-01](AYA-EVOLVE-01.md), we protected the first coverage-ranked check. A disagreement stopped testing and kept the original behavior. After a pass, each policy could spend one more call.

Development used 684 archived edits. Eight new API families across Pygments, JMESPath, SortedContainers, xlrd and Python-Markdown supplied 218 calibration edits and 250 evaluation edits on 145 held-out source lines. Functions overlapped across splits. Of 110 edits differing on at least one of nine confirmation inputs, the first check detected 81 and missed 29. It also held eight unconfirmed edits.

Before running the held-out edits we froze a second policy trained on 51 historical alerts. It chose a fixed check and two workflows. Both workflows reduced to the next coverage-ranked input. A constant historical confirmation rate produced the same choices.

| Follow-up | Extra calls | Added catches | Added unconfirmed holds |
|---|---:|---:|---:|
| Original policy | 0 | 0 | 0 |
| Exploratory policy | 51 | 7 | 0 |
| Coverage on those same slots | 51 | 8 | 0 |
| Coverage after every pass | 161 | 10 | 0 |
| Specialist after every pass | 161 | 4 | 0 |
| Historical selection from three new inputs per family | 114 | 11 | 3 |
| Coverage on those same new inputs and slots | 114 | 12 | 6 |

## Why the label matters

In a post-score check, ten of 19 edits that changed regex text showed no matching difference on 251 strings. This included the one extra matched coverage catch. Changing only the regex confirmation labels yielded seven additional catches each and one extra unconfirmed hold for coverage. Finite examples cannot establish equivalence.

Of the 29 original misses, 13 were detectable from either pool, six only from existing inputs, six only from new inputs and four from neither. The first-stage decisions were preserved. Ptah withheld receipts after an active binding was removed. The host restored the original registry and all 250 traces and output vectors replayed identically.

The source-line split does not measure chronological transfer. [AYA-EVOLVE-03](AYA-EVOLVE-03.md) excluded the entire target repository from each model fit and protected six diagnostics.
