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
