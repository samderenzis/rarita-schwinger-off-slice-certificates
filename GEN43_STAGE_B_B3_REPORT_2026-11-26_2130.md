# GEN43 Track B — Stage B revision B3 (Perplexity plan, owner-authorized)

- **Date:** 2026-11-26 21:30 CT.
- **Author:** Claude.
- **Review status:** none. Not human verification; AI agreement is not human review.
- **Authorization:** owner, 2026-11-26 20:08 CT: *"I authorize his improvements and any you find worthwhile."* The scope, the corrections and the N3 pre-registration are in `GEN43_STAGE_B3_AUTHORIZATION_AND_PREREGISTRATION_2026-11-26_2010.md` (sha256 `31b4b84b41a74d78b47626dbbf1080908e24703521e94804af2729db8fafce99`), written before any C1 or J computation.
- **Preserved unchanged:** B1 (`10a69f1a…9624`) and B2 (`8bb98459…0088`). Phase 2.1 is frozen; no frozen file was modified; nothing was committed or pushed.

**Tags used below:**

| Tag | Meaning |
|---|---|
| **CERT** | exact claim checked by M-V, which rebuilds every object itself |
| **EXACT-GEN** | exact SymPy computation on the generator side, not checked by M-V |
| **DERIVED** | written reasoning, unchecked by machine |
| **NUM** | floating-point cross-check only (never upgrades a verdict) |
| **HYP** | hypothesis |
| **LIT** | literature context only (no transfer to G-5) |

Coordinates as in B1:
- μ = √6·m·λ at fixed m² = 823/142944;
- witness μ_w² = 823/47648, i.e. λ² = 1/2, μ_w ≈ 0.131425;
- ray ξ′ = (2τ, 0, 1 − τ², 0), r = |ξ′| = 1 + τ²;
- y = x².

## 1. Totals

| Item | Result |
|---|---|
| Certificates | **57/57 CERTIFIED**: 15 from B1/B2 + 42 new. B08 now depends on B07z |
| Negative controls | **52/52** give the pre-set verdict (16 new) |
| Unit tests | **66/66** (4 new in `test_stage_b4.py`) |
| Planted bugs | **47/47**: B1/B2 33 (all 47 mutant patterns re-checked to apply exactly once on B3 code) + B3 14, see §8. Stage A harness: 51/51 |
| Deterministic digest | `d2c20a3015b8c8f44e5ffeb63f3fa93161a851c94160197aee763654be23c03c` (Linux, Python 3.13.18; reproduced twice; regeneration byte-identical) |

## 2. P0 repairs

**R1 — parity (B15, B28, CERT).**
- d₀ = det S⁰ is even in μ alone and in ε alone.
- d₀·P (all 16×16) and d₀·A are entrywise invariant under (μ, ε) → (−μ, −ε). **The intertwiner is the identity.**
- **Exact witness:** entry (4,2) of d₀A changes under μ → −μ at (μ, ε, τ) = (1/7, 1/3, 1/5). So the *matrix* A, and hence P, is not even in λ at fixed ε.
- **New (B28):** Q̂ is even in μ alone and in ε alone. With d₀ even and B09, **the characteristic polynomial of A depends only on μ² and ε², i.e. on λ² and ε².**
- **Consequence for U6 (proposal):**
  - spectra and algebraic multiplicities are λ²-only and symmetric in ε;
  - entrywise data and eigenvectors are not;
  - whether Jordan data are symmetric under ε → −ε at fixed λ > 0 is **OPEN**. The entrywise symmetry pairs (μ, ε) with (−μ, −ε), which lies on the λ < 0 branch.
- The fixed-q case is separate and OPEN.

**R2 — R8 (B07z, B08, CERT + DERIVED wording).**
- The zero pattern is its own certificate (B07z), and B08 depends on it.
- **Argument:** rank(A − r) ≤ rank(rows 0–3) + rank(rows 4–7) + rank(rows 8–11) ≤ 2 + 4 + 2 = 8. The outer row blocks are supported only on their diagonal 4×4 blocks, so their rank equals that block's rank, which is ≤ 2 by vanishing 3×3 minors.
- **Consequence:** geometric multiplicity of +r ≥ 12 − 8 = 4. That is a lower bound only. The upper bound (geo ≤ 4) needs the 8×8 minor, which B3 provides only at exact points (§4).

**R3 — multiplicity (B16, CERT).** At the slice crossing (τ = 1/10, ε = 0, witness), Q̂ = d₀(x² − r²)² exactly. So d₀·char_A = d₀(x² − r²)⁶: algebraic multiplicity **4 (light factor) + 2 (Q̂) = 6** at +r and at −r.

**R4 — coverage, now machine-checked (B12–B14, B17, B18, CERT).**
- **Homogeneity (B18):** d₀P, L and C₁ are of degree 1 in ξ.
- **Endpoint τ = 1, i.e. ξ′ = (2, 0, 0, 0), r = 2 (B17):** checked directly in chart 2, which is valid there (δ₂ = 4).
  - d₀A₂ has zero blocks; the blocks D₁ (rows/cols 4–7) and D₂ (8–11) have rank(D − 2d₀) ≤ 2 and det(x d₀ − D) = d₀⁴(x² − 4)².
  - det(x d₀ − X) = d₀³·Q̂(x, τ = 1) for the chart-1 Q̂. That is an agreement between the two charts.
  - Hence **R8 and the dispersion identity hold at τ = 1.** The B2 continuity argument is **deleted**.
- **τ = −1:** a rotation by π in the (1,2) plane maps ξ′(τ) to ξ′(−τ) (DERIVED). It is two B14 rotations with t = 1.
- **Coverage (DERIVED, elementary):** τ ↦ ξ′(τ)/(1 + τ²) = ((2τ)/(1 + τ²), 0, (1 − τ²)/(1 + τ²), 0), τ ∈ [0, 1], is the rational parametrization of the quarter circle, from (0,0,1,0) to (1,0,0,0). Any (ρ₁, 0, ρ₂, 0) with ρ₁, ρ₂ ≥ 0, not both 0, is a positive multiple of exactly one such point: τ = ρ₁/(ρ₂ + √(ρ₁² + ρ₂²)).

**R5 — det S⁰ zero set (B04, B05, B27, CERT; values EXACT-GEN).**
- Each factor is quadratic in μ, so the zero set is explicit.
- **On the slice (ε = 0):** f₁ and f₂ vanish at μ² = 49695209/1560853184 (λ² ≈ 0.92165); f₃ and f₄ have no positive root. **So on the slice, det S⁰ ≠ 0 for 0 < λ² < 0.92165.**
- **At the witness λ:** zeros at ε ≈ ±8.82287 (f₁, f₂) and ±10.11812 (f₃, f₄). This matches the frozen ≈ 8.823 and 10.118.
- **B27:** S⁰ = i·diag(c_k f_k). Each diagonal entry is a constant times one factor, so it changes sign only across its own zero set.
- **B05** (renamed in wording from "example only" to "*det S⁰ ≠ 0 on the box μ ∈ [0.13, 0.133] × ε ∈ [−8, 8]*"): all four factor signs are proven, and the product sign follows.

**R6 — wording.**
- The result is now: *certified on the ray, in both charts and at the endpoint; it extends to all real ξ ≠ 0 by certified rotation equivariance (B14) plus the elementary coverage step above.*
- The extra-root data in §3 are root locations of the principal symbol only. There is **no** certificate of hyperbolicity, causality or signal speed. The frozen CONVENTIONS say characteristic speeds are not signal speeds.

## 3. P1 — exact classification data

**C1 (B20, B26, CERT).**
- Q̂ = a₂y² + a₁y + a₀ with a₂ = d₀; all coefficients are real.
- The crossing polynomial g = Q̂(x = r) has 45 terms, degrees (8, 4, 8) in (μ, ε, τ), and is irreducible over ℚ (EXACT-GEN). M-V certifies g.
- **disc_y = ε²·μ²·D(μ, ε, τ)** (CERT). So on the whole slice the two extra y-roots coincide. This is the frozen record's "disc_X Q = 0 (factor v)" at ε = 0.

**Root location on the pre-registered grid** (25 points, witness μ; exact sign decisions in ℚ(μ_w), each certified):

| τ | ε = ±1, ±1/2 | ε = 0 |
|---|---|---|
| 0 | both y > r² | double root, y > r² |
| 1/10 | one y < r², one y > r² | **double root at y = r²** (slice crossing) |
| 1/5, 1/2, 9/10 | both 0 < y < r² | double root, 0 < y < r² |

- No negative or complex y occurred on the grid.
- **N3 pre-registered statement** ("all extra roots inside 0 ≤ y < r² at every grid point") is **FALSE**. At τ = 0 (ξ ∝ (0, 0, 1, 0)) both extra roots satisfy |x| > |ξ|. So the witness is not "uninteresting" in the pre-registered sense.
- The labels describe root location only (see R6).

**X5 (NUM), y±/r² along the ray.** These are floats at 30 digits.
- At τ = 0: (1.0226, 1.0409) for ε = ±1, and the double root 1.0327 at ε = 0.
- The ratios fall below 1 between τ = 1/10 and 3/20.
- At τ = 1: (0.167, 0.241) and 0.1996.
- The ε = +1 and ε = −1 columns are identical, as B28 implies.
- One float entry at ε = 0, τ = 9/10 came out "complex". That is rounding: the exact certificate says double root.

**C3 (B21, CERT).** Write ν = εμ = 3q − μ. At μ = 0 (Pauli coupling off, minimal coupling, q = ν/3):
- d₀ = c·(23824ν − 60383)(23824ν + 60383)(47648ν − 60383)(47648ν + 60383);
- critical ν_c = ±60383/47648 ≈ ±1.26727 and ±60383/23824 ≈ ±2.53454, i.e. **q_c ≈ ±0.42242, ±0.84485** (in these units, at b₁ = 1, b₂ = 1/3, m² = 823/142944);
- these equal Perplexity's ±49695209/39214304 and ±49695209/19607152 (common factor 823).
- **Witness regime (EXACT-GEN):** q_slice·b₁/m² = 4√2450894/823 ≈ 7.6089. The witness is an algebraic witness, not a weak-field regime.

**C2 (B21, CERT + HYP).**
- At (μ = 0, ν = 60383/47648, τ = 1/10), d₀ = 0 while a₁ ≠ 0. Since a₂ = d₀, one y-root behaves like −a₁/d₀ and diverges as d₀ → 0 (DERIVED).
- **HYP (not tested):** this is the Velo–Zwanziger-type signature at critical coupling.
- **LIT:** Velo and Zwanziger showed that the charged Rarita–Schwinger equation in an external potential is a hyperbolic system whose wave fronts propagate faster than light (Phys. Rev. 186, 1337, 1969). No transfer to G-5.

**C4 (B24, B25, CERT).** The free, flat limit b₁ = b₂ = 0, which also makes the λ- and q-terms vanish:
- d₀·char_A = d₀(x² − r²)⁶: all 12 roots are luminal;
- rank(A − r) = rank(A − r)² = 6 at τ = 1/10, so A is diagonalizable there.
- The 4-D "8 propagating modes" count was **not** used (G-5 is 5-D).

**C5 (B19, CERT).** C₁² = π′²|ξ|²I₄ and tr C₁ = 0. So det(x − C₁) = (x² − π′²|ξ|²)² and the constraint roots are ±π′|ξ|, i.e. ±|ξ|/2 at π′ = 1/2. det(x − P) = det(x − C₁)·det(x − A) follows from LP = C₁L (B03) and the chart (DERIVED; frozen R3).

## 4. P2 — Jordan structure (pointwise, exact)

**J1 (DERIVED + CERT instance).** P and P + N·L have the same restriction to ker L for any N. The certified instance is π′-independence (B07, and B11 at π′ = 1/3). So the Jordan structure of A is intrinsic to the constrained system.

**J2/J3 (B22, B23, CERT).**
- **T-J at the slice crossing** (witness, ε = 0, τ = 1/10): ρ = (12, 8, 6, 6). Weyr (4, 2) gives **J₂ ⊕ J₂ ⊕ J₁ ⊕ J₁**: geometric multiplicity 4, algebraic 6.
  - An exact Jordan chain (A − r)v₂ = v₁ ≠ 0, (A − r)v₁ = 0 over ℚ(i) is certified.
  - **This agrees with the frozen record**, as pre-registered.
- **Off the crossing on the slice** (τ = 0, 1/5, 1/2, 9/10): ρ = (12, 8, 8). Semisimple: geometric multiplicity = algebraic = 4.
- **T-J′ (off-slice crossing): NOT DONE.** No exact rational off-slice crossing was found in a search over small rationals, and M-V has no ℚ(i)(θ) rank routine. Frozen points A/B (in ℚ(i)(√Δ)) were not re-checked.

**N1 (NUM).** The norms are ‖exp(−isA)‖ in the K-basis coordinate norm (not a physical energy norm):

| Point | s = 100 | s = 1000 | Eigenvector condition number |
|---|---|---|---|
| Slice crossing | 22.3 | 221.5 (linear growth, as a J₂ predicts) | ≈ 10³² (numerically defective) |
| τ = 1/5 (slice) | ≈ 10.3 | 13.1 (saturating) | ≈ 180 |
| ε = 1/2, τ = 1/10 | 24 | 77 (transient) | ≈ 3900 |

**J3 reconciliation with the owner's preprint: UNKNOWN.** The preprint was not opened in B3, and it would not be independent confirmation in any case.

**J4 (LIT; limits of meaning).**
- For constant-coefficient first-order systems, the Cauchy problem is L²-well-posed exactly when the system is strongly hyperbolic (EMS Press article on L² well-posed mixed problems).
- A Jordan block Jₘ with m ≥ 2 in the Kronecker decomposition makes the system intrinsically weakly hyperbolic (arXiv:1811.05558).
- For variable coefficients, well-posedness can also depend on Levi-type conditions on lower-order terms (Garetto–Ruzhansky, Math. Ann. 2013).
- **So:** a principal-symbol Jordan block at isolated covectors gives *necessity-type* information only. Nothing here decides well-posedness of the curved-patch problem.

## 5. P3 — context (checkable parts only)

- **X1 (DERIVED, from rs_model).** S^ρ already contains the curvature term ½G^ρ_ρΓ^ρ: the Einstein tensor of R_t × S²(1/b₁) × S²(1/b₂). The connection Ω enters D. The background is curved and fixed; there is no dynamical gravity. All statements hold on the frozen chart V′ only.
- **X2 (DERIVED).** In the frozen model, A_φ₁ = −cos θ₁/b₁, so the flux through S²(1/b₁) is 4π/b₁, i.e. monopole strength 1/b₁.
  - Dirac's condition qg = n/2 (natural units) would require 2q/b₁ ∈ ℤ for a global U(1) bundle over the full sphere (hep-th/0209012).
  - At the witness, 2q_slice/b₁ ≈ 0.0876, which is not an integer. **The model is consistent only as the local patch V′**, as the frozen docstring states; it is not a global bundle.
- **X3 (g-factor) and the comparisons with supergravity or Porrati–Rahman: NOT DONE.** They need a squared-operator derivation that has not been written.
- **X4 (B27, CERT).** The signs of S⁰'s diagonal entries are the signs of the det S⁰ factors. The positivity hypothesis is not tested.

## 6. Corrections applied to the supplied plan

1. The R1 intertwiner is the identity, not a nontrivial T.
2. d₀ is det S⁰ by definition.
3. C4's 4-D counting is not used.
4. S^ρ contains curvature (X1).
5. "Superluminal / luminal onset" was replaced by neutral root-location labels.

## 7. Still open

- **T-J′** (an off-slice exact crossing): needs algebraic-extension ranks.
- **The 8×8 minor uniformly** (T1/T2 leaves).
- **Jordan symmetry under ε → −ε at fixed λ > 0.**
- **The fixed-q parity question.**
- **X3.**
- **N2:** a second implementation by a different author, ideally human. This is the most valuable remaining check.
- **The run on the owner's Windows PC.** Expected there: `stageb` digest `d2c20a30…c03c`, 66 unit tests OK, Stage A self-test digest `067ce32f…79da`.
- **U1–U31:** no status changed; proposals only. **U15:** no human verification exists.

## 8. Planted bugs (B3)

**First run of the 14 new mutants: 9/14 caught.** The 5 misses were:

| Mutant | Why it was missed |
|---|---|
| Endpoint cross-chart comparison skipped | the existing control was rejected earlier, when Q̂ was verified |
| Chain relation not checked | the swapped-vector control failed an earlier test |
| ℚ(√w) sign rule inverted | no grid point reached the mixed-sign branch |
| C₁² comparison skipped | true claim; no control could trip it |
| Homogeneity comparison skipped | true claim; no control could trip it |

**Fixes:**
- a control that isolates the chain relation (v₂ doubled);
- `test_stage_b4.py`: an exact unit test of the sign rule (10 cases, including mixed signs and exact zeros), plus broken-object tests for C₁², homogeneity and the cross-chart comparison.

**Rerun of the 5:** all caught. **B3: 14/14.**

**Fourth time across B1–B3:** a check that no control can trip is untested. Every check now has a control or a broken-object test.
