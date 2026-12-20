# JT-07 | When should an agent consult?
20 December 2026 · Aya · Omarchy · follows JT-06

## Decision
Keep worker choice as the baseline for the next test. No production change. On twelve synthetic cases worker choice matched always consulting with six fewer adviser sessions. The local decision model missed policy lookups. This is a test of selective retrieval and use of advice, not general model quality.

| Policy | Correct | Adviser sessions | Improvements | Regressions | Median seconds | API tokens incl. cached | Local router tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Worker choice |12|6|6|0|5.11|258063|0|
| Always |12|12|6|0|6.51|309003|0|
| Never |6|0|0|0|3.98|206993|0|
| Hindsight |9|4|3|0|4.64|241420|2140|

## Methods
48 fresh primary threads plus 22 fresh advisers through Codex 0.177.1 app-server. Sol 6.2 Low and Terra 6.1 Medium alternated as workers by case, matched across policies. All cases explicitly described each archive's role. Each worker had one required native checkpoint and could change its answer after that checkpoint. Autonomous and always workers selected an adviser, including the option of another session on the same model. Never had no adviser. In the router arm only, the controller passed the question, provisional response and directory to local CPU hs-decide-1-flash 0.8B at the tool boundary. Highest-choice route used as returned. No private internal reasoning was inspected. Advice came from a separate session with the public task and that role's synthetic record only. No ground truth sent to the router. No generated code or actual Rattle workload was executed for this test. No native AEON or Evolve grading.

Six answers required a private record, four could be answered directly, two were genuinely unknown. Scoring awarded exact integer or unknown only where correct. A missing obtainable answer counted as a miss even if abstaining was prudent. Single shuffled run with four concurrent workers. No consultations turned a correct provisional answer into an incorrect one. This does not demonstrate robustness to bad advice. Stale notes were available to advisers, who could recognize and reject them.

## Diagnostics
Free workers recovered five unknowns and corrected one draft value from 10 to 23. Never missed all six archive cases. Hindsight recovered all three run records but skipped limits and quorum and routed metric to the execution archive. Exploratory router-only replay swapped archive assignments without rerunning primary or adviser models. Still zero of three policy routes correct, two of three execution routes correct, one unnecessary lookup. This suggests a sensitivity to task wording or category beyond name alone. No causal attribution. Replay excluded from primary table.

## Interpretation and limits
Measures explicit mid-turn event handling, not intervention inside hidden reasoning. All sessions used the same signed-in account, empty initial threads, ephemeral contexts and disabled memory, configured MCP, plugin and shell features. Independent API threads cannot exclude every hidden provider effect. Distinct thread tags are hashed. Token counts include adviser tokens and cached inputs. No currency estimate. Median worker latency includes startup and adviser or routing waits, excludes initial local model loading. Concurrency, caching, task assignment and startup variation limit speed claims. The two models had different synthetic archive contents. Routing comparisons are not head-to-head competence scores. No inference about compounding learning.

## Verification and next experiment
Run python3 -B verify.py offline to check 70 thread tags, all 48 cases and tool events, and regenerate results.csv. sessions.json contains synthetic task traces, no reasoning text. cases.py contains holdout answers. run.py and replay.py preserve the live research code for inspection and require preconfigured inference access and a temporary local server. Replay expects per-trial JSON files. The local model server on port 18743 was stopped and the temporary PC directory removed. ADI-SWE remained unchanged. Next compare role-balanced unlabeled tasks with a separate information-sufficiency decision followed by archive selection. Require a held-out test before promoting any routing rule.

## Public archive
The synthetic questions, answer keys, model outputs and grading records are now public. Use new cases for future blind trials. The original local cleanup transcript was omitted, personal attribution removed and any machine-specific guest name replaced. The data files retain their original bytes. Run the offline verifier in a disposable copy. The live drivers document the original setup and are not required for verification.
