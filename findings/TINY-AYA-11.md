# TINY-AYA-11 — self-supervised multimodal developmental stream
Date: 2026-12-23 UTC. Isolated Omarchy CPU pilot, not production promotion.

## Objective
The developmental objective is broader than completing assigned tasks: learn from changing experiences, recognize uncertainty, acquire missing information, adapt representations or allocate additional weights, and preserve earlier understanding. The user's requested test was a controlled multimodal experience stream. This study extends [TINY-AYA-10](https://github.com/shetautnetjer/cognitive-harness-research/blob/42403708dd1834dae63b1656a4fb89162c6d3753/findings/TINY-AYA-10.md), not a claimed implementation of an always-on perceiving intelligence.

## Protocol
Three seeds (1101–1103), four ordered environments A→B→C→A. Each event contains a rendered 12×12 pixel array, sampled 96-value audio waveform and four positions of categorical token one-hot vectors (not natural-language sentences). Three attributes generate co-occurring signals with changing mappings by environment. No semantic/task label is given to training: hide one view, predict it from the remaining views, and optimize squared reconstruction error on the naturally paired observed target. This is a fixed masked-view self-supervised objective, not independently invented learning objectives or temporal JEPA.

A common genesis MLP (48 hidden units) trains on 64 batches of 24 events per seed. After genesis, each adapting arm receives at most 144 gradient minibatches (48 per subsequent phase), 24 examples each; replay replaces 8 new samples per batch with past samples. A frozen control makes no additional updates. All arms see the same generated stream and separated evaluation seeds. The held-out test excludes all attribute combinations whose sum is 0 mod 4 from training; 96 held-out events per environment/seed, each tested with each view hidden, with four candidate targets drawn from distinct latent compositions. That is 2,592 retrieval decisions per arm, 864 per environment; repeated masks and seeds are not independent human tasks. The four-choice chance baseline is 25%, and untrained/shuffled controls below estimate realized performance.

Recurrent refinement reuses the same weights with h_next=tanh(z+hR). Fixed growth grows at a measured masked-reconstruction-error threshold 1.2× genesis calibration, up to three specialists, selecting the best existing specialist on the observed current paired window. Inactive experts retain their previous weights. The adaptive-recursion variant trains alternating depths 1/2/3, then selects depth per view using a separate familiar-composition calibration window, minimizing reconstruction error plus 0.015 per additional iteration. This is a simple recursion-inspired prototype, not a reproduction of Mixture of Recursions. Calibration-window and inference costs differ across banks: gradient-example budget is matched, total FLOPs and memory are not. No test labels enter policy training. Evaluation uses designated source windows for calibration; blind global routing is untested.

The orthogonal arm freezes the foundation matrices, learns a hidden rotation with a finite-precision Cayley step and uses replay. This is OFT-inspired, not an OFTv2 replication. A curiosity arm chooses the missing view according to a running prior reconstruction-error estimate with 25% uniform exploration, instead of uniform mask selection. It does not formulate natural-language questions or autonomously select the objective. No private sensor feeds, background watcher, network calls or live runtime edits.

## Outcomes after returning to A
| Arm | A (/864) | B (/864) | C (/864) | Total (/2592) | Correct B/C changed to wrong on return | Wrong B/C changed to correct |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Frozen genesis | 864 | 546 | 580 | 1990 | 0 | 0 |
| Online all-weight update | 864 | 655 | 666 | 2185 | 219 | 53 |
| Replay | 863 | 650 | 681 | 2194 | 167 | 50 |
| Orthogonal rotation + replay | 864 | 573 | 614 | 2051 | 7 | 9 |
| Curiosity + replay | 860 | 653 | 693 | 2206 | 162 | 43 |
| Growth, depth 1 | 864 | 612 | 795 | 2271 | 0 | 0 |
| Growth, fixed depth 2 | 864 | 601 | 796 | 2261 | 0 | 0 |
| Growth, adaptive recursion | 864 | 608 | 801 | 2273 | 0 | 0 |

Growth produced two additional actual expert checkpoints for each of three seeds and preserved every B/C predicted label across return to A (1,728 paired comparisons per growth arm). This is meaningful only for the controlled stream: inactive expert matrices were byte-equivalent, and calibration selected the same specialist. It is not a no-forgetting theorem. Orthogonal rotation actually changed the rotation matrices (maximum coordinate differences 0.041–0.053) while base matrices remained unchanged; worst observed orthogonality residual 6.14×10^-6. It retained more but learned less on this stream. Curiosity devoted ~58% of masked queries to image prediction, with only 12 additional correct retrievals versus random-mask replay; no statistically supported advantage, and not evidence of autonomous curiosity.

Depth-1 growth holds 98,208 parameter array elements versus 32,736 for the single model, excluding optimizer arrays. All three adaptive runs selected depth one for every environment/view at final calibration; adaptive gained two correct retrievals versus depth-1 growth while consuming twice as many training recurrence passes (6,912 versus 3,456 per seed). Do not promote additional loops on this evidence.

### Additional post-hoc controls, same held-out worlds
| Control | A | B | C | Total | B/C net change on return |
| --- | ---: | ---: | ---: | ---: | ---: |
| Untrained random initialization | 210 | 230 | 181 | 621 | n/a |
| Shuffled paired-view genesis | 238 | 219 | 247 | 704 | n/a |
| Preallocated three specialists, source-ID training assignment | 864 | 612 | 791 | 2267 | 0 |
| Approximately parameter-matched wider single MLP + replay | 862 | 636 | 675 | 2173 | -119 |

Shuffling the naturally paired modality substantially weakens retrieval, supporting that the genesis model learned cross-view structure rather than only a candidate-position artifact. The preallocated bank nearly ties dynamic growth, so this supports specialist separation more strongly than a unique benefit of adaptive growth. Wide single replay uses 98,688 parameter entries, comparable to the bank; it still forgets on return. These controls share the outcome scorer and are not an independently blinded experiment.

## Verification and continuity
All 72 adapting/frozen per-seed phase checkpoints reloaded and reproduced their predictions exactly. A separate same-session scorer regenerated held-out stimuli using the fixture generator, verified disjoint combinations and candidate construction, loaded saved arrays, independently ran the forward equations, compared distances, and checked paired outcome flips on 64,800 saved decisions (including genesis and all stages). The actual SDK Ptah executable, built in QOC-01 from [832569a](https://github.com/shetautnetjer/cognitive-sdk/tree/832569af3296c9aec5a493c3509c74ed00859972), replayed 64,803 typed label receipts: all 64,800 matching predictions verified, and stale/incorrect/conflicting controls deferred/refuted/deferred. Ptah verifies supplied current typed observations and agreement, not a theorem about model correctness, semantic understanding or retention on new real-world data. Supplemental controls were recorded separately, reloaded where applicable; they were not part of the main Ptah count. Prior TINY-AYA-10 manifest was verified unchanged.

## Decision and next meaningful test
Retain the depth-one specialist bank as the strongest economical candidate; leave the isolated weights unpromoted. Because preallocation nearly ties growth, test lower-cost incremental capacity, e.g. small adapter growth rather than full duplication, with strict memory and actual execution-budget matching. Use an independently sourced licensed visual/audio/text dataset next, with naturally changing temporal contexts, hidden domain boundaries, controlled unfamiliar relations, and a fresh evaluator. Test whether independently useful questions can arise through controllable exploration, whether prior skills transfer outside a known source calibration window, and when learning should stop. Preserve source evidence separately from weights and freeze old deployment/checkpoints until acceptance. No general intelligence, live sensory learning, neural foundation-model adaptation, or production runtime has been established.

