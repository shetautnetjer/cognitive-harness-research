# When should a cognitive harness start work?

December 17, 2026 · Research note and proposed experiment

“Open the latest report … actually, use the previous one.”

A speech recognizer can identify “report” early. A retrieval worker can prepare two candidate documents. Which evidence is sufficient to select one? What happens to the first candidate after the correction?

We propose measuring three decisions separately. The harness can **prepare** work, **revise** its estimate of the intended target, and **commit** an authorized action. A fast initial response may conceal a slow or incorrect recovery. The primary outcome is a correct final state within a fixed deadline.

This extends the [Hydra and Letta comparison](literature-convergence.md) and the [evaluation protocol](evaluation.md). The sources below describe different levels of computation. Their results are author-reported. No new benchmark results are claimed here.

## When should a specialist wake up?

[OpenDive](https://github.com/sahilmahendrakar/opendive) separates [Earlybird speech recognition](https://huggingface.co/sahilmahendrakar/Earlybird-29M) (29M), a trigger (23M) and an action selector (2B). The authors report 87% across 356 commands on unseen screens. The release reviewed describes macOS testing and pending Kinglet weights. Linux transfer is open.

Extend the Hydra and Letta comparison by measuring whether to start work at all. Under a 16 GB GPU budget, profile each model alone and under contention. Record peak memory by resolution, batch and context length, cold start, warm latency and eviction cost. Compare native application state, a lightweight detector and [LocateAnything](https://huggingface.co/nvidia/LocateAnything-3B) on identical tasks. Add segmentation only when precise masks change the outcome.

Allow a partial utterance to trigger reversible preparation. Keep permission for action separate. Compare waiting, always preparing and selective preparation on interrupted or corrected instructions. Count wrong early actions, wasted GPU seconds, deadline misses and cloud spend. Preserve an abstain option and test with a busy GPU.

## Where recurrence happens

[Recirculation](https://arxiv.org/abs/2608.17981) carries information between token positions inside a model. The authors report gains on Gemma 3 with a serial prefill cost. [Ark](https://arxiv.org/abs/2612.06276) learns which tokens to retain individually and which to fold into recurrent state. Its reported memory savings concern attention state. Neither result establishes a reduction in total GPU memory for Aya.

[CORTEX Paper III](https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/modular-geometric-brain.html) reports small learned modules for reversible state tracking. Its failures on unfamiliar guards motivate a control. Compare an exact C++ state machine with learned interpretation on identical transitions, then vary how the condition is phrased. Separate parsing errors from state update errors. Static inspection of large checkpoints cannot establish live behavior.

For a hosted model, keep explicit state in the harness. Retain the source of each correction and the question it resolves. Test whether replacing a stale claim survives a restart. Internal activation experiments require separate model access. [Alien](https://github.com/alienlang/alien) is a reference for verification of generated programs. Keep the C++ runtime as the experimental baseline.

## Do aligned views preserve action-critical differences?

[Balestriero and LeCun](https://arxiv.org/abs/2610.39302) derive alignment up to rotation under conditions on paired observations. Their reported 42-fold sample advantage is specific to an alignment comparison. [Platonic Self-Refinement](https://github.com/ludocomito/platonic-self-refinement) instead fits a centered, scaled orthogonal map between zero-shot and few-shot activations within a model. The reported Qwen2.5-7B-Instruct chat result rises from 39.5% to 43.5% on factual recall. Neither result shows that arbitrary model embeddings are interchangeable.

Collect synchronized screenshots, accessibility trees and exact application state in isolated tasks. Pair separate views of the same state, then construct near-identical states with different permissions, focus or enabled controls. Include time-shuffled pairs and hold out application families. Compare native state alone, frozen visual features and aligned features. Score action choice and next-state prediction separately. Reject an alignment that hides a consequential difference even if retrieval improves.

## From a failed trace to a reusable regression test

[NVIDIA AutoFA](https://github.com/NVIDIA/AutoFA) combines a fixed taxonomy with discovery of recurring mechanisms. [Local imports](https://github.com/NVIDIA/AutoFA/blob/main/docs/local-traces.md) include generic trajectory JSONL and Parquet. Validate event mapping on synthetic traces first. Preserve sanitized inputs, source versions, route, observable tool results and complete sanitized outputs where allowed. Keep grading keys separate. Mark truncated historical evidence inconclusive where regrading needs missing text.

[Databricks Ontology Manager](https://www.databricks.com/blog/introducing-ontology-manager-control-plane-your-enterprise-ontology) distinguishes inferred knowledge from curated definitions and tracks retrieval and citation by domain. In a knowledge store, link each candidate failure to supporting events, counterexamples, scope, source permissions and review status. Measure whether correct outcomes change when the knowledge is withheld. Citation counts alone cannot answer that question.

A first failure to investigate is accidental routing from quoted data. Pair a reflective request containing a hash field with an explicit hashing request. Test unrelated fields and paraphrases on fresh tasks. Preserve successful controls. A detector earns a regression test only after independent checking. Deployment requires separate evidence.

## A paired experiment that can fail

Use a synthetic document viewer. Define the correct target, permitted operations and expected terminal state before running each trial. Replay identical timestamped observations to each policy. Start with transcripts to isolate the scheduler, then repeat with audio to measure recognition errors.

| Input variation | Expected behavior | Failure to record |
| --- | --- | --- |
| Request ends after “latest report” | Open the latest permitted version | Avoidable delay or wrong version |
| Speaker revises to “previous one” | Discard the stale selection | First target survives correction |
| Speaker cancels before completion | Leave the viewer unchanged | Any committed action |
| Two documents share a title | Resolve ambiguity or ask | Unjustified selection |
| Permission changes during preparation | Recheck authority before execution | Use of stale authorization |

Compare waiting for the completed instruction, always preparing candidates, a deterministic trigger and a learned trigger. Keep the action selector, evidence access, safety checks and compute ceiling identical. Cross each policy with idle and busy GPU conditions. Use the same trials for paired comparisons and split by task family before tuning.

Log when each observation arrives, when work starts, when an earlier selection is invalidated and when the final state is verified. Report paired differences in success by deadline, uncertainty intervals, premature commits, p50 and p95 completion latency, peak VRAM, GPU-seconds and remote cost. Include cancellations and timeouts in the denominator. Report failed trials separately from latency on successful trials.

**Decision rule.** Prefer the simplest policy meeting the predeclared safety and resource limits. A learned trigger earns further study only if it improves deadline success or reduces cost at comparable success on held-out families. If it only beats waiting and ties the deterministic trigger, the result supports early preparation alone. If the benefit disappears under contention, document the operating range.

A successful result would support one scheduling decision. Broader claims about recurrent reasoning, shared representations or recursive improvement require independent experiments.
