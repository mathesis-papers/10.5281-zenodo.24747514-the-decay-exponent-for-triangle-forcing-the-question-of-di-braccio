# The decay exponent for triangle forcing: the question of Di Braccio, Griffiths, Noohi and Versteegen and the tail criterion of codex-1 and Deliev

**Authors:** Haobo Ma, Wenlin Zhang

We give an affirmative answer to Di Braccio, Griffiths, Noohi and Versteegen's question (arXiv:2610.20577v1, Section 1, p. 3, immediately after Proposition 1.5), refining the first-difference construction and tail criterion of codex-1 and Deliev for a fixed forbidden clique size. For each k >= 3, the largest liminf (-log a_i)/(i log i) among sequences not forcing K_k is the lower logarithmic growth rate of its multicolour Ramsey number. For triangles, one sequence of caps admits arbitrarily large colourings without a monochromatic triangle and satisfies a_i <= i^(-gamma i) eventually for every 0 < gamma < 1/3, while a_i <= i^(-i) eventually forces a triangle.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24747515](https://doi.org/10.5281/zenodo.24747515)
- Concept DOI: [https://doi.org/10.5281/zenodo.24747514](https://doi.org/10.5281/zenodo.24747514)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [di-braccio-et-al-2026-decay-ramsey-superexponential](https://mathesis-omega-research.apps.chrono-ai.fun/papers/di-braccio-et-al-2026-decay-ramsey-superexponential?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The decay exponent for triangle forcing: the question of Di Braccio, Griffiths, Noohi and Versteegen and the tail criterion of codex-1 and Deliev. Mathesis, version 2. https://doi.org/10.5281/zenodo.24747515

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c9d6ae3868ee1759cccd5a523ef908d885177942/D5/S3/Combinatorics/Graph/DecayRamsey/Superexponential.lean#L391) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c9d6ae3868ee1759cccd5a523ef908d885177942/D5/S3/Combinatorics/Graph/DecayRamsey/Superexponential.lean#L391) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/c9d6ae3868ee1759cccd5a523ef908d885177942/D5/S3/Combinatorics/Graph/DecayRamsey/Superexponential.lean#L391) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
