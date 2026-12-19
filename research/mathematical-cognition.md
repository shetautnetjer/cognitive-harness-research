# Mathematical foundations of recurrent cognition

2026-12-16 — proposed research, not validated results.

## Architecture and ownership

Aya is the integrated intellectual system composed of Systems 0, 1 and 2, with identity, knowledge and developmental continuity. The cognitive harness is the runtime coordinating these faculties. The Cognitive SDK is a portable library of reusable computational operators and interfaces, not the executive or operating system. ADI is a separate agent-native OS research project and experimental environment; it is not a dependency of the cognitive architecture. C++20 is the selected native implementation direction, with optional CUDA and existing ML frameworks.

System 0 includes grounded observations, deterministic hooks, exact operators and learned prediction (including candidate JEPA architectures). System 1 consists of decision models providing adaptive intellectual judgment. System 2 consists of LLMs providing interpretation, deliberation and synthesis. These are functional roles in a recurrent graph, not mandatory serial gates or fixed model sizes. System 2 may invoke System 0 directly.

## Cognitive dynamics and residuals

A proposed external cognitive-state model is z_(t+1) = F_theta(z_t, u_t, o_t), where u is a cognitive operation and o is new evidence. This is not a claim about inaccessible model hidden states.

Candidate residuals:

| Residual | Observable discrepancy | Candidate intervention |
|---|---|---|
| Prediction | Predicted versus observed state | New observation, predictor correction |
| Logical | Violated explicit constraint | Solver or symbolic check |
| Evidence | Unsupported claim or missing source | Retrieval or independent investigation |
| Intent | Uncertainty about intended outcome | Alternative interpretation or clarification |
| Execution | Intended versus verified effect | Native state inspection |
| Knowledge | Conflicting or superseded evidence | Provenance comparison |
| Allocation | Missed useful computation or unnecessary work | Reassess decision policy |

Residuals may be numerical, symbolic or probabilistic; unknown is not zero. Do not sum incomparable quantities without calibration. Proxy reduction is not truth. Test whether residual-driven intervention improves verified utility over ordinary deliberation under matched budgets.

## Predictor-corrector and cognitive compilation

PDE-JEPA motivates structured evolution; NeDO motivates learning correction procedures; neural operator research motivates combining learned approximations with explicit numerical refinement. Transfer to cognition is a hypothesis. Compare exact/native, memory-only, learned-only and combined baselines. Distinguish online correction of a working state from offline learning of reusable operators.

System 2 may discover recurring structure and propose a C++ operator, workflow, decision policy or specialist model. Independently qualify correctness, generalization, calibration, resource use and regression before promotion. Escalate novel cases and failures back to deliberation. Preserve no-op and rejection.

Relevant disciplines: dynamical systems, numerical analysis, operator learning, graph theory, control theory, information theory, Bayesian inference, variational methods, constraint satisfaction, metareasoning and scientific computing. Convergence of an optimizer is not evidence of general understanding.

## Heterogeneous cognitive scaling

Distinguish horizontal parallelism (independent LLM contexts and hypotheses) from heterogeneous parallelism (predictors, decision models, exact computation, retrieval and deliberation). Combine explicit typed outputs and provenance, not assumed compatible latent spaces. Compare serial, parallel homogeneous and parallel heterogeneous configurations under matched resources. Worker count is not intelligence.

## Research references

Candidate sources from the research discussion; primary-source verification and reproduction remain outstanding for these notes:

- [PDE-JEPA](https://arxiv.org/abs/2609.34715)
- [NeDO project](https://zhoujingyu.com/nedo/) and [code](https://github.com/zhojyu/nedo)
- [Learning Iterative Reasoning through Energy Minimization](https://proceedings.mlr.press/v162/du22d.html)
- [Learning Iterative Reasoning through Energy Diffusion](https://proceedings.mlr.press/v235/du24f.html)
- [Unifying Reasoning and Planning through Energy Minimization](https://arxiv.org/abs/2612.07853)
- [Letta swarm harness](https://www.letta.com/blog/swarm-harness/)

No quantitative results from these sources are asserted here.

## December 17 extension — experience-conditioned cognitive dynamics

[Experience-conditioned cognitive dynamics](cognitive-dynamics.md) develops the proposed external-state model into a conditional model of the effects of intellectual operations, with experience conditioning, causal identification, metareasoning and numeric/epistemic ablations. [Recursive development](rsi.md) separates improving an operator from improving the process that discovers it.

## December 19 — Transferring mathematics into cognitive operations

**Research proposal.** Begin with a recurring failure and describe the state, allowed actions, observations, objective and resource limit. Search for results with the same structure across disciplines. Record the source revision, exact theorem, assumptions, scope of any formalization, a counterexample to naive reuse and a test against a simple baseline. Keep a rejection when the assumptions fail.

### First candidate — selecting experiences under a fixed budget

[OpenAI math family 125](https://github.com/openai/math/blob/main/lean/docs/125.md) documents the scope of a metric k-median formalization. For a finite set X of prior episodes and a fixed count k, choose representatives S within X to minimize the sum over x in X of the smallest distance d(x,s) to any s in S. Equalize episode length for the first test. A count limit alone cannot enforce a token budget.

- Start with a known symmetric metric and solve small instances by enumeration. Compare with random, recent and nearest-query examples plus a no-recall control. Evaluate held-out task success, missed rare cases, retrieval time and total tokens. Lower representation cost alone cannot establish transfer.
- For [intrinsic-energy JEPA](https://arxiv.org/html/2602.12245v1), distinguish similarity from the effort to adapt a stored solution s to a target x. That effort runs from s to x. If the two directions cost 1 and 10, reversing the arguments changes the objective. Keep this a separate directed experiment. The symmetric approximation guarantee does not automatically apply.
- For [NeDO](https://github.com/zhojyu/nedo), test whether previous corrections help on a numerical task with a defined residual. Compare a fixed update with a history-conditioned update under equal computation. Verify the final answer independently and include divergence cases. A dialogue discrepancy does not supply a gradient.

### Further leads and limits

Use the [manuscript catalogue](https://github.com/openai/math/blob/main/CONTENTS.md) as a discovery index. Verification varies by manuscript. These are possible analogies only.

| Family | Candidate use | Check first |
| --- | --- | --- |
| 110, k-server | Move limited resources as requests arrive | Does a metric capture switching costs? |
| 120, matching | Assign one worker per compatible task | Do duration or team constraints invalidate simple matching? |
| 121, edit distance | Compare action sequences | Can equivalent parallel orders appear different? |
| 124, scheduling | Schedule dependent unit jobs | Three identical processors exclude general heterogeneous workers. |
| 131, graph switches | Sample alternative structures | Undirected degree preservation does not guarantee valid task DAGs. |
| 139, sampling | Explore candidate numerical states | Verify curvature assumptions before using the bound. |
| 140, regression | Study memory and sample tradeoffs | Check the one-pass noiseless Gaussian model. |

Follow the [experimental protocol](evaluation.md) for attribution. Require a separate [improver comparison](rsi.md) before crediting recursive improvement. No new operator, formal verification or benchmark result is claimed.
