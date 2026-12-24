# COG-CODEX-04 · Discovering checks beyond a fixed diagnostic menu

December 23, 2026. Exploratory pilot, not a generalization benchmark.

[COG-CODEX-03](COG-CODEX-03.md) found 19 of 81 regressions escaped all six available diagnostics. This study asks whether a reasoning model can propose a new observation rather than merely rank existing tests.

Select two controlled edits in each of the pinned tomli, PyYAML and Mistune origins from COG-CODEX-03 in stable hash order, restricted to edits whose eight existing visible and diagnostic calls agreed with the parent. Final nine test labels were not used to select the edits or in model prompts. At one new candidate input per edit, compare a fixed deterministic input transformation with suggestions from three fresh GPT-6.1 Terra medium Codex sessions. The model had source excerpts, the changed line and existing inputs; no tools.

| Method | Newly observable parent/candidate divergences |
|---|---:|
| Deterministic transformation | 1/6 |
| Codex proposes a candidate input | 4/6 |

All 12 proposed probes and 48 original diagnostic agreements matched independent execution replay. Total reported model tokens 41,597, including cached input. The comparator is equal on candidate test count, not inference/time/cost.

Both misses occurred on PyYAML. One proposal never reached the modified line; reversing the order of grammar indicators in an exploratory follow-up triggered a scanner error. The second reached the line without activating the modified condition; additional branch inputs interrupted the bounded mutated runner while the parent completed. Interruptions are separate evidence, **not** verified output divergences. Neither corrective follow-up is added to the matched result.

Ptah checked the supplied outcome claims: four verified, two refuted, and a false control refuted. The independent executed tests are the source of the evidence; the verifier does not prove program equivalence.

The next experiment should compare a frozen Boros residual policy with deterministic coverage/branch rules on new repository families, with matched acquisition budgets. Do not train or promote a model from these six selected cases. Raw traces, weights and prompts remain private.
