# ADI-SWE · Experiment 001

Measured 20 December 2026 at 01:55 UTC. The source branch contains eleven local commits after f63bbdc through 6faaa9c. See [commit sequence](commits.txt). The research export leaves that branch unpublished.

## Verification scope

A fresh Cua Firecracker fork ran the evidence checker and its planted tests from an archive of the pinned commit. The original 21 manifest conditions and 40 file hashes passed. Target state records before and after matched. The original and repeated checker suites both passed 75 cases without skips. These cases assess the evidence checker. They do not represent 75 workload trials.

Run `python3 -B findings/ADI-SWE-001/audit.py` from the repository root. It verifies the public checksums and selected recorded observations. The publication review checked preserved evidence and did not repeat the five live workloads. The full private manifest is separate from the public subset.

| Study | Measured outcome | Interpretation |
|---|---|---|
| M1 · Python ADI | 2/2 passed after staging dependencies. Branch diff spans 20 files, 4,423 additions and two deletions. | Advisory judgment branch reviewed by diff only. Separate SDK 2/2 and combined harness 4/4 overlap. OS evaluator reached 14/18 with imports configured, 17/18 with the expected path and 18/18 with synthetic Git history. |
| M2 · Guest and display | Distinct guest kernels. Desktop service unavailable. X11 terminal input and file readback succeeded. | Partial. Both saved images matched their recorded hashes during review. One guest window does not establish general desktop control or isolation. |
| M3 · Findings store | Original, reload and copied path held observations at two. Hypotheses and links grew 1→2→3, unknowns 2→4→6 and tool runs 2→2→3. | Repeated ingestion duplicates derived records in this fixture. Initial offline dependency and Python failures are preserved. |
| M4 · Swan | Rust 6/6, C++ 4/6. C4 local score and C5 header inclusion lacked direct answers. | Installed 45f4bba with guest helpers on fixture 249f7cb. R6 was name-based. C6 required manual signature review. The installation was reported 119 commits behind at measurement. |
| M5 · Patch round trip | Both staged trees matched the stored hash on review. One Cargo test passed. Protected gate passed base and head. | The ordinary development fork reached a public TCP endpoint. Offline status comes from the separate gate report. No independent offline network probe. |

## Evidence handling

The archives contain selected original log lines, counts, the frozen question sheet and reduced metadata. M1 numstat replaces filenames with row numbers. M2 omits host details and screenshots. M3 preserves the three table snapshots. M4 groups direct responses by query, omits code bodies and keeps references separate. The frozen questions matched f84ceab. The reviewer checked the pinned source lines, including the C++ declaration and definition. M5 omits the patch, endpoint address and machine-specific gate fields. Private source, filesystem inventories and full environment logs remain local.

Next checks should use a current Swan build, measure repeat-ingestion behavior on a second fixture, exercise a supported desktop service, and independently verify the offline boundary.
