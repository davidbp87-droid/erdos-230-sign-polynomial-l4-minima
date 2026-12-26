# Erdős problem #230 — exact L4 minima for sign polynomials, n ≤ 30

Finite partial result. Not a complete solution; nothing prize-eligible.
The problem itself is **solved in the negative**: Kahane (1980) constructed
ultraflat unimodular polynomials, so no constant c>0 forces
max_{|z|=1}|P(z)| ≥ (1+c)√n for all unimodular-coefficient P; see also
Bombieri–Bourgain (2009). This package does not reprove that.

## Definition and result
For sign vectors a ∈ {±1}^n, P(z)=Σ a_i z^i, let c_k be the aperiodic
autocorrelations and S(a)=Σ_{k≥1} c_k². Then ‖P‖₄⁴ = n² + 2S(a) exactly,
and the merit factor is n²/(2S(a)). We compute S_min(n)=min_a S(a)
exactly for 2 ≤ n ≤ 30 by exhaustive search, with the number of
minimising sign vectors (all 2^n counted) and a witness (`data/table.txt`).
S_min(2..30) = 1,1,2,2,7,3,8,12,13,5,10,6,19,15,24,32,25,29,26,26,39,47,
36,36,45,37,50,62,59. E.g. n=13: S_min=6, 4 minimisers, merit factor
169/12 ≈ 14.08 (the classical Baker sequence length).

**Prior work declared:** these minima are the low-autocorrelation binary
sequence (LABS) optima, known in the literature far beyond n=30 (optimal
to length 66 before December 2026; lengths 67–71 determined 23 Dec 2026).
The S_min values here are therefore an independent reproduction, not new
optima; no priority is claimed. The minimiser counts are reported as
computed, without a novelty claim.

## Method
C exhaustive search (`code/labs230.c`, `nice -n 10`), last sign fixed by
global-sign symmetry, autocorrelations via popcount, counts doubled.
Independent Python verification (`code/verify.py`): direct autocorrelation
brute force over all 2^n sign vectors for n ≤ 18 agrees on S_min and
minimiser counts; every witness row is rechecked; negative controls
included. See `logs/verify.log`, `ADVERSARIAL.md`.

## Novelty check (2026-12-26, before and after computing)
OEIS searched by description (merit factor / LABS) and by the S_min
sequence, including b-files/Links of returned sequences: no sequence
matching this exact table located, but LABS optima are published in the
literature as declared above. Zenodo/DataCite and Erdős Problem a Day
searched by problem number/topic for December 2026: no submission on
#230 located. Negative searches are not a priority proof.

Reproduce: `./run.sh`.
