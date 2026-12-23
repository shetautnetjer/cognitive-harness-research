# MEM-CURATE-01 — memory tax, review queue and safe memory curation

## Research context
NeptuneMemory (https://github.com/aws/neptune-memory) uses graph-backed MCP, mixed LPG/RDF data model, vocabularies and local audit/episode replay. Its hosted prerequisite requires AWS Neptune Analytics, S3/Vectors and Bedrock; upstream README quotes about $0.48/hour smallest active graph. No install, AWS resources or access grants. CI documentation says local engine graph tests, hosted path not CI-tested. Study its architecture for provenance/handoffs rather than pay for another store now.
Memory Tax (https://arxiv.org/abs/2610.34073; https://github.com/hexuan21/MemoryTax) evaluates gains and losses relative to raw-history retrieval; reports many dedicated stores underperform retrieval-only baselines, but some combinations help nontrivial questions. Evaluate faithfulness, access, backbone robustness and costs; do not assume summaries or graph edges improve accuracy. Our pilot is not a reproduction of that benchmark.
Existing Aya Developmental Sleep design and BSL-07 already preserve factual history, source pointers, corrections and derived views. Use the memory owner to approve and verify changes; exploratory Dream proposes hypotheses, not facts. Retain authorized original evidence under applicable privacy/retention policy; propagate authorized deletion, never hide a secret retained copy.

## Local controlled experiment
2,400 train, 800 development, 1,200 fresh synthetic claim histories (seven types; explicit shifted frequencies). Actual native Boros 11→20→1, scikit-learn random forest regressor and isolation forest; identical pre-review features for prediction, supervised target is independently checkable improvement in weighted loss from opening original source. Isolation forest receives no labels. Raw history is an ideal complete source oracle here, not real-world truth. All review events are bounded to synthetic data. No real memories opened, modified, archived, suppressed or deleted. 
At fixed review budget 300/1,200, simulated price .3 per review and severity 1 or 5:
| Review policy | Correct | Errors | Remaining weighted missed loss | Net loss incl review fees |
|---|---:|---:|---:|---:|
| Summary only (0 reads) | 434 | 766 | 1718 | 1718 |
| Random | 627 | 573 | 1313 | 1403 |
| Isolation Forest | 692 | 508 | 936 | 1026 |
| Severity × anomaly | 626 | 574 | 758 | 848 |
| Hand rule | 706 | 494 | 750 | 840 |
| Random Forest | 672 | 528 | 728 | 818 |
| Boros | 674 | 526 | 690 | 780 |
| Full raw replay (1,200 reads) | 1200 | 0 | 0 | 360 |

Boros reduces weighted missed loss vs RF 38, hand 60, random 623 under same quota; hand fixes more total errors (272 vs Boros240). Boros found costly errors, not greatest raw accuracy. At supplied price .3 full replay is best; fixed-policy crossover vs all replay at 690/(1200-300)=.7667 price units; not a learned or real price threshold. Anomaly-only suppression of its 300 flagged cases would hide 42 correct current views including 34 rare valid cases. Anomalies are investigation candidates, not deletion targets. No actual suppression occurred. Training time tiny on this host, not end-to-end cost.

## Derived memory projection and proposed architecture
Exact append-only event/version/source registry in SQLite, projection for as-of times 1/2, compare independently to canonical source. Preserve immutable observations, current interpretation, conflicting/unknown status and source lineage; invalidate derived view on new authoritative event. This finite query projection is not independently verified for arbitrary text, provenance mutation or new features. 
Hypothalamus analogy: regulate budgets, novelty, risk, unresolved conflicts and consolidation timing; no literal brain equivalence. MemoryD/Chronicle keep current views separate from source episodes. Developmental Sleep groups/reindexes, reopens stale records, curates lessons; Dream generates candidates only. Ptah checks source provenance, timestamps, scope and contradictory evidence; Evolve measures held-out access and memory tax. Boros and RF rank investigation value, isolation forest notices rare cases. 
Separate representation learning program: JEPA learns predictive representation, NeDO proposes local numerical corrections, NablaPO uses gradients only in differentiable simulations; time series forecasts workload and drift; OFTv2 adapters can preserve selected geometry but not automatically preserve factual recall or behavior. Plato's Key https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key reported 24.5% of tested dark memories recovered with rotated donor keys, not universal alignment; ATG https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md is a tensor-representation communication lower bound under specific assumptions, not a proof of better neural adapters. Use finite controlled proof transfer and matched functional retention.
Next: independently labeled real privacy-safe/public temporal lineage/dependency cases, paired raw/chunked/retrieval and exact projection comparisons, varying review fee, verified corrections, protected old memories and source availability. Before deletion honor authorization and owning lifecycle policy. No deployment, install or personal memory changes.

Audit: 24,000 independently replayed decisions; Ptah 14,245 verified, 9,755 refuted and two stale/conflict controls deferred against authored fixture truths. SQLite independent as-of view 1,200/1,200; 2,400 materialized points; append invalidation and historical preservation pass. Model reload parity and 17 file local manifest verified, prior ULTRA-SEM-BOROS-01 remains intact. No actual memory suppression, deletion or changes to live runtime.
