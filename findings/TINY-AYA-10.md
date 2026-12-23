# Tiny Aya 10 · Investigating regressions missed by the previous suite

December 22, 2026. Synthetic pilot. At the same budget of 108 investigations, a learned detector located 83 upcoming bursts and a recent-disagreement ranking located 73. At their original thresholds the disagreement rule found more bursts. Keep the detector advisory.

## What changed

We reconstructed the 480 cases and five targeted checks of Tiny Aya 09. Four deliberately faulty variants passed all 485 checks. The SQL variant discarded customer ID zero. The graph variant compressed distinct destination IDs into one byte. The rounding variant wrapped large results to signed bytes. The intent variant missed uppercase commands. Inputs exercised SQLite, Relate Cypher with Python postprocessing, decimal rounding and a controlled two-clause grammar. These are injected application defects.

Each of 400 independent windows contained eight observations and eight subsequent cases. Seed 1011 sampled 100 windows per domain. The same fault state and exposure rate applied to each pair. The detector received noisy shadow disagreement, the simulated noise rate and expected exposure. A burst meant at least two errors in the subsequent eight cases. There were 131 bursts and 161 faulty windows.

The new regressor used 8192 synthetic training windows, seed 1010, 64 epochs and 16 hidden units. The training target was an active fault with exposure above 0.15. The test measured realized bursts. The earlier regressor used a fixed healthy history and recent agreement. The recent rule triggered on three or more disagreements. Thresholds were 0.50 for the new score and below 0.75 for the earlier reliability score.

| Policy | Investigations | Bursts found | Missed | Alerts on healthy windows |
|---|---:|---:|---:|---:|
| Never | 0 | 0 | 131 | 0 |
| Always | 400 | 131 | 0 | 239 |
| Recent disagreements | 204 | 110 | 21 | 77 |
| Earlier regressor O | 204 | 110 | 21 | 77 |
| New regressor P | 108 | 83 | 48 | 20 |

The equal-budget comparison was retrospective, with ties broken by input order. The learned detector had additional inputs. No statistical superiority or transfer to production is established.

## Repairs and retention

The alert set included 88 faulty windows across all four families. One Astra request described the four symptoms and offered bounded repair choices. Local code implemented the alternatives. Ptah compared outputs with fixture labels. The faulty variants failed all 256 targeted holdout cases. The selected variants passed all 256 and retained 485 earlier answers. A deliberately regressed candidate failed 64 checks. All 100 stale controls deferred. The isolated registry returned to its original bytes. A separate replay preserved 21,536 prior routing decisions.

The challenge generator and the symptom descriptions were supplied by the experimenter. Inputs were resampled from small pools and may repeat. The held-out seed 1013 used the same fault families as the diagnostic seed 1012. This evaluates constrained selection. It does not establish autonomous bug discovery or arbitrary code repair. The next test should hide the noise rate, vary the fault family and evaluate a continuous stream with measured investigation costs.

## Earlier checkpoints

- **07**. Across 10,000 reused simulated cases the acquisition specialist requested help 4,468 times versus 5,399 for the earlier router. Harmful reversals declined from 265 to 193. The rule still led on mean utility. Graph predictions tied the majority baseline at 19/32.
- **08**. A cost-aware extension specialist matched the price rule across 768 scenarios but missed five of 1,652 finer non-tied price comparisons. Costs were simulated.
- **09**. In 384 lifecycle scenarios the learned selector made 53 incorrect item decisions versus 17 for recent probes. After adding checks for known faults both had 4,464 correct and 144 abstentions. This motivated testing failures that passed those checks.

These are aggregate lab notes. No private traces, model weights or independent replication are included. Related code is in [SDK PR 4](https://github.com/shetautnetjer/cognitive-sdk/pull/4) and [harness PR 5](https://github.com/shetautnetjer/cognitive-harness/pull/5).
