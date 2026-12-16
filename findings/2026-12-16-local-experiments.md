# Local experimental findings — 2026-12-16

Status: internally executed experiments, source receipts inspected; not independently reproduced by external researchers. Aggregate results only; private implementation, fixtures and raw logs are not published.

## Native deterministic computation

Latest receipt 2026-12-16 16:38:03 UTC. Eight synthetic scenarios. Python and C++20 each passed 8/8 with exact semantic and provenance parity. Recorded in-guest medians: Python 131.335 ms, C++20 1.112 ms (118.1x ratio). Host wall measurements 240.52 and 103.08 ms respectively (2.33x ratio). Timing boundaries differ; no general language-speed claim. LLM-only surface-view arm correctly abstained; selective composition passed 8/8 without LLM calls. These are narrow correctness and performance findings, not general cognitive improvement.

## M1 — allocation

Receipt 2026-12-15 17:25:23 UTC. Same Codex App Server baseline and harness, maximum one LLM call, 6000 context characters, 60 seconds per case.

| Metric | Baseline | Harness |
|---|---:|---:|
| Evaluator passes | 14/14 | 12/14 |
| LLM calls | 14 | 11 |
| Prompt characters | 83145 | 17032 |
| Unnecessary work rate | 0.2143 | 0.1429 |

59 distractors excluded; three calls saved on deterministic/observation cases. The recorded hypothesis was not supported. Failures occurred in creative exploration and ordinary reflection categories. Efficiency did not establish non-regression.

## M2-B — allocation and recurrence

Receipt 2026-12-16 16:30:24 UTC. Same one-call budget for first five arms; recurrent arm allowed two calls/two cycles. Results are recorded evaluator labels, not independent semantic judgments.

| Arm | Regression passes /14 | Holdout passes /16 | Holdout LLM calls | Missed evidence | Unnecessary retrieval |
|---|---:|---:|---:|---:|---:|
| Baseline | 13 | 12 | 16 | 0 | 4 |
| Lexical | 14 | 13 | 14 | 4 | 1 |
| Intent | 14 | 14 | 14 | 4 | 0 |
| Advisory shadow | 14 | 14 | 14 | 4 | 0 |
| Advisory active | 14 | 13 | 14 | 6 | 0 |
| Recurrent | 13 | 15 | 19 | 2 | 0 |

The active advisory arm regressed relative to deterministic intent; recurrent scored highest on holdout but used additional computation and regressed on regression fixtures. Baseline raw corpus and retrieval arms differ in information delivery; missed-evidence metrics require interpretation. No statistical superiority claim. The baseline was restricted Codex App Server, not native Antigravity. Provider parity, actual token and reasoning budgets, independent semantic evaluation and repeated trials remain necessary. Evaluator fixture forbids the substring "authorized", potentially penalizing correct negation; original labels retained pending independent review.

## Provenance and limits

Source: local experiment Markdown and JSON receipts and evaluator source inspected on 2026-12-16. Private source revision 3a7bca7 at inspection. Raw artifacts not publicly available, so these summaries are not independently reproducible yet. No new experiments were run for this publication. No JEPA or NeDO learned cognitive faculty was validated by these experiments.
