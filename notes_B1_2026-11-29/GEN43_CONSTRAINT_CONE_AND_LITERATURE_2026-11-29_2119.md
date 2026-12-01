# GEN43 — the secondary-constraint cone, and how it sits in the literature

**Status.** AI work only (Claude); no human review. New check C22: exact SymPy in one engine, plus two numerical items,
run in Claude's workspace (20 s, log attached); not owner-run. Passing checks are not mathematical correctness.
Frozen CONVENTIONS apply: principal-symbol characteristic speeds are **not** signal speeds, so every "outside the light
cone" below is a root-location statement only.

## 1. What C22 finds (plain summary)

C20 showed that on the null cone, det S(k) equals the B20 crossing polynomial. C22 asks the obvious next question: what is
the zero set of det S(n) for *all* covectors n = (r, ξ), and how does it relate to the eigenvalues r of the reduced
principal symbol P(ξ)?

At the paper's witness parameters (on the Pauli slice):

1. **EXACT (ξ = (x, 0, y, 0), symbolic x, y).** The characteristic polynomial of P(ξ) factors completely:

   charpoly_P(r) = (r² − |ξ|²)⁴ · (4r² − |ξ|²)² · Q(r, ξ)² / (16A²),  Q = A r² − B x² − C y²,

   with A = 1750347625, B = 349353481, C = 1807525225, and **det S(r, x, 0, y, 0) = Q(r, x, y)² / 132101812606622109696**.
   So the eigenvalues of P are: the light cone (multiplicity 4 per sign), the π'-dependent quotient pair ±|ξ|/2 (paper
   §5, π' = ½), and a pair on the cone det S(n) = 0. **The "extra pair" of the B-stage is exactly the
   secondary-constraint cone.**
2. **EXACT at 6 generic rational ξ** (all four components): Q(r; a, b)², with a = ξ₁² + ξ₂², b = ξ₃² + ξ₄², divides the
   characteristic polynomial. This checks the SO(2) × SO(2) reduction used in item 1 at those points.
3. **EXACT.** On this sheet, (r/|ξ|)² = (B f + C(1 − f))/A with f = a/|ξ|². It exceeds 1 iff f < (20/101)², with
   maximum √(C/A) = 1.0162020 in the S²(3) plane (f = 0). **The boundary direction f = (20/101)² is exactly the paper's
   witness direction ξ* = (20/99, 0, 1, 0):** there the constraint cone is tangent to the light cone.
4. **EXACT at a rational covector with r/|ξ| = 1.01609 > 1** (a rational point of the conic Q = 0 obtained from the
   witness point): the eigenspace has dimension 2, it lies in ker L (constraint-satisfying modes), and P − r is
   semisimple there.
5. **EXACT at ξ* ∝ (20, 0, 99, 0):** r = |ξ| has multiplicity 6 (4 light-cone + 2 constraint-cone roots merging) and
   rank(P − r) = 12 ≠ rank(P − r)² = 10. This is the paper's Jordan chain, now seen as the **tangency of the constraint
   cone with the light cone**.
6. **NUM off the slice** (ε ∈ {−½, ⅓, 2, 5, 9, 12}, 3 covectors each): every root n₀ of det S(n₀, ξ) is an eigenvalue of
   P(ξ) to < 10⁻¹³. The double sheet splits into two simple sheets. At ε = 9 and ε = 12 some roots are non-real
   (non-real eigenvalues of P, i.e. loss of hyperbolicity there, in line with B32).
7. **NUM, π' ∈ {0, 3/10, 1, 2}:** the constraint-cone eigenvalues do not move with π'.

### What this unifies (interpretation; HYP unless marked)

One algebraic object, the cone det S(n) = 0, accounts for four previously separate B-stage facts:

| Earlier fact | Now read as |
|---|---|
| B26: extra roots outside the light cone near τ = 0 on ray 1 | the constraint cone contains timelike covectors there (EXACT on the slice, item 3) |
| B20 / C20: crossing polynomial g on the null ray | det S on the null cone = condition that a constraint-cone sheet meets the light cone (C20 EXACT; "meets" reading supported by items 1, 6) |
| Paper: Jordan chain at ξ* on the slice | tangency of the (double) constraint cone with the light cone (items 3, 5 EXACT) |
| B32 / C3: non-real roots past det S⁰ = 0 | constraint-cone roots n₀ becoming non-real (item 6, NUM at two points only) |

What is **not** shown: a proof for all ξ off the (x, 0, y, 0) family (only 6 points), any off-slice exact statement,
that the tangency mechanism is the only way the paper's obstruction arises, or anything about signal speeds.

## 2. Adjacent literature (what each says, in our words, and how it relates)

All of these are already in the frozen paper's bibliography except where marked.

| Work | What it establishes | Relation to C22 |
|---|---|---|
| Velo & Zwanziger, Phys. Rev. 186, 1337 (1969) | Minimally coupled charged RS field: the characteristic determinant has factors from the secondary constraint; covectors where they vanish can be timelike, read as faster-than-light wave fronts | C22 is the same structure in GEN43's model: the extra characteristic sheet *is* det S(n) = 0 |
| Johnson & Sudarshan, Ann. Phys. 13, 126 (1961) | Quantum inconsistency (equal-time anticommutators) of the minimally coupled field | background only |
| Seetharaman, Prabhakaran & Mathews, PRD 12, 458 (1975) | RS in a **homogeneous magnetic field**: complex energies and indefinite norm above a critical field 2eH/3m² = 1 | closest flat-space analogue of GEN43's parallel-magnetic background; matches the pattern "real-but-outside-cone, then non-real" (item 6) |
| Madore, Phys. Lett. B 55, 217 (1975) — **not in the paper's bibliography** | Characteristic surfaces of a classical spin-3/2 field in an Einstein–Maxwell background | curved + magnetic characteristic analysis; worth reading before claiming novelty |
| Deser, Pascalutsa & Waldron, PRD 62, 105031 (2000) | Massive spin-3/2 electrodynamics with a Pauli term: causality conditions come from the ψ₀ coefficient of the constraint; minimal-coupling critical field B² = (3m²/2e)² | C17–C19 map; C22 shows GEN43's ψ₀ coefficient controls the characteristic cone too |
| Porrati & Rahman, PRD 80, 025009 (2009) | A non-minimal Lagrangian in constant EM fields that propagates only physical modes inside the light cone; pathologies avoided by choosing the non-minimal couplings | shows the constraint cone can be pushed inside the light cone by the right couplings; GEN43's Pauli slice does not do this at the witness parameters (item 3) |
| Rahman, PRD 87, 065030 (2013) | The helicity-½ mode is the one that goes bad; consistent interactions are those that keep it inside the light cone | suggests checking whether C22's constraint-cone modes are the helicity-½-like sector (open) |
| Deser & Waldron, NPB 631, 369 (2002) | Charged gravitating massive higher spins: causality bounds with dynamical metric | context for curved backgrounds |
| Frauendiener, J. Phys. A 36, 8433 (2003) | Curved background + EM field: the constraints are not preserved unless Einstein manifold with zero field (for his formulation) | GEN43 uses a different formulation in which constraint closure holds (J1); a careful comparison is open |
| Krawczyk, Meissner, Nicolai & Sikorski, PRD 114, 045013 (2026) ("KMNS") | Einstein–Maxwell backgrounds: the ψ₀-coefficient determinant and the characteristic determinant have the same structure; timelike normals signal propagation outside the light cone; distinguishes hyperbolicity from causality | the most direct published statement of the mechanism C22 exhibits; strongest support for the reading in §1 |
| Benakli; Benakli, Daniel & Ke; Delplanque & Skvortsov (2023–2026) | Consistent charged massive spin-3/2 equations in constant EM backgrounds (g = 2, EFT treatment) | different formulations; no direct comparison done |
| Adler, PRD 92, 085022 (2015); Adler, Henneaux & Pais, PRD 96, 085005 (2017) | Massless gauged RS: no superluminal wave modes in Abelian backgrounds; canonical structure pathological | contrast: the massive, Pauli-coupled case differs |

## 3. Proposed additions to note 0.6 (for ChatGPT to audit)

**New paragraph after "Mechanism":**

> *The secondary-constraint cone.* At the witness parameters, for covectors ξ = (x, 0, y, 0), the characteristic
> polynomial of the reduced principal symbol factors as (r² − |ξ|²)⁴(4r² − |ξ|²)²Q², and det S(r, x, 0, y, 0) is a
> constant multiple of Q², with Q = 1750347625 r² − 349353481 x² − 1807525225 y² (C22, exact symbolic calculation; the
> factor Q² is also checked at six covectors with all components nonzero). The remaining eigenvalue pair of the reduced
> symbol thus lies exactly on the zero set of det S(n). This sheet lies outside the light cone for directions with
> f = (ξ₁² + ξ₂²)/|ξ|² < (20/101)², and is tangent to it at f = (20/101)², the direction of ξ*, where the paper's Jordan
> chain sits. Off the slice, the same coincidence holds numerically at the points tested. Under the frozen conventions,
> characteristic speeds are not signal speeds, and we make no causality claim. In the Velo–Zwanziger and KMNS analyses,
> characteristic covectors arising from the secondary constraint that are timelike are read as propagation outside the
> light cone; the structure here is analogous.

**Scope table rows to add:** C22 item 1 EXACT-GEN (two-variable family); items 2, 4, 5 EXACT (points); items 6, 7 NUM.

## 4. Open items this raises

1. Exact proof of the factorization for all ξ (not just x, 0, y, 0) — e.g. symbolic ξ with SO(2)×SO(2) equivariance
   from B14.
2. Exact off-slice statement: does det S(n₀, ξ) divide charpoly_P(n₀) for symbolic ε? (attempted; the symbolic run was
   too slow in this session and was stopped.)
3. Helicity-½ identification (Rahman 2013).
4. Read Madore (1975) and Seetharaman et al. (1975) in full before any novelty claim.
