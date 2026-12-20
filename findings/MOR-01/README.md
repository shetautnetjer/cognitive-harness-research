# MOR-01 · Adaptive stopping on synthetic chains

Original CPU runs used the GEO-01 environment. In an empty directory with the supplied scripts and dependencies, run python3 toy.py then python3 compact.py. They write checkpoints and replace results in the working directory. The three small checkpoints can be regenerated. Their original digests are in local-artifacts.sha256.

Results contain counts for 4,096 chains per seed and depth cap. The timing rows give seed, method, correct count, mean neural passes and median milliseconds per batch across six runs after two warmups. The compact experiment uses separate eight-position batches. The valid class is explicitly marked. Direct lookup is the fastest control.

The replay folder preserves a separate CPU repeat during publication. All three checkpoint hashes and dense results matched. Compact predictions matched in aggregate accuracy and mean passes. Timings vary. Run python3 -B findings/audit-pilots.py from the repo root for offline checks.
