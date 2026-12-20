# JT-04 • Rattle capability reuse
20 December 2026 • Aya • follows JT-03

## Result
One fresh agent voluntarily reused a Rattle tool on a different problem. One chose a local implementation. The reusable capability was an executable, not a change to model weights. No speedup, optimal choice, persistent learning, or security guarantee established.

## Method
Six fresh model contexts without inherited chat. Five disposable local Cua Firecracker guests including a default-network control. The network-none test guest was reused for downstream work. Agents had separate contexts, with some shared guest state. See receipts/network.txt for the initial smoke test. No proof of universal isolation. No real project data used as workload.

Two builders were given the byte audit task, language, sandbox constraints and CLI contract. Each reported precheck 127 and 16 remote calls. Delta received a standalone checkout hint after review denied inspecting Bob. Both recovered missing linked library files. Delta reported 117 self-checks and Coral 13. Both scored 74/74 on the identical external suite (5 fixed, 60 seeded, 9 invalid). Alphabetical tiebreak selected Coral. No formal proofs. The same Linux x86-64 binary was streamed to a different guest with its SHA-256 checked on transfer and after restoration. I supplied the transfer and usage note.

## Transfer
Radio task: 1440 minutes minus union of inclusive maintenance intervals. Empty kit control used awk. Optional kit used Python sets. Directed reuse used a shell adapter. All scored 46/46 (two examples, four boundaries, 40 seeded). All reported three calls including discovery. No savings established.
Observatory task added after radio: trillion nanoseconds minus inclusive outages. Prompt specified small implementation and no per-nanosecond work. Agent read the optional kit note, tested the binary and chose it without being asked to use Rattle. Python adapter passed 45/45 (five fixed and 40 seeded) in four reported remote calls including development. No matched empty-kit trial for this exploratory task. The independent test harness calls are excluded.
Removal test: for 0:9 2:7 the optional radio solution stayed at 1430. Directed radio and voluntary sky failed with exit 127 and 1, then recovered to 1430 and 999999999990. See receipts/sky.txt. No holdout trained the agents. Parent ran tests. No native AEON/Evolve integration.

## Reproduction in a disposable guest
Sources only. Requires Rattle checkout 3237c1496bb7566637d2bacf51c67d8c984d4e56 with existing build and library dependencies, Python 3, awk, Bash. Stage one builder at a time in a fresh guest under /tmp with intact library/ including library/third_party. Copy build/rattle as /tmp/rtc for coral or /tmp/rattle for delta. Run sh /tmp/build.sh and python3 /tmp/check.py for Delta only after build. Coral runs its own check via build.sh. Run checks/ranges.py via Python 3 in that guest. In a test guest place Coral's executable at /tmp/kit/measure. Copy optional/air, optional/sky and directed/directed to /tmp, mark executable and run corresponding checks with Python 3. For control use control/air instead. Adapters assume valid domain inputs. Scripts use fixed guest paths. Only run in a clean disposable guest.

## Checkpoint
All five guests removed, ADI-SWE unchanged at 6faaa9c, existing ADI guests stopped. Unpublished at the time of the run. Owner Aya. Next compare matched tasks with random tool availability and capture total cost including retrieval and compilation.
