# Submission: Erdős problem #230 — exact sign-polynomial L4 minima, n≤30

David Balsa <davidbp87@gmail.com>

Problem #230 is solved in the negative by Kahane's ultraflat polynomials
(1980). This is a finite partial result only, not a solution and not
prize-eligible.

For a ∈ {±1}^n, P(z)=Σ a_i z^i, ‖P‖₄⁴ = n² + 2S(a) where S is the sum of
squared aperiodic autocorrelations. Exhaustively, S_min(n) for n=2..30 is
1,1,2,2,7,3,8,12,13,5,10,6,19,15,24,32,25,29,26,26,39,47,36,36,45,37,50,
62,59, with minimiser counts and witnesses tabulated (n=13: S_min=6,
merit factor 169/12).

Prior work: these are LABS optima, known in the literature to length 66
(67–71 determined 23 December 2026); the values are an independent
reproduction, no priority claimed.

Method: C exhaustive search with global-sign symmetry; independent Python
direct-autocorrelation brute force for n≤18 agrees on minima and counts;
all witnesses rechecked; negative controls pass (logs/verify.log).

Intended repository (not yet created):
erdos-230-sign-polynomial-l4-minima. Reproduce with ./run.sh.

Novelty caveat: searches on 26 December 2026 (OEIS incl. b-files/Links;
Zenodo/DataCite; Erdős Problem a Day) located no December 2026 submission
on #230; LABS literature as above. Not a proof of priority.

Disclosure: produced with Muse Spark 1.3 (AI), authorised by David
Balsa, who did not personally check the mathematics. Not peer reviewed.
David Balsa consents to publication. Finite partial result only.

Signed: David Balsa
