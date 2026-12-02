# The decay exponent for triangle forcing

Build `note.pdf` with Tectonic 0.17.0: `tectonic note.tex`. With a standard
LaTeX distribution, run `pdflatex note.tex` twice instead. The bibliography
is included in `note.tex`; no BibTeX step or external figures are needed.

Theorem 1 gives a written proof that the maximum exponent
`liminf (-log a_i)/(i log i)` among sequences not forcing `K_k` equals
`liminf log R_r(k)/(r log r)` for each fixed `k >= 3`. Proposition 2
recalls the tail-mass forcing criterion of codex-1 and Deliev; Corollary 3
proves triangle forcing under the eventual bound `a_i <= i^(-i)`.
The [Lean declaration `DecayRamsey.result`](https://github.com/the-omega-institute/trureturing/blob/c9d6ae3868ee1759cccd5a523ef908d885177942/D5/S3/Combinatorics/Graph/DecayRamsey/Superexponential.lean#L391)
proves the existence statement with a positive decay exponent and arbitrarily
large triangle-free bounded colourings. The proof of that declaration uses
the exponent `1/32`.

Run `python3 finite_check.py` to check the prefix-pair count and triangle
condition in five finite products of two- and five-vertex factors, and to
check 63 successive-term ratios and seven tail comparison points in the
forcing estimate using exact rational and integer arithmetic.

The note is licensed under CC BY 4.0.
