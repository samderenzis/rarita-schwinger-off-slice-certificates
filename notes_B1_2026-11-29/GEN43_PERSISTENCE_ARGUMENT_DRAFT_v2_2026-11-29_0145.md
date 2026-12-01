# Persistence of the off-slice Jordan block along the crossing set — DRAFT v2

- **Written by:** Claude, 2026-11-29 01:45 CT. **Status: DRAFT, HYP.** AI-reviewed (ChatGPT, rounds 1–3; see
  `GEN43_OFFSLICE_REVIEW_RECORD_2026-11-29_0145.md`). **Not human-verified.**
- **Replaces** `GEN43_PERSISTENCE_ARGUMENT_DRAFT_2026-11-29_0130.md` (v1), which stays as history.
- **Changes from v1:**
  1. Facts F5 (irreducibility) and F7 (chart) are now backed by checks C6 and C1.
  2. Corollary C's condition is now backed by check C2.
  3. N is replaced by a rational-coefficient polynomial Ñ = |N|². C1 showed that N has Gaussian-rational
     coefficients, a point v1 got wrong.
  4. Proposition B now speaks of complex dimension and treats real points separately (review B2).
  5. Finite exceptions are claimed only on curve components through the certified points (review B2).
  6. The exact type J₂ ⊕ 3J₁ now also persists locally (from C2(b)).
- **Labels:**
  - **EXACT**: certified by the project's verifier.
  - **EXACT-X**: exact arithmetic in a Claude-written exploratory script that reuses the verifier's arithmetic. Not
    pre-registered; the owner re-run is pending.
  - **STD**: standard textbook fact.
  - **NEW**: argued here.

## 1. Setting (unchanged from v1)

Ray model of the certificates repository: b₁ = 1, b₂ = 1/3, m² = 823/142944.
- **Parameters** (μ, ε, τ), with:
  - μ = √6·λ·m;
  - charge q = (1 + ε)·λ√(2/3)·m;
  - covector ξ′(τ) = (2τ, 0, 1 − τ², 0);
  - r = 1 + τ².
- **A = A(μ, ε, τ):** the 12 × 12 matrix of P on ker L in the kernel chart K (B06), where K = [−L₁L₂₃₄; δ·I₁₂],
  δ = (1 − τ²)². The entries of d₀·A are polynomials in (μ, ε, τ) with Gaussian-rational coefficients (verifier
  construction: exact division by δ; B07).
- **d₀ = det S⁰:** a polynomial in (μ, ε) with rational coefficients (B04).
- **Q̂(x; μ, ε, τ):** from B09. The crossing polynomial is g := Q̂(r), with rational coefficients (B20). It has 45
  terms and total degree 16.
- **Crossing set:** 𝒞 := {(μ, ε, τ) ∈ ℝ³ : g = 0, d₀ ≠ 0, |τ| < 1, μ > 0}.
- **The certified points:** P₁, …, P₄ are the B36/B0 points, at μ = μ_w, τ ∈ {11/100, 9/100, 1/20, 1/10}, and
  θ = με algebraic.

## 2. Facts used

| # | Fact | Source | Label |
|---|---|---|---|
| F1 | d₀ · det(x − A) = (x² − r²)⁴ · Q̂(x), identically | B09 | EXACT |
| F2 | rank(A − r) ≤ 8 identically, where d₀ ≠ 0 | B08 | EXACT |
| F3 | At each Pᵢ: ranks of (A − r)ᵏ are (12, 8, 7, 7) | B36 | EXACT |
| F4 | At each Pᵢ: d₀ ≠ 0 | B44 (B0); re-derived in C1 | EXACT |
| F5 | g is irreducible over ℚ | **C6:** restriction to a rational line gives a degree-16 univariate G, certified irreducible by the verifier's modular test (primes 5, 7, 19); negative control passes. SymPy's EXACT-GEN result agrees | **EXACT-X** (independent of SymPy) |
| F6 | rank ≥ k is an open condition: a nonzero k × k minor stays nonzero nearby | — | STD |
| F7 | The chart K spans ker L wherever δ ≠ 0 (B06 + B02); d₀·A is polynomial (B07). **C1:** δ ≠ 0 at every Pᵢ, and an explicit 8 × 8 minor N of d₀(A − r) is nonzero at each Pᵢ. Every tested 9 × 9 minor containing it vanishes, consistent with F3 | B06, B07, **C1** | EXACT + **EXACT-X** |
| F8 | At each Pᵢ: g = 0, ∂Q̂/∂x(r) ≠ 0 (r is a simple root of Q̂) and **∂g/∂τ ≠ 0**, with signs +, −, −, − at τ = 11/100, 1/10, 1/20, 9/100. g rebuilt from the verified Q̂ equals the certified B20 g | B36 (first two); **C2** (all, re-derived) | EXACT / **EXACT-X** |
| F9 | N has Gaussian-rational coefficients. At P₁, P₃, P₄ its real part is nonzero; at P₂ (τ = 1/10) its imaginary part is nonzero. Ñ := N_R² + N_I² has rational coefficients, and at real points Ñ = 0 ⟺ N = 0 | **C1** | EXACT-X |

## 3. Proposition A (local persistence, exact type) — NEW, inputs checked

**Claim.** For each i there is a neighbourhood Uᵢ of Pᵢ in (μ, ε, τ)-space such that at every point of 𝒞 ∩ Uᵢ:
- (a) d₀ ≠ 0 (H3);
- (b) P restricted to ker L has the eigenvalue r = 1 + τ² (real) with Jordan type **exactly J₂ ⊕ 3J₁**. In particular
  there are v, w ∈ ker L with (P − r)v = 0, (P − r)w = v and v ≠ 0 (H12).

**Proof.**
1. d₀ is a polynomial and nonzero at Pᵢ (F4), so it is nonzero near Pᵢ. Likewise |τ| < 1 near Pᵢ. So A = (d₀A)/d₀ is
   continuous near Pᵢ, and K is a basis of ker L there (F7).
2. N ≠ 0 at Pᵢ (F7), so N ≠ 0 nearby (F6). So rank(A − r) ≥ 8 nearby, and by F2 it is exactly 8. The geometric
   multiplicity of r is 4.
3. On g = 0 we have Q̂(r) = 0. Since r > 0, (x² − r²)⁴ = (x − r)⁴(x + r)⁴ with x + r ≠ 0 at x = r. By F1, the
   algebraic multiplicity of r is 4 + (the multiplicity of r as a root of Q̂). That is ≥ 5.
4. ∂Q̂/∂x(r) is a polynomial in (μ, ε, τ), nonzero at Pᵢ (F8), so nonzero nearby. So r is a simple root of Q̂, and its
   algebraic multiplicity is **exactly 5**.
5. Algebraic multiplicity 5 and geometric multiplicity 4 force exactly one block of size 2: type J₂ ⊕ 3J₁. Take w in
   the generalized eigenspace with (A − r)w ≠ 0, put v := (A − r)w, and map both through K. Since PK = KA up to the
   factor δ (B07), this gives v, w ∈ ker L with the H12 relations. r = 1 + τ² is real. ∎

## 4. Proposition B (all of the crossing set except a set of lower dimension) — NEW, inputs checked

Let Z := {Ñ = 0} ∪ {d₀ = 0} ∪ {∂Q̂/∂x(r) = 0} ∪ {τ² = 1}. All four are polynomials with rational coefficients.

**Claim.**
- (i) H3 and H12 hold at every point of 𝒞 \ Z, with type exactly J₂ ⊕ 3J₁.
- (ii) Z ∩ {g = 0} has **complex** dimension ≤ 1. So its real points have real dimension ≤ 1.
- (iii) On every two-dimensional smooth piece of the real crossing set, the exceptional set is closed and nowhere
  dense: H3 and H12 hold on an open dense subset of each such piece.

**Proof.**
- **(i)** Steps 1–5 of Proposition A use only Ñ ≠ 0 (so N ≠ 0 at real points, by F9), d₀ ≠ 0, ∂Q̂/∂x(r) ≠ 0 and
  τ² ≠ 1.
- **(ii)** Let h be one of the four polynomials above. Then h(P₁) ≠ 0, by F4, F8, F9 and τ₁ = 11/100. So h does not
  vanish identically on the complex irreducible component of {g = 0} through P₁. g is irreducible over ℚ (F5), so the
  Galois group of ℚ̄/ℚ acts transitively on the absolutely irreducible components of {g = 0}. h has rational
  coefficients, so if it vanished on one component it would vanish on all of them, including the one through P₁. So h
  vanishes on no component, and each h = 0 cuts {g = 0} (pure complex dimension 2) in complex dimension ≤ 1. The real
  points of a complex algebraic set of complex dimension ≤ 1 have real dimension ≤ 1 (STD).
- **(iii)** Follows from (ii): a closed set of real dimension ≤ 1 has empty interior in a real 2-manifold. ∎

**Caveat (review B2).** (iii) says nothing about real pieces of the crossing set of real dimension ≤ 1, if there are
any (for example isolated real points or real curves of the surface). Those could lie inside Z.

**At the witness (μ = μ_w fixed).** The real crossing set near each Pᵢ is a smooth real curve (C2: ∂g/∂τ ≠ 0). The
restriction of Ñ (built for that Pᵢ, as in C1) to the complex curve component through Pᵢ is not identically zero,
because it is nonzero at Pᵢ. So it has only **finitely many** zeros on that component; the same holds for d₀ and
∂Q̂/∂x(r). **H3 and H12 hold at all but finitely many points of each curve component through a certified point.** The
finite exceptional list is check C3 (PC job). No claim is made about curve components that do not pass through a
certified point.

## 5. Corollary C (open intervals of charges) — NEW, condition checked

By F8, ∂g/∂τ(Pᵢ) ≠ 0 at all four points. The implicit function theorem then gives a real-analytic τ = τᵢ(μ, ε) on a
neighbourhood of (μ_w, εᵢ), with τᵢ(μ_w, εᵢ) = τᵢ and (μ, ε, τᵢ(μ, ε)) ∈ 𝒞 ∩ Uᵢ. By Proposition A, H3 and H12 hold
there with type J₂ ⊕ 3J₁.

**At the witness m, λ, b (μ = μ_w).** q = (1 + ε)·λ√(2/3)·m is an invertible affine function of ε, since λ, m ≠ 0.
So: **for every charge q in an open interval Jᵢ around each of the four certified charges, H3 and H12 hold at the
covector ξ′(τᵢ(μ_w, ε)).**

The intervals are local. The implicit function theorem gives no size, overlap or global continuation; C5 (numerical)
and C3 (exceptions) address that.

**What this does not give (review B4).** At these new points:
- H11 is supported only by exploratory SymPy checks (q free, covector symbolic). It is not certified to the F3
  standard; see `GEN43_THM44_STATUS_CORRECTION_2026-11-29_0145.md`, C-3.
- H6–H10 and Theorem 4.4 have AI review only.

So the statement "all machine-checkable hypotheses hold on open intervals of charges" would still be an overstatement.
The correct statement is: **H3 and H12 hold (with exact type) on open intervals of charges, conditional on the
EXACT-X checks**; the other inputs are as recorded in the correction note.

**With μ free as well:** the same holds on an open set of (λ, q) at fixed m and b, for H3 and H12. H11 there would need
C4 (λ symbolic) and, to be certified, the F3 standard.

## 6. Checks

| # | Check | Status |
|---|---|---|
| C1 | Chart validity and a nonzero 8 × 8 minor at each Pᵢ | **PASS** (exact, exploratory; `B1_persistence_checks/c1_chart_and_minor.py`). Owner re-run pending |
| C2 | Sign of ∂g/∂τ at each Pᵢ; crossing; simple root | **PASS** (exact, exploratory; `c2_dg_dtau.py`). Owner re-run pending |
| C6 | Irreducibility of g over ℚ, independent of SymPy | **PASS** (exact, exploratory; `c6_irreducible_g.py`). Owner re-run pending |
| C3 | Finite exceptional set on the witness curve components through the Pᵢ (resultants of g(μ_w, ·, ·) with Ñ, d₀, ∂Q̂/∂x(r)) | to do; heavy; for the owner's PC |
| C4 | H11 with λ symbolic | to do; medium |
| C5 | Numerical size of the charge intervals Jᵢ | to do; small; report only |

## 7. Status

- Propositions A and B and Corollary C are now argued with every input checked. The inputs are EXACT (verifier), or
  EXACT-X (C1, C2, C6: exact arithmetic, exploratory, owner re-run pending).
- An adversarial AI reviewer found no error in the central reasoning.
- **Still HYP:** the extension of Theorem 4.4, which needs H11 to the F3 standard and human review of the analytic part.
- **Not human-verified.**
