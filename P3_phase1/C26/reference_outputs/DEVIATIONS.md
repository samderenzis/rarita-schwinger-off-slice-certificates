# C26 runner: deviations from pre-registration v3 (recorded as they happen)

## D1 (2026-12-01 07:49 CT, before M3b was run)
- **Pre-registered:** M3 (one entry of A10 changed by +1) must be caught; "13/13 caught".
- **What happened:** at the host (certified B36 point, tau = 1/20), M3 is an *equivalent mutant*. The coupling row c
  stays nonzero, so the ranks [12,8,7,7], the Jordan type J2+3J1 and rank K = 1 are all unchanged. No correct
  checker can catch a mutant whose output is identical. 12 of the 13 mutants were caught, and none was missed.
- **Owner instruction (07:49 CT, verbatim):** "Do whatever is proper".
- **Action, specified here before running:** M3 stays in the record as EQUIVALENT. A non-equivalent companion,
  **M3b**, is added. At the same host, the block-II rows are changed so that the resonant coupling vanishes exactly.
  - Let l be the left null vector of A11 - r (E2 field), and k the first index with l_k != 0.
  - Replace A10 by A10 - e_k (l A10)/l_k, and A12 by A12 - e_k (l A12)/l_k. Then l A10 = 0 and l A12 = 0, so c = 0.

  By L3, the host's type must change to 5J1 (ranks [12,7,7]).
- **M3b counts as caught iff** E2's mutated rank sequence differs from E1's unmutated one AND from the certified
  ranks [12,8,7,7] (X1). Calibration passes only if M3b is caught and no mutant is missed.
- **Also recorded:** two code bugs, found and fixed during calibration, before any new GEN43 point was computed.
  1. AEval.interval() returns an Iv object; it was unpacked as a pair. The run crashed after M1.
  2. A tuple was compared with a list in the extra consistency check "B20 g = Qhat(r)". The check falsely failed
     at every point.

  Neither bug changed any mutant's verdict. Both fixes are in this runner version.
- 07:50 CT: the pass condition first used 13 instead of 14 (with M3b there are 14 mutants) and printed a false STOP; corrected. The mutant verdicts were unchanged.
- 07:51 CT, anchors stage: E1 crashed at the B36 tau = 11/100 anchor. qi() used sympy.nsimplify on exact Gaussian rationals, and nsimplify can return radical guesses. It now converts exactly with no heuristics (as_real_imag + Rational), and the rotation-ratio check uses simplify instead of nsimplify. The other four anchors had already matched their certificates in E1 and E2; the anchors stage is re-run in full.
- 07:55 CT, after the grid: E1 gained a SymPy fallback field (used only if python-flint cannot be imported, e.g. no Windows wheel for Python 3.14). It was tested by re-running the anchors with C26_NO_FLINT=1: identical results. All stages were then re-run from scratch with the final code into a clean folder; these are the reported pilot outputs.

## L5 notes (2026-12-01 08:51 CT)
- L5 was not in runner 1.0.0. It was added as stage `l5` in runner 1.1.0, after the grid and the owner's re-run
  (digest c9631626... reproduced on the 9900X, 08:39 CT). The grid digest is unchanged in 1.1.0.
- **Code bug found while building L5, before any L5 result was used:** the real-root lister dropped roots whose
  SymPy isolating interval touched the boundary tau = +-1. A known point exposed it: the slice node at tau = 1/10
  was missing from the m_Q >= 2 list. Now intervals are refined until they lie strictly inside or outside (-1, 1).
  A test exercised 6 polynomials, including rational roots, roots at +-1 and outside roots.
- **Finding at the m_Q >= 2 points (X5 made no prediction):** the 8 real "triple crossings" of paper 2
  (eps* = +-10.13298, +-10.39692) have type J3+3J1 (ranks [12,8,7,6,6]).
  - EXACT: computed over the field K(theta)(i), with K of degree 20.
  - L3b: predicts the same type (N_D != 0, N_D K != 0).
  - NUM: confirmed by the E1 model through an independent numerical path (slopes 3,1,1,1 at all 8 points).

## Optional strengthening of review item A (2026-12-01 09:49 CT, owner instruction "go optional first")
- New in runner 1.3.0: the L5 candidate generation is reproduced independently.
  - Tools: SymPy plus Python Fractions; no FLINT and no code shared with the L5 engine.
  - Method: per row, two seeded random combinations of the 48 conditions; exact resultants by evaluation and
    interpolation (degree 238, bound 240, extra-point check); H_j = their gcd.
  - Every real root in (-1, 1) lies on a settled candidate factor: L5 GENERATION CHECK PASS.
  - Tamper test: hiding tau = 0 made all 4 rows fail, as required.
- The grid, L5 and evidence digests are unchanged.
