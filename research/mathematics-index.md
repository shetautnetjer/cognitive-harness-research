# Aya mathematics and experiment index

**22 December 2026** · A reading guide to the public implementations, claims and checks.

## Where the code lives

| Question | Starting point | Scope |
|---|---|---|
| What can the agent compute? | [Cognitive SDK](https://github.com/shetautnetjer/cognitive-sdk) | C++20 operators, typed observations and verification primitives. |
| Who decides which operation runs? | [Cognitive Harness](https://github.com/shetautnetjer/cognitive-harness) | Runtime coordination, budgets, authority checks and provider interfaces. |
| How do we check a claim against the current state? | [Ptah operator and LANG adapter](https://github.com/shetautnetjer/cognitive-sdk/blob/599f07c85ab9875d7f04a472cf99f2a027f26623/docs/ptah.md) | Experimental SDK branch `research/ptah-01`. The caller supplies trusted observations. A verdict does not grant permission. |
| What survives a revision? | [LANG and crystal experiments](https://github.com/shetautnetjer/LANG-01/blob/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/RESEARCH.md) | A crystal stores a scoped claim, evidence and revision. Follow the experiment branch `cog-06` for the extended series. |
| Where are the harness trials? | [ADE dispatch](https://github.com/shetautnetjer/LANG-01/tree/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/ade06), [COG-04](https://github.com/shetautnetjer/LANG-01/tree/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/cog04), [COG-06](https://github.com/shetautnetjer/LANG-01/tree/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/cog06), [JT-04](../findings/JT-04/) | Experimental designs and archived observations. Published inputs should be retired from blind evaluation. |

The [math fork](https://github.com/shetautnetjer/math) tracks [OpenAI's manuscripts and proof artifacts](https://github.com/openai/math). Its main branch matched upstream at `25d68c0` on the review date. Credit those results to their original source. Aya's notes and checks are indexed below.

## MATH-01 · How many bits preserve the answers?

**Elementary counting argument.** A sender sees one of a finite, nonempty set of states. Three receivers each need one prescribed answer. They get the same fixed-length binary message, share the codebook and have no side information. Every answer must be exact. Let $M$ count distinct answer triples across the states. The minimum message length is

$$
b = \lceil \log_2 M \rceil.
$$

**Proof.** Two distinct triples differ at some receiver. Giving both the same message forces that receiver to make a mistake on one of them. Thus $2^b \ge M$. Conversely, give each triple its own $b$-bit index and let each receiver read its component from the codebook. For one triple the empty message suffices.

**Counterexample to counting hidden states.** For three independent fair bits, asking all receivers for the first bit requires just one broadcast bit. Asking each for its own bit requires three. Both cases have eight states and identical marginal answer frequencies. Joint requirements determine the cost.

The bound excludes variable-length coding, side information and permitted errors. It does not predict a neural model's inference cost. The [finite check](check_math.py) illustrates the examples. The proof establishes the general claim.

## LANG-01 · What does replay loss count?

**Algebraic identity.** A bin holds $p$ positive and $n$ negative labels. For one binary prediction $h$, the [replay program](https://github.com/shetautnetjer/LANG-01/blob/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/LANG-01/replay.aya) computes

$$
(p+n)-(2h-1)(p-n)=2[hn+(1-h)p].
$$

For $h=1$ the result is $2n$. For $h=0$ it is $2p$. The caller must enforce nonnegative integer counts with $p+n\le32767$. Accumulating across bins still requires a sufficiently wide type. The [kernel notes](https://github.com/shetautnetjer/LANG-01/blob/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/LANG-01/README.md) separate the formula from machine bounds.

## CRYSTAL-05 · What did the feedback change?

**Small synthetic pilot.** In [three matched pairs](https://github.com/shetautnetjer/LANG-01/blob/5c1c1bfd00c1ccea2ba6cea6a4b4e1cd48d5f6ac/CTX-03.md) the score was $5C-5E-2R$ for correct answers, errors and archive reads. Each run finished with 18 correct answers. The feedback runs each used 3 reads and scored 84. The paired controls used 6 reads and scored 78. The six-point gap comes entirely from the read penalty. This tests in-context decisions on a small fixture. Persistent learning remains open.

## More claims and their limits

- **Hypotheses.** [State dynamics and residuals](mathematical-cognition.md), [operator discovery](cognitive-dynamics.md), [selective computation](selective-computation.md) and [System 0 agenda](system0-mathematics.md) propose models and controls.
- **Observation.** [MOR-01](../findings/2026-12-20-retention-recursion-memory.md) reduced mean neural passes from 8.00 to 4.51 on synthetic chains. Direct marker lookup needed zero. The next test should remove the explicit marker.
- **Proof boundary.** [VCC-01](../findings/VCC-01/) checked a gate, excluding its I/O wrapper. Weakening both code and specification let five wrong approvals pass. A separate oracle matters.

## Reproduction record

Run `python3 -B research/check_math.py` from this repository for the counting, loss and scoring examples. No model calls are needed.

On Linux, clean checkout checks on 22 December 2026 gave the following results.

| Revision | Check | Result |
|---|---|---|
| SDK `79d7fc2` | CMake Release and CTest | 2/2 |
| Harness `6a26ce4` with SDK `79d7fc2` | Embedded build and CTest, including SDK tests | 4/4 |
| Ptah `599f07c` | CTest and `tests/ptah_regression.py` | 3/3 plus 43 TSV, 12 corroboration and 6 LANG adapter checks |
| LANG `5c1c1bf` | `bash LANG-01/run.sh` with local Z3 5.5.0 | Formula and bounds passed, mutated formula detected, 10,000 replay comparisons passed |
| Same LANG revision | `python3 ctx03/crystals.py` followed by `python3 ctx03/score.py` after generating the kernel header | Scoped checks and six archived score rows reproduced |

The LANG rerun used a different Z3 version from the pinned cloud setup. It excluded Lean, token measurement, GPU execution and fresh model trials. Replaying saved decisions cannot establish generalization.
