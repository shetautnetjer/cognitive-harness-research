# Cognitive Harness Research

An open research program investigating how fixed foundation models can become more capable through recurrent, heterogeneous cognitive runtimes.

[COG-CODEX-02 · When should a coding agent take a second look?](findings/COG-CODEX-02.md) Five approaches tied across four two-file changes. A simple retry rule matched learned review with one fewer turn on replay.

## Central hypothesis

A foundation model's weights need not change for the combined system to improve. Predictive faculties, adaptive decisions, native computation, memory, and independently evaluated developmental feedback may improve intellectual outcomes under matched resources.

This is a hypothesis, not a claim of consciousness, general intelligence improvement, or access to proprietary model internals.

## Architectural boundaries

Aya is the integrated intellectual system composed of Systems 0, 1 and 2. The Cognitive Harness coordinates recurrent cognition; the Cognitive SDK supplies reusable native computational faculties. ADI is a separate agent-native operating system and experimental environment. Neither the harness nor SDK is defined by ADI or requires it.

## Research across sessions

Khamani Conklin leads [Shetaut Netjer](https://shetautnetjer.org/) and works with Aya, an AI collaborator, across research and coding sessions. We use Supermemory to recover checkpoints, earlier decisions and unresolved questions. We trace a remembered claim back to its GitHub report, code or saved run before citing it. When a run cannot be reconstructed, we keep that limitation with the result.

For example, MEM-01 compared memory selection on a private pool of 30 Supermemory records and two Cognitum lessons. The public record gives aggregate scores and the evaluation design. The underlying conversations and memory entries stay private. The study evaluated selection over a fixed pool, so its results do not measure provider search quality.

### Pilot reading guide

These are archived observations from December 2026. Each proposed test below remains a next step.

#### [MEM-01 · Memory selection](https://shetautnetjer.org/research/mem-01)

We tested 24 questions with a known source and four with no supported answer. Across two orderings, both the five-record shortlist and the full pool scored 26 of 28. The mistakes changed.

The pool contained 30 Supermemory records and two Cognitum lessons. The question author had seen the records, so these scores may overstate performance on unfamiliar requests.

**Proposed test** — Have independent reviewers write questions and score missed evidence separately from unsupported answers.

[MEM-01 evidence](findings/MEM-01/) · [Methods and score tables](findings/2026-12-20-retention-recursion-memory.md)

#### [MEM-02 · Unseen skills](https://shetautnetjer.org/research/mem-02)

At a confidence threshold of 0.65, accepting the local classifier’s confident “none” decisions missed five of 12 unfamiliar skill cases. Sending every “none” to Jev recovered those five in replay at the cost of eight additional calls.

A classifier trained on two skills can be confident even when the right skill is outside its vocabulary. This replay measured a tradeoff on constructed examples.

**Proposed test** — Hide an entire family of skills during training and compare successful referrals at a fixed call budget.

[MEM-02 evidence](findings/MEM-02/)

#### [JT-06 · Capability inheritance](https://shetautnetjer.org/research/jt-06)

Two groups of agents repaired coverage logic, added period counting and combined both tools for rail billing. All 14 final submissions passed 64 of 64 checks.

The tasks were designed to fit together. Reuse here leaves open whether an inherited tool helps on unrelated work or reduces total cost.

**Proposed test** — Compare inherited and empty libraries on unfamiliar tasks, counting the cost of creating the original tools.

[JT-06 evidence](findings/JT-06/)

#### [JT-07 · Selective consultation](https://shetautnetjer.org/research/jt-07)

On 12 synthetic cases, agents that chose when to consult solved all 12 with six adviser sessions. Always consulting also solved all 12 and used 12 sessions.

The local decision model missed policy lookups. A small set of successful decisions cannot establish when skipping advice is safe.

**Proposed test** — Test fresh cases where a policy changes silently and measure the cost of missed consultations.

[JT-07 evidence](findings/JT-07/)

#### [GEO-01 · Retention after fine-tuning](https://shetautnetjer.org/research/geo-01)

Across three paired Qwen runs, orthogonal fine-tuning preserved 171 of 207 previously correct capital answers. Rank-8 LoRA preserved zero under the same stress test. Both learned all 16 inventory tags per run.

The 207 observations repeat 69 prompts across three runs. The scoring rule required an exact answer prefix and could reject paraphrases. This comparison applies to the tested settings.

**Proposed test** — Repeat with matched tuning budgets and a second scoring method that accepts valid alternative spellings.

[GEO-01 evidence](findings/GEO-01/) · [Methods and score tables](findings/2026-12-20-retention-recursion-memory.md)

#### [MOR-01 · Adaptive stopping](https://shetautnetjer.org/research/mor-01)

On 12,288 synthetic chains, adaptive stopping averaged 4.51 neural passes instead of eight. All three methods answered every case correctly. Direct lookup was fastest at 0.286 milliseconds per batch.

An explicit marker identified the final record. A simple rule could use that signal directly, which limits what this task tells us about learned stopping.

**Proposed test** — Remove the marker and compare accuracy and processing time on longer chains.

[MOR-01 evidence](findings/MOR-01/) · [Methods and score tables](findings/2026-12-20-retention-recursion-memory.md)

## Evidence checks and adaptive learning

[Read the five pilot records](research/adaptive-learning.md) for Boros (B-SPEC-05), Ptah (PTAH-01), BSL-07, COG-06 and Tiny Aya (TINY-AYA-06). Each entry separates observations, limitations and a proposed follow-up.

### Publication review

The [website source and test](site/README.md) preserve the original constellation and link newly archived studies. PR CI checks visible study content, direct navigation and sitemap coverage without contacting production. Scheduled/manual checks also compare the live site to the manifest.

GitHub Actions checks the register on pushes to main and pull requests. Tuesday and manual runs also compare the site, sitemap, canonical links and the five pilot summaries. A new directory under findings needs an explicit decision to publish or retain in the archive.

For a local or Capy review, run `python3 -I research/check_publication.py --live` in a clean public checkout. Report failures for human review. No credentials or private session data are needed. This check does not publish, rerun experiments or certify scientific claims.

## Research map

### December 23 follow-on reports

These bounded reports reconcile completed experiments without retelling private sessions or publishing raw traces. They include rejected candidates and negative findings.

- AYA-EVOLVE · [01 replacement and rollback](findings/AYA-EVOLVE-01.md) · [02 the value of a second check](findings/AYA-EVOLVE-02.md) · [03 held-out behavioral tests](findings/AYA-EVOLVE-03.md).
- [COG-CODEX-01](findings/COG-CODEX-01.md) · live matched coding baseline; [COG-CODEX-03](findings/COG-CODEX-03.md) · when to investigate; [COG-CODEX-04](findings/COG-CODEX-04.md) · discover missing tests.
- [MEM-03/04](findings/MEM-03-04.md) · capability discovery, masked availability and wording shifts.
- [EVOLVE-ULTRA-02/03](findings/EVOLVE-ULTRA-02-03.md) · revised relationship evidence and retention failures.
- [Tiny Aya 13-MV–16](findings/TINY-AYA-13-MV-16.md) · computation, delayed value and reopening hypotheses.
- [Ptah 15–17](findings/PTAH-15-17.md) · complete evidence, bounded multicore and incremental checks; [released alpha](https://github.com/shetautnetjer/ptah/releases/tag/v0.1.0-alpha.1).
- [Software factory qualification](findings/FACTORY-RESEARCH-01.md) · packaging, composition, independent negative controls and measured local optimization.
- [Revising evidence](findings/2026-12-23-revising-evidence.md) · Tiny Aya 17–18, EVOLVE-ULTRA-04, COG-08 and PTAH-08; fresh observations, directional transfer and retained negative findings.


- [Cognitive development pilot archive](findings/2026-12-22-cognitive-development-pilots.md) — AL, BSL, B-SPEC, NeDO and Tiny Aya 01–05 checkpoint summaries; scope and negative results retained. These archived notes are not new website articles or independent replications.

- [Mathematics, implementations and reproduction record](research/mathematics-index.md) — SDK, harness, Ptah, LANG, crystals, MATH-01 and the limits of each check.

- [MEM-01 skill discovery](findings/MEM-01-skill-discovery/) and [MEM-02 unseen skills and abstention](findings/MEM-02/) — synthetic cases, local replay and provider score checks.

- [Revisable memory](research/revisable-memory.md) — BSL-07 limits, BSL-08–12 proposals and controls for COG-01 and PLASTIC-01.

- [EP-01 evidence provenance](findings/EP-01/) — replay, contradictions and source attribution across 24 import orders.

- [ADI-SWE Experiment 001](findings/ADI-SWE-001/) — five baseline measurements, partial results and offline receipt checks.

- [GEO-01 retention](findings/GEO-01/), [MOR-01 adaptive stopping](findings/MOR-01/) and [MEM-01 public subset](findings/MEM-01/) — run `python3 -B findings/audit-pilots.py` for offline checks.

- [JT-01 judgment transfer](findings/JT-01/) and [JT-02 selective recall](findings/JT-02/) — partial recovery from original reports. Includes recorded tables and derived CSV files. Run `python3 -B findings/audit-judgment.py` to check consistency. Original agent transcripts were unavailable.

- [JT-03 discovery](findings/JT-03/), [JT-04 reuse](findings/JT-04/), [JT-05 repair](findings/JT-05/) and [CC-01 contamination control](findings/CC-01/). Run `python3 -B findings/audit-jt.py` to verify archived evidence offline. JT-03 preserves source and commands only alongside its report. No independent runtime log survives in that bundle. Later studies include receipts. Personal attribution and unrelated machine details were removed. Use fresh holdouts for future trials.

- [JT-06 capability inheritance](findings/JT-06/) and [JT-07 selective consultation](findings/JT-07/) — study protocols, synthetic trial records, scoring scripts and offline checks.

- [VCC-01 raw dispatch pilot](findings/VCC-01/) — synthetic inputs, model outputs, proof failures and per-case replay.

- [Architecture](research/architecture.md): System 0/1/2, predictor-corrector cognition and typed graphs.
- [Recursive improvement](research/rsi.md): improving the harness versus improving its ability to improve.
- [Experimental protocol](research/evaluation.md): controls, ablations and protected holdouts.
- [Research bibliography](research/bibliography.md): starting literature and limitations.
- [Mathematical cognition](research/mathematical-cognition.md): cognitive residuals, predictor-corrector computation, compilation and heterogeneous scaling.
- [Cognitive non-interference](research/non-interference.md): provider parity, intellectual freedom and evaluation integrity.
- [Local experimental findings](findings/2026-12-16-local-experiments.md): measured results, negative findings and limitations.
- [Retention, adaptive recursion and memory selection](findings/2026-12-20-retention-recursion-memory.md) — GEO-01, MOR-01 and MEM-01 results, controls and replication limits.
- [System 0 mathematical experiments](research/system0-mathematics.md): proposed learned and native computational mechanisms.
- [Literature convergence](research/literature-convergence.md): predictive representations, randomized exact computation, harness scaling and stronger RSI.
- [Selective computation](research/selective-computation.md) — when to prepare work, revise a decision and commit an action under a fixed budget.
- [Multimodal representation](research/multimodal-representation.md): text tokenization, visual/audio/video encoding, hashing, predictive dynamics and correction.
- [Experience-conditioned cognitive dynamics](research/cognitive-dynamics.md): system identification, effects of intellectual operations, learned correction and operator discovery.
- [Roadmap](ROADMAP.md): proposed research milestones.

## Principles

C++ is a candidate native runtime foundation; Python and existing ML frameworks remain useful experimental instruments. Cognitive operations are optional and recurrent, not a mandatory pipeline. Predictions are not observations or permissions. Negative results are valuable.

This repository contains public research notes only. Private implementations, identity documents, credentials, personal records and operational infrastructure are outside its scope.

Contributions and critical review are welcome.

## License

The original work in this repository is available under the [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE). Section 2 excludes Anthropic and the other parties defined there. Copies and derivatives must preserve the applicable notices and restrictions. See the license for the independent-user provision and full terms.

Third-party materials retain their original terms. This license does not cover external works linked from this repository.

[TOPO-01 results](findings/TOPO-01.md) · [Tiny Aya 07–10](findings/TINY-AYA-10.md)

## 24 December · Further verified research

- [Ptah 18–25](findings/PTAH-18-25.md): retention, incremental checks, dependency observations and mandatory fallback.
- [Ptah 26–29](findings/PTAH-26-29.md): controlled multi-file coding comparisons, persistent indexing and replay choice.
- [AYA-EVOLVE-04](findings/AYA-EVOLVE-04.md): generated checks, failed promotion threshold and cross-version limits.
- [MEM-05–07](findings/MEM-05-07.md): rejected rule replacement and matched diagnostic controls.
- [MEM-08–10 and factory qualification](findings/MEM-08-10-FACTORY.md): integrated verification, supervised repair and tentative Rust references; Swan remains draft.
