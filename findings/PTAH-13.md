# PTAH-13 — Revision-bound debugger evidence

2026-12-23 UTC. Owner Aya; maintainer acceptance pending. Reproducible owned-fixture spike in [Ptah draft #3](https://github.com/shetautnetjer/ptah/pull/3), initial e056139b08045fd393e2e744bdbdf7d35a6271ce, reviewed privacy follow-up 661958b9e9eb823adc59c5b7bc913a15f5e850b3, stacked on PTAH-12 acffc64d003176496cdee5c0c11310cc2833bf76. No production code merge, live process attachment or arbitrary third-party binary inspection.

## Experiment

An owned C++ unsigned saturating subtraction function was compiled with GCC 16.2, debug symbols, O0, non-PIE, two revisions with cap 255 vs 127. Installed GDB 18.1 batch mode with auto-load and debuginfod disabled observed the two input values and local result at a source breakpoint before normal process exit. Independent standalone executions matched each GDB observation, and a Python reference specified the expected cap. Ten fixed boundary inputs were tested for each revision. Actual Zword decompile with debug info and types disabled used the artifact identity returned by the CLI, full response, and bound the JSON digest. Local function analysis, IR and graph reported complete; whole binary index was partial, and Zword incorrectly inferred uint64 return width instead of uint32. Ghidra 12.1.4 headless independently rendered both bounds and uint32 return using the existing debug metadata. The two tools were not given symmetric debug information, so this does not compare their quality. Ghidra output was manually inspected, not accepted as a formal proof.

## Measured results

| Control | Result |
| --- | --- |
| Current GDB vs standalone and reference | 20/20 native Ptah verified |
| Wrong predicted output | 20/20 native Ptah refuted |
| Earlier revision replay on current head | 10/10 deferred, including 5 same-valued cases |
| Modified log, typed value, static digest, binary digest, arguments | 5/5 deferred |
| Identical capture replay | 20/20 same receipt |
| Two artifact revisions | 10/10 distinct receipts |
| Compromised collector rewrites log and value, recomputes its hash | False acceptance reproduced; explicitly not solved |

Four clean captures including the public runner replay after independent review preserved the counts. Reviewer recommended refusing output directories inside Git worktrees; implemented guard and verified exit 2 without creating a capture directory, then reran successfully externally. Hosted CI verifies Ptah baseline and C++23 but not the installed third-party debugger tools. Debugger logs contain process-specific values; identical capture replay is stable, not new process identity. The exact final runner binary digests were 7615533e4e8e1d57f5c7db4d01d6ad36aa4992b227540dc034a02ff2c3d2d27a and 89814aa9787754779b40655e549050620eac384fcdb08fdcfd86ac9786eb5848. Source/tool and capture context, binary/static hashes, function and args feed the PTAH-12 native binder. Freshness is relative to the trusted controlled builder revision; no independent authentication of a live process or an entire repository state. Zword infers semantics; a hash provides identity not truth. A forged self-consistent capture is a retained counterexample, not a security success. Actual installed tools, owned fixtures, isolated capture; raw logs and binaries kept private.

## Next capability

Keep Zword/Ghidra as hypothesis generators, GDB as an observation producer, Ptah as typed verification and revision evidence, and Orca as coordination. Promote only after source-authenticated capture identity, exact ABI claims, transformed/optimized builds, an independently specified hidden fixture family and separate evaluation of wrong acceptance, stale rejection, incomplete coverage and time-to-diagnosis. An independently qualified instruction lifter and Rattle proof adapter are different tasks. No Orca, IDE, CUDA or production deployment in this pilot; no claim of general decompiler correctness or speedup.
