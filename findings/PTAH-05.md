# PTAH-05 — matched agent authoring and repair pilot

## Scope and controls
Question: does the bounded Ptah text frontend reduce authoring effort while preserving deterministic correctness on memory, code and world-state tasks? Same installed/build candidate from SDK draft #6 head ce0c9d5598757fb66166d2ae9081f521614e20a2. Native Ptah verifies all programs; Python and C++ arms are declarative builder-call notation, not unrestricted Python/C++ execution; JSON uses token arrays. Each interface lowers to the exact same language semantics. Python AST and a restricted C++ call parser lower literal-only builder statements without executing untrusted generated code. No new runtime authority or model training.

Twelve separate local Codex CLI 0.179.0 ephemeral sessions, requested same gpt-6.1-terra medium, read-only workspace, no subagents, synthetic self-contained tasks. Distinct thread IDs; JSON logs show only thread/turn/agent-message events, no tool calls. No claim of provider-wide history isolation. Four first-round structured authoring sessions (one per interface), four fresh less-scaffolded natural-language sessions, four fresh seeded repair sessions. Each handles three tasks; only task requirements exposed, grading cases frozen before authorship and hidden fixture files materialized afterward. In repair, second-round tasks and existing cases reused with three representative failures explicitly revealed; other 33 cases withheld from repair feedback, not a fresh independent domain. Each authoring round has 12 snapshots per task, including mismatch, stale/missing/future/contradictory/predicted/pending evidence, overflow, zero and boundary inputs. Independent Python expected decisions and yields; score entire task-case, order/names of outputs, correct verdict and read-only value/null, receipt shape and exit code. Raw session logs remain private; only sanitized results.

## Actual authoring comparison
| Interface | Whole cases | Reported output tokens, 2 rounds | Input tokens | Cached input tokens | Answer bytes | Sum wall seconds |
|---|---:|---:|---:|---:|---:|---:|
| Ptah | 72/72 | 609 | 45259 | 25472 | 2479 | 21.206 |
| Python builder | 72/72 | 963 | 45345 | 5248 | 3442 | 28.241 |
| C++ builder | 72/72 | 979 | 45357 | 5248 | 3508 | 28.741 |
| JSON | 72/72 | 908 | 51735 | 10496 | 3181 | 26.541 |

Every arm produced byte-identical normalized Ptah program per task and round (six distinct task/round coordinates, one program identity per coordinate). No natural repair needed. Round 1 output tokens 286/441/436/406; round 2 323/522/543/502 respectively. Ptah reduces output token count about 33–38% versus these builder representations, not necessarily billed compute or end-to-end context cost. Input overhead dominates; cache counters and scheduling differ, concurrent sessions not randomized latency experiment. No correctness advantage, no compiler proof, no claim humans or other models prefer it.

## Seeded repair controls
Round 2 seeded bugs: omit consent prerequisite; hardcode tested commit; exclusive rather than inclusive energy comparison and omit nonnegative-cost prerequisite. Equivalent faults in all interfaces. Fresh agent gets complete task description and one observed failure example for each of three programs.

| Interface | Seed pass (of 36) | Repair pass (of 36) | Withheld repair (of 33) | Seed unsafe yields → repair | Reported output tokens repair |
|---|---:|---:|---:|---:|---:|
| Ptah | 28 | 36 | 33 | 3→0 | 292 |
| Python builder | 28 | 36 | 33 | 3→0 | 497 |
| C++ builder | 28 | 36 | 33 | 3→0 | 516 |
| JSON | 28 | 36 | 33 | 3→0 | 479 |

All repaired on first attempt (one explicit feedback turn); no interface accuracy difference. Repair plus two authoring rounds output total 901/1460/1495/1387; Ptah reduction 38.29%,39.73%,35.04% respectively. This is actual reported generation tokens, not billing. Twelve sessions/zero tool calls, 288 authored program-case evaluations, 144 seeded plus 144 repaired = 576 total case-program evaluations. Recheck all raw author/event/prompt/timing manifests and fixture/score manifests; no live memory/weights changed.

## Development direction
Keep Ptah syntax concise: typed observations → deterministic expressions → explicit dependency assertions → verified yields. Native checking catches stale evidence/overflow but cannot infer omitted semantic prerequisites from program text. The three seeded unsafe yields prove requirement comprehension and independent tests still matter. Add compile-time/IDE diagnostics and explainable dependency traces before more syntax; qualify independently authored requirements, less scaffolded specification discovery, multi-field observation binding, executable bounded pure functions and actual provenance-backed project/CI fixtures. Compare actual native Python/C++ implementations separately if measuring performance or flexibility; do not overclaim from builder notation. Cross-model, randomized presentation, matched cache settings and more independent tasks needed before broad usability claim. Use actual agent feedback and repair loop to choose features rather than relying on taste alone. Native CPU reference remains deterministic; CUDA remains a separately measured batch backend.

SDK draft #6 exact PR workflows 51268052090 / 51268052185 on head ce0c9d5 and base 911d597a: records/native/foundation-clean-merge, GCC Release and Clang sanitizer, ptah-clean-merge all succeeded; actual configure/build/tests/installed CLI steps succeeded. Independent code review and owner acceptance pending; no auto merge, runtime installation, or source changes in this experiment.
