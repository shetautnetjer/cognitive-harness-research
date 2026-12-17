# Literature convergence and experimental implications

2026-12-16. Public synthesis of selected research notes, not an exhaustive literature review. Paper results are author-reported, not reproduced by this project. Freehand, Letta, Dynamic Dictionaries and Waiting for Gödel primary pages were rechecked for this note; remaining entries are carried forward from earlier research notes and require source/method verification before reproduction.

## Predictive representation, dynamics and planning

| Source | Mechanism and limitation | Proposed experiment |
|---|---|---|
| [I-JEPA](https://arxiv.org/abs/2301.08243), [V-JEPA 2](https://arxiv.org/abs/2506.09985) | Predict embeddings; recognition is not action prediction | Compare frozen features, exact state and action-conditioned predictors |
| 360-degree JEPA (candidate; exact citation to qualify) | Cross-view correspondence need not preserve every action-critical feature | Match native state, OCR/detector, frozen encoder and VLM under view changes |
| [LeWorldModel v3](https://arxiv.org/abs/2603.19312v3) | Compact learned dynamics; physical control results do not establish desktop transfer | Compare native transitions and simple learned dynamics before pixel prediction |
| [LeVJEPA v1](https://arxiv.org/abs/2608.27395v1) | Representation training efficiency is not planning utility | Measure training and downstream costs separately |
| [Temporally Centered SIGReg](https://arxiv.org/abs/2607.26924v3) | Stable features can suppress transients relevant to decisions | Hold identity constant while varying state changes |
| [SADL v1](https://arxiv.org/abs/2611.21596v1) | A healthy normalized projector may conceal encoder collapse | Inspect encoder and projector spectra, effective rank and task-specific feature retention |
| [H-JEPA v2](https://arxiv.org/abs/2610.06805v2) | Temporal hierarchy is not the System 0/1/2 taxonomy | Compare flat and hierarchical prediction with native subgoal predicates |
| [Short Hops, Long Plans](https://arxiv.org/abs/2612.11606v1) | Experience graph and local prediction; latent distance need not be path cost | Compare exact search, graph planning and short/long rollouts |
| [ETA-JEPA](https://github.com/plouis01/ETA-JEPA) | Familiar-state memory and planning can explain high scores; latent aliases may erase door constraints | Separate memory table, planner and learned representation; test novel layouts |
| [Counterfactual World Models](https://arxiv.org/abs/2611.24778v1) | Factual transitions do not generally identify same-disturbance counterfactuals | Clone initial states and control nuisance variables; distinguish observed and simulated history |
| [PDE-JEPA](https://arxiv.org/abs/2609.34715) | Structured dynamics with parameter-dependent response | Test stable versus context-dependent transitions; do not impose PDEs on discrete tasks |
| [Operator Language Model](https://arxiv.org/abs/2612.22806v1) | Learned candidate plus classical numerical refinement | Compare solver-only, predictor-only and combined; test wrong equations and boundary conditions |
| [NeDO](https://zhoujingyu.com/nedo/) | Learned iterative correction with physics-gradient grounding | Compare learned updates to classical optimizers with matched accuracy and resources |

A candidate System 0 planning contract: for a finite horizon h and absorbing goal states G, set V_0(s)=1 for s in G and 0 otherwise. For non-goals, V_h(s)=max_a sum_{s'} P(s'|s,a)V_{h-1}(s'); V_h(g)=1. This is optimal bounded reachability for the specified Markov model, not for an arbitrary learned embedding. State aliases, impossible edges and uncalibrated probabilities invalidate its assumptions. Keep environmental state graphs separate from cognitive-operation graphs. Reobserve after authorized actions.

Representation quality, prediction quality, planning quality and verified task utility are separate measurements. Predictive compression must preserve decision-critical distinctions, including exceptions, negation, units, identity and time. A learned representation may propose equivalence but cannot replace exact queryable predicates.

## Randomized native algorithms and exactness

[Constant-Time Dynamic Dictionaries Need Randomness (v1)](https://arxiv.org/abs/2612.15100v1), December 9, 2026, proves a deterministic dynamic dictionary lower bound for N keys from a universe of N^2 and O(N) words of storage: an adversarial sequence of O(N) insertions/lookups takes Omega(N log log log N) cell probes. The authors report Lean verification of the main results. This is not a universal bound on databases, static lookup or wall time.

SDK hypothesis: choose data structures according to access patterns and requirements, not a blanket preference for deterministic algorithms. Randomized exact dictionaries, ordered trees, static indexes and approximate search address different needs. Compare adversarial and ordinary workloads, memory, tail latency, expected/amortized/worst-case guarantees and exact equality checks. Record seeds when relevant; never use hash or embedding similarity as authority or integrity proof. No new storage engine is implied.

## Harness design and parallel cognition

[Freehand](https://microsoft.github.io/FreeHand/) (December 2026) reports an average 5.1 percentage-point score advantage and 45% lower cost against first-party harnesses across 11 frontier-model settings, but first-party harnesses outperform Freehand on the tested lower-tier models. This motivates model-dependent assistance, not universal removal of scaffolding.

[Letta Swarm Harnesses](https://www.letta.com/blog/swarm-harness/) (December 16) uses a coordinator, four workers with fresh contexts, shared memory filesystem and messaging. Authors report a mixed-model swarm achieving 11.5% vLLM decoding speedup in six hours and a single Opus agent achieving 5.0% in twelve hours; these are different durations and not matched total compute. They also report 82.2% on FrontierMemory. The paper/blog motivates horizontal active-context scaling, not proof of a recurrent heterogeneous cognitive architecture.

### December 16 addendum — complementary evidence from Hydra and Letta

[Hydra: Scaling Multi-Agent Reinforcement Learning for Research](https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf), Figures 2–3 and Sections 5–6, reports asynchronous peers sharing policy weights, a communication board and programmatic research tools. On WANDR at high effort, mean reward rises from 65.5% (one peer) to 80.6% (four peers), while modeled latency falls from 97 to 69.3 minutes. Four low-effort peers exceed one high-effort peer by 8.3 percentage points with less than half the modeled latency, but cost $0.67 more per task. The policy trained with at most four peers also generalizes to eight and sixteen on that benchmark. A designated lead remains; peer delegation emerges under joint latency and tool-cost penalties. These are author-reported outcomes, not independent replication or matched-cost evidence for arbitrary models. [Released harness](https://github.com/perplexityai/hydra) is a candidate comparative baseline.

[Letta's dynamic workflows and decision models](https://www.letta.com/blog/dynamic-workflows/) (September 28, 2026) independently document agent-authored workflows, heterogeneous subagents, parallel/pipelined execution and structured decision-model calls. These are implementation precedents for context isolation and adaptive dispatch, not a controlled demonstration of the full cognitive architecture. The December swarm blog cited above could not be reopened during this addendum; its earlier reported metrics remain provisional pending source recheck.

**Convergence, not priority or superiority:** Letta establishes practical orchestration mechanisms; Hydra supplies empirical evidence for learned cooperative research. The broader public hypothesis here is that optional recurrent allocation across native operators, learned prediction, decision policies, memory and deliberative agents can improve a fixed-model system under matched resources. Swarms are one possible cognitive operation, not a required topology. Neither external result validates this integrated hypothesis, stronger RSI, or agent-native OS claims.

**Proposed comparison:** extend the existing horizontal-parallelism experiment: single native model; equal-total-budget independent workers; fixed coordinator/workers; peer messaging with identical models; heterogeneous dynamic workflows; recurrent optional cognitive allocation with native computation, abstention and verification. Separate harness effects from post-training effects by holding model weights constant where possible. Vary breadth and depth independently; include ambiguous intent, false premises, narrow tasks where no fan-out is useful, and open-ended research. Record independently verified utility, actual wall time versus modeled latency, aggregate tokens/tool costs, duplicate work, correlated errors, missed contradictions, unnecessary delegation and convergence quality. Use held-out task families and preserve null results. No experiment, training or deployment is authorized by this reference.

Compare minimal native provider, optional SDK capabilities, selective adaptive assistance, mandatory scaffolding, homogeneous workers and heterogeneous faculties. Match actual resources and available evidence; vary model capability. Test ordinary conversation, creative exploration, novel hypotheses, math, contradictory sources and no-op. Record useful insight, interference, context duplication, conflicts, user burden, latency and total cost. Scope worker contexts and reconcile source-linked results rather than broadcasting all memory.

Additional candidate baselines: [metacognitive harness](https://arxiv.org/abs/2605.14186), [OptimalThinkingBench](https://arxiv.org/abs/2508.13141), [rational metareasoning](https://pubmed.ncbi.nlm.nih.gov/29106268/), [FLARE](https://arxiv.org/abs/2305.06983), [Self-RAG](https://arxiv.org/abs/2310.11511). Qualify benchmark versions, licenses and applicability before running.

## Developmental learning and stronger RSI

[GEPA](https://arxiv.org/abs/2507.19457) and [DSPy](https://dspy.ai/api/optimizers/GEPA/overview/) address evaluated procedure/program optimization, not learned environmental prediction. [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954), [Hyperagents](https://arxiv.org/abs/2603.19461) and [AlphaEvolve](https://arxiv.org/abs/2506.13131) motivate candidate improvement and meta-improvement studies.

[Waiting for Gödel](https://arxiv.org/abs/2612.06167) (December 3) reports improved validation performance after harness self-modification across five models and three benchmarks, yet evolved editors did not consistently produce better edits on identical targets. Fewer generated tokens are not evidence of stronger RSI. Compare original and evolved improvers on the same unseen targets, strong prompt baselines and equal budgets.

Keep online correction, offline operator learning and independently reviewed promotion distinct. Test environment-only, memory-only, exact computation, learned prediction, procedure optimization and combined faculties. Qualify improvements on protected holdouts and report regressions, seeds and uncertainty. The public local findings do not validate any of the learned JEPA/NeDO mechanisms or stronger RSI.

## Priority order (proposal)

1. Provider parity and non-interference; reproduce local findings with independent semantic scoring.
2. Exact native and memory baselines, state alias and transient-preservation fixtures.
3. Small predictive retrieval and graph reachability experiments, with memory/planner ablations.
4. Numerical predictor-corrector and learned iterative solver experiments on small synthetic problems.
5. Matched-resource horizontal and heterogeneous parallelism; then meta-improvement evaluation.

Aya comprises Systems 0/1/2. The cognitive harness coordinates them; the portable SDK supplies reusable computational faculties. ADI is a separate OS and possible experimental environment. No new services, training runs or deployments are implied.

## December 17 extension — multimodal representation

[Hugging Face Tokenizers v1.0](https://huggingface.co/blog/tokenizers-v1-release) provides native text-processing precedents for SIMD, static vocabulary indexes and amortizing repeated work. [Multimodal representation](multimodal-representation.md) connects these engineering mechanisms with discrete audio/visual tokenization, continuous JEPA representations, the dynamic dictionary lower bound and NeDO-like residual correction. These mechanisms are complementary, not equivalent; the extension proposes ablations and preserves the distinction between encoding quality, prediction, correction and verified cognitive utility.
