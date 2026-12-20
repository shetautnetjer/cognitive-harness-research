# GEO-01 · Retention and recovery

The archive contains the original ten scripts, environment lock, per-item correctness sets, intervention results, metrics and build or training logs. Local paths in logs were normalized. The initial Gemma wrapper error is preserved. Original file checksums are in hashes.sha256. Weight files remain local and local-artifacts.sha256 identifies the derived adapters and maps.

Run python3 -B findings/audit-pilots.py from the repo root to regenerate metrics in a temporary directory. The original summarize.py overwrites metrics.csv in its working directory. No GPU is required to check the table.

## Reading the data

Old means 100 capitals. Chem means 40 chemical symbols. New means 16 trained tags. A correct prefix counts as a hit. Lost counts original hits absent after adaptation. Restored75 counts the subset that returned at 75% adapter strength. Broken75 counts full-strength hits lost when scaling back. The same items recur across seeds. The 171/207 OFT and 0/207 LoRA comparison measures retained initial hits across matched seeds 71, 181 and 197. It does not control update size or parameter count.

## Original training layout

Use a fresh directory, Python 3.12, requirements.lock, CUDA with BF16 and a local snapshot. Set HF_HUB_OFFLINE=1. Each script takes the snapshot path, integer seed and a new output directory. The original GPU was an RTX 5070 Ti.

- Qwen/Qwen3-0.6B-Base at da87bfb608c14b7cf20ba1ce41287e8de496c0cd. Run pilot.py for 17, 29, 43 into qSEED, then sweep.py into sSEED. Run replicate.py for 71, 89, 113 into rSEED and oft.py for 71 into oft71. Run paired_oft.py and paired_replicate.py for 181 and 197 into pairedoftSEED and pairedreplicateSEED.
- google/gemma-4-E2B at 433813a669639fd7eaa83155828e9000ed357d53. Run gemma.py for 17 into g17b, then gemscale.py into gs17. Run gemrep.py for 29 and 43 into grSEED.

The publication check regenerated scores from saved observations. Training was not repeated. See the [cross-study report](../2026-12-20-retention-recursion-memory.md) for negative results and limitations.
