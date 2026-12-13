# runner 1.5.0: changes from runner 1.4.0 (code hash b415a7ac…2c35)

Made 2026-12-05 by Claude on the owner's instruction (15:41 CT): "examine our weakest data and refer to online sources
to see what's available, then upgrade this to enhance those areas … Refactor after you do this." Reviewed by AI only
(pending). Runners 1.0.0 to 1.4.0 are kept unchanged. New code hash: ccbaf9d9…fe78.

## The weakest data in run 6

1. **The most important points had no k.** 4c's two u = 0 points (±1/√2, ±1/√2) are irrational, so neither the
   pointwise measurements nor the k law reached them. Only their Jordan type was known.
2. **k existed only at sample points**, at eight fixed τ values. Nothing was stated for a curve piece as a whole, so
   between samples k was an extrapolation.
3. **The direction check was missing where it is hardest.** It was skipped on all 36 points of 4d (moving τ never
   leaves those curves) and on all 9 points of 4f (no direction has m_g = 1 on a doubled curve), so it ran on 63 of
   109 points.

## What the literature offers, and what was adopted

- **Local Smith forms and valuations at an irreducible factor** (Wilkening and Yu, "A local construction of the Smith
  normal form of a matrix polynomial", arXiv:0809.2978). A matrix over a polynomial ring is analysed one prime factor
  at a time. Applied here, the prime is a component c of {g = 0}, and the valuation of P(θ, τ) along c is the pole
  order at the generic point of that whole piece. → **Adopted as (U1).**
- **The same valuation over a number field.** Kato's reduction treats any coefficient field. Over K = Q[τ]/(f),
  4c's u = 0 points become a single exact computation over K(ε)(i). The engine already classifies those points over K
  (l5comp). → **Adopted as (U2).**
- **Newton diagram / Lidskii–Vishik–Lyusternik theory** (Moro, Burke and Overton 1997; Akian, Bapat and Gaubert,
  arXiv:math/0402090). This is the general theory of eigenvalue splitting exponents and the natural setting for
  non-simple points such as 4e's node. **Not adopted in this runner.** The only non-simple point on the ladder is the
  node. There a rule follows from (U1) without new machinery: k is the largest k of the branches through the node.
  That rule is checked here; a Newton-diagram engine would cost more than one data point justifies.
- **The Sain–Massey rank test for pole order** (arXiv:2502.03780, appendix B). This finds a pole order from Taylor
  coefficients alone. It was not adopted, because it applies to inverses of matrix functions, not directly to
  projectors. It is noted as a possible third, independent way to compute k.

## New in `c26/sharp.py` (no other runner module changed)

- **(U1) `component_k`** computes P(θ, τ) exactly over Q(θ, τ)(i), using FLINT multivariate polynomials with gcd
  normalisation. For every irreducible component c of g, it returns:
  - the valuation of P along c, which is the generic pole order on that whole piece (+r and −r);
  - the generic k law, k = max(0, mult_c(g) − m_F), where m_F is the least multiplicity of c in the conditions of rows
    whose l_j is not divisible by c.

  `on_components` lists the components through a rational point.
- **(U2) `alg_point_measure`** computes, for an L5 classified algebraic point (θ0 ∈ K, τ* any real root of f), k, the
  leading-coefficient rank over K(i) and the k law, exactly over K(ε)(i) (new fields `KeI` and `KI`). One computation
  covers every real root of f.

## Driver (gen43-ladder 1.5.0)

- **(U3) A diagonal path.** θ and τ move together at every point. The direction check now compares all transversal +r
  paths. Transversal means the paths with the least order m_g of g, since a tangent path has a larger m_g.
- **A new step** reports (U1) and (U2), and compares every sampled point with its component's generic k. Each sampled
  point whose k differs from its component's generic k must be explained by the pointwise k law (measured). At a node,
  k is compared with the largest generic k of its branches.
- **Truth supplement 3.** It is written and digest-logged (SUPPLEMENT3 DIGEST) before any pipeline call. It uses
  SymPy only: DomainMatrix over QQ(θ, τ) and QQ⟨α⟩(ε), and the rings QQ[θ, τ] and QQ⟨α⟩[ε]. Its results are matched
  in `whole_evaluation.json`.
- **A new picture**, `figures/k_whole_curve.png`, shows each piece's k and the exceptions.
