# Experience-conditioned cognitive dynamics and operator discovery

2026-12-17 — research hypothesis, not a validated agent architecture or implementation.

## The missing bridge

The proposed bridge between JEPA and learned iterative correction is **a model of the effects of computation itself**, conditioned on experience, task, available evidence and implementation. A harness might learn which mechanisms produce useful changes in its explicit information state, identify why an operator fails, and improve the operator or the process that discovers operators. This is a transfer hypothesis, not a claim that cognition obeys physical PDEs.

Aya is the integrated system of Systems 0/1/2; the harness coordinates them and the portable SDK provides reusable operators. ADI is a separate OS and possible experimental setting. No mandatory ordering of cognitive faculties is implied.

## Primary research and transfer limits

Primary abstracts/project descriptions were checked on December 17, 2026. No source has been independently reproduced here.

| Research | Demonstrated research mechanism | Candidate transfer |
| --- | --- | --- |
| [LeMémoire v1](https://arxiv.org/abs/2611.38780v1) | Conditions a JEPA dynamics predictor on persistent action/outcome history; adapts at test time without weight updates; reports PushT out-of-range planning success of 50% vs 72% | Condition predictions of cognitive interventions on qualified experience; separate memory adaptation from training |
| [PDE-JEPA v1](https://arxiv.org/abs/2609.34715v1) | Geometry alignment and decomposition of parameter-independent evolution and parameter-dependent responses for parametric PDEs | Compare reusable operator dynamics with contextual effects and representation quality; do not assume an additive decomposition fits agents |
| [Func-JEPA v1](https://arxiv.org/abs/2611.19542v1) | A representation of mathematical functions with Sobolev-inspired geometry and learned differentiation; conventional computer algebra remains stronger on several tasks | Represent qualified operations and their composition; exact code, preconditions and effects remain inspectable |
| [Operator Language Model v1](https://arxiv.org/abs/2612.22806v1) | Infers PDE operator identity from descriptions or examples and refines a prediction using classical numerical solvers | Infer candidate governing constraints before choosing a solver; verify the constraints themselves |
| [NeDO](https://zhoujingyu.com/nedo/) | Learns iterative updates minimizing the incremental potential in deformable simulation; conventional numerical safeguards can be interleaved | Investigate reusable numerical correction operators and generalization across problem families, not one-shot answer imitation |
| [Learning to select computations v3](https://arxiv.org/abs/1711.06892v3) | Bayesian metalevel policy search approximates useful computation selection and stopping in studied domains | Estimate the value of an intellectual intervention, accounting for metareasoning overhead |
| [Learning to learn by gradient descent by gradient descent v2](https://arxiv.org/abs/1606.04474v2), [Celo v2](https://arxiv.org/abs/2501.12670v2) | Learned numerical optimizers and generalization to related or held-out optimization tasks | Compare learned updates and meta-training against tuned conventional methods, including training cost |
| [GEPA v2](https://arxiv.org/abs/2507.19457v2) | Reflective search over prompts informed by trajectories and feedback | Improve language-mediated procedures where appropriate; not a numerical world model or proof of RSI |

## External state and causal identification

Let z_t denote a typed, observable information state: task and candidate interpretations, claims, evidence references, contradictions, explicit constraints, outstanding questions, operator versions, budgets and uncertainty. It is not a proprietary model's hidden activations or private chain of thought. Let u_t denote an available intellectual operation (retrieve, observe, compute, simulate, verify, compare, deliberate, ask or stop). Let c_t denote context and e_t new evidence.

A candidate predictive distribution is p_theta(z_(t+1) | z_t, u_t, c_t, h_t), where h_t is a bounded summary of qualified past intervention/outcome records. A deterministic transition is a special case. The observed outcome may revise z_t and future predictions. Do not label an unobserved counterfactual as ground truth.

A context-conditioned model could be tested with a shared transition component plus a context-dependent correction, inspired by PDE-JEPA. Treat this structure as an ablation, not an assumed law. If an operator fails, distinguish missing input, state aliasing, representation collapse, model dynamics, wrong objective, numerical instability, allocation and evaluator error. Controlled interventions and paired replays on comparable starting states are needed for attribution. Prediction error alone cannot identify a unique cause.

LeMémoire suggests updating the experience conditioning without changing weights. Compare stateless, current-episode and cross-episode conditioning, exact memory/replay, simple empirical estimates and learned predictors; control history length, storage and lookup costs. Test relevant and irrelevant history, stale records, changing dynamics, resets and unseen operator/task families. Separate performance on familiar transitions from adaptation and generalization.

## Computation as an action

For an explicit state, a simplified one-step value-of-computation estimate is E[V(z') | z,u] - V(z) - C(u), where V represents independently defined expected terminal utility and C the cost in compatible units. When utilities or costs cannot be commensurated, report them separately and use a constrained or Pareto comparison. The estimate is not a universal cognitive score, a hard permission gate, or a requirement to predict every computation. Compare simple selection and direct/native provider baselines. System 1 can advise and System 2 can challenge or bypass an allocation; System 0 operators remain independently callable.

For a well-posed numerical problem with explicit objective J, an iterative candidate update x_(k+1) = x_k + g_phi(x_k, r_k, c) can use measured residuals or gradients. Check feasibility and convergence against independent numerical methods. For symbolic or epistemic discrepancies, use typed constraint violations, source conflicts, missing observations or discrete graph edits rather than invented gradients. No scalar residual establishes truth. Keep observations, predictions and authorization distinct.

## Two small experimental families

1. **Numerical operator discovery:** discretized parameterized Poisson problems with explicit boundary conditions and reference solutions. Compare a tuned classical solver, predictor warm-start + same solver, learned iterative correction from a standard initial guess, combined prediction/correction, and simple initialization controls. Separate training, inference and refinement costs; record error, residual, feasibility, iterations, wall time and stability across held-out grids, coefficients and boundary conditions. A correct residual under the wrong governing equation is a failure. Evaluate whether a learned operator improves accuracy or cost relative to conventional multigrid/preconditioned baselines, not merely an unoptimized implementation. Candidate improvements to representation, conditioning, objective, update rule and computational kernels are separate experiments.
2. **Epistemic computation dynamics:** a synthetic knowledge environment with exact document versions, hidden or missing evidence, deterministic computation, known contradiction labels and controlled changes to operation reliability/cost. Compare direct reasoning, deterministic allocation, memory-only, empirical transition model, learned action-conditioned predictor and predictor+adaptive correction. Use paired trials, unseen task families and ordinary no-op cases. Record complete sanitized outputs, evidence coverage, calibration, useful revisions, false conclusions, overhead and total resources. An efficient exact operation must not silently terminate a broader intellectual question.

Use existing native C++ operators, available ML libraries and small CPU/GPU workloads; Python training and CUDA acceleration only where justified. Record seeds, versions, train/development/holdout splits and independent scoring. Include matched-resource and separately labeled extra-compute comparisons. No deployment or new infrastructure is implied.

## Developmental bridge

A numerical correction is first-order improvement. Learning a reusable predictor or correction operator is second-order capability development. Improving the process that discovers such operators is the stronger RSI hypothesis. See [recursive improvement](rsi.md) for the editor-versus-target qualification design. GEPA may optimize evaluated prompt/program components; learned optimizers, native solvers and algorithm search may improve other components. A qualified operation can be reused, rejected or superseded without changing the foundation model.

This is a candidate research direction alongside [multimodal representation](multimodal-representation.md), [mathematical cognition](mathematical-cognition.md), [selective computation](selective-computation.md) and [non-interference](non-interference.md). Reject claims of general cognitive improvement if observed gains are explained by memory, extra compute, favorable fixtures or evaluator artifacts.

## Memory as a cognitive operation

Research note · 2026-12-18 · Candidate mechanisms, no provider selection or benchmark results.

A past decision can be the right answer to “why did we do that last month?” and the wrong instruction for today. Separate eligibility (scope, authority, validity at the requested time), retrieval (which eligible evidence to show), consolidation (what lesson to keep), and learning (whether later behavior improves). A high retrieval score alone cannot establish truth or authorize an action.

### What Hindsight actually computes

The [Hindsight paper, §4.2, equations 12–16](https://arxiv.org/html/2512.12818v1) describes TEMPR. These are paper-level formulas, not a claim that every release has the same defaults.

- **Graph activation, Eq. 12.** For a destination j, take the maximum incoming product `A(i,t) × edge_weight × δ × link_type_multiplier`. Here t counts propagation steps. The decay factor attenuates a hop. A link multiplier can amplify it. This is not a clock for forgetting a stored fact.
- **Time match, Eq. 14.** For a positive width query interval, score a candidate by `1 − |event_midpoint − query_midpoint| / (query_width / 2)`. An older event can be the best match for an older question. Treat missing or zero-width dates separately.
- **Fusion, Eq. 15.** Semantic, BM25 keyword, graph and temporal searches each contribute `1 / (k + rank)` if present, zero otherwise. Sum the contributions and rerank the shortlist with a cross-encoder. With illustrative k = 60, two second places give 2/62 ≈ 0.0323 versus 1/61 ≈ 0.0164 for one first place. Two channels can rediscover the same source. That is ranking agreement, not independent corroboration.

[Hindsight’s consolidation article](https://hindsight.vectorize.io/blog/2026/05/21/agent-memory-consolidation) separately describes a recency boost at retrieval. These sources do not establish a universal biological retention curve.

### Which mechanism should we compare?

| Reference | What to isolate in an experiment |
| --- | --- |
| [LAM Lab Cognitum](https://www.lamlab.ai/science) | The proposed continuous model `dΦ/dt = (−L + U)Φ` combines graph diffusion and intervention. Test whether its spectral features predict future usefulness beyond simpler age features. Human learning results do not establish agent recall gains. |
| [Supermemory](https://supermemory.ai/docs/concepts/graph-memory) | Test expiry, supersession and graph-derived facts against historical and current questions. No exact scalar decay rule was identified in this source. |
| [Letta](https://docs.letta.com/configuration/memory) | Compare background lesson consolidation with raw episodic retrieval. Measure lost exceptions and erroneous generalizations. |
| [Mem0](https://docs.mem0.ai/platform/features/memory-decay) | Optional search bias multiplies relevance by a factor from 0.3 to 1.5. Compare retrieval frequency with reinforcement only after independently verified usefulness. |
| [OpenViking](https://github.com/volcengine/OpenViking/blob/main/openviking/utils/time_decay.py) | Event ranking uses exponential decay with a seven-day scale and 0.5 factor after optional protection. Keep archival retention independent. |
| [Agent Zero](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/AGENTS.md) | Vary similarity threshold and result limit as a simple baseline. “AgentMemory” remains ambiguous and is excluded pending an exact project link. |
| [Noeri](https://noeri.ai/blog/self-improvement-unlocks-continual-learning/) | Test sequential learning on unseen projects. Separate learning from stored examples, extra inference and improvements to the procedure itself. |
| [Adaption inference stacks](https://docs.adaptionlabs.ai/inference-stacks/key-concepts/) | Background writes and relevant memories injected into instructions can alter behavior. Test immediate versus later recall with memory on and off. [Adaptive Data and AutoScientist](https://docs.adaptionlabs.ai/autoscientist-quickstart/) can produce a new checkpoint. Evaluate training in a separate arm. |

### Falsifiable experiment

Use synthetic project histories with a superseded decision, a protected constraint, a once-useful workaround and a frequently retrieved error. Include a same-name project in another scope and questions with no valid answer. Preserve dated originals. Filter by authorized scope and as-of validity before ranking.

Compare keyword plus semantic retrieval, then add Hindsight-style fusion, age weighting, outcome-based reinforcement and consolidation one change at a time. An optional proposed score for eligible records is `(aS + bG + cI + dE) × exp(−(age/τ)^p)` for normalized semantic relevance, graph relevance, importance and prior verified utility. Fit nonnegative weights and positive timescale and shape on development cases only. Use a no-decay control for durable constraints. This is a hypothesis, not a vendor formula.

Hold model, tools, token ceiling and total budget fixed. Reset banks between arms. Count background work, storage and latency. Measure current and historical accuracy separately, stale instructions acted on, cross-project leakage, correct abstentions and downstream success. Replay with a provider removed. Reject any scope violation. Prefer the simplest method with reproducible held-out gains and no regression on protected constraints.

## Equation reference and evaluation fixtures

2026-12-18 · Research reference. Use these as separate operators. The formulas below do not imply a shared implementation or a universal law of forgetting.

### Hindsight · recall

[Hindsight v1, §4.2, Eqs. 12–16](https://arxiv.org/html/2512.12818v1) in compact notation:

1. Graph propagation — `A(j,t+1) = max_{(i,j,w,l) in E} A(i,t) · w · δ · μ(l)`. Here δ is the per-hop factor in (0,1), μ is the link-type factor and w is edge weight. Test with A=1, w=0.5, δ=0.8, μ=1 → 0.4 for a single incoming edge.
2. Temporal eligibility — `R_time = {f : start(f) ≤ end(Q) and end(f) ≥ start(Q)}` for closed intervals with known dates. A fact ending exactly at query start qualifies.
3. Temporal ranking — `s_time = 1 − 2 |mid(f) − mid(Q)| / width(Q)`. For a ten-day range, a midpoint one day off center scores 0.8. Guard zero width separately. An overlapping long event can have its midpoint outside the range, so the raw score can be negative.
4. Rank fusion — `RRF(f) = Σ_i 1/(k + rank_i(f))` across four lists. Missing ranks contribute zero. With one-based ranks and k=60, ranks 1 and 3 give 1/61 + 1/63 ≈ 0.03227.
5. Final reranking — sort shortlisted facts by cross-encoder relevance to Q, then respect the context budget. The fusion score does not establish validity.

### Retention and ranking controls

- [LAM Lab](https://www.lamlab.ai/science) — `dΦ/dt = (−L + U)Φ`, where L is the graph Laplacian and U is intervention. Their example uses `R(t) = exp(−(t/S)^β)`, S = 1/λ₁ for positive spectral gap λ₁. At t=S, R=1/e for any β>0. Treat the retention curve as a model to test. With U=0 the constant mode of an ordinary connected graph Laplacian persists.
- [OpenViking](https://github.com/volcengine/OpenViking/blob/main/openviking/utils/time_decay.py) — equivalent event weighting under the documented source parameters: `D = 2^(−max(0, age_days − protected_days)/7)`. Fourteen days beyond protection gives 0.25.
- [Mem0](https://docs.mem0.ai/platform/features/memory-decay) — `rank_score = base_score × D(history)`, 0.3 ≤ D ≤ 1.5. This describes the multiplier bounds, not a reconstruction of the internal function.
- **Aya hypothesis** — `M = V × (aS + bG + cI + dE) × exp(−(age/τ)^p)`. V is eligibility at query time. Exclude invalid items before ranking. S, G, I and E denote semantic match, graph relevance, importance and independently verified utility. Fit weights and positive τ,p on development data only. Never age out governing constraints. This is unrelated to the S used for LAM’s timescale.

### Proposed Adaption pilot for Evolve

Start with 20 synthetic project histories across five categories: supersession, historical recall, similar project names, missing evidence and repeated false claims. Keep an independent local answer key with allowed source IDs, expected action or abstention and forbidden outcomes. Split by project family before generating variants.

Use [Invent](https://docs.adaptionlabs.ai/runbooks/invent-a-dataset/) for candidate examples or [Extend Trajectories](https://docs.adaptionlabs.ai/adaptive-data/extend-trajectories/) for one unanswered follow-up per row. Reject ambiguous or answer-leaking prompts. Keep protected tests out of generation and training. [Custom rubrics](https://docs.adaptionlabs.ai/api/resources/datasets/subresources/custom_evals/methods/create) assess data pairs. Score the actual harness independently against the key with memory off and on, holding model and budget fixed. Record stale actions, cross-project leaks, abstentions and cost per accepted case. Twenty examples test the pipeline only.

Request a credit estimate with `estimate=True` before generation. Record the estimated credits and the actual account rate separately. Inference token prices do not price dataset creation. No paid job, training or upload was performed.
