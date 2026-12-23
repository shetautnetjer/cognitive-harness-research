# ULTRA-SEM-01: semantic, signed and temporal relationships (exploratory)

## Objective and evidence
On Omarchy, use frozen original ULTRA-50g (168705 parameters; original SHA256 f1c5377b2cf547aaa67520ffb6fce27b75b6eb3417b86dc9cf9dba89964ed10f), local EmbeddingGemma 2 Q8_0, and RTX 5070 Ti (16303 MiB; PyTorch 2.15.0+cu132). No parameter training, installs, production change or private training data. Authored 16 four-option scenarios and shuffled choices before inference; identical structural topology deliberately removes disambiguating geometry. ULTRA actual CPU and CUDA gave exact within-device four-way ties; device score delta 4.77e-6. This is a limitation fixture, not a representative ULTRA accuracy benchmark or SEMMA reproduction. The local embedding service returned 768 dimensions, 80 texts in 20.75 s; metadata advertised 512, so record actual response shape.

| Arm | Semantic (8) | Signed/current (6) | Unknown (2) | Total (16) |
|---|---:|---:|---:|---:|
| Frozen ULTRA tie | 0 | 2 | 0 | 2 |
| Lexical overlap | 1 | 0 | 0 | 1 |
| Embedding cosine | 6 | 0 | 0 | 6 |
| Cosine with supplied evidence eligibility/abstention | 6 | 2 | 2 | 10 |

Cosine is useful for generating hypotheses, not establishing entailment or temporal validity. Even typed filtering misses four of six signed/current cases, because valid but irrelevant evidence remains. Eligibility is authored, not inferred by model; no promotion. No-answer cases have no eligible evidence; filtering defers. Preserve all wrong answers and raw embeddings locally. 

A synthetic 32768-observation common-driver control gave Pearson r=.94085, but residual correlation conditioned on the measured driver r=-.01061. A deliberately linked alternative retained residual r=.31468. This is a linear confounder example, not causal identification in observational logs. Correlation is not independence or causation.

CUDA resident FP32 normalized dense multiplication 512 queries x 8192 candidates x 512 dimensions, seven repetitions after warmup, median CPU (2 threads) 15.946 ms, GPU .174 ms, max abs delta 3.13e-7, all 512 top1 agree. ~91.6x kernel-only; end-to-end embedding, host transfer, graph construction, verification excluded. Do not claim end-to-end speedup.

## Literature and proposed next steps
- SEMMA, EMNLP 2025: structure plus relation text, authors report improvements on 54 KGs. https://aclanthology.org/2025.emnlp-main.1621/ and https://github.com/arvindh75/semma. Prioritize an independent semantic edge stream with frozen ULTRA and small calibration head. No paid relation-enrichment API required for a local first test.
- TRIX, LoG: entity and relation prediction for unseen graphs, useful to hypothesize the relation itself. https://proceedings.mlr.press/v269/zhang25a.html
- Expressivity ICML 2025: richer relational motifs increase model expressivity under the theoretical framework; test three-relation conjunctions rather than merely deeper binary layers. https://proceedings.mlr.press/v267/huang25a.html
- HYPER, ICLR 2026: multi-argument ordered hyperedges; author evaluation on 16 inductive datasets, useful for agent/action/artifact/revision/evidence records. https://arxiv.org/abs/2506.12362
- GRATE temporal relative gaps and FITTER cross-domain temporal reasoning are reported research, not locally replicated. https://arxiv.org/abs/2607.10197 ; https://arxiv.org/abs/2608.10668
- Next freeze disjoint real public graph sources, source lineage, polarity, timestamps and explicit unknowns; compare structural frozen, semantic cosine, lexical, temporal/type rules, semantic+structural fusion, relation prediction and budgeted Boros routing. Include relation inversion, negation, independent copies, revision/config changes, rare relationships, empty edge and unavailable evidence. Ptah checks current evidence for promoted claims; not authority from proximity. AEON logs cost and runtime; Evolve evaluates protected holdout, old successes lost, calibration/abstention and rejects unsafe changes. Use CUDA bounded batches, avoid all-pairs explosion. No training until evidence of a repeatable residual and matched simpler baselines.

## Status
Research-only pilot. Owner Aya Dots; next action independently labeled, unseen relation families and temporal/semantic hard negatives. Local checkpoint, exact fixture, raw scores and audit retained; original checkpoint unchanged. No deployment authorized.

Independent numerical audit: 64 predictions were recomputed from retained embeddings and authored labels (max cosine delta 1.97e-7); Ptah returned 19 verified, 45 refuted, plus two deliberately stale/conflicting controls deferred. The old Evolve manifest and original ULTRA checksum passed. This verifies the fixture bookkeeping, not natural-language truth.
