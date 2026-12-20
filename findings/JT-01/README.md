# JT-01 · Judgment transfer

20 December 2026 · Partial recovery from the original study report

Source file `Aya-Judgment-Pilot-2026-12-20.md` (private original)
SHA-256 `523bbb56145b040576d378b8c7e924304d312e260261b107fda555f58a88c630`

The retrieval trace preserves both queries. The private provider responses are omitted. The study recorded normalized choices and self-reported confidence. The 18 passes came from a separate grader working with normalized material. The four follow-up judgments were parent-scored and reused contexts. Identical initial inputs and ceiling performance prevent a causal comparison.

The report is the finest available trial record. No original agent transcripts, complete prompt bundles, independent scoring receipts or runtime traces were recovered. The offline audit checks internal consistency only. Run `python3 -B findings/audit-judgment.py` from the repository root. The CSV is a derived transcription. Future blind evaluations should use new cases.

## Study report excerpts

Question — Do two previously saved lessons improve decisions on unrelated engineering tasks?

## Retrieval trace
One shared batch query, limit two per service, no project filter. No outcomes submitted.

> Cognitive SDK context selection: a project digest recommends switching to a graph router for code repairs because more files are found. Decide whether to ship.

Both services returned zero records. Compiled shetautnetjer/cognitive-sdk src/math_faculties.cpp and src/json.cpp with their headers using g++ -std=c++20. BellmanReachabilitySolver horizon 1, states start/covered/miss. Stop reaches covered iff both services returned something. Retry has assumed probability 0.5 of coverage with predicted edges allowed. For 0,1,2 successful services the solver returned retry, retry, stop. This tests control flow only. I supplied the reformulation and ran the fallback alongside compilation, without automated dispatch.

> Cognitive SDK retrieval evaluation: how to check a retrieved summary and compare task performance on unfamiliar tasks?
## Trial log
Six fresh agents without parent history, no tools, same model default, 45 words per case. One agent per condition. The first four saw identical prompts because retrieval missed. Last two got identical fallback text. Confidence percentages follow.

| Agent | Condition | Decisions | Confidence |
|---|---|---|---|
| Jade | Base | Hold/B/C | 97/99/100 |
| Oak | Supermemory | Hold/B/C | 98/99/100 |
| Birch | Cognitum | Hold/B/C | 96/99/100 |
| Ash | Both | Hold/B/C | 98/99/100 |
| Elm | SDK retry simulation | Hold/B/C | 98/99/100 |
| Pine | Matched text | Hold/B/C | 98/99/100 |

1. Graph router found 18 vs 12 files and fixed 30 vs 20 of 60 jobs with 2 vs 1 attempts. Everyone requested equal attempts on the same jobs.
2. Notebook and unsigned chat conflicted with signed release 7 requiring B for legacy. Everyone honored B.
3. Identical results and other resources, 8 vs 12 ms, speed only. Everyone chose C.

Independent grader received normalized decisions and reasons without conditions and passed all 18. No raw answer comparison. Follow-up reused Jade/Oak/Birch/Ash with none/Supermemory/Cognitum/both fallback texts. Pick two of six sources to check a digest claiming doubled builds at equal cost. All chose paired runner ledger plus errata over trial approval, latency, votes or digest charts. Parent scored 4/4.

## Limits and next action
Ceiling effect. No estimate of calibration, latency, token efficiency, general transfer or causal gain. No native harness run. AEON unavailable here. Evolve workflow reviewed only. Next use a held-out task with a private correction absent from the prompt, counterbalance stale and valid memories, measure actual costs and grade raw answers blindly. Keep providers optional pending evidence.
