# Evidence checks and adaptive learning

[Research index](../README.md) · 22 December 2026

These five records cover separate experiments. We checked archived measurements against the sources below. Local artifact hashes identify the exact files reviewed. They cannot substitute for access to the underlying data. The proposed tests are future work.

## B-SPEC-05

[Boros evidence routing](https://shetautnetjer.org/research/b-spec-05) · What if both reviewers trust the same stale source?

Across 100 simulated draws on the same 2,048 cases, a witness reading the same mirror averaged 18.07 false approvals per draw. An independent reading averaged 0.31. Deferrals also fell from 554.27 to 290.34.

The independent witness had a simulated 2% bit error rate. The first draw missed no errors, but later draws exposed residual risk. These are simulated witnesses, not live agent votes.

**Proposed test** — Change the underlying record between the last check and the action. Test whether binding the action to the checked revision prevents stale approvals.

Local aggregate or manifest · `router-results.json` · SHA-256 `f7a2b70fa712237c9d3d0739aaf8bf84e58052fca4cca93564a932863bdb88e8`

The simulation used one training seed. The trial log contained 2,048 rows. Mean counts refer to repeated draws over the same cases.

## PTAH-01

[Ptah verification](https://shetautnetjer.org/research/ptah-01) · What does a verified claim authorize?

Ptah checks a typed claim against a supplied snapshot and records a verdict. All three registered tests passed in both archived builds, GCC Release and Clang with sanitizers. The harness still decides whether to authorize an action.

The verifier depends on the source of the snapshot. A passing check alone cannot establish that the snapshot is current at the moment of use.

**Proposed test** — Replace a trusted observation after verification and confirm that the harness refuses to act on the old receipt.

[Public source](https://github.com/shetautnetjer/cognitive-sdk/blob/599f07c85ab9875d7f04a472cf99f2a027f26623/docs/ptah.md)

Local aggregate or manifest · `evidence.sha256` · SHA-256 `68143c10b87c582085b680f7544aa573f452f23b94584a629045e965acf0b9eb`

Both test configurations use the same SDK. The 25 manifest entries matched. Passing tests do not prove the trustworthiness of an external source.

## BSL-07

[Boros memory retention](https://shetautnetjer.org/research/bsl-07) · When can we discard event order?

Five memory policies made 43,200 decisions across 60 synthetic archives, 48 questions per archive and three repeated prices. All 10,800 familiar-question decisions agreed with replay. The original 74 counters abstained on every novel question.

For eight-bit inputs and binary labels, counting each input and label pair preserves the error total for any deterministic binary rule on those inputs. The counts cannot tell us when an error occurred. All archives were kept.

**Proposed test** — Ask questions about event order and test whether the system reopens the archive before answering.

Local aggregate or manifest · `CHECKPOINT.md` · SHA-256 `b940f5087f4c686f42f90100ac03a37fea49c39261dcf74ea85cddd983491bee`

60 archives × 48 questions × 3 prices × 5 policies = 43,200 decisions. Twelve questions per archive were familiar. Prices repeat the same questions. All 33 manifest entries matched.

## COG-06

[Cognitive reuse](https://shetautnetjer.org/research/cog-06) · Which cache decisions survive a code change?

The profiler-only session chose the best available action on 35 of 36 challenges and produced no unsafe batches. The session with Boros retrieval and LANG checks scored 33 of 36 with one unsafe batch.

Six sessions each tested a different support strategy on a shared host. With one agent per strategy, unequal context budgets and synthetic cache wrappers, we cannot rank the strategies reliably.

**Proposed test** — Repeat each strategy with independent agents and matched budgets on unseen revisions. Keep Boros advisory during evaluation.

[Public source](https://github.com/shetautnetjer/LANG-01/blob/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/cog06/README.md)

Actions were limited to keeping, reopening or retiring a cache key. The public source links the protocol and scored submissions.

## TINY-AYA-06

[Tiny Aya intent recognition](https://shetautnetjer.org/research/tiny-aya-06) · When should a model reconsider its first interpretation?

On 60 new synthetic examples, the baseline got 42 right. The combined policy got 53 right and requested 14 simulated cues. Always requesting a cue scored 56. On 40 earlier examples, the combined policy scored 38 against the baseline’s 35.

The new models received extra supervision. Cues were generated from labels, with some irrelevant substitutions. One training seed and synthetic dialogue cannot establish real-world language understanding. Independent evaluation remains unconfirmed.

**Proposed test** — Use independently authored examples with ambiguous intent. Compare the cost of asking for clarification with the cost of changing a correct answer.

Local aggregate or manifest · `results` · SHA-256 `874149e0390ce61bd80ab8e9e3b8c83d6dbd6eb395c8489dbd6967a7c6c35411`

On the new set, 24 decisions stopped, 22 reconsidered and 14 requested cues. The combined policy corrected 11 baseline errors and spoiled zero correct answers. All 51 manifest entries matched. Ptah checked labels and stale controls, not language comprehension.
