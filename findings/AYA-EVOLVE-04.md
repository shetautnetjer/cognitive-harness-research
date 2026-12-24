# AYA-EVOLVE-04 · Can agents generate checks beyond the existing menu?

Following [AYA-EVOLVE-03](AYA-EVOLVE-03.md), the candidate generated executable behavioral tests. A first batch of 329 frozen plans yielded 307 complete observations; 22 incomplete and three unstable object representations were excluded on replay, leaving 304 cases.

Guided generation added 25 confirmed catches on 197 calls with five additional unconfirmed holds. Twenty-one of the catches were invisible to the entire fixed menu. The candidate **failed the prespecified positive threshold**. At 99 calls, the fixed menu won 13 to 10. No learned model was fitted or promoted.

Seventeen exported generated tests passed on Python 3.14.10; one differed on 3.12.16. The version-specific result was withheld rather than treated as portable. The host restored the baseline, matching all 5,350 retained observations and before/after digests. Ptah verifies supplied evidence, not the completeness of the behavioral oracle or defect semantics.

The earlier studies [01](AYA-EVOLVE-01.md), [02](AYA-EVOLVE-02.md), and [03](AYA-EVOLVE-03.md) are distinct controlled studies. Coverage remained the baseline. This aggregate excludes private traces and original prompts. Next: freeze a budgeted generation policy and require independent corroboration of each alert, including acquisition costs and cross-version behavior.
