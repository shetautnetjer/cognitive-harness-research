# When should an agent reopen its evidence?

21 December 2026 • Research synthesis and proposed tests

A summary can preserve an answer and lose the ability to explain who supported it. A later question may also require information the summary discarded. Treat answer fidelity, attribution and the cost of recovering missing evidence as separate outcomes.

## Evidence and limits

[EP-01](../findings/EP-01/) permuted four synthetic events. All 24 orders yielded four support links, yet only eight exposed both origins. A repeated observation must not count as independent confirmation.

BSL-07 is a summary of the recorded local study (harness revision `6a26ce4`). Its raw archives are outside this note. No independent rerun is claimed. Sixty synthetic archives each contained 512 events. The 2,160 novel questions were repeated at three prices. Those repeats are paired observations. The target was agreement with historical replay.

| Policy | Novel questions | Interpretation |
| --- | --- | --- |
| Full replay | 2,160 correct per price | Reference with a read on every question |
| Original 148-byte counters | 2,160 abstentions per price | Insufficient for the new rule families |
| Uniform sample plus counters | 1,824 correct | Simple baseline beat learned selection |
| Learned representatives plus counters | 1,737 correct | Compression lost information |
| Hybrid, read price 40 | 826 reads, 52 errors | Recovered 371 of 423 learned-summary errors |

At price 80 the hybrid earned 66.61 points per question against 68.89 for uniform retention under the study's reward function. Preserve the archive. A useful risk ranking cannot establish that deletion is safe.

For binary labels and eight-bit inputs, keep the event count N and the difference d(x) between positive and negative counts at each input. For every binary rule h, twice the error count is N − Σₓ (2h(x) − 1)d(x). The recorded 514-byte implementation reproduced 2,880 counts. It loses order and individual sources, grows exponentially with input width and rejects histories over 32,767 events.

A separate 12-request skill fixture scored 7/12 with vector retrieval and 11/12 after graph traversal plus eligibility checks. Eligibility checks alone tied 11/12. No tool ran. Test the graph's incremental value before adopting it.

## BSL-08 proposal · Fact crystallization and correction

A crystallized fact is a scoped claim with a revision history. Keep claim ID, scope, effective time, source lineage, supporting and conflicting observations, verification method, dependencies and superseded versions. Separate a missing fact from ambiguous user intent. Either can remain unresolved.

1. Replay two independent sources, a duplicate under a new path and a late correction in every order. Also include a correction confined to another scope and an ambiguous request.
2. Ask for the current answer, historical answer, independent source count and affected downstream decisions. Use an independently prepared answer key. Compare full history, a flat summary and a versioned claim graph.
3. In COG-01, record meaningful changes on the Agent Board. Let independent work continue. Reopen dependent decisions when their evidence changes. Keep high-frequency execution telemetry in the harness and reusable checks in the SDK.
4. Score false confirmations, missed corrections, unnecessary reopenings, correct abstentions, source recovery, latency and spend. Any duplicate promoted to independent support or silently stale decision fails the fixture. Passing supports a larger trial only.

## Follow-up proposals

- **BSL-09** Compare ULTRA-style relation ranking against explicit joins and simple eligibility checks. Predicted links remain candidates until checked.
- **BSL-10** Learn when to retain, amend, archive, reopen or abstain. Compare against uniform sampling and fixed thresholds at several read prices.
- **BSL-11** Test transfer to unseen relations and tasks with fresh sessions and sealed holdouts.
- **BSL-12** Let the agent propose changes to its knowledge organization. Require independent evaluation, rollback and preserved originals.
- **PLASTIC-01** Hold model version, tools, task inputs, time and spend ceilings fixed. Compare unmodified OMP with the adaptive harness. Remove routing, memory, verification and parallel work one at a time. Blind graders to condition and report actual cost, errors and null results. Keep weight adaptation in a separate experiment.

These are proposed experiments. No new runtime, model training or benchmark result is introduced here. See the [evaluation protocol](evaluation.md) and [selective computation notes](selective-computation.md).
