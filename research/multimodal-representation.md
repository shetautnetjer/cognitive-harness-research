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


## Geometry-aware multimodal graph retrieval: Sinter-SSL (2026-12-17)

**Status:** research hypothesis and proposed ablations, not a trained graph retrieval system or a finding about ADI. Primary preprint and author release were inspected on December 17, 2026.

### Why this is a distinct research direction

Raphael Pisoni's [Sinter-SSL preprint](https://www.pisoni.ai/Sinter-SSL.pdf) ([DOI](https://doi.org/10.5281/zenodo.25292695), [companion article](https://www.pisoni.ai/posts/sinter-ssl/), December 16, 2026) investigates self-supervised visual representations in unnormalized Euclidean space. Its single Vision Transformer uses multi-view attraction around weighted instance centers, heavy-tailed inter-instance repulsion, and a regularized attraction toward the origin to control uncertain/noisy representations. Auxiliary global and region-level objectives preserve the intended spatial saliency signal.

For a nonzero representation x in R^d, retain both its direction u = x / ||x||_2 and radial energy r = ||x||_2^2 / d. Direction can support content similarity; radial energy is a candidate signal of coherent visual presence under this specific training objective. Distance to a relevant cluster center and agreement between views may supply additional distinct information. Normalizing x to unit length discards r unless it is independently stored. Neither norm nor cluster distance is a calibrated probability of correctness, relevance, epistemic certainty or action safety. An arbitrary encoder's feature norm cannot be assumed to behave like Sinter-SSL's.

The authors report 71.16% ImageNet-1k augmented linear-probe top-1 and 85.33% zero-shot CUB-200 object localization (CorLoc@0.5) from radial spatial energy; the paper also reports blank/dead-frame discrimination on CIFAR-100 variants. These are author-reported visual results, not independent replication, desktop event accuracy or multimodal graph retrieval results. Larger backbones, additional dense benchmarks and broader reproducibility remain open. The author's release describes this as the first component of a broader Sinter research family, not a promise that subsequent components will implement GraphRAG.

### Proposed graph contract

Separate storage, representation geometry, relationship discovery, and authority. BrainFS or another existing interface can expose persistent records, while retrieval and graph operators remain reusable Cognitive SDK capabilities; they need not be implemented inside a particular operational memory service or coupled to ADI.

- **Evidence nodes:** immutable source reference, event/region/time bounds, modality, schema and encoder/checkpoint version, access scope, raw evidence locator and observed/predicted/inferred status.
- **Representation nodes or attached indexes:** modality-specific dense and sparse representations, optional patch-level features, raw norm (when meaningful), normalized direction, calibrated quality signals and transformation provenance. Keep exact identifiers and lexical lookup available.
- **Entity and episode nodes:** stable verified identifiers for applications, objects, tasks, processes, document entities and temporal episodes. Entity proposals remain reversible; similarity alone cannot merge identities.
- **Typed edges:** observed-in, co-occurs-with, refers-to, supported-by, contradicts, temporal-next, candidate-similar-to and predicted-transition. Distinguish exact/observed edges from learned proposals; store method, source evidence, scope and uncertainty. A prediction never becomes an observed transition merely by retrieval.
- **Cross-modal association:** start with shared time, region, exact identifiers, verified entity matches or limited paired examples. A visual Sinter embedding is not directly comparable to a text embedding just because dimensions match; fit and evaluate an alignment or use modality-specific search and rank fusion. [Platonic representation JEPAs](https://arxiv.org/abs/2610.39302) and [Platonic Reasoning](https://arxiv.org/abs/2611.41696) motivate testing alignment separately, not assuming a universal latent geometry.

A candidate retrieval pipeline is query-dependent: exact/lexical and modality-specific ANN retrieval produce candidates; calibrated feature-quality estimates and evidence-supported graph expansion may rerank them; return original evidence references, contradictory alternatives and unknown states. An illustrative learned ranker may use angular similarity, radial-quality features, cross-view agreement, time and graph support, with modality/checkpoint-specific calibration. Do not multiply all scores by norm or remove low-norm records: a blank display, silence, subtle warning or absence can itself be task-critical. Keep graph traversal costs independent of vector distance until tested; enforce authorization and provenance at retrieval boundaries, not via model scores.

A concrete desktop example: a permission dialog may have a visual region, text span, accessibility event, compositor state and process event linked to one episode. Visual association can propose which records are relevant, while exact state and evidence establish the claim. A blank frame can be both weak visual content and strong evidence of malfunction; a frozen frame can be high norm but stale. Detect freezes with temporal evidence and native state, not saliency alone.

### Convergence with existing research

| Component | Experimental role; scope limit |
|---|---|
| [EmbeddingGemma 2](https://developers.googleblog.com/en/embeddinggemma-2-the-developer-guide/) and [Tokenizers v1](https://huggingface.co/blog/tokenizers-v1-release) | Independent semantic retrieval and text preprocessing baselines; tokenization, representation and indexing are distinct. Verify released model modalities and compatible preprocessing. |
| Sinter-SSL | Candidate visual geometry, regional saliency and quality features; not a multimodal graph method by itself. |
| LeJEPA / SADL / temporally centered SIGReg | Alternative representation objectives and diagnostics; measure collapse at the layer actually used for retrieval. |
| Platonic JEPA / Platonic Reasoning | Candidate cross-modal alignment and grounding; test anchor, pair, modality-gap and generalization assumptions. |
| [LeMémoire](https://arxiv.org/abs/2611.38780v1), [Short Hops, Long Plans](https://arxiv.org/abs/2612.11606v1), H-JEPA | Experience-conditioned retrieval and local/hierarchical prediction from verified transitions; compare direct search and graph traversal. |
| PDE-JEPA / NeDO | Candidate predictive and corrective mechanisms after retrieval, with task-specific residuals and independent constraints; no evidence that a semantic graph has a physical energy law. |

### Falsifiable experiment: G0–G4

Use existing native observation fixtures and controlled replay, initially frozen encoders and an existing vector/graph store. No new daemon, tokenizer, training pipeline, or production Brain migration is required to test the hypothesis. Include desktop regions, brief transitions, blank/frozen render, visually similar but distinct dialogs, moving objects, conflicting text, small critical text, audio timing and nonvisual native events. Hold out entire applications, episodes and nuisance conditions; do not split correlated frames across train/test. Label relevance and exact provenance independently of model scores.

| Arm | Comparison |
|---|---|
| G0 | Exact identifiers, full-text/lexical and native structured event retrieval. |
| G1 | Frozen text/vision encoders with cosine-only retrieval, plus the same native baseline. |
| G2 | Sinter-SSL features: direction-only versus raw Euclidean, direction + separately calibrated radial/region features; isolate encoder choice from scoring geometry. Include a conventional visual encoder and identical candidate count. |
| G3 | G2 plus typed graph expansion, versus graph-only, late rank fusion and an alignment-based arm. Ablate evidence edges, temporal edges, learned similarity, norm and cross-view agreement independently. |
| G4 | Optional experience-conditioned short-horizon predictor and residual-driven corrective retrieval versus memory-only, direct graph search and exact lookup. Compare at matched compute and latency; log additional-compute experiments separately. |

Primary measures: recall@k, MRR/nDCG, exact evidence recall, critical-event recall, false entity merges, unsupported edge rate, contradiction retention, cross-modal retrieval by direction and modality, calibrated risk/coverage if a probability is claimed, p50/p95/p99 end-to-end latency, CPU/GPU memory, throughput and total inference cost. Track feature norms by modality/checkpoint/condition, effective rank and graph hubness; test norm under scale/crop/blur/domain shift. Test near-zero vectors, blank and static displays, appearance-equivalent states with distinct native evidence, stale events, and graph expansion that introduces unrelated or unauthorized records.

Reject or narrow the hypothesis if radial features fail to improve held-out retrieval beyond equal-budget cosine and exact-state baselines, if they suppress rare but critical evidence, if graph expansion increases unsupported associations, or if added latency/compute outweighs utility. Report null/negative results and separate detection, retrieval, prediction, correction and task outcome metrics. A learned representation is advisory; the existing native observed/predicted authority boundary and direct evidence access remain intact.

Resources: [preprint](https://www.pisoni.ai/Sinter-SSL.pdf), [author explanation](https://www.pisoni.ai/posts/sinter-ssl/), [JAX/Flax research code](https://github.com/4rtemi5/sinter-ssl), [pretrained ViT-S/16 weights](https://huggingface.co/4rtemi5/sinter-ssl). The author states AGPL-3.0-or-later/commercial dual licensing; check the applicable repository and weight licenses before reuse or distribution. Pretrained inference and held-out evaluation should precede custom training; a reported single 32 GB training GPU does not establish feasibility at the same batch size on a smaller GPU.

See [System 0 mathematics](system0-mathematics.md), [literature convergence](literature-convergence.md), [non-interference](non-interference.md), [selective computation](selective-computation.md) and [recursive improvement](rsi.md).
