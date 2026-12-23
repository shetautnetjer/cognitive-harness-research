# BSL-09 — ULTRA-50g adaptation, continual retention and radial SSL qualification
Date: 2026-12-23 UTC. Isolated CPU pilot using local checkpoint; no production model changes.

## Research question
Can the actual small ULTRA graph reasoning checkpoint be adapted with independently selectable orthogonal weight transformations, and can retaining specialist versions protect old graph behavior as a new relationship pattern is learned? The stored BSL-09 proposal motivates this qualification. Sources: [ULTRA](https://github.com/DeepGraphLearning/ULTRA), [50g checkpoint](https://huggingface.co/mgalkin/ultra_50g), [OFTv2](https://aclanthology.org/2025.emnlp-main.1627/), [Sinter-SSL](https://www.pisoni.ai/Sinter-SSL.pdf). Sinter is a separate teacher-free visual representation hypothesis; it is not automatically a graph edge objective.

## Actual checkpoint and wrapper
Loaded the existing ULTRA-50g model strictly: 168,705 parameters, SHA-256 f1c5377b2cf547aaa67520ffb6fce27b75b6eb3417b86dc9cf9dba89964ed10f, upstream revision 427966ad8ed60420eef034063d44f3153addff90 with the previously qualified local unfused PyG compatibility copies. No model downloads, no source changes. Frozen checkpoint strict load and identity adapter score equality passed.

Adapted the input of two last entity-layer Linear modules with eight-dimensional skew blocks, 896 trainable stored scalar parameters total; all underlying Linear weights frozen. Multiply input vectors by the five-term truncated Cayley–Neumann series, with per-block Frobenius norm capped at 0.35. This is a small original OFTv2-style wrapper, not the upstream PEFT package, quantized OFTv2 or a reproduction of efficiency claims. Actual adapter values changed, reload reproduced results exactly, and separate exact input-Cayley comparison differed by at most 0.000343 across the tested vectors/blocks. Approximate orthogonality does not guarantee functional retention.

## Synthetic graph link prediction
Each graph has four observed support and four withheld query motifs, each query has four candidate tails with explicit constructed positive/negative paths. Family A uses relation pair 0→1, B uses 1→0, C uses 1→1. Randomize node ids and motif order; six disjoint heldout graph seeds per family, 24 queries per family. A/B models train 24 gradient steps per single family (8 graphs × 3 epochs), pooled model 48 over both families; full-tuning baseline matched per-family steps. One initialization/checkpoint, small repetitive motifs, A/B are isomorphic after renaming relation ids. Neither family represents real memory or software dependency evidence. C is a structurally different repeated-relation pattern. Exact support-derived path enumeration provides a deterministic verifier.

| Arm | A (/24) | B (/24) | C (/24) |
| --- | ---: | ---: | ---: |
| Frozen ULTRA-50g | 0 | 0 | 0 |
| A-specialist orthogonal (896 trained params) | 24 | 24 | 0 |
| B-specialist orthogonal | 24 | 24 | 0 |
| A-specialist full tuning (168,705 trained params) | 24 | 24 | 0 |
| B-specialist full tuning | 24 | 24 | 0 |
| Pooled A/B orthogonal | 24 | 24 | 0 |
| Pooled adapter subsequently tuned on C | 0 | 0 | 24 |
| Pooled adapter subsequently tuned on C with replay | 0 | 0 | 24 |
| Separate C orthogonal adapter from frozen base | 0 | 0 | 24 |
| Preserved A/B + C bank, observable support-selected adapter | 24 | 24 | 24 |
| Exact support-derived rule | 24 | 24 | 24 |

Continuation used 24 updates per arm; replay replaced four of eight per-epoch C graph batches with four old graphs. Both continued shared adapters lost **all 48 formerly correct A/B link decisions**. Bank routing derives whether the relation pair repeats from observed support triples, without heldout target labels or an explicit domain field; keeps original checkpoint, pooled A/B, separate C. Exact support-derived path enumeration also scores 72/72 and is cheaper here. Frozen ULTRA failing this authored motif set does not describe upstream benchmark performance. Separate A and B specialists did not uniquely help; their patterns are relation-renaming equivalents, and pooling sufficed. No blind real graph transfer or latency claim.

## Sinter-inspired visual radial experiment
Kept the official Sinter code/weights untouched. An original small pixel encoder sees paired translated/noisy views of rendered toy shapes, no semantic labels; compare normalized cosine contrastive learning, unnormalized Euclidean attraction/repulsion, and Euclidean plus a simple radial penalty on known synthetic noise/blank augmentations. Three training seeds, 120 steps each, disjoint calibration and evaluation seeds. This is not the paper's weighted grain compression objective or its ViT; it merely probes a proposed transfer: whether norm is an observation-quality signal, independently from graph link truth. Each arm evaluates 384 counterpart-retrieval examples and corruption types; training and eval candidate retrieval are toy draws and many motifs overlap.

| Arm | Correct retrieval (/384) | AUC clean norm > noise norm | AUC clean norm > bright noise norm | Blank frames flagged (/384) | Clean frames flagged (/384) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cosine | 46 | 0.325 | 0.037 | 0 | 126 |
| Euclidean | 32 | 0.396 | 0.244 | 128 | 184 |
| Radial | 23 | 0.707 | 0.140 | 384 | 118 |

Radial loss helps norm separation for one synthetic noise family but hurts retrieval and does not generalize to bright noise. Its hypothetical calibration-derived quality filter would flag every blank frame, including blank states that could be decision-critical. Quality flags are not truth, importance or permission to discard. Retain raw and normalized information as separate features where warranted; do not adopt this prototype or indiscriminately suppress low-energy evidence. Official Sinter's research/licensing and real visual benchmark qualification remain separate.

## Verification and decision
Independent same-session scoring derived exact target labels from observed support edges, recomputed per-arm predictions from saved scores, checked the bank routing against observed relation patterns and verified 792 graph prediction rows against 795 typed Ptah receipts (including stale, incorrect, conflict controls defer/refuted/defer). Actual source checkpoint hash remained unchanged; each adapter reloaded, actual parameters changed, and prior package remains intact. The visual encoders also reloaded and reproduced evaluation metrics. No formal proof of retention or relationship truth on real data.

Keep the two complementary research adapters isolated, not automatically merged into the model or knowledge graph. OFT geometry itself does not prevent catastrophic forgetting. Prefer versioned adapters, exact/native relation traversal where applicable, routing and verified promotion over periodic in-place rewrites. Next: independent held-out real project graph snapshots with temporal changes, unknown links kept distinct from negative labels, exact/native and simple reranking controls, equal update/compute/verification budgets, and a separately scoped real visual representation benchmark for geometry/quality. No new production model, source edits, live graph writes, or downloaded Sinter/PEFT dependencies.

