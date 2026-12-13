# runner 1.7.0: changes from runner 1.6.0 (code hash 7adfa31b…874e)

Made 2026-12-05 by Claude on the owner's instruction (20:31 CT): "Examine this carefully, determine where the data can
be expanded and where it can be refined, then upgrade and rerun it." Reviewed by AI only (pending). Runners 1.0.0 to
1.6.0 are kept unchanged. New code hash: 5e00712c…dc52f.

## Where the data was thin after run 8

All law tests of run 8 tabulated by cell (m_g, m_F):

| Cell (m_g, m_F) | (1, 0) | (2, 0) | (1, inf) | (1, 1) | (2, inf) | (3, 0) | anything else |
|---|---|---|---|---|---|---|---|
| Tests | 337 | 67 | 19 | 3 | 2 | 2 | 0 |

Almost every test had a coupling that does not vanish (m_F = 0). The cases where the gap and the coupling vanish
together, where the law makes its most specific predictions, were essentially untested:
- (1, 1) had only 3 tests;
- (2, 1) → 1, (2, 2) → 0, (3, 1) → 2 and (3, 2) → 1 had none.

Points that are not simple crossings had no rule at all (6 measurements). And k was measured in at most three fixed
directions plus the tangent.

## Refinements (runner and driver)

- **(R1) The direction sweep.** At every rational sampled point, k is measured with the law along the six directions
  (0,1), (1,−1), (1,0), (1,1), (1,2), (2,1) and every tangent direction (`sharp.sweep_dirs`).
- **(R2) The law by cell.** The law is tabulated by cell (m_g, m_F) over all sweep paths of the ladder and the
  extension together (`law_coverage.json`, `figures/law_coverage.png`).
- **(R3) A branch rule at non-simple points.** Here the law's lemma (rank B11 = 3) fails. The rule predicts k as the
  largest, over the components c of g through the point, of max(0, order of c along the path − generic m_F of c)
  (`sharp.branch_pred`). It is checked as an observation, since few points qualify.

## Expansion: four more extension families (not pre-registered, findings only)

| Family | h1, p | Target cells |
|---|---|---|
| X6 | θ − τ², θ − 1/4 | u = 0 at (1/4, ±1/2): (1, 1) across, (2, 1) → k = 1 along the tangent |
| X7 | θ − τ², (θ − 1/4)² | (1, 2) and (2, 2) |
| X8 | θ² − τ³, τ | u = 0 at the cusp: (3, 1) along the tangent, (2, 1) along other directions, (2, inf) along θ |
| X9 | θ² − τ³, τ² | (3, 2) along the tangent, (2, 2) along other directions |

X6 tests the most notable prediction: k = 1 at a point where the matrix is diagonalisable (type 5J1). The projector
still blows up when the point is approached along the curve. A Jordan type at a point therefore does not fix the
behaviour nearby, which bears on uniform diagonalisability (the Kreiss condition).

## Truth

- SUPPLEMENT 5 (ladder) and part s5 of the extension supplement hold the sweep and the branch rule, built in SymPy
  only.
- The extension truth now has nine families; every listed type is re-derived by SymPy rank sequences.

All of this is digest-logged before any pipeline call.
