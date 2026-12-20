# MEM-01 · Memory selection

This public subset contains the three original benchmark scripts, environment lock and nine aggregate rows. Private records, prompts, identifiers, answer keys, error indices, score arrays, model files and traces are excluded. The private evaluator regenerated the original summary byte for byte before export. The public audit checks aggregate consistency only. The original trial cannot be independently reconstructed from these files.

The author wrote 24 single-target questions and four unsupported questions after reading the 32 records. Ranking metrics exclude the decline option. For decision models including_abstain counts correct positive selections with decline enabled. Add none_correct to score all 28. Both full orders and both shortlists reached 26/28 with different error patterns. Four unsupported probes are too few to establish calibration.

Codes bm25, gemma, bge, qwen and rerank denote BM25, EmbeddingGemma 2, BGE-M3, Qwen3-Embedding-0.6B and BGE reranker v2 m3. hs and hs2 use two candidate orders with Hindsight hs-decide-1-flash. short_ uses five precomputed BGE candidates. Warm ms and p95 exclude indexing and model loading. median_plus_bge adds stage medians and is an estimate.

For an independent study use an isolated directory and a new cases.json with 32 docs containing text and tasks containing pairs of zero-based document index and query, using -1 for unsupported tasks. The evaluator assumes the final two documents form a subgroup. Review local model paths and serving code before use. Run bench.py per full method, then shortlist.py for hs and hs2 after bge, then evaluate.py. Outputs and console diagnostics may contain sensitive information. Keep them private.
