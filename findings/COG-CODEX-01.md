# COG-CODEX-01 · First live coding comparison

**December 23, 2026 · Local research pilot**

All four configurations repaired all four bugs after two turns. The full stack used 2,182 more reported tokens than native Codex and took 3.83 more seconds in summed session time. There is no demonstrated performance advantage in this pilot. The most informative result was a first patch that passed every primary check while failing two additional upstream cases.

## Matched results

One fresh session per task and configuration. The primary suite contained two visible and six hidden checks per task. Extra checks came from upstream test cases with small adaptations for isolated execution. Times include app-server setup, patch generation and public checks. They exclude offline context preparation and retrospective scoring. The sessions ran in pairs, so the sums are not elapsed experiment time.

| Configuration | First pass, primary | First pass, including extra checks | Final repairs | Total tokens | Cached input | Output tokens | Session sum |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · Native Codex | 4/4 | 3/4 | 4/4 | 118,087 | 77,523 | 2,980 | 64.94 s |
| B · Codex + SDK | 4/4 | 4/4 | 4/4 | 118,349 | 98,847 | 2,943 | 64.43 s |
| C · Codex + harness | 3/4 | 3/4 | 4/4 | 118,298 | 78,067 | 2,648 | 59.90 s |
| D · Full stack | 4/4 | 4/4 | 4/4 | 120,269 | 89,032 | 3,030 | 68.77 s |

Each configuration finished with 32/32 primary checks, including 24/24 hidden checks, and 16/16 additional cases. No final patch broke an original passing check. C had the lowest summed time. B had the lowest median session time at 12.07 seconds. Four paired tasks, variable prompt caching and concurrent execution are insufficient to rank speed or estimate financial savings. No dollar or energy measurement was made.

## Did the second turn help?

All four configurations changed their iterator patch on the second turn. No other task changed between turns.

- A initially passed every primary check, including the hidden tests. The new upstream cases covered a repeatable iterable that fails partway through. Reopening it could duplicate its cached prefix on indexing or materialization. A one-line change retained the active iterator and fixed both cases.
- C initially proposed an edit whose text anchor could not be applied uniquely. The broker kept the original code. Feedback on the rejected edit let C recover on its second turn.
- B and D already passed the additional cases on the first turn. Their revisions preserved those successes.

A retrospective policy that stops when the two visible tests pass and the patch applies would have used 17 of 32 turns. It would have retained all 128 primary checks but only 62 of 64 extra cases, leaving 15 of 16 repairs fully correct. Always reviewing yielded 16 of 16. This analysis used recorded prefixes, without another paid inference run. The rule was examined after the pilot and is not an independent evaluation.

| Recorded use | Two turns everywhere | Stop on visible success |
|---|---:|---:|
| Total reported tokens | 475,003 | 251,515 |
| Cached input | 343,469 | 131,053 |
| Total less cached input | 131,534 | 120,462 |
| Output tokens | 11,601 | 9,873 |

The 47.0% difference in total tokens shrinks to 8.4% after subtracting cached input. Neither is a billing estimate. A useful next test is to freeze a review rule driven by gaps in test coverage, including repeated reads, exceptions and changes to shared state, then compare it with always reviewing and stopping on green on new multi-file bugs.

## What ran

- **A** used native Codex app-server with the same two visible tests and mechanical edit feedback as all other configurations.
- **B** added actual Cognitive SDK Ptah verdicts for the parent and the first candidate's public checks. Those verdicts largely duplicate the test outcomes, so this measures a narrow use of the SDK.
- **C** added the C++ harness KnowledgeIndex and BrokerCommandProvider. The index selected one of four parent-revision documents. The broker ran a real ephemeral Codex thread. The target document had a descriptive title prepared from the task, so retrieval was assisted.
- **D** additionally used the frozen EVOLVE-ULTRA-04 Boros model to rank related files from historical source metadata. A bounded excerpt from the selected file and a review instruction conditional on public results were added. This repurposed an import-change model for investigation. The selected context could be irrelevant. Both turns were still mandatory, and no specialist swarm or online training was involved.

All 16 sessions used GPT-6.1 Terra, medium reasoning, Codex CLI 0.179.0, separate temporary directories, distinct ephemeral thread IDs and no inherited conversation. Shell tools, web search, plugins, subagents, memory, hooks and connected services were disabled for this run. Each session had two turns, 120 seconds, 48,000 reported tokens, 20,000 UTF-8 prompt bytes per turn and 12,000 reply bytes per turn. Usage-event checks enforce acceptance, so these are not prepaid token reservations. Every session finished within limits. The four configurations were rotated through task order. Fresh sessions can still share provider-side prefix caching.

## Task provenance

Each task used the parent of the linked public fix. Solvers received a source excerpt or module and returned structured replacements. Candidates were tested separately in local network-isolated processes. The full upstream package suites were not run. Coverage and Celery used extracted functions or classes. Scrapy used the parser module with an unrelated authentication dependency stubbed. Neither public availability nor fresh sessions rule out model pretraining exposure.

| Upstream reference | Bug | Extra checks |
|---|---|---:|
| [coverage.py · 9a048371](https://github.com/nedbat/coveragepy/commit/9a048371c41fa879dabab7404ab347f191da89fd) | Human sorting of Unicode filenames | 5 |
| [Celery · 75ca8cc](https://github.com/celery/celery/commit/75ca8ccf5aa6976e437ae8e0ecfbb51d516385b1) | Stale heap entries after reinsertion | 4 |
| [Scrapy · a0951524](https://github.com/scrapy/scrapy/commit/a0951524990e4c43b1b4e8a3783942a0ad95ce7f) | Literal dollar signs and quoting in curl data | 3 |
| [Celery · 6b3b7cb](https://github.com/celery/celery/commit/6b3b7cbaf99a5386583c0cbcf4497845c753ae34) | Lazy iteration after a source exception | 4 |

## Evidence and decision

The original revision of every task failed a hidden primary check and an extra case. Every upstream fix passed. First and second patches were reconstructed from saved responses. Ptah returned 331 verified, 22 refuted and 2 deferred verdicts across 355 primary receipts. The refutations include intentionally broken inputs, an unsuccessful first attempt and a negative control. Stale and conflicting controls deferred. The native verifier checks agreement with recorded outcomes. The executed tests supply the evidence, and untested behavior remains unknown.

A second offline run matched the primary results, diffs and additional test results. All five native harness and SDK tests passed. No prior checkpoint was changed. No model was promoted and no implementation patch was published. This is an aggregate report of the completed pilot; original session outputs and checkpoints remain private.

The next comparison should use unresolved dependencies across files, similar names across versions, and independent execution tests. Hold model, tools, time and tokens fixed. Count false confidence and failures as well as solved tasks. Evaluate the review policy on withheld bugs before adopting it.
