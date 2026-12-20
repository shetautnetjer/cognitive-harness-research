# Retention, adaptive recursion and memory selection

20 December 2026 · Local pilot results · [Research map](../README.md) · [Evaluation protocol](../research/evaluation.md)

Three pilots tested different ways to preserve useful behavior while changing the computation. Orthogonal fine-tuning preserved more prior answers in a narrow stress test. A learned stopping rule reduced work on synthetic chains, though an explicit rule was faster. A five-record shortlist preserved the total number of correct memory decisions while changing some errors.

These results motivate follow-up experiments. They do not establish an improvement in general reasoning or a deployed routing policy. All counts below come from saved local runs. Repeated questions across seeds are repeated observations of the same facts.

## GEO-01 — Can we preserve recall or recover it after adaptation?

Qwen3-0.6B-Base and Gemma 4 E2B learned 16 unrelated inventory tags. The base weights stayed frozen. We adapted available query and value projections in the first 14 layers for 60 full-batch AdamW steps at a learning rate of 0.001. A correct response had to begin with the greedy token sequence for the canonical answer. Alternative spellings and paraphrases could count as failures.

**Prevention.** On three paired Qwen runs, both rank-8 LoRA and blockwise orthogonal fine-tuning (OFT, block size 16) learned all 16 tags. The base model answered 69 of 100 capital prompts correctly. The table counts how many of those same 69 remained correct at full adapter strength.

| Seed | LoRA retained | OFT retained |
|---|---:|---:|
| 71 | 0 | 66 |
| 181 | 0 | 54 |
| 197 | 0 | 51 |
| Total | 0/207 | 171/207 |

Seeds 181 and 197 varied the tag assignments within matched pairs. OFT also retained all 105 previously correct chemical-symbol responses across the three runs. Equal steps and tag memorization leave parameter counts, update sizes and method-specific learning rates uncontrolled. Compare early stopping and tuned baselines at equal held-out task performance before choosing a training method.

**Recovery.** A lost answer was correct at baseline and wrong at full LoRA strength. We counted it as recovered if it became correct again at 75% strength. We chose 75% after exploring Qwen seeds 17, 29 and 43. All runs below retained all 16 tags at that setting.

| Model and seeds | Subject | Recovered / lost | Other previously correct post-tuning answers broken |
|---|---|---:|---:|
| Qwen 17, 29, 43 | Capitals | 122/200 | 1 |
| Qwen 71, 89, 113 | Capitals | 25/207 | 0 |
| Qwen 71, 89, 113 | Chemical symbols | 60/99 | 0 |
| Gemma 17, 29, 43 | Capitals | 59/72 | 5 |
| Gemma 29, 43 | Chemical symbols | 2/80 | 0 |

The initial 61% capital recovery fell to 12% on fresh Qwen seeds. Gemma's result also varied sharply by subject. This measures changes in accessible answers with a frozen base. It cannot determine whether full-weight training would erase information.

**Rotation control.** We fitted a centered, scaled orthogonal map from adapted to base activations using 3,200 unrelated prompts. We intervened on the last token entering block 14 at each decoding step. The map restored 3/200 lost Qwen capital answers and 2/45 for Gemma seed 17. Shuffling the alignment pairs restored 2/200 and 2/45 respectively. On Gemma the fitted map also broke 29 post-tuning successes. This gives little evidence for rotation-specific rescue. [Plato’s Key](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key) uses donor states across models, a different intervention. See also [OFT](https://arxiv.org/abs/2306.07280) and [PEFT-Arena](https://arxiv.org/abs/2605.28819).

## MOR-01 — When should a shared block stop?

A small neural block passed information between adjacent records in synthetic correction chains. It learned class prediction and a supervised stopping signal on up to four positions. At test time the adaptive implementation removed finished chains from subsequent batches. The terminal record had an explicit marker, so a direct lookup could solve the task.

Each method answered all 12,288 examples correctly across three fresh CPU batches of 4,096 with eight positions. Timings are medians across seeds 17, 29 and 43, each using six timed runs after two warmups.

| Method | Mean neural passes per chain | Median ms per batch |
|---|---:|---:|
| Fixed depth | 8.00 | 23.280 |
| Adaptive stopping | 4.51 | 13.635 |
| Direct marker lookup | 0 | 0.286 |

Adaptive stopping saved about 44% of neural passes. The direct rule was about 48 times faster than adaptive inference. Keep that baseline and remove the explicit marker in a follow-up. This per-chain test draws on [Mixture-of-Recursions](https://arxiv.org/abs/2507.10524) without reproducing its token-level transformer experiment.

## MEM-01 — Which memory should enter context?

We froze 24 authored questions with one intended record each and four questions with no supported answer. The private pool contained 30 Supermemory records and two Cognitum lessons. Models saw record text without source IDs or labels. The question author had read the records. No independent traffic sample or blind relevance judgments were available.

| Method | First / 24 | Top three / 24 | Mean reciprocal rank | Warm median ms |
|---|---:|---:|---:|---:|
| BM25 | 17 | 21 | 0.792 | 0.06 |
| EmbeddingGemma 2 | 20 | 23 | 0.906 | 12.13 |
| BGE-M3 dense | 23 | 24 | 0.979 | 5.17 |
| Qwen3-Embedding-0.6B | 23 | 23 | 0.967 | 7.46 |
| BGE reranker v2 m3 over all records | 22 | 23 | 0.943 | 111.48 |
| Hindsight hs-decide-1-flash, first order | 24 | 24 | 1.000 | 84.74 |

Ranks exclude the abstention option. Times cover individual queries across all 28 cases after one warmup, excluding indexing, loading and provider calls. BM25 ran on CPU. Neural methods ran on an RTX 5070 Ti. Hindsight used fallback PyTorch kernels. The reranker scored every query-record pair, while dense methods reused document embeddings.

**Decisions with abstention.** Hindsight could choose a record or decline. Two candidate orders tested sensitivity to presentation. The two-stage variant used the five highest BGE-M3 scores.

| Candidates and order | Correct selections / 24 | Correct declines / 4 | Total / 28 | Median or estimate, ms |
|---|---:|---:|---:|---:|
| All, A | 23 | 3 | 26 | 84.74 |
| All, B | 23 | 3 | 26 | 86.59 |
| Five, A | 23 | 3 | 26 | 26.18 estimated |
| Five, B | 22 | 4 | 26 | 25.11 estimated |

The estimates add the BGE median to the decision median on precomputed shortlists. They exclude orchestration and do not measure an end-to-end median. Equal totals hide a trade-off between answering supported questions and declining unsupported ones. Four unsupported examples cannot establish reliable abstention.

**Next test.** Compare BGE-M3 alone, selective escalation and always consulting the decision model on independent historical queries. Include superseded records, missing evidence and multiple acceptable answers. Freeze thresholds on separate data. Measure downstream task success, unsupported selections and end-to-end latency. Keep private examples, model artifacts and raw traces outside this repository.
