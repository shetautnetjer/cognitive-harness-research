# Recurrent cognitive architecture

Status: proposed research architecture, December 2026.

Aya is the integrated system of all three cognitive faculties, not System 2 alone. The harness coordinates them; the portable Cognitive SDK provides reusable operators. ADI is a separate operating system and experimental environment, not the cognitive runtime.

System 0 denotes foundational observation, representation, prediction, exact computation and correction. JEPA is a candidate learned faculty, not a synonym for System 0.

System 1 denotes adaptive judgment: uncertainty estimation, information needs, cognitive allocation and practiced policies. Decision models may advise, but cannot grant authority.

System 2 denotes deliberation: abstract reasoning, hypothesis formation, critical review and redirection of other faculties.

These are functional distinctions, not biological or consciousness claims.

## Recurrent composition

```mermaid
flowchart TD
 S[Stimulus and experience] --> C[Typed cognitive state]
 C <--> P[System 0: prediction and computation]
 C <--> D[System 1: adaptive judgment]
 C <--> R[System 2: deliberation]
 C <--> K[Knowledge and experience]
 C --> E[Independent evaluation]
 E --> Q[Reviewed candidate improvements]
 Q --> C
```

Represent explicit operations and dependencies as graphs, not hidden chain-of-thought. Typed references may carry observations, tensors, distributions, source references, exact numbers, uncertainty and provenance. Do not assume alignment of different models' latent spaces.

## Predictive retrieval

Predict information needs before or alongside deliberation. Compare lexical search, semantic retrieval, graph traversal, memory-only lookup and learned prediction. Relevance is not necessity. Prefetching may be wasteful or introduce distractors.

## Predictor-corrector cognition

A learned faculty proposes an approximate state or solution; a native operator checks or refines it against explicit constraints. Examples include numerical solvers, compiler checks and application-state verification. Correctness depends on the adequacy of the constraints and observations.

## Environment

Prefer structured application state, APIs, accessibility and events where sufficient; selectively use images and temporal perception. Compare isolated OS environments to identify whether limitations arise from kernels, application interfaces, representation or cognitive allocation. Do not assume a new OS is necessary.

