# runner 1.4.0: changes from runner 1.3.1 (code hash 896b1268…0e58)

Made 2026-12-05 by Claude on the owner's instruction: "continue deep diving … extrapolating theoretically what should
give us a better picture and sharper details … Refactor it based on what you find and then rerun." Reviewed by AI only
(pending). Runners 1.0.0 to 1.3.1 are kept unchanged. New code hash: b415a7ac…2c35.

## The theory behind the additions

Near a simple crossing the two coalescing eigenvectors mix with an amplitude of the form (coupling) / (gap)
(first-order perturbation theory; Kato). The gap closes at the order m_g of g along the path. The coupling that would
keep the eigenvalue semisimple is measured by the L5 necessary-and-sufficient conditions F, which vanish at the order
m_F. So the spectral projector should blow up with pole order

    k = max(0, m_g − m_F)

This predicts every k measured in runs 4 and 5 (k = 1 at an ordinary crossing: 1 − 0; k = 0 at a u = 0 point:
1 − 1; k = 2 on the doubled curve of 4f: 2 − 0). It holds only at a simple crossing (rank B11 = 3, so some adjugate
row l_j is non-zero; the equivalence lemma). Elsewhere, for example at the node of 4e, it predicts nothing.

Two further consequences follow:
- **Direction independence.** At a smooth point, crossing the curve along any transversal direction gives the same k.
- **Leading-coefficient rank.** The coefficient of ε^−k in the Laurent expansion of P(ε) is a basis-free matrix whose
  rank counts the Jordan chains that form. For J2 + 3J1 it should be 1; for 2J2 + 2J1 it should be 2.

## New in `c26/sharp.py` (no other runner module changed)

- `path_measure(cache, τ0, θ0, a, b, sign)` computes the projector along any rational straight path
  θ = θ0 + aε, τ = τ0 + bε for the eigenvalue sign·r(ε), exactly over Q(ε)(i). It returns:
  - k and the Q(i)-rank of the leading Laurent coefficient;
  - m_g, m_F, k_pred and law_ok, for +r only, where the law applies.
  Paths on which g vanishes identically are skipped.
- `family_cache` builds A, d0, g and the four L5 condition rows once per family (by calling the existing `l5.build` and
  `l5._row_minors`).

## Driver (gen43-ladder 1.4.0)

The driver runs three paths per typed rational point:
- θ moves, +r;
- τ moves, +r;
- θ moves, −r.

It also checks two rules:
- At every point, the θ/+r value from the new route must equal the 1.3.x projector order.
- Wherever both paths are transversal (m_g = 1), the two values must agree (direction independence).

A second truth supplement (SymPy ring QQ[e] and DomainMatrix, with no pipeline code) is written and digest-logged
before any pipeline call as SUPPLEMENT2 DIGEST. Each of its quantities is matched point by point in
`paths_evaluation.json`. A new picture, `figures/k_law.png`, plots the measured k against m_g − m_F.

## Qualification added 2026-12-06 (ChatGPT run-9 review, required change 5 and 6)

- **Status of the k law.** k = max(0, m_g − m_F) at simple crossings, along the specified analytic path, is a strongly
  supported conjecture for this matrix construction. By run 9 it had 1023 paths in 11 cells (m_g, m_F) and no
  failure. It is not a theorem. A proof would need an exact local form P(ε) = N(ε)/D(ε) + H(ε) (H regular) with
  ord D = m_g and the least valuation of N's entries equal to m_F. The missing step is showing that this least
  numerator valuation equals the least valuation of the L5 conditions, and that no cancellation changes the
  leading pole.
- **Direction independence** holds for transversal (non-tangent) approaches at smooth points only; tangent approaches
  have a larger m_g and can have a larger k (runs 8 and 9).
- **Leading-coefficient rank = number of Jordan chains** is a verified property of this construction, not a general
  theorem of matrix perturbation theory.
