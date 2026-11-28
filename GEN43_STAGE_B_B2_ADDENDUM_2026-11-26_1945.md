# GEN43 Track B — Stage B revision B2: off-ray coverage, general charts, representation tests

- **Date:** 2026-11-26 19:45 CT.
- **Author:** Claude.
- **Review status:** none. Not human verification.
- **Scope:** still Stage B (M2-B symbolic prerequisites; frozen definitions read-only). This revision was made at the owner's request to *"optimize it around your results and enhance details … focus on facts"* while the owner is away.
  - No new stage was opened.
  - Nothing was committed or pushed. No frozen file was read beyond the M0-verified bundle, and none was modified.
- **Supersedes nothing:** B1 (`GEN43_TRACKB_STAGE_B_B1_2026-11-26_1900.zip`, `10a69f1a…9624`) is preserved unchanged. B2 adds to it, and the B1 report stays valid for B00–B11.

## 1. What B2 adds

| ID | Claim (exact; checked by M-V, which rebuilds every object) | Closes |
|---|---|---|
| B12 | **General kernel charts.** For each vector block k = 1..4, L_k² = (\|ξ\|² − ξ_k²)·I₄. K_k (pivot on block k) satisfies L K_k = 0, with δ_k I₁₂ on its other rows. δ₁ + δ₂ = ξ₁² + ξ₂² + 2ξ₃² + 2ξ₄² is positive definite, so for every real ξ ≠ 0 one of the charts 1, 2 has δ_k > 0. There, rank K_k = 12 and span K_k = ker L. Symbolic ξ, m, λ̃, ε, π′ | U7 (general ξ, rank/kernel part); rank L = 4 basis-independently (L_k invertible) |
| B13 | **Ray chart 2.** On ξ′ = (2τ, 0, 1 − τ², 0): δ₂ = (1 + τ²)², which is > 0 for every real τ, including τ = ±1 where chart 1 (B06) degenerates. L K₂ = 0 and **P K₂ = K₂ A₂** exactly (K₂Â₂ = δ₂N₂) | the ray endpoint ξ′ ∝ (1, 0, 0, 0) |
| B14 | **Rotation equivariance.** With t = tan(θ/2) symbolic, R_n = (1 + t²)R, S_n = I − tΓⁱΓʲ and Ŝ = R ⊗ S, in the (1,2) and (3,4) planes of ξ: (d₀P)(Rξ)·Ŝ = Ŝ·(d₀P)(ξ), L(Rξ)·Ŝ = S·L(ξ), C₁(Rξ)·S = S·C₁(ξ), all up to the stated powers of (1 + t²). S_n(I + tΓⁱΓʲ) = (1 + t²)I and R_nR_nᵀ = (1 + t²)²I. Symbolic m, λ̃, ε, π′, ξ, t | the off-ray step that was **SymPy-only** in the frozen records (`m2_rotation_invariance.py`) is now M-V-certified |

## 2. Coverage argument (written; each step uses only certified identities and standard linear algebra)

1. **Rotation (B14).** For real ξ, rotate (ξ₁, ξ₂) → (ρ₁, 0) and (ξ₃, ξ₄) → (ρ₂, 0) with ρ₁, ρ₂ ≥ 0.
   - A rotation by θ ≠ π has t = tan(θ/2) real. θ = π is two rotations by π/2 (t = 1).
   - B14 gives P(Rξ) = Ŝ P(ξ) Ŝ⁻¹ and Ŝ ker L(ξ) = ker L(Rξ). So A(Rξ) is similar to A(ξ): same characteristic polynomial, same rank of A − r, same Jordan type, and |Rξ| = |ξ|.
2. **Homogeneity.** P and L are linear in ξ; this is structural, from the formula, and both modes build P that way. So (ρ₁, 0, ρ₂, 0) is a positive multiple of a point ξ′(τ) on the homogeneous ray with τ ∈ [0, 1], or of (2, 0, 0, 0) at τ = 1. Every ξ ≠ 0 is therefore covered.
3. **Ray interior, τ ∈ (−1, 1)** (chart 1): B07 (PK = KA), B08 (R8) and B09 (dispersion).
4. **Ray endpoint, τ = ±1** (chart 2, B13): K₂ is a basis of ker L for every real τ, and P K₂ = K₂A₂.
   - On τ ≠ ±1, A₂ and chart 1's A are matrices of the same operator P|ker L, so they share the characteristic polynomial and the rank of A − r.
   - A₂'s entries are rational in τ with denominators (1 + τ²)ᵏ and d₀, so there are no real poles.
   - The identities d₀·char = (x² − |ξ′|²)⁴Q̂ and "all 9×9 minors of A₂ − r vanish" hold on a dense set of τ, hence everywhere by continuity, including τ = ±1.
   - **No extra computation was done for this step; it is a written argument for review.**
5. **Conclusion (for review, not self-declared):** with m, b₁, b₂ fixed at the witness and d₀ ≠ 0, R8 and the dispersion identity hold for **every real ξ ≠ 0**, not only on the ray.

## 3. Representation independence (plan §3 M2-B; corroboration only)

`tests/test_stage_b3.py` conjugates every Γ by a fixed non-unitary invertible matrix S over ℚ(i) and re-verifies the shipped certificates.

- **Still CERTIFIED:**
  - Clifford relations and det M = 81 (U1);
  - LP = C₁L, the chart, PK = KA, R8, the dispersion identity;
  - both frozen spectral checks (B10);
  - det S⁰ (without the diagonal claim).
- **REFUTED, as expected:**
  - **"S⁰ is diagonal":** a property of this representation only.
  - **L L† = 3|ξ|²I:** the conjugate transpose makes it invariant under unitary S only. rank L = 4 itself is basis-independent, and B12 also certifies it.
- **Not run under the transform:** B11, the entry-level frozen matrix, which is representation-specific by design.

## 4. Verification of the verifier (B2)

**New negative controls (6):**
- a single-chart cover (not positive definite);
- a wrong K₁ dependence;
- δ₂ claimed as 1 − τ²;
- δ₂ claimed as (−(1 + τ²))², which has the right product but not the positive factor form the nonvanishing argument uses;
- the rotation with the wrong spinor sign (I + tΓⁱΓʲ);
- a rotation in the (1,3) plane, which mixes the background-field planes.

All are REFUTED as expected. A separate check also refuted the (2,3) plane.

**Totals:**

| Check | Result |
|---|---|
| Certificates | 15/15 CERTIFIED |
| Negative controls | 36/36 |
| Unit tests | 62/62 (28 Stage A + 34 Stage B) |
| Deterministic digest | `413bee1abb4d2b3a069a5992cc6fc45c30d9cec1a7c18307003972a89d37b02e` (Linux, Python 3.13.18; certificates regenerated byte-identically) |
| Stage B planted bugs | **33/33 caught**; 5 new for B2: cover positivity, chart-2 factors, rotation P identity, rotation spinor sign, chart-builder sign. Details in §7 |

## 5. Methods and sources (facts used; background is marked as such)

- **Rank of stacked blocks** (used in B08): rank[X; Y] ≤ rank X + rank Y. This follows from rank subadditivity rank(A + B) ≤ rank A + rank B, applied to [X; 0] + [0; Y]. Source: freshrimpsushi, *Proof of the subadditivity of matrix rank*.
- **Block-triangular determinant** (used in B09): det of a block (lower) triangular matrix = product of the diagonal-block determinants. This is standard linear algebra; the zero pattern it needs is certified exactly (B07).
- **Spinor rotation** (used in B14): a rotation by θ in the (i,j) plane is generated by the bivector ΓⁱΓʲ, and the spinor factor is the half-angle rotor cos(θ/2) ± sin(θ/2)ΓⁱΓʲ. Sources: Oregon State, *Geometry of Clifford algebras* §6.5; arXiv:1007.2481, eq. 46.
  - B14 uses the unnormalized rational form I − tΓⁱΓʲ, t = tan(θ/2). The sign was fixed by the exact identity: B14 certifies "−" and refutes "+". The normalization cancels in Ŝ P Ŝ⁻¹.
- **Background, not a premise.** The plan's §2 rule applies: no transfer from 4-D R-4 to the 5-D G-5 model without a derivation.
  - **Velo–Zwanziger (Phys. Rev. 186, 1337, 1969):** the charged Rarita–Schwinger equation in an external potential is equivalent to a hyperbolic system with initial conditions, and its wave fronts propagate faster than light.
  - **Johnson–Sudarshan (Ann. Phys. 13, 126, 1961):** equal-time commutation relations and relativistic covariance are incompatible for a charged spin-3/2 field in an external electromagnetic field.

## 6. Still open after B2 (unchanged status; proposals only)

- **The written extension in §2 step 4** and the coverage conclusion in step 5 need the reviewer's check.
- **The 8×8 minor of D_n(P − r)K** is a Stage E leaf item.
- **The γ⁵ identity (U2)** is R-4 / M2-A, which is not authorized.
- **Domains for det S⁰** (B05 is an example) are the owner's choice.
- **Shared transcription source:** the generator and M-V were written by the same author from the same frozen text. The B11 entry check guards against transcription error relative to the frozen pipeline, not against errors in the frozen definitions themselves.
- **U1–U31:** no status changed. **U15:** no human verification exists.

## 7. Planted-bug result (B2)

- **Full run** (all 33 mutants, 28 min): 32/33 caught.
  - **The miss:** "chart-2 δ factors not compared". The existing control (1 − τ²) was already rejected by the product comparison, so the separate "each factor is exactly 1 + τ²" rule was never exercised.
  - **Fix:** a new control, δ₂ claimed as (−(1 + τ²))², isolates that rule. Rerunning that mutant alone: caught.
  - Adding a control cannot un-catch the other 32 mutants, because each was caught by the pipeline no longer reporting ALL PASS. **B2 result: 33/33.**
- **Stage A harness** on this code: 51/51 (unchanged since B1).
- **Same lesson as B1:** a check that no control can trip is untested. Each check now has a control or a broken-object unit test.
