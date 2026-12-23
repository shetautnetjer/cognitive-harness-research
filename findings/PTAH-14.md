# PTAH-14 — Authenticated witnesses and one-use challenges

2026-12-23 UTC. Owner Aya; maintainer acceptance. Follow-up to PTAH-13 compromised-collector counterexample. Controlled source and optional build/CI in [Ptah draft #4](https://github.com/shetautnetjer/ptah/pull/4) initial 32f0c404ccea22f88d6743693c24e6104640be68, reviewed follow-up 1b5d54a903acaa0fecf7ba473f3c610de545091b, stacked on #3 661958b9e9eb823adc59c5b7bc913a15f5e850b3. No production service or promotion.

## Prototype
Separate cryptographic signer identity, evidence agreement, revision freshness and one-use acceptance. Optional C++20 gate verifies exact canonical role/nonce/artifact/revision/input/output/capture digest messages using two distinct pinned Ed25519 keys and OpenSSL EVP one-shot verification ([official API](https://docs.openssl.org/3.3/man7/EVP_SIGNATURE-ED25519/)). It requires authenticated agreement before native typed Ptah verification. Trusted coordinator issues random 128-bit challenge and deadline, pins artifact head and claim, and consumes terminal verdict/receipt atomically in SQLite. Same durable ledger is necessary; native gate itself is stateless. Coordinator checks deadline both before and after native validation. No new default core dependency or installed target. Optional hosted workflow checks signed controls, not the external local debugger/sandbox.

## Reproduced local measurements
Four owned x86-64 Linux GCC binaries, O0 and O2 at saturation limits 255/127, sixteen stratified boundary/random inputs per build. GDB18.1 captured three uint32 argument registers at actual function entry, then separate standalone execution and reference expression checked each value. OpenSSL4.1.1 disposable role keys signed each capture. Native gate and durable challenge controls:

| Test | Result |
| --- | --- |
| Signed observations agreeing with correct claim | 32/32 verified |
| Signed observations disagreeing with wrong claim | 32/32 refuted |
| Same terminal challenge replay | 64/64 deferred |
| Eight simultaneous valid submissions of one challenge | 1 verified, 7 deferred |
| Wrong key, swapped roles, duplicate key, modified signed message, signed trailing data, truncated signature | All deferred |
| Two rogue keys; attempt to supply caller pin override through coordinator | Deferred; interface rejects override |
| Trusted host intentionally configures low-level gate with rogue pins | False acceptance reproduced; host configuration is trusted |
| Validly signed disagreement by one lying collector | Deferred |
| Expired, different challenge, stale unconsumed head | All deferred |
| Both authorized role signers fabricate same result | False acceptance reproduced; not resolved |

Native CMake GCC/OpenMP existing 6/6, Clang ASan/UBSan existing 5/5, separate signed control suite passed under sanitizer. Optional gate not installed or part of protected required check list. Several actual external reruns preserved result counts. Independent review caught that the first coordinator prototype exposed caller-selected pins. Removed that argument, reran the full live and sanitizer controls, and retained both the rogue-pair rejected case and the trusted-host wrong-pin accepted counterexample. Local bubblewrap child with only runtime, public exported synthetic evidence and scratch could not read test keys or ledger, could not modify read-only export, and its modified copy with old signature was refused by native gate.

## Boundary and next step
Signing proves message identity relative to pinned keys, not capture truth. Both logical collectors and coordinator use the same OS account in this experiment. Bubblewrap isolates a specifically restricted child, not arbitrary unrestricted agents under the same account. No proof of source-to-binary compilation, privileged attestation, hardware security, universal debugger correctness, clock integrity or rollback-resistant ledger. An attacker controlling both authorized signers or trusted coordinator can still lie. No exactly-once delivery claim after crash; consume and store receipt before returning, with terminal state retained. Separate capture principals and protected keys/ledger, independently authenticated source/runtime identity and trusted head acquisition remain deployment requirements. Ptah can gate knowledge and world-state claims; authorization remains separate. No raw captures, keys, private paths or binaries in Git.
