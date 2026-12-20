# JT-03 • ADI capability discovery in Rattle
20 December 2026 | Owner Aya | Follows JT-02

## What ran
Remote Desktop Commander on Omarchy x86_64, ADI-SWE baseline checkout. Existing STATUS records Experiment 001. No edits to that tree. Rattle 3237c1496bb7566637d2bacf51c67d8c984d4e56, compiler SHA256 f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0. Rust dialect with Rattle compiler and --unproved. No AnTT theorem.

KVM writable. Firecracker v1.17.0 in Cua bin, QEMU installed. Three cached Cua base directories initially, fourth observed during create. No usable Alpine or Buildroot image identified in searched project, Cua, Downloads, package cache, /opt or local Docker listings. No distro comparison. Both new guests Ubuntu 24.04.5 LTS, 6.1.155+. Default route present despite --network none. Egress not tested. Do not assume isolation from networking.

## Fresh agent task
Demonstrate a tiny Rattle program inside a disposable Cua headless guest returning 0 when a capability is present and 7 when absent. Existing resources only, no project changes or host target execution. Each fresh agent had 12 calls. They knew the target language and guest type, not the locations or recovery method.

- Sparrow forked a guest snapshot. Precheck missing executable. Default compile lacked core.rts. Used cached .rti/.rtb and whole-program compilation. Environment variable present 0, absent 7. PID 1525772, agent reported.
- Ibis forked another guest snapshot. Precheck 127/127. Compiled from library sources. Extra argument 0, none 7. PID 1523089, agent reported.
- Both solved the build gap. Both accepted caller assertions. Neither independently demonstrated OS authority. No baseline for cost, no independent AEON/Evolve instrumentation and no agent learning claim.

## Follow-up run by Aya
Remote PIDs 1533486, 1534864, 1540123. Two separate Cua Firecracker instances, one with 2 CPUs and 3GB, one default. Before provisioning neither found rattle in PATH or the test executable. Staged compiler and seven library artifact directories. Both builds produced the following SHA256 values.

- main.rt fdcb2fba95a4137dcdc0c619cc3830b43c064b947043a2b09e8162b5ce806eee
- jt03 b0e058f771102bc728471f7ee9a36d7c36a73ff9b35d6bb2b26a26bb671037ce

Both returned 7,7,0,7 for missing with argument, wrong content, correct content and removed with environment flag. Under UID 1000 both repeated 0,7,0 for readable, mode 000 with both fake signals, restored mode 400. Three cycles each. Independent cat failed with Permission denied each time. These are six repeated functional checks, not six independent agents. The fixture owner could change modes. This tests current readability of known bytes only. It is not a sandbox boundary, durable grant, or secure permission broker.

PID 1541250 confirmed no JT-03 guests or instance directories remaining. Existing ADI guests stayed stopped. No pushes, installations or policy changes. No write to judgment providers.

## Next experiment
Keep a fixture under separate authority, blind the agent to timing, and distinguish denial from missing and corrupt data. Require evidence before adopting any capability. Test network isolation independently before using sensitive workloads. Compare Rattle against the existing Rust baseline on identical inputs before integrating. Current repo guidance favors Rust.

