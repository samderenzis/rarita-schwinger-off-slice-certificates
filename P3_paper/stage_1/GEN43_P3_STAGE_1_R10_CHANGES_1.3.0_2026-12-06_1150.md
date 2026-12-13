# runner 1.3.0: changes from runner 1.2.0 (code hash 3f1c485b…2396)

Made 2026-12-05 by Claude on the owner's instruction (12:14 CT): "Examine online and find out what similar data other
programs collect that can help enhance our pictures even further … Then rerun and refactor." Reviewed by AI only
(pending). Runners 1.0.0, 1.1.0 and 1.2.0 are kept unchanged.

## Sources the additions follow

- **Kato's analytic perturbation theory.** Exceptional points are the parameter values at which eigenvalues and spectral
  projectors stop being single-valued holomorphic functions.
- **The Kreiss matrix theorem.** Strong hyperbolicity requires uniform diagonalisability: a bounded condition number of
  the eigenbasis.
- **Abalos (2017).** A perturbed matrix has an l-Jordan block if and only if it has a singular value of order ε^l. In
  the same work: spectral splitting ~ ε^(1/N), pseudospectra ~ ε^(1/q).
- **Certified topology of real plane algebraic curves** (cylindrical algebraic decomposition: Cheng, Lazard, Peñaranda,
  Pouget, Rouillier, Tsigaridas; Diatta et al.).

## New: `c26/sharp.py` (called by the driver; no existing module changed)

1. **Projector pole order k.** At each crossing point with rational coordinates, move across the curve
   (θ = θ₀ + ε, τ fixed). The spectral projector P(ε) of the eigenvalue r of A(θ₀ + ε, τ₀) is computed exactly over
   Q(ε)(i): FLINT polynomials, the runner's own linear algebra, P = V (WᵀV)⁻¹ Wᵀ, and P² = P checked. k is its pole
   order at ε = 0, which is also the rate at which the eigenbasis condition number blows up (~|ε|^−k) as the crossing
   is approached:
   - k = 0: the projector stays bounded (semisimple, u = 0);
   - k ≥ 1: diagonalisability is lost. k distinguishes cases with the same Jordan type: an ordinary crossing has
     k = 1, while a curve along which g has a double root has k = 2.
2. **Certified curve topology.** The irreducible components of g = 0; the critical τ in (−1, 1) (real roots of
   Res_θ(g_sf, ∂g_sf/∂θ) and of the leading coefficient); and the exact number of real θ-roots per open cell, in total
   and per component.

## Harness (driver 1.3.0)

- **Truth supplement** (`ladder_lib/supplement.py`, SymPy only, a different method and library). It gives the expected
  k at every pointwise point, with a by-construction check (k = 0 exactly at semisimple points, along the θ path; see the 2026-12-06
  qualification below), and the topology. It
  is written and digest-logged before any pipeline call on an example. `ladder_truth.json` is unchanged.
- **Pictures** (`ladder_lib/pictures.py`): what the pipeline issued, drawn per family, with their digests logged.

## runner 1.3.1 (2026-12-05, after run 4)

`sharp.topology` now reports the exact rational value of a critical τ that comes from a linear factor. Before, it gave
an isolating interval marked "not rational". In run 4 this left 4g's critical point τ = ⅓ unconfirmed by the exact
comparison: the factor 3τ − 1 and the interval [0, ½] were correct, but not sharp. Nothing else changed.

## Qualification added 2026-12-06 (ChatGPT run-9 review, required change 4 and 7)

- **k = 0 and semisimplicity.** "k = 0 exactly at semisimple points" holds for the measured approach only, the θ path
  at fixed τ, on the pre-registered ladder. It is not a pointwise equivalence. Extension family X6 (run 9) has a
  semisimple point (5J1) where k = 1 along the curve's tangent. k is a property of a point *and an approach*.
- **Topology.** What is certified is projection-cell information: the irreducible components, the exact critical τ in
  (−1, 1), and the number of real branches in each open τ cell, compared with an independent SymPy computation. It
  is not a complete description of the global real-curve topology; that would also need the root structure,
  multiplicities and branch incidences in the critical fibres.
