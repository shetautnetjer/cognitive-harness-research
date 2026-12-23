# ULTRA-SEM-BOROS-01: contextual relationship combination search

## Design
On Omarchy RTX 5070 Ti, actual frozen ULTRA and EmbeddingGemma 2 CUDA inference generated structural and cosine features. Source-observed support motif, supplied positive/current/independent-source eligibility, raw and deduplicated source counts, and abstention margin are separate inputs. Native Boros trained small surrogate networks (18 saved/reloaded checkpoints) to acquire combinations. No ULTRA/Gemma weight update. 945 finite mixes, common 24 scored candidates plus 12 per Boros, random and hand-ranked search. Exhaustive cached development grid as honest comparator; declared simulated feature costs, wrong answer -1, correct +1, avoidable abstention -.2. 
The global study has 120 dev and 120 untouched test scenarios, 15 unique text groups per split, 3 source domains each, each group repeated 8 times with new graph-support/metadata/permutation draws. Text groups share abstract templates. Not real agent logs. Training/test groups disjoint by domain, candidate configurations frozen before fresh embeddings. 
Contextual study reclassifies BOTH previous sets as development, selects per known query kind with matched 24+12 searches on each kind and freezes before a second test: 160 scenarios, 20 unique text groups, 4 new domains (theater, forestry, cookery, microscopy), 8 repeats each. Query kind is supplied, not inferred. No claim of learning autonomous relation typing.

## Global mix first holdout
| Arm | Correct/120 | Wrong | Avoidable defer | Net (simulated) |
|---|---:|---:|---:|---:|
| Cosine | 16 | 104 | 0 | -.7933 |
| Frozen ULTRA | 50 | 70 | 0 | -.2017 |
| Boros-selected: 2 cosine + 1 ULTRA, hard eligibility | 73 | 47 | 0 | .1137 |
| Hand search | 73 | 47 | 0 | .1267 |
| Random search | 31 | 80 | 9 | -.5283 |
| Exhaustive development choice: cosine + .5 exact motif, hard eligibility | 73 | 47 | 0 | .1387 |
| Prewritten hand mix including .08 margin | 73 | 32 | 15 | .2267 |

Boros added 57 correct vs cosine, zero paired losses; 4/12 extra feasible configs vs random 2 and hand 3. Exhaustive grid took .408s after feature caching, so learned global search is unnecessary for this tiny cheap space. All 3 candidate mixes mis-handle directed queries: 8/24 correct, while pure exact witness and ULTRA each hit 24/24. No global promotion.

## Context routed second holdout (fresh 160)
| Arm | Correct incl valid deferral | Wrong | Avoidable defer | Net |
|---|---:|---:|---:|---:|
| Cosine | 40 | 120 | 0 | -.5600 |
| Prior global Boros | 115 | 45 | 0 | .3345 |
| Fixed contextual rules | 128 | 24 | 8 | .5828 |
| Context Boros | 134 | 0 | 26 | .7560 |
| Context random | 134 | 0 | 26 | .7486 |
| Context hand search | 134 | 0 | 26 | .7502 |
| Context exhaustive dev choice | 142 | 11 | 7 | .7832 |

Boros per-kind: semantic cosine with .2 margin (24/32); directed exact motif (32/32); signed .5 cosine+ULTRA with .2 margin (14/32 correct, remaining 18 deferred); independent prior eligible evidence + motif (32/32); unknown hard gate (32/32 valid defers). Note selected signed recipe has NO hard gate; cannot treat it as verifier despite zero wrong answers in this controlled test. Compared fixed routing, 14 correct gains and 8 lost (deferred) old correct cases, all in ordinary semantics; reject production activation. Random and hand select identical answers; Boros only slightly reduces declared cost (.049 vs .0564/.0548), no real cost advantage measured. Some selected terms are inactive given context but charged; simplify unused features before further search. Exhaustive gets higher utility under costs but eleven incorrect responses. Choosing zero errors instead of highest utility depends on consequence; neither qualifies as broadly safe.

## Decision / next test
Use relation-specific dispatch first: meaning retrieval, verified directed relationships, current signed evidence, independent source corroboration, unknown/abstain. Then calibrate narrow combinations against held-out real source data; do not infer truth from relationship score. Preserve hard current-source checks independent of Boros, add independent entailment/contradiction, test sign inversions and stale revisions, and test learned query-type router separately. Compare exact enumeration for cheap cached feature grids, Boros for costly model/training/architecture combinations and multi-objective search. Existing SEMMA/TRIX/HYPER/GRATE work informs next scope; no claim of implementing those systems. Native Boros checkpoint parity, authored labels and all recorded decisions independently audited, Ptah typed verification and prior checkpoint checks. No deployment, no model updates, no raw private data.

Audit: 2,480 independently recomputed decision rows, Ptah 1,485 verified, 995 refuted against authored labels; two stale/conflict controls deferred. 18 native Boros checkpoint files, 37 total artifact manifest entries, original ULTRA SHA and previous ULTRA-SEM-01 manifest verified. Verification is label and decision-accounting scope, not external factual proof.
