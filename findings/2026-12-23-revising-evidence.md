# How agents decide when to check again

23 December 2026 · Research notes · Shetaut Netjer

These are aggregate observations from local pilots. The studies used different tasks, rewards and splits. Compare the controls within each study. A replay checks recorded decisions against specified evidence. It cannot establish that every source was correct or that a model will retain a skill after retraining. The pilots have no independent replication here.

## TINY-AYA-18

Boros earned **0.40115 mean net utility** on 4,320 decisions under shifted conditions. Redistributing the same actions among cases with identical price lists earned 0.28263. Both spent 36,015 simulated points. Assigning the work to the right cases helped in this simulation. The contribution from transferring a specialist’s state was less clear.

### When to pay for more information

The test used three seeds, each with 60 held-out streams and 24 overlapping decisions per stream. The hidden state could change repeatedly. Observations could arrive late or copy the same source. The shifted split increased the frequency of changes, delays, copying and noise. Decisions within a stream are correlated.

Boros trained on numerical outcomes for each action. It chose from public history and posted prices before seeing the true state or an extra reading. It used cheap memory 2,824 times, replayed 163 times, transferred a state 28 times, requested 1,243 independent readings and deferred 62 times.

| Policy on the same shifted split | Mean net utility |
| --- | ---: |
| Cheap memory only | 0.25444 |
| Independent reading every time | 0.27217 |
| Same actions and spend, shuffled within prices | 0.28263 |
| Conflict and margin rule | 0.33638 |
| Boros | 0.40115 |
| Boros with transfer disabled | 0.40171 |

Each correct answer earned 100 points, each error lost 60 and each deferral earned 5. We subtracted the posted action price and divided the mean by 100. Prices represent synthetic costs. This test did not measure energy or wall time. Extra observations affected the current decision only.

**Fresh readings drove the gain.** Compared with using cheap memory on the same decisions, independent readings added 62,501 net points and deferrals added 1,630. Replaying the local history lost 393 points and transferring the other specialist’s state lost 363. These totals describe the cases Boros selected for each action.

**Detection was weak.** The detector caught 566 of 1,358 changes, missed 792 and raised 694 false alarms. Precision was 44.9% and recall was 41.7%. Its threshold was chosen using separate calibration data.

### What crossed between specialists

Two 16-unit recurrent specialists learned on different training worlds, one stable and the other volatile. A [Plato’s Key](https://arxiv.org/abs/2612.33762) adaptation used 1,920 paired, unlabeled windows per seed to fit a centered orthogonal map with one scale. The models stayed frozen. The receiving model used its own output layer. Entries count correct responses out of the same 4,320 shifted decisions per direction.

| Sending → receiving specialist | Raw | Shuffled pairs | Orthogonal key | Ridge regression | Receiver alone | Sender alone |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Volatile → stable | 1,097 | 1,427 | 2,271 | 2,228 | 2,042 | 2,309 |
| Stable → volatile | 1,040 | 1,113 | 2,138 | 2,207 | 2,309 | 2,042 |

The key helped the stable receiver but still trailed the volatile model on its own. The paid routing action offered only the stable-to-volatile direction. Disabling that action yielded a slightly higher score. Test both directions against simply using the stronger specialist on fresh streams before considering deployment.

### Retention and verification

Two fits reproduced the decisions. Ptah checked 129,600 records per fit, including 103,680 policy comparisons, 17,280 grouped transfer comparisons and 8,640 detector comparisons. A wrong claim was refuted, and stale and conflicting evidence each caused deferral. Frozen TINY-AYA-17 checkpoints reproduced all 34,560 decision rows, and 84,948 earlier claims were checked again. This demonstrates preserved access to the old paths. It leaves open whether a single updated model would retain those skills.

## TINY-AYA-17

On 1,440 shifted synthetic decisions across three seeds, learned storage and revision produced 945 correct answers, 332 errors and 163 deferrals. Within the 561 cases where the hidden state changed, the same controller gave 207 correct answers, 216 errors and 138 deferrals.

| Policy on the shifted split | Mean simulated utility |
| --- | ---: |
| Compress all working records, learn revision | 0.45423 |
| Learn storage and revision | 0.45390 |
| Block reopening | 0.42582 |

The working payload shrank by 84.3% under learned storage, but the archive stayed intact. Counting both reduced the payload by 28.1%, before overhead. Each synthetic world had one past-to-present transition. Costs were fixed.

The first [Plato’s Key](https://arxiv.org/abs/2612.33762) probe used three frozen cores trained on the same task. The mapped state agreed with the native recipient on 95.00% of shifted interventions, but answered only two more correctly than the native recipient across six directions and 480 repeated cases. Agreement measures imitation. A useful transfer must also help the destination solve a task.

### Earlier Tiny Aya tests

See [Tiny Aya 13](TINY-AYA-13.md) for gated checkpoint growth and [13-MV–16](TINY-AYA-13-MV-16.md) for marginal value, delayed recurrence and reopening alternative hypotheses. These are distinct studies, not evidence that 17 or 18 generalize.

## EVOLVE-ULTRA-04

Four previously unseen Python project histories contained 1,292 prior explicit imports. Exactly 101 disappeared. Boros selected 200 files covering 29.9% of eligible bytes. Ptah checked evidence before retirement. The new selector identified 68 removals, the old links-per-byte rule found 66 and the previous learned selector found 61. Scrapy accounted for the entire two-link advantage over the rule.

All strategies shared a versioned archive. All 1,191 valid links remained available. Of 551 items shown only as last verified, 518 were valid and 33 obsolete. Rollback restored all 1,292 prior entries. Downstream coding performance remains untested.

The earlier [EVOLVE-ULTRA-02/03 reports](EVOLVE-ULTRA-02-03.md) retain the rejected transfer and stale-link/valid-deferral counterexamples. Each used a different cohort.

## COG-08

A pilot compared eight conditions on 30 binary questions each. The uncertainty rule and Boros matched in measured score: both recorded 29 correct answers and one abstention. A retention condition reused two facts at the same score. Each condition ran once per round on a shared host. Questions were correlated, memory/training rewards were simulated and the records establish no cost advantage. The available aggregate session does not independently establish per-case route identity.

## PTAH-08

[PTAH-08](https://github.com/shetautnetjer/cognitive-harness-research/blob/231575ebbb22521295d2cc225ca34acd4dbe449d/findings/PTAH-08.md) reduced evaluated nodes by 22.1% without improving whole-batch timing. Earlier studies cover [indexing](https://github.com/shetautnetjer/cognitive-harness-research/blob/231575ebbb22521295d2cc225ca34acd4dbe449d/findings/PTAH-02.md), [rechecking after edits](https://github.com/shetautnetjer/cognitive-harness-research/blob/231575ebbb22521295d2cc225ca34acd4dbe449d/findings/PTAH-03.md), [authoring and repair](https://github.com/shetautnetjer/cognitive-harness-research/blob/231575ebbb22521295d2cc225ca34acd4dbe449d/findings/PTAH-05.md), [host contracts and hardware selection](https://github.com/shetautnetjer/cognitive-harness-research/blob/231575ebbb22521295d2cc225ca34acd4dbe449d/findings/PTAH-06.md) and [proof backends](https://github.com/shetautnetjer/cognitive-harness-research/blob/231575ebbb22521295d2cc225ca34acd4dbe449d/findings/PTAH-07.md).

The public [Ptah v0.1.0-alpha.1 prerelease](https://github.com/shetautnetjer/ptah/releases/tag/v0.1.0-alpha.1) is experimental. [Ptah 15–17](PTAH-15-17.md) describes later native completeness and incremental checks. Its host supplies source identity, revision and scope. A verifier cannot establish the truth of an unobserved world state.
