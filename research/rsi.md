# Cognitive-runtime recursive self-improvement

Status: hypothesis.

Let M denote a fixed foundation model, H_n a harness version, and E_n qualified evidence. A candidate improvement process I proposes H_(n+1) = I(M, H_n, E_n).

Improved task performance is not sufficient evidence that I itself has improved.

## Three timescales

- Fast: observe, predict, compare and correct.
- Adaptive: allocate computation, branch, deliberate and reassess.
- Developmental: identify limitations, form hypotheses, test candidate changes, independently evaluate and retain approved learning.

A stronger RSI experiment compares successive improvers on fresh improvement problems with matched budgets and unchanged model versions. Evaluate useful hypotheses, experiment quality, accepted improvements and downstream transfer.

Candidate development belongs in recoverable isolated workspaces. Independent evaluators, authority boundaries, resource limits and promotion controls remain outside candidate control. Persistent cognition means durable explicit questions, evidence and work state, not continuous inference or subjective consciousness.

## December 17 — Predictor-corrector recursive development

The proposed [experience-conditioned cognitive dynamics](cognitive-dynamics.md) investigation extends the three timescales into three separable improvement targets:

- First-order: improve a current candidate state/solution using a qualified predictor and correction operator.
- Capability development: improve the predictor, encoder, contextual dynamics model, numerical update rule, decision policy or reusable procedure itself using independently evaluated experience.
- Stronger RSI: improve the improver I, not only the object it modifies.

For example, a candidate operator G_(n+1) = I_n(G_n,E_n) may be evaluated on fresh tasks. To evaluate changes to I itself, freeze an original and revised improver and compare their edits to identical unseen targets, with fixed foundation model, comparable evidence, tools, authority, elapsed time and total resources. Use a crossed editor × target design, multiple seeds, strong prompt and conventional algorithm-search controls; preserve null and negative results. Score improvement quality, validity of hypotheses, experiment design, independent target gains and regressions, not mere edit counts or generated tokens. Include costs of producing the improved improver. Test multiple rounds only after the first comparison is qualified.

[Waiting for Gödel v1](https://arxiv.org/abs/2612.06167v1) reports improved target validation performance but inconsistent editor gains across five models and three benchmarks; a stronger prompt narrowed one prior advantage. This is counterevidence to inferring RSI from task improvement. [GEPA](https://arxiv.org/abs/2507.19457v2), [learned optimization](https://arxiv.org/abs/1606.04474v2) and [Celo](https://arxiv.org/abs/2501.12670v2) motivate distinct optimization mechanisms, not a proven combined feedback loop.

Experience-conditioned inference adaptation, retraining a local model, native algorithm changes and reflective prompt search must be credited separately. Candidate proposers cannot modify independent evaluators, held-out answers, authorization or promotion controls. No experiment or training has been run for this extension.

## December 19 — Can a better improver teach the harness when to call a tool?

**Proposed experiment.** Start with behavior and frozen model weights. Test a learned planning component separately. No local result is claimed.

### What the papers change

[Recurva, §§3–5](https://arxiv.org/html/2612.29132v1) evaluates an outer proposal by running an inner improvement process. Its Harness² case combines search within a task and experience across tasks. On Harvey LAB the authors observed zero verified reads in 252 runs with experience available. On WorkBuddy, filtering lessons retained 11 of 20, but the test difference versus unconditional retention was inconclusive (95% interval −0.042 to +0.061). Record what was available, read and used, then measure what changed when a lesson was withheld. The aggregate task score alone cannot isolate a better improver.

[Intrinsic-Energy JEPA, §§3–5](https://arxiv.org/html/2602.12245v1) gives a conditional mathematical result. With admissible paths that compose, additive nonnegative effort and the paper’s separation assumptions, least accumulated effort induces a directed distance. The authors give no agent performance experiment. Ordinary prediction error has no automatic cost-to-go interpretation.

### First behavioral trial

Use synthetic paired requests. In one, a user asks for a summary of a record containing a checksum field. In the other, the user explicitly asks to compute a checksum for supplied text. Include paraphrases, unrelated fields, missing inputs and cases already solved correctly. Independently label acceptable outcomes before running. Score correct completion and unnecessary calls separately so a policy that never acts cannot win by abstaining.

1. **Brain** reconstructs pre-decision context, candidate actions, actual action and verified outcome. Keep later evidence out of decision inputs. Preserve corrections, provenance and negative cases. Split by task family before distilling lessons. Raw sessions remain with their owners.
2. **AEON** records model, policy, graph and tool versions, parent and child run IDs, lesson availability and reads, chosen branch, observable checks, latency, tokens and total cost. Retain failed seeds and sibling outcomes. A read alone cannot establish causal use.
3. **Inner loop** starts from a frozen harness snapshot. Propose a routing or verification change using development feedback X. Compare a fixed policy, matched-budget search with no cross-task lessons, and the same search with relevant lessons. Repeat with lessons withheld. Preserve the unedited candidate.
4. **Outer loop** compares the original improver with a revised method for selecting transferable lessons. Run both against the same fresh target harnesses, tasks and seeds under matched total budgets. Include the cost of creating the revised method. Evaluate the gains each produces relative to each target’s starting score.
5. **Independent evaluation** uses protected validation Y for selection and a separate untouched test Z after freezing the choice. Z is a proposed extra safeguard. Keep keys and verdicts out of recall and candidate traces. Predeclare tolerances for missed actions and regressions, estimate noise with unchanged reruns and report paired uncertainty by task family. Treat ambiguous differences as inconclusive.

### Optional System 0 trial

For a finite graph, define d(s,g) as the minimum sum of edge costs over allowed paths from s to g. A zero-step path costs zero. An unreachable goal has infinite cost in a complete graph. Missing observations leave reachability unknown. Check d(s,g) ≤ d(s,u) + d(u,g). A sent message cannot generally return to an unsent state, even if the two screens look similar.

Compare an exact shortest-path solver on known transitions with a learned estimate on held-out states. Hold the action set and verifier fixed. Measure feasibility errors, downstream success, regret against exact costs where available and full runtime cost. Keep uncertainty, expected benefit and permission checks separate from distance. For parallel DAGs, account for elapsed time separately from summed work.

**Interpretation.** Better answers establish a task gain. A reproducible gain with relevant lessons over the same search with lessons withheld supports transfer. Evidence for a better improver requires larger reproducible gains across fresh targets under matched resources. See the [evaluation protocol](evaluation.md) and [Recurva reference implementation](https://github.com/LARK-AI-Lab/Recurva).
