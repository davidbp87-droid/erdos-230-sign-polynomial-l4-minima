# Adversarial review — #230
- Symmetry: fixing a_{n-1}=+1 and doubling counts is exact (global flip).
  Python brute force n≤18 without symmetry confirms counts.
- Pruning trap found and avoided: breaking when partial S equals the
  incumbent would miscount ties; code breaks only on S>best. (An early
  pilot with the >= break gave inflated counts and was discarded.)
- ‖P‖₄⁴=n²+2S: standard Parseval/autocorrelation identity; merit=n²/(2S).
- Prior work: LABS optima known to 66, 67–71 Dec 2026 — values are a
  reproduction; README/SUBMISSION say so. No novelty claim for counts.
- Negative controls: all-plus vector not minimal; tampered S rejected.
- Residual risk: n=19..30 rely on C exhaustiveness + witness recheck.
