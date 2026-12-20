# MEM-02 · When a local skill router should ask for help
20 December 2026 · Offline evaluation with live provider calls. No deployment.

A local classifier trained on two skills cannot name a third. At a 0.65 cutoff, accepting confident local “none” answers lost five of twelve new-skill cases. Forwarding every “none” to Jev recovered those five at the cost of eight more calls in replay.

| Method | Familiar /12 | Unseen /12 | No activation /12 | Total /36 |
|---|---:|---:|---:|---:|
| Cognitum automatic | 0 | 0 | 12 | 12 |
| Accept first suggestion | 8 | 0 | 11 | 19 |
| Frozen MEM-01 classifier | 12 | 0 | 8 | 20 |
| Jev 1.14.0 | 10 | 12 | 12 | 34 |
| BGE-M3 top two then Jev | 10 | 12 | 12 | 34 |
| Local with Jev fallback, replay | 11 | 12 | 12 | 35 |

## Design and interpretation

The [MEM-01 extension](../MEM-01-skill-discovery/) trained only on S, P and N. J means checking code intelligence against a JetBrains IDE and O means desktop customization. Unseen means absent from local classifier training. Cognitum had only S and P registered. Jev received all four descriptions or the two nearest by normalized embedding similarity, plus N and A. Catalog coverage differs, so the totals compare configurations. They cannot establish an intrinsic model ranking.

Six synthetic requests per class, one author. N denotes clear ordinary work. A denotes a request needing clarification. The primary metric accepts either response for both groups. Requiring the correct distinction gave Jev 33/36 and the hybrid 34/36. Both asked for clarification on a parameter count. Jev missed a Rust project setup at 0.96 confidence and an OFT comparison. The hybrid recovered only the latter. Applying a blanket 0.80 Jev confidence cutoff reduced primary accuracy to 33/36.

Cognitum Assist used auto mode with execution disabled. Jev received only the synthetic request and procedure choices. The prompt asked which procedure was needed, with N for clear out-of-scope requests and A for insufficient information. The shortlist kept all 24 positives. Median elapsed times were 5.30 ms local, 172.3 ms full Jev and 170.75 ms shortlisted Jev excluding retrieval. The hybrid accepted local S/P at probability ≥0.65, otherwise using saved full Jev decisions on 26/36 requests. The 10 avoided calls are a simulation. The confident-N comparison was exploratory. No end-to-end hybrid speedup was measured.

## Verify

From repository root run `python3 -B findings/MEM-02/audit.py`. In each new directory run `sha256sum -c SHA256SUMS`. Both scores.csv files use one-based protocol order and 1 for correct. Provider columns contain evaluation flags only. Raw hosted responses, credentials, private memories and machine paths are excluded. The audit recomputes group counts and fallback decisions from saved evidence. It makes no provider calls.

To refit, use disposable copies of both directories as siblings. Use the [original dependency versions](../MEM-01/requirements.lock), CUDA and a local BAAI/bge-m3 snapshot at hf/models--BAAI--bge-m3/snapshots/5617a9f61b028005a4858fdac845db406aefb181 alongside those directories. Set HF_HUB_OFFLINE=1 and OMP_NUM_THREADS=4. Run train.py inside MEM-01-skill-discovery and then local.py inside MEM-02. These overwrite outputs in the copies. An isolated refit reproduced all local choices, shortlist rankings and cutoff decisions. Timings vary.

Before considering deployment, independently label fresh requests, equalize available catalogs, add overlapping skills and measure live fallback cost and false activations. Keep hosted decisions evaluation-only.
