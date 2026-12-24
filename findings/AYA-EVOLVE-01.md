# AYA-EVOLVE-01 · What happens when a learned policy replaces coverage?

A learned policy detected **26 of 75** changes in behavior. A deterministic coverage rule detected **47**. The learned policy found one case that coverage missed and lost 22 that coverage caught. We kept coverage as the baseline.

## Experiment

Building on [COG-CODEX-03](COG-CODEX-03.md), a small Boros model estimated the value of creating a fixed check, training a specialist to pick a diagnostic, composing a workflow of up to three checks, or skipping the addition. The host built each choice from bounded templates. Coverage ranked inputs by whether they reached the edited line, then the enclosing function, then additional lines.

Development used 471 prior controlled edits. Eight API families from Boltons, MarkupSafe, python-semver and Toolz supplied 154 local calibration cases. We held out edits on distinct source lines. Of 213 held-out mutations passing both visible tests, 75 differed from the original package on at least one of nine separate confirmation inputs.

| Policy | Caught out of 75 | Unconfirmed holds | Calls |
|---|---:|---:|---:|
| No addition | 0 | 0 | 0 |
| Fixed check everywhere | 32 | 5 | 213 |
| Specialist everywhere | 31 | 4 | 213 |
| Workflow everywhere | 46 | 5 | 455 |
| Coverage | 47 | 5 | 213 |
| Boros assuming 12 uses | 26 | 4 | 142 |

An unconfirmed hold means the diagnostic disagreed but the nine confirmation cases did not. The model chose two specialists and two workflows. After 108 edits a fresh process rediscovered the same four artifacts. It invoked them on 52 of the remaining 105 edits and detected 11 hidden changes. These are a subset of the results above.

## Retention

The experimental replacement lost previously detected cases. [Ptah](https://github.com/shetautnetjer/ptah) withheld approval and the host restored the prior registry. The official verifier used pinned values. An isolated equality comparison prototype also ran. Both relied on host-supplied evidence.

The training objective rewarded improvement over doing nothing, even when an existing check performed better. [AYA-EVOLVE-02](AYA-EVOLVE-02.md) tested the incremental value of acting only after coverage passed. These controlled mutations can be correlated. A changed output alone does not establish a real defect.
