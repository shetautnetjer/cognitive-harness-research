# Cognitive development pilots · December 20–22, 2026

Research archive reconciliation, December 23 UTC. This note fills a gap between earlier public retention studies, the later [adaptive-learning register](../research/adaptive-learning.md), and [Tiny Aya 07–10](TINY-AYA-10.md). It summarizes saved local experiment checkpoints. It is **not** a new experiment, independent replication, or an assertion that the prototypes were promoted. The original weights, private traces, machine paths and provider credentials are intentionally not distributed. Where the local checkpoint reports a result, that is the evidence class; this reconciliation did not rerun its training or external requests.

## Learning in weights, not merely context

| Study | Observation recorded in the checkpoint | Limitation / next check |
|---|---|---|
| AL-01 | A randomly initialized 10.3M-parameter recurrent model learned synthetic random associations. After a second block, old recall fell to 53.39% without rehearsal; full replay restored both blocks. Fresh CPU inference received only parameters and query keys. | Full replay used more examples; matched rehearsal did not establish a Boros advantage. Random association recall is not rule discovery. |
| AL-02 | A scratch recurrent model learned two supplied arithmetic rules. Boros selected 72/131 future forgetting events versus 69/131 for confidence drop and 20/131 for random in the recorded comparison. | Familiar-number interpolation, not new rule discovery. Selection recall is not causal rescue; compare actual matched rehearsal over whole unseen rule families. |

## Retention and information acquisition

| Study | Observation recorded in the checkpoint | Limitation / next check |
|---|---|---|
| BSL-01 | In a synthetic paired-view digit task, frozen clean/right/left means were 88.89/50.56/40.47%; combined OFT/fast-memory-style adaptation gave 88.89/86.34/88.69% on homogeneous small batches. Exact inverse recovered 88.89% for all. | Mixed-batch routing failed (123/327); single-image updates lost previously correct clean items. Inspired implementations, not proof of the named methods. |
| BSL-02 | On paired mixed-shift tasks, local routing moved from 44 to 56 correct out of 60 and the rule stayed at 56; a remote model moved from 51 to 40. | Wording/catalog changes affected routing, and no robust autonomous discovery was established. The mathematical checks concern finite gate behavior, not truth of the observations. |
| BSL-03 | Unpaired synthetic drift: new-case frozen mean 11.94%, adaptation 82.78%, exact inverse 91.11%. Prior old replay was retained. | Strict all-success retention failed on newly acquired fallback successes. Compare more realistic drift against exact correction. |
| BSL-04 | With supplied source contexts, bounded mathematical synthesis was selected for 144/144 affine cases. A gate rejected a same-context reversal that would lose 143/144 protected old hits. | Contexts supplied; some fallback successes on new tasks were lost. No autonomous context discovery. |
| BSL-05 | The full-history policy scored 1,536/1,536 current and 1,536/1,536 earlier replay answers with a stable cue plus reversed proxy. Recent-history selection matched current accuracy but retained zero correct earlier replay answers. | Without an identifiable current signal, the full-history policy abstained and failed retention. Keep prior evidence; do not count abstention as retained correctness. Finite Rattle/Z3/Lean checks do not prove the learning algorithm. |
| BSL-06 | 74 fixed error counters (148 bytes) reproduced full-history decisions in the tested snapshots versus 3,040 bytes of revealed pairs. Selective information purchases scored 59.07 synthetic utility points per probe vs. 50 never and 12.22 always. | Excludes code/schema, pending feedback and audit data; cannot reconstruct new features or individual events. The 16-bit counts require overflow handling. No real acquisition cost measured. |
| BSL-07 | Already in [revisable memory](../research/revisable-memory.md) and [adaptive learning](../research/adaptive-learning.md). | Fixed sufficient statistics cannot be assumed adequate for future hypotheses. |

## Specialization, independent evidence and world state

| Study | Observation recorded in the checkpoint | Limitation / next check |
|---|---|---|
| B-SPEC-01 | On 60 synthetic skill/tool/memory cases, the local Boros policy scored 43/60, nearest-example 41/60, and tested remote specialists 58–60/60. | Some confidently wrong concrete routes; local forgetting prediction roughly tied confidence drop. Bounded catalogs. |
| B-SPEC-02 | Two fixed remote specialists and the learned router each scored 56/56 on a synthetic holdout. Binding and sentinel fixtures blocked all 35 seeded failures per family. | No naturally unanimous errors or accuracy lift over fixed specialists. Two manually dispatched workers did not isolate independent evidence or learned escalation. |
| B-SPEC-03 | With identical endorsements and withheld source facts, majority missed all eight false claims in a 16-claim constructed packet. Source-aware checks resolved all 16. | Different evidence budgets. Extra reviewers saw the same controlled text; source independence and actual marginal swarm benefit not established. Exact revision checks remain mandatory. |
| B-SPEC-04 | Across 48 synthetic held-out sessions (864 actions), Ptah plus Boros scored 763; direct flags plus Ptah also scored 763. Exploratory separate workspace cache scored 796. | Inactive workspaces were frozen. Two identically wrong witnesses defeated all 516 grounded checks; caller must establish fresh independent source identity. No actual permissions exercised. |
| NEDO-01 | Learned correction 7.25% error vs. PCG 7.34% and direct solver 7.31%. Under stale observations, evidence refresh alone scored 22.24% vs. learned correction plus refresh 22.38%. | No established learned advantage over PCG; direct solve fastest for these small graphs. Synthetic observations; compare identical evidence budgets. |
| PTAH-01 / B-SPEC-05 | See the [active evidence register](../research/adaptive-learning.md) and [SDK contract](https://github.com/shetautnetjer/cognitive-sdk/blob/832569af3296c9aec5a493c3509c74ed00859972/docs/ptah.md). | Typed verification checks supplied observations and revision, not authentication, world truth or authorization. |

## Tiny Aya early checkpoints

| Study | Observation recorded in the checkpoint | Limitation / next check |
|---|---|---|
| TINY-AYA-01 | Goal 1,133/1,200, action 1,168/1,200; all 600 paired preference scenarios correct. No clarification on 600 cancellation cases; guard fixed targeted cases but mixed action accuracy fell to 1,116/1,200. | Structured numerical descriptors, not real audio/video or real user intent; same generator. |
| TINY-AYA-02 | Detachable uncertainty adapter matched rule on 4,800 explicit conflicts; full system missed all 600 indirect conflicts while direct adapter got 336/600. | A perfect route between these two outputs still has 264 misses on this cohort. New evidence or capability required; no promotion. |
| TINY-AYA-03 | On 10,000 simulated decisions, no-consult 7,490, learned router 8,322, deterministic rule 8,531. Learned routing repaired 1,097, spoiled 265. Two live synthetic packing consultations each solved 12/12; local greedy 7/12. | Numeric precomputed features, simulated costs and manually coordinated sources. Prompt comparison small; not autonomous browser or prompt learning. |
| TINY-AYA-04 | A local retrieval prototype improved from 22/40 to 28/40; paired agreement fell from 16 to 13. | Small authored examples with overlapping topic; no regional speaker validation or neural update. Test exact intent distinctions separately from style. |
| TINY-AYA-05 | Reply-only 20/40, context-only 23/40, joint 29/40, fused 35/40; both halves correct in 15/20 paired contexts. Separate crossed-attitude evaluation 8/16. | Synthetic language/register examples; no claim about AAVE or other speaker groups. Independent speaker-reviewed scenarios needed. |
| TINY-AYA-06–10 / TOPO-01 | See [adaptive-learning register](../research/adaptive-learning.md), [TOPO-01](TOPO-01.md) and [Tiny Aya 07–10](TINY-AYA-10.md). | Preserve their specific limitations; no production promotion inferred. |

## Source ownership and continuity

- [Cognitive SDK](https://github.com/shetautnetjer/cognitive-sdk/pull/4) owns native operations and Ptah; [Cognitive Harness](https://github.com/shetautnetjer/cognitive-harness/pull/5) owns integration/authority and runtime policy. Their merged revisions and CI are not equivalent to the local experimental checkpoints above.
- [LANG research map](https://github.com/shetautnetjer/LANG-01/blob/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/RESEARCH.md) owns the crystal, ADE and COG experiment lineage on review branches; do not imply branch records are merged into its main or publicly deployed. [Mathematics index](../research/mathematics-index.md) links scoped proofs and reproductions.
- Research summaries live here; operational STATUS, DECISIONS and test evidence belong to the implementation repository. Notion and memory tools can locate earlier decisions, but remembered claims need a source revision before acceptance.
- Next: review independently authored holdouts, retain negative findings, and reconcile remaining source families by stable experiment ID rather than copying transcripts.
