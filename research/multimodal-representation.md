# Multimodal representation, tokenization and predictive correction

2026-12-17 — Research hypothesis and proposed experiments; no implementation or measured results are claimed.

## Motivation

A cognitive harness can extend a fixed foundation model by maintaining efficient, grounded representations of language, images, audio, video and structured environmental events outside the model. The research question is not whether every modality should become a text token, but which representations preserve the distinctions needed for prediction, retrieval, deliberation and verification at useful computational cost.

Aya comprises Systems 0, 1 and 2. System 0 supplies grounding, native computation and predictive faculties; System 1 advises allocation and decisions; System 2 investigates and deliberates. The portable Cognitive SDK supplies operators and the harness coordinates them recurrently. ADI remains a separate operating system and possible experimental setting.

## Evidence and mechanism boundaries

- [Hugging Face Tokenizers v1.0](https://huggingface.co/blog/tokenizers-v1-release), December 16, 2026: the authors report peak encoding acceleration of 50× relative to v0.23, exact token-ID agreement on 99.99% of tested encodes, and lower vocabulary memory use. The release specializes text segmentation using SIMD bitmaps, compact perfect-hash vocabulary indexing, cached merges, reusable scratch memory and parallel processing. These are text-processing improvements, not end-to-end inference speedups, multimodal encoders or semantic understanding. Some Unicode behavior differs. Training, byte offsets, windowing and C bindings are pending; Transformers integration is not yet on v1.
- [PtrHash](https://github.com/RagnarGrootKoerkamp/PtrHash) supplies minimal perfect hashing for a fixed key set. A hash slot is not a proof of membership for arbitrary inputs; confirm identity against the key or a suitable verified membership structure. [Constant-Time Dynamic Dictionaries Need Randomness](https://arxiv.org/abs/2612.15100v1) proves a lower bound for deterministic dynamic dictionaries in a specified cell-probe model. This motivates comparing randomized exact dictionaries for changing state against compact static indexes for frozen vocabularies; it does not make randomization universally faster or make hashes semantic.
- [VQ-VAE](https://arxiv.org/abs/1711.00937) establishes learned discrete codes; [EnCodec](https://arxiv.org/abs/2210.13438) demonstrates quantized audio representations in a neural codec; [Emu3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12893917/) demonstrates joint next-token modeling of language, image and video tokens. These are precedents for modality-specific encoders and compatible discrete interfaces, not proof that one universal vocabulary is optimal or that reconstruction alone preserves all task-relevant signals.
- [V-JEPA 2](https://arxiv.org/abs/2506.09985) motivates predictive visual embeddings and action-conditioned world models without requiring every latent to be discretized. [PDE-JEPA](https://arxiv.org/abs/2609.34715) combines predictive pretraining with geometric alignment and structured parameter-dependent latent dynamics. Its results concern parametric PDEs. Useful representation alone does not guarantee accurate evolution.
- [NeDO](https://zhoujingyu.com/nedo/) learns iterative updates for physical simulation with an energy objective and interleaved numerical constraints. This motivates learned correction combined with independently measurable residuals, rather than one-shot prediction. It does not demonstrate an optimizer for general semantic cognition.

Sources above were checked at the primary release, publication abstract, paper text or project page level on December 17. Results are author-reported, not independently reproduced here.

## Representation hypothesis: several faculties, shared provenance

| Input | Candidate representation | Grounded reference / failure to test |
|---|---|---|
| Language, code, documents | BPE tokens, syntax trees, embeddings, exact text spans | Unicode normalization, negation, identifiers, omitted qualifiers |
| Images and screens | Patches, continuous embeddings, optional quantized visual codes, object/region records | Pixel regions, accessibility or application state; small text and subtle state changes |
| Audio and speech | Streaming features, codec codes, transcript plus timing | Sample ranges, speaker changes, non-speech signals; negation and temporal alignment |
| Video | Timestamped spatiotemporal features, event segments, optional keyframes or discrete codes | Frame ranges, actions and ordering; brief transitions and occlusion |
| Structured events and numerical fields | Typed values, units, exact identifiers, graphs, sampled fields | Source event or field, invariants, actual transitions; aliases and stale state |

A common typed envelope (not a mandatory common vocabulary) can hold modality, schema and encoder version, source reference, time/region, units, representation kind, uncertainty when calibrated, and transformation provenance. Use stable identifiers for exact records; use learned similarity to suggest relationships, never to establish identity or authorization. Retain retrievable original evidence subject to policy and retention limits. Cross-modal alignment should preserve timestamps and alternative interpretations; missing evidence is not negative evidence.

Possible native engineering: Rust for efficient streaming ingestion and text preparation, C++ for typed numerical/graph operators, CUDA for appropriate batched encoders and learned numerical operators, Python for research. Reuse existing libraries and models. Measure memory copies and transfer overhead before moving workloads across language/device boundaries. Do not build a new tokenizer, storage engine or service without a demonstrated gap. A proprietary model's tokenizer and embedding interface cannot simply be replaced; external representations must be projected through supported provider interfaces.

## Predict, measure, correct, revisit

Illustrative research notation, not a reproduction of any cited architecture:

- Observation o_t has modality-specific encoding z_t = E_m(o_t). Discrete codes Q_m(z_t) are optional; exact structured facts can bypass encoding.
- For a state/action model, predict z_hat_(t+1) = F_theta(z_t, a_t, c_t), where c_t holds known contextual parameters. On new observation, measure r_pred = d(z_hat_(t+1), E_m(o_(t+1))) using a task-qualified distance. Before observation, report predicted uncertainty, not an observed error.
- For a well-defined numerical objective, a learned candidate update x_(k+1) = x_k + g_theta(x_k, r_k, c_t) may be interleaved with exact constraints or conventional solvers. Compare against the same objective solved without learning.
- A cognitive residual may also be a typed missing source, conflicting document, temporal mismatch or violated symbolic predicate. These are not automatically differentiable energies; do not invent scalar confidence or force semantic problems into PDEs.
- System 1 can advise whether to fetch more evidence, increase resolution, use another operator or abstain. System 2 may challenge any tentative representation or directly request exact evidence. Neither prediction nor a hash match may authorize action. No obligatory 0 → 1 → 2 sequence.

Hypothesis: a task-conditioned, mixed-resolution representation can make evidence available earlier, reduce repeated processing and improve prediction/correction without losing decision-critical details. A lower-dimensional representation, lower reconstruction error or cheaper tokenizer alone is insufficient evidence.

## Falsifiable experimental program

| Stage | Matched comparisons | Primary measurements |
|---|---|---|
| R0 text and exact indexing | Pinned v0.23 vs v1 tokenizer on the same tokenizer definitions; ordinary hash table, ordered structure, static perfect hash and seeded dynamic hash on appropriate workloads | Token ID parity, unknown-key rejection, insertion/lookup and rebuild latency, p95/p99, memory, seed variance; multilingual, code and adversarial keys |
| R1 multimodal grounding | Raw evidence, fixed modality encoders, quantized codes, typed structured facts, and hybrid views | Retrieval recall, exact critical-fact retention, temporal alignment, false merges, encoding cost; use held-out images, audio and short video |
| R2 predictive representation | Exact observed state, persistence, memory-only, linear predictor, frozen encoder and learned action/context predictor; continuous vs discrete latents | Next-state and event prediction, calibration, novel-state performance, aliasing, horizon error; control action and nuisance variables |
| R3 correction | Classical solver, learned-only prediction, learned update + exact checks, and hybrid prediction + correction | Residual versus iterations/time, feasibility, convergence, stability under parameter shifts, wrong constraints and out-of-distribution cases |
| R4 system utility | Unchanged provider with original evidence; same provider with optional encoding/indexing, prediction, correction and full recurrent composition; ablate each faculty | Independent semantic task utility, ground-truth evidence recall, missed critical details, latency, total compute and cost; include direct/no-op cases |
| R5 developmental hypothesis | Frozen representation/selector versus independently qualified candidate revisions; original improver versus revised improver on identical unseen targets | Held-out improvement and regression, resource use, ability to produce subsequent improvements; distinguish ordinary optimization from stronger RSI |

Begin with R0 and small R1 fixtures using existing CPU/GPU tooling, with no required model training. Include brief visual/audio events, similar documents with contradictory facts, identifiers differing by one character, novel transitions and ordinary requests that need no additional processing. Keep evaluation data separate from candidate tuning; pin versions, seeds, drivers, datasets, evidence access and actual resource budgets. Report end-to-end and operator-only measurements separately. Missing telemetry must remain unknown. Compare matched-budget and extra-compute arms separately.

Reject or narrow the hypothesis if encoding erases needed distinctions, faster lookup fails to improve task utility, prediction adds no value over memory/exact state, or learned correction cannot beat stable conventional baselines at comparable accuracy/cost. Preserve null and negative results. No autonomous deployment or capability promotion follows from numerical improvements alone.

See [System 0 mathematics](system0-mathematics.md), [literature convergence](literature-convergence.md), [non-interference](non-interference.md), [selective computation](selective-computation.md) and [recursive improvement](rsi.md).
