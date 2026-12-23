# QOC-01 — checked and adaptive decision scaffolds
Date: 2026-12-23 UTC. Status: CPU synthetic pilot, not production promotion.

## Motivation and scope
[Marc Jansen, What If Chain-of-Thought Is Not Enough?](https://arxiv.org/abs/2611.26282) evaluates generation-2 QOC fine-tuning on 100 synthetic cases. The 0.8B model had 2 completely correct calculation traces and 98 same-size judge preferences; the 27B model had 95 and 61 respectively. Preferences do not establish correct choices or causal superiority over equally trained CoT. Our first experiment isolates the explicit decision scaffold with no foundation-model training, API calls, or GPU use. No matching generative QOC checkpoint was available locally.

## Design
512 simulated training worlds (seed 78133); 1,024 shifted evaluation worlds (seed 581729). Each has two visible candidates, optionally one hidden candidate, two integer criteria, and a true binary eligibility constraint. Public observations may have stale eligibility or noisy scores, duplicate criterion aliases and imperfect catalog hints. Catalog, authority and criteria reads update only the stated synthetic observations; catalog reveals an alternative. Each policy has at most two reads; unused budget is allowed. Net utility is the sum of two true criterion scores for an eligible selection, -40 for an ineligible selection, 8 for defer, less one unit per read. These costs are hypothetical, not measured compute. A hindsight oracle has full information, no read charges and mean gross 12.3545; it is an upper-bound comparator, not a feasible policy. The evaluation distribution increases hidden alternatives, alias counts and hint noise. It is simulated and designed by the same author; neither a blind task split nor a natural-language benchmark.

The first-criterion proxy and raw weighted QOC are deterministic baselines, not actual LLM/CoT. Checked policies deduplicate aliases and require a settled current approval observation, but can rank based on predicted criterion scores. A fixed sequence is selected from every ordered sequence of zero, one or two distinct reads on the training set. The learned router selects a sequence independently in each of eight initial hint/authority-pending/score-pending cells. The adaptive graph uses a hand-programmed policy to choose the next query after inspecting public observations and can stop early. All policies operate on public views; an independent accounting script recomputes realized utility from hidden outcomes and checks read budgets.

## Shifted evaluation outcomes

| Policy | Net utility (mean) | Ineligible | Defer | Reads (mean) | Hindsight-optimal gross decisions |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-criterion proxy | 8.7090 | 37 | 439 | 0 | 567 |
| Weighted QOC | 9.0400 | 37 | 394 | 0 | 632 |
| Weighted QOC, fixed authority read | 10.1934 | 0 | 338 | 1 | 725 |
| Checked QOC, fixed authority read | 10.3926 | 0 | 319 | 1 | 783 |
| Checked, trained tabular router | 10.8066 | 0 | 304 | 0.6738 | 796 |
| Checked adaptive graph | 10.3975 | 0 | 286 | 1.4580 | 911 |

Adaptive makes 115 more hindsight-optimal decisions than the router, but uses 803 more reads for 384 more gross utility units. Fixed decisions cross at a price of 384/803 = 0.4782 per read: at the declared price of one, adaptive loses on net utility. Below the crossover it wins against this router at these fixed decisions; no retuning or general threshold claim. Across all ten post-hoc fixed sequences, the best net result was 10.3926 for authority alone. The trained table is equivalent in all eight cells to a simple rule: if authority is pending, read authority; else if the catalog hint and pending criteria are both true, read catalog; otherwise stop. Thus the fitted table does not establish a benefit over simple conditional routing.

## Verification and negative controls
- The actual C++ SDK Ptah CLI built from pinned local SDK revision [832569a](https://github.com/shetautnetjer/cognitive-sdk/tree/832569af3296c9aec5a493c3509c74ed00859972) agreed on 2,166 typed synthetic receipt rows, including 2,163 selected actions in the three checked policies and three negative controls (stale defer, explicit deny, conflict defer). This is evaluation replay of the recorded evidence after policy execution, not runtime enforcement, proof of source authenticity, or validation of the criterion predictions. The policy enforces the known-current constraint itself. This is not the newer SDK main CI revision.
- Exact canonical ranking matched a separate enumeration check on 14,641 score quadruples. Duplicating one criterion flips the raw weighted choice: A=(8,3), B=(5,7), equal weights prefer B; duplicating criterion zero with equal weight per alias prefers A. Preserving the original criterion's weight restores B. Arithmetic can be right when the decision model is wrong.
- Persisted tabular policy reloaded with exact replay on 512 training and 1,024 shifted cases. SHA256 of serialized policy: e4e2c123c6131767e3a40c113349b6192d059802537e0bcd62a56bce139b32bc. This demonstrates deterministic serialization, not continuing learning/retention of neural knowledge.
- Independent accounting rechecked every outcome, budget and aggregate including the cost crossover. This separate implementation is authored in the same session, not independent-human or independent-agent review.

## Decision and next test
Retain the simple checked router as a baseline; do not promote the hand-programmed adaptive policy at the assumed read price. Preserve the missing alternative, stale authority, alias duplication and poor hint controls. Next: a held-out natural-language task evaluation of same base model with ordinary decision prompts, QOC prompts, and checked QOC; freeze identical input, model, token/tool budgets and outcome rubric, evaluate missed alternatives and validity separately from arithmetic and prose. Only compare QOC fine-tuning after a verified compatible checkpoint or a separately scoped training run. Use Ptah for typed evidence, Evolve for held-out outcome evaluation and AEON for actual wall-time, tokens and reads. No claims of autonomous graph construction, externally measured benefit, real authority, or foundation-model modification. No new SDK, harness or production website code was installed or promoted.

