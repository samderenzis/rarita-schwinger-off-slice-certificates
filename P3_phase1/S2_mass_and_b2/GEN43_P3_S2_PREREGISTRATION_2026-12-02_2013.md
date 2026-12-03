# GEN43 Paper 3: stage S2 pre-registration, version 7: other values of m and b

- **Recorded:** 2026-12-02 20:13 CT, by Claude (builder). Nothing for S2 has been computed: no S2 code exists, and no
  quantity at any (m, b) other than the paper's has been evaluated.
- **Owner instruction:** "Begin in order" (2026-12-02 19:46 CT), after choosing the order S2, then the "family where the
  divergence identity survives", then S4.
- **Status:** a PROPOSAL. Approving this plan does not authorise running it. No S2 code is written before Sam accepts
  it after review.
- **Review:** AI only (ChatGPT). No human expert has reviewed this work. Passing tests are not mathematical
  correctness.
- **Builds on:**
  - C26 (results record v1.2 and Addendum A);
  - S1 (results record v4; release P3-S1);
  - S3 (results record v1.3; release P3-S3, DOI 10.5281/zenodo.24766372).
- **Rules unchanged:**
  - the frozen Phase 2.1 bundle and all frozen verifier files stay as they are;
  - no commit or push by Claude;
  - the evidence labels;
  - characteristic speeds are not signal speeds;
  - the paper's Theorem 4.4 off the slice stays a hypothesis.
- **Lessons from S3, built in here:**
  - the no-solution case is fully specified in advance (§2.2), so no post-hoc amendment is needed;
  - no grid quantity of any kind may be computed before the S2-0 stage has passed (§7);
  - the code-and-run order is enforced by the driver.

## Changes from version 6 (ChatGPT review: GO WITH FIXES, 1 fix + 1 wording point)

| # | Fix | Where |
|---|---|---|
| 1 | The lower-degree branch is removed. It is shown exactly that every registered point, development values included, has [K : Q(i)] = 4. The code re-checks this at each point; a lower degree is a STOP, not an adaptation. | §2.2 R5 |
| — | Wording: a zero norm for a non-zero element means the assumed quadratic extension is invalid for that step, not "K is not a field" | §2.2 R5 |

## History: changes from version 5 (ChatGPT review: GO WITH FIXES, 1 fix)

| # | Fix | Where |
|---|---|---|
| 1 | Exact arithmetic in K is now fully specified: the zero test, multiplication, inversion by norms through the tower Q(i) ⊂ Q(i, √3) ⊂ K, a non-zero check on every denominator, x·x⁻¹ = 1 checked after every inversion, and where E1 divides (pivots, M⁻¹, δ, rational SymPy expressions). | §2.2 R5, new item "Exact arithmetic in K" |

## History: changes from version 4 (ChatGPT review: GO WITH FIXES, 3 fixes)

| # | Fix | Where |
|---|---|---|
| 1 | At every node, I2 explicitly checks that the chart K has rank 12 and L·K = 0. Since rank L = 4, this means K is a basis of ker L there. | §2.1a I2 |
| 2 | √3 is handled exactly: s is a formal symbol, and every E1 quantity is reduced to a normal form modulo s² − 3 (and MM² − m²) before any comparison, rank or determinant. Any other symbol or radical left over is a STOP. | §2.2 R5 |
| 3 | Before the node rule is used, d₀ is checked to be a non-zero polynomial in θ of degree ≤ 4. If d₀ ≡ 0, it is a STOP. | §2.1a I2 |

## History: changes from version 3 (ChatGPT review: GO WITH FIXES, 3 fixes)

| # | Fix | Where |
|---|---|---|
| 1 | The degree bounds are transferred to E1's determinant by an exact per-node similarity argument. At every node, both matrices represent the same linear map d₀·P on the same subspace ker L, which E1 checks at each node. | §2.1a I2 |
| 2 | λ is not constructed as an element of K. It is passed to the frozen constructor as a formal expression and enters only through λc₁, q (which is overridden) and μ. All evaluated coefficients are checked to lie in K. | §2.2 R5 |
| 3 | R5 separates read-back from recording: λ² is read back as (λc₁)²/c₁², the sign of λ from λc₁/c₁, and λ itself is recorded only | §2.2 R5 |

## History: changes from version 2 (ChatGPT review: GO WITH FIXES, 3 fixes)

| # | Fix | Where |
|---|---|---|
| 1 | The interpolation degree bounds are derived a priori from the frozen construction (written argument below), not taken from `ctx_free`. `ctx_free`'s output must fall within them, or it is a STOP. | §2.1a I2 |
| 2 | The exact rational interpolation nodes (and reserve nodes) are fixed now | §2.1a I2 |
| 3 | Field closure: λ enters only as λc₁ = i√3/16, q and μ = √3·m, all in K = Q(i, √3, m). No √2 appears. The code builds every input as an element of K and STOPs if any other radical appears. | §2.2 R5 |

## History: changes from version 1 (ChatGPT review: GO WITH FIXES, 8 fixes)

| # | Fix | Where |
|---|---|---|
| 1 | The S1 background is stated precisely: whole curve at the witness; "every classified simple crossing" at the 37 couplings | §0 |
| 2 | Moving along the m-axis also changes w = 3m², so that axis is not a fixed-coupling experiment | §0, §3 |
| 3 | An independent reconstruction (E1, SymPy, from the raw tuple) verifies the model and the L5 inputs at every point, so nothing rests on `ctx_free` alone | new §2.1a |
| 4 | R4 at the paper's point: any failure is a STOP. A non-unique solution is a STOP. | §2.2 R4 |
| 5 | An R4b failure needs an exact non-zero residual, independently re-verified, before NOT APPLICABLE | §2.2 R4 |
| 6 | R5 reads back every input (b₁, b₂, m with its sign, λ, λ², w, c, π′, q and ε). Non-paper routing is tested on the development values before the grid. | §2.2 R5, §2.4 |
| 7 | Any evaluation of a grid quantity before S2-0 passes is an immediate STOP. The budget rule and status precedence are defined. | §4.1, §7 |
| 8 | The exact B07/B08/B09 pattern and the root-ordering convention are written out | §2.3, §4 |

## 0. Question

C26 and S1 found, at the paper's background and mass (m² = 823/142944, b₁ = 1, b₂ = 1/3):
- at the witness coupling, every simple light-cone crossing on the whole real crossing curve (d₀ ≠ 0, |τ| < 1) is
  J₂ ⊕ 3J₁;
- at each of 37 sampled couplings, every classified simple crossing is also J₂ ⊕ 3J₁;
- the off-slice triple crossings are J₃ ⊕ 3J₁.

All of that is at one choice of m, b₁ and b₂.
- b₁ and b₂ set the background: the field strengths and the sphere radii, ℝ × S²(1/b₁) × S²(1/b₂), with
  F₁₂ = b₁ and F₃₄ = b₂.
- m is the mass.
- The paper's m² = 823/142944 was chosen so that the witness covector gives an exact rational crossing
  (r = 101/99). It is not forced by a consistency condition.

> **The S2 question.** At other pre-fixed values of b₂/b₁ and of m², with λ² = 1/2 (the paper's value) and the same ray
> and domain: is every simple crossing on the whole real crossing curve still J₂ ⊕ 3J₁? Or are some semisimple? And
> how do the multiple-root crossings (m_Q ≥ 2) change?

**Note on the m-axis.** With λ² = 1/2 fixed, w = μ² = 3m². So moving along the m-axis changes the mass **and** the
coupling w together. That axis is not a fixed-coupling experiment; it studies the combined change. The b-axis keeps m
and w fixed.

Either answer is informative:
- persistence would show the result is not special to the paper's choice of constants;
- a semisimple crossing, or a change of type, would locate where it fails.

## 1. Scope and fixed inputs

**Fixed throughout:**
- λ² = 1/2, the paper's value. So μ = √6·λ·m = √3·m and w = μ² = 3m² at each point.
- c = −1/3, the frozen Pauli coefficient (S3 showed the method needs it).
- π′ = 1/2.
- The ray ξ′(τ) = (2τ, 0, 1 − τ², 0), r = 1 + τ².
- The domain: d₀ ≠ 0 and |τ| < 1, with d₀ recomputed at each point.
- The off-slice variable: q = (1 + ε)·μ/3, θ = μ·ε, as in S1.

**Varied:** (b₂, m²), with b₁ = 1. Fixing b₁ = 1 sets the overall scale. The grid is in §3.

**Frozen sources:**
- the verifier's model, `g5.model("ray", b₁, b₂, m²)`, which already takes these three as parameters;
- `bhmap_defs.Model(m, λ, b₁, b₂, π′, q)`.

Both are used unchanged. No constructor copy is needed, unlike S3.

## 2. Stage S2-0 (must pass before any grid point other than the paper's is read)

### 2.1 The recomputed pipeline (the branch S3 left as a guarded stop, D-S3-4)

C26 and S1 take these from pinned certificates at the paper's point:
- the block pattern (B07);
- the rank bound (B08);
- the factorisation (B09);
- the crossing polynomial g = Q̂(r) (B20);
- the Q̂ coefficients (B36).

S2 builds a **certificate-free** path, `ctx_free(b₂, m²)`. It recomputes every one of these from the verifier's own
model, using the S3 `structure()` method:
- the verifier handlers h_g5_restricted, h_g5_R8 and h_g5_dispersion, run on the model at that point;
- Q̂ from det(x d₀ − d₀A₁₁) = d₀³ Q̂, by exact division;
- g = Q̂(r).

The S1 per-coupling job (L5 elimination, m_Q ≥ 2 classification, D-S4 exclusion, independent checker, generation
check G1–G4, NUM corroboration, read-back) then runs on `ctx_free`. Its inputs:
- the independent checker `l5check` and the generation check `l5gen` rebuild from the expected (b₂, m², w) through
  `ctx_free`, not from the pinned certificates;
- the pinned-certificate guard of S3 (D-S3-2) is extended: any pinned certificate load at a non-paper point is
  refused.

### 2.1a Independent reconstruction at every point (against common-mode error in `ctx_free`)

`ctx_free` and everything downstream of it use E2 (the verifier's model). A second engine, **E1**, rebuilds the key
objects independently: the frozen `bhmap_defs.Model` (SymPy), constructed directly from the raw tuple
(b₁, b₂, m, λ, π′, q) with no shared code path. At every point:
- **I1.** E1's X, Y, S^ρ and d₀ = det S⁰, mapped to the ray variables, equal `ctx_free`'s exactly. They are compared
  as polynomials in (θ, τ) at the fixed w.
- **I2.** For Q̂ and g, which feed L5: E1 computes the restricted symbol T = d₀·P|ker L in its own basis at a fixed
  grid of rational points (τ, θ), and compares the characteristic polynomial exactly.
  - **A priori degree bounds**, from the frozen construction (`g5.Model.Bnum`, `covector`, `L`, `_chart`,
    `_restricted`, read as text), not from `ctx_free`'s output. At fixed m, λ, b and π′:
    - θ enters only through q = (μ + θ)/3, and S^ρ is affine in q, so deg_θ S^ρ ≤ 1. Hence deg_θ d₀ ≤ 4 and
      deg_θ adj(S⁰) ≤ 3.
    - The covector ξ′(τ) has degree ≤ 2 in τ, and P is linear in ξ.
    - Bnum = d₀·M·P(ξ) is Σ_j ξ_j [d₀Γ + Γ·adj(S⁰)·S^k + d₀π′ΓΓΓ], so deg_θ ≤ 4 and deg_τ ≤ 2.
    - The chart K = [−L₁·L₂₃₄; δI] has deg_τ ≤ 4, with δ = (1 − τ²)² of degree 4.
    - N = M⁻¹·Bnum·K has deg_τ ≤ 6 and deg_θ ≤ 4.
    - Ā = d₀·A = N[4:16]/δ is an exact division (B07), so each entry has deg_τ ≤ 2 and deg_θ ≤ 4. d₀ does not depend
      on τ.
    - Therefore every coefficient in x of det(x·d₀ − Ā) has **deg_θ ≤ 48 and deg_τ ≤ 24**.
  - **Transfer to E1's determinant (exact, at every node).** At each node (τ, θ) with δ ≠ 0 and d₀ ≠ 0:
    - Ā is the matrix of the linear map d₀·P restricted to ker L(ξ), in the chart basis K. The relation P·K = K·A
      holds identically (B07, `h_g5_restricted`), so it holds at every node.
    - **K is a basis of ker L at that node (checked).** At each node the code checks exactly that rank L = 4,
      L·K = 0 and rank K = 12. Since L has 16 columns, ker L has dimension 12, so K spans ker L. (δ ≠ 0 makes
      rank K = 12 expected, through the δI block; it is checked anyway.)
    - T_E1 is the matrix of the **same** map in E1's basis B. At that node E1 checks exactly that L·B = 0,
      rank B = 12, and d₀·P·B = B·T_E1 in full.
    - Two matrices of one linear map on one subspace, in two bases, are similar. So
      det(x·d₀ − T_E1) = det(x·d₀ − Ā) at that node, as polynomials in x.
    - Hence E1 evaluates, at each node, exactly the polynomial whose degrees are bounded above. The per-node E1
      checks are part of I2; any failure is a STOP.
    - I3 (the explicit intertwiner S at two nodes) is an extra cross-check. The transfer does not rest on it.
    - The right-hand side d₀¹¹·(x² − r²)⁴·Q̂(x) must satisfy the same bounds. If `ctx_free`'s Q̂ makes it exceed
      them, that is a **STOP**.
  - **Fixed nodes (now):**
    - τ ∈ { i/53 : i = −12, …, 12 }: 25 nodes, all with |τ| < 1 so δ ≠ 0;
    - θ ∈ { j/7 : j = −24, …, 24 }: 49 nodes.
    - **d₀ check first.** d₀ does not depend on τ. Before the nodes are used, E1's d₀ is computed as a polynomial in θ
      (it is compared to `ctx_free`'s in I1). The code checks that it is **not identically zero** and has degree ≤ 4
      in θ. If d₀ ≡ 0, that is a **STOP**; if its degree exceeds 4, that is a **STOP**.
    - Then d₀ has at most 4 roots. If d₀(θ_j) = 0 at a θ node, which can therefore happen at most 4 times, that node is replaced by the next unused reserve,
      in this order: 25/7, −25/7, 26/7, −26/7, 27/7, −27/7, 28/7, −28/7. Any replacement is recorded.
    - 49 × 25 nodes exceed the bounds (48, 24) by one in each variable. Exact agreement at every node therefore proves
      the identity for each x-coefficient, by bivariate interpolation on a product grid.
  - At each node it checks exactly that det(x·d₀ − T) = d₀¹¹·(x² − r²)⁴·Q̂(x), as polynomials in x, with Q̂ taken
    from `ctx_free`. This is the product of the three B09 block determinants: d₀⁴·d₀³·d₀⁴.
  - Separately, the checker verifies g = Q̂(r) by exact symbolic substitution (SymPy, independent code).
  - The bounds, the nodes used and any reserve replacements are recorded.
- **I3.** The E1/E2 intertwiner of S3 (rank L = 4; L·B = L·K = 0; B = K·S; det S ≠ 0; T_E2·S = S·T_E1) at two of
  those grid points.
- Any I1–I3 failure is a **STOP**.

R1–R3 confirm that the new route reproduces the established results at the paper's point. I1–I3 are what validate it
at every other point.

### 2.2 Regression and validity checks (all exact; any failure is a STOP)

- **R1 (structure regression at the paper's point).** At (b₂, m²) = (1/3, 823/142944):
  - `ctx_free` reproduces the pinned Q̂ (B36) and g (B20) entry by entry;
  - B07, B08 and B09 are CERTIFIED.
- **R2 (job regression at the paper's point).** The S1 witness job run on `ctx_free` (w = 823/47648) reproduces the
  C26 digests: L5 `2f40409e…c201` and evidence `1cc57594…b1b0`. The objects each digest covers are listed.
- **R3 (S1 regression through the free path).** One more S1 coupling, run on `ctx_free` at the paper's point,
  reproduces its S1 result record (status, counts, types). This is k = 15, the last coupling below the witness.
- **R4 (the divergence identity at each point).** The frozen operator family must keep its constraint structure at
  every grid point.
  - **R4a.** The frozen Y(m, λ, b), the bhmap_defs formula, satisfies the first-derivative cancellation condition of
    S3 §2.1. This uses the S3 Ŷ system with m, λ, b at the point and c = −1/3, solved directly in exact arithmetic. The
    solution must exist and be unique, and it must equal the frozen Y at that point.
  - **R4b.** The divergence identity (D + Ŷ)_A R^A = S^ρ ψ_ρ holds on the chart, by bhmap_defs.vanishes_on_chart.
  - **Pre-specified handling (complete; no amendment needed).**
    - **At the paper's point:** any R4a or R4b failure is a **STOP**. The frozen identity is established there.
    - **At a new point, R4a:**
      - no solution, with an exact inconsistency certificate (y·M = 0, y·b ≠ 0) re-verified by the independent
        test-function checker at a symbolic chart point (S3 audit A-S3-1 method, registered here): **NOT
        APPLICABLE**;
      - a unique solution equal to the frozen Y: proceed to R4b;
      - a unique solution different from the frozen Y: **STOP** (a reading or builder error);
      - more than one solution (a non-trivial null space): **STOP**, because the registered uniqueness condition
        has failed.
    - **At a new point, R4b fails while R4a holds:** NOT APPLICABLE only with an **exact witness**:
      - a specific non-zero coefficient of the residual (D + Ŷ)_A R^A − S^ρψ_ρ, after the chart rewrite, given as an
        explicit element of K times a monomial in (C₁, S₁, C₂, S₂) and a derivative order;
      - re-computed independently by the test-function checker, and found non-zero there too.
    - A bare false return from `vanishes_on_chart` without such a witness is an **ERROR**, not an outcome.
    - No symbolic-parameter solve is registered, so S3's check 2(b) question does not arise. The identity is checked
      point by point only.
- **R5 (field and inputs).**
  - At each point the exact field is K = Q(i, √3, m), with m² as given. **[K : Q(i)] = 4 at every registered point.**
    - **Why.** √3 ∉ Q(i), so [Q(i, √3) : Q(i)] = 2. The field Q(i, √3) = Q(i, √−3) is biquadratic over Q. Its only
      quadratic subfields are Q(i), Q(√3) and Q(√−3). So a positive rational r is a square in Q(i, √3) exactly when
      its square-free part is 1 or 3. Then [K : Q(i)] = 4 exactly when the square-free part of m² is neither 1 nor 3.
    - **The registered values,** with m₀² = 823/142944 = 823/(2⁵·3·1489), 823 and 1489 prime:
      - k = 1, 1/4, 4: square-free part 2·3·823·1489 = 7352682;
      - k = 1/2, 2: square-free part 3·823·1489 = 3676341;
      - development value k = 3/2: square-free part 823·1489 = 1225447.
      None is 1 or 3, so every registered point has full degree 4.
    - **Run-time check.** At each point, the code recomputes the square-free part of m² exactly (integer
      factorisation of numerator and denominator) and requires it to be neither 1 nor 3. A lower degree is a
      **STOP**. No lower-degree arithmetic branch exists, and none is registered.
  - **Closure in K.** λ = 1/√2 is **not** an element of K and is **never constructed as one**.
    - The frozen `bhmap_defs.Model` takes λ as an argument. It uses λ only in λc₁ (lines 39–40) and in the default
      for q (line 33), which S2 always overrides by passing q explicitly.
    - E1 receives λ as the formal SymPy expression s/√6. Here s is a plain SymPy symbol standing for √3, and √6 is
      SymPy's exact `sqrt(6)`. SymPy cancels √6/√6 exactly, so λc₁ = (s/√6)·i·√6/16 = i·s/16, as in S3.
    - **How s² = 3 is enforced.** A free symbol does not know that s² = 3, so the code imposes it:
      - every quantity E1 produces is expanded and reduced to a normal form, as S3's `to_K` does: it is written as
        a polynomial in s and MM over Q(i), and each power is replaced exactly, s^a → 3^⌊a/2⌋·s^(a mod 2) and
        MM^b → (m²)^⌊b/2⌋·MM^(b mod 2);
      - the result is a vector of four Gaussian-rational coordinates in the basis {1, s, MM, s·MM}, that is
        {1, √3, m, √3·m};
      - all comparisons, ranks and determinants at nodes are done on these reduced forms, in exact K arithmetic;
      - if anything else is left over (√6, √2, another radical, another symbol), the conversion fails. That is a
        **STOP**;
      - a self-check: (λc₁)² reduces to exactly −3/256.
  - **Exact arithmetic in K (every E1 operation).** This covers polynomial reduction above, and also every division
    and inverse.
    - **Representation.** An element is the 4-vector of Gaussian rationals (Python `Fraction` pairs) in the basis
      {1, s, MM, s·MM}. Write it as a + b·MM with a, b ∈ Q(i, √3), and each of those as u + v·s with u, v ∈ Q(i).
    - **Zero test.** An element is zero exactly when all four coordinates are zero. This is valid because the basis
      is independent over Q(i), which the [K : Q(i)] = 4 check confirms at every point.
    - **Multiplication.** Multiply as polynomials, then reduce with s² = 3 and MM² = m².
    - **Inversion, through the tower Q(i) ⊂ Q(i, √3) ⊂ K:**
      - in Q(i, √3): (u + v·s)⁻¹ = (u − v·s) / (u² − 3v²);
      - in K: (a + b·MM)⁻¹ = (a − b·MM) / (a² − m²·b²), where the denominator lies in Q(i, √3) and is inverted by the
        first rule;
      - the final division is by a Gaussian rational, done exactly with `Fraction`.
    - **Denominator checks.** Before any inversion, the element must be non-zero by the zero test, or it is a
      **STOP**. Each norm denominator (u² − 3v², then a² − m²·b²) is then checked to be non-zero exactly. A zero norm
      for a non-zero element would mean the assumed quadratic extension is invalid for that inversion step. That is
      a **STOP**. It cannot happen when the degree checks pass, but it is checked anyway.
    - **After every inversion,** x·x⁻¹ = 1 is checked exactly. Any failure is a **STOP**.
    - **Where E1 divides,** all with these rules:
      - Gaussian-elimination pivots, for the rank checks, solving for B, solving d₀·P·B = B·T for T, and the
        determinants. A pivot is chosen only if it is non-zero by the zero test.
      - M⁻¹, the constant matrix inverse. It is inverted exactly, and M·M⁻¹ = I is checked.
      - δ = (1 − τ²)²: a non-zero rational at every node, since |τ| < 1, and checked.
      - S⁰ is never inverted. The construction uses adj(S⁰) and d₀, so there is no division by d₀.
    - **Symbolic expressions before evaluation.** Any SymPy expression with a denominator is written over a common
      denominator (`together`, then `fraction`). Numerator and denominator are reduced into K separately, and the
      denominator must be non-zero there. If it still depends on (θ, τ), its value at each node is checked
      non-zero. Only then is the division done, with the rules above. A denominator that is zero, or whose zero-ness
      cannot be decided exactly, is a **STOP**.
    - S3's `to_K` only reduces polynomials; it does not divide. The division and inversion rules above are new S2
      code. They are tested on fixed known cases, including (λc₁)⁻¹ = 16/(i·s) = −16i·s/3, before any grid run.
    - E2 never sees λ; it uses lt = μ/m = √3.

    So λ appears only through:
    - λc₁ = i·√6·λ/16 = i√3/16;
    - μ = √6·λ·m = √3·m;
    - q = (μ + θ)/3, with the slice value λ√(2/3)·m = √3·m/3.
    - In E2, λ enters only through lt = μ/m = √3.

    So every evaluated coefficient lies in K. The code checks that each one reduces into the basis
    {1, √3, m, √3·m} over Q(i). Any other radical, √6 or √2 included, is a **STOP**.
  - **Conventions:**
    - m is the **positive** square root of m²;
    - λ = +1/√2;
    - μ = √6·λ·m > 0, so w = μ² = 3m²;
    - q = (1 + ε)·μ/3, with θ = μ·ε the crossing variable;
    - c = −1/3; π′ = 1/2; b₁ = 1.
  - **Read-back.** Every input is written to the job's evidence and read back **from the computed objects**, not from
    the table:
    - b₁ and b₂ from the F̸ part of X (the coefficients of Γ₁Γ₂ and Γ₃Γ₄);
    - m, with its sign, from the mass term −(m/3)Γ_A of X;
    - λc₁ from the Pauli term of X. From it, **λ² is read back** as (λc₁)²/c₁² with c₁ = i√(3/128): this must give
      exactly 1/2. **The sign of λ** is read back as the sign of λc₁/c₁, which must be positive. λ itself, 1/√2, is
      **recorded**, not read back, because it is not in K;
    - c from the ratio of the Γ_AF̸ and F̸Γ_A terms;
    - w and μ from the mu map of the E2 model;
    - π′ from P;
    - q and ε from S^ρ: the coefficient of the iq/2 term against θ.
  - Any mismatch with the expected tuple is a **STOP**.

### 2.3 Structure at each point (S3 §2.3 method)

At every grid point, B07, B08 and B09 are re-derived, and Q̂ and g recomputed, before the job runs. "Same shape"
means exactly the frozen handlers' conditions, with Ā = d₀·A the 12×12 restricted symbol in the verifier chart:
- **B07:** the entries of Ā in the blocks rows 0–3 × columns 4–11 and rows 8–11 × columns 0–7 are identically zero
  (`REQ_ZERO`). P·K = K·A holds exactly. Ā does not depend on π′.
- **B08:** every 3×3 minor of the diagonal blocks 0–3 and 8–11 of d₀(A − r) vanishes identically.
- **B09:**
  - det(x·d₀ − Ā_kk) = d₀⁴·(x² − r²)² for the blocks k = 0 (rows and columns 0–3) and k = 2 (8–11);
  - det(x·d₀ − Ā₁₁) = d₀³·Q̂(x) for the middle block (4–7), with Q̂ even in x, of degree 4, with leading coefficient
    d₀.

These are the conditions of `h_g5_restricted`, `h_g5_R8` and `h_g5_dispersion` in the frozen verifier, run
unchanged.
- If all hold, the job runs.
- Otherwise the point is **STRUCTURE CHANGED**. It is reported with the new structure, and no job runs there.

### 2.4 Planted bugs (all must be caught before the grid is read)

Q-M1 to Q-M3 are exercised at the **development values** (not grid points), so the non-paper routing and the guard are
tested before any grid quantity exists.

- **Q-M1:** `ctx_free` silently uses the pinned g at a non-paper point. Caught by the guard and by the I2 check.
- **Q-M2:** b₂ and b₁ swapped in one engine. Caught by R5 read-back and by an E1/E2 disagreement.
- **Q-M3:** the job reports one point but computes at another. Caught by R5 read-back.
- **Q-M4:** m² used where m is needed (a square-root slip). Caught by R5 read-back and by R1/R2 at the paper's
  point.
- **Q-M5:** Q̂ taken from the wrong diagonal block. Caught by the B09 handler and by R1.
- **Q-M6:** the divergence certificate y with one entry altered. Caught by the checker's re-verification.
- **Q-M7:** the sign of m flipped (the negative root). Caught by R5 (m read back with its sign) and by I1.
- **Q-M8:** an R4b "failure" injected as a bare false with no residual. It must be classified ERROR, not NOT
  APPLICABLE.

The S1 calibration (C26 synthetic tests, mutants M1–M13 and M3b, S-M1 to S-M5) and the S3 planted bugs P-M1 to P-M8
are re-run unchanged first.

## 3. The grid (fixed now; no selection afterwards)

There are two axes through the paper's point, with b₁ = 1 and λ² = 1/2 throughout:

| Axis | Values | Reason |
|---|---|---|
| **b-axis** (m² = 823/142944) | b₂ ∈ {1/5, 1/4, **1/3**, 1/2, 2/3, 1} | sphere-radius ratio from 5 to 1; b₂ = 1 is the equal-sphere case, with extra symmetry |
| **m-axis** (b₂ = 1/3) | m² = (823/142944)·k, k ∈ {1/4, 1/2, **1**, 2, 4} | mass from half to twice the paper's |

That is 9 new points, plus the paper's point, which is regression only (R1–R3). At each point the coupling is
w = 3m².

**Development values (not results; for debugging and the pilot only):** (b₂, m²) = (2/5, 823/142944) and
(1/3, (823/142944)·3/2).

## 4. What runs at each point

1. R4, R5 and §2.3 give one of: APPLICABLE, NOT APPLICABLE or STRUCTURE CHANGED.
2. **If APPLICABLE:** the S1 per-coupling job on `ctx_free`, unchanged in substance:
   - completeness rule;
   - INCONCLUSIVE on any unsettled candidate;
   - the independent checker and the generation check;
   - NUM corroboration.
3. **If APPLICABLE:** a C26-style pointwise cross-check at τ ∈ {1/20, 1/10, 1/5, 3/10, 1/2, 7/10, 9/10} and −1/5. It
   uses E2 + L3 at every real crossing root, and E1 with the S3 intertwiner (rank L = 4, L·B = L·K = 0,
   B = K·S, det S ≠ 0, T_E2·S = S·T_E1) at a fixed subset.
   - **Root order:** at each τ the real roots θ of g(θ, τ) with d₀ ≠ 0 are ordered by increasing value. A rational
     root is placed by value, and an algebraic root by its isolating interval, which is refined until disjoint.
   - The subset is the **smallest** root at τ = 1/10 and the smallest root at τ = 1/2. If there is none at a τ, that
     is recorded, with no substitute.
4. **Per-point record:**
   - the status;
   - the inputs and their read-back;
   - the structure;
   - the R4 outcome;
   - the L5 status and the types of all simple-root points;
   - the m_Q ≥ 2 points (count, types, slice or off-slice);
   - the pointwise cross-check;
   - the digests.

### 4.1 Statuses (exactly one per point)

| Status | Meaning |
|---|---|
| COMPLETE | the job ran to the end; L5 is settled; classifications done |
| INCONCLUSIVE | the job ran but an L5 candidate is unsettled |
| NOT APPLICABLE | R4 failed in a pre-specified way (§2.2), with a re-verified certificate where it applies |
| STRUCTURE CHANGED | B07, B08 or B09 do not hold in the C26 shape |
| ERROR | any computation or implementation failure, including a timeout, the budget overrun, or an unwitnessed R4b failure; never an outcome |

**Precedence and flags.**
- The R4 check runs first. It decides whether the constraint structure the method needs exists.
- If R4 gives NOT APPLICABLE, that is the **primary status**, and the §2.3 structure result is still computed and
  recorded as a separate flag (structure SAME or CHANGED).
- If R4 passes and the structure differs, the primary status is STRUCTURE CHANGED.
- ERROR overrides everything.

**Budget.** If a point exceeds 2 hours on the owner's 9900X, that **point** is ERROR (budget). The run continues with
the remaining points. The results record cannot be finalised while any ERROR stands; each ERROR must be investigated
and explained first.

Every STOP in §7 halts the whole run before a status is assigned.

## 5. Pre-registered expectations

| ID | Expectation | Kind |
|---|---|---|
| Y1 | R1–R3 at the paper's point | regression; failure is a STOP |
| Y2 | Q-M1..Q-M6, P-M1..P-M8 and the S1/C26 calibration all caught or passed | calibration; failure is a STOP |
| Y3 | per point: status | **no prediction** |
| Y4 | per COMPLETE point: whether every simple crossing is J₂ ⊕ 3J₁ | **no prediction**. Persistence at the paper's point and across 37 couplings suggests it is plausible, but nothing derived links b or m to the coupling row of L3. |
| Y5 | per COMPLETE point: the m_Q ≥ 2 points (count, types) | **no prediction** |
| Y6 | per APPLICABLE point: the pointwise cross-check agrees with L5, and every intertwiner residual is zero | consistency; failure is a STOP |

## 6. Labels and limits

- **Per COMPLETE point:** L5 is EXACT-GEN, with the settled S1 wording, on the stated model at that (b₂, m², w).
  - The inputs to L5 are validated at that point by the independent E1 reconstruction (I1–I3).
  - The certificate-free route is confirmed against the established results by the paper-point regressions (R1–R3).
  - No pinned certificate is used at a new point.
- **Structure and R4 facts:** EXACT, as computations on the stated model. They are not certificates.
- **Scope:** the 9 new points, one coupling each (λ² = 1/2). Nothing is claimed:
  - between grid points;
  - at other couplings;
  - at other c;
  - for b₁ ≠ 1 at the same ratio b₂/b₁ (that is scaling, not checked).
- **No claims about:** strong hyperbolicity, well-posedness, the paper's Theorem 4.4 off the slice, signal speeds,
  causality, or physical viability.
- **No novelty claim.**

## 7. Code, order, budget and stop rules

**Code (all new files; frozen files untouched):**
- `c26/ctx_free.py`: the certificate-free context, built on the S3 `structure()` method;
- `c26/s2zero.py`: R1–R5, Q-M1..Q-M6, and the test-function checker for R4;
- `gen43_s2.py`: the driver.
- Copies of S1 files are changed only as listed in a deviation log written before the run. The changes are
  `points.py`, `l5check.py` and `l5gen.py` taking their objects from `ctx_free`, and the certificate guard.

**Order** (enforced by the driver; each stage refuses to start until the previous one has passed):
1. S1 calibration and the S3 planted bugs, unchanged.
2. S2-0: R1–R3, Q-M1..Q-M6, and R4/R5 at the paper's point.
3. The pilot at the two development values.
4. The grid.
5. Results record, then review with a planted-error calibration copy (key to 06_StageB/PRIVATE).

**No grid quantity of any kind is computed before stage 2 passes.** That includes solvability, structure and
crossing counts.
- Any accidental evaluation of a grid quantity before S2-0 passes is an **immediate STOP**.
- The event and all affected outputs are recorded as a deviation.
- The affected results cannot be presented as coming from an unchanged execution of this pre-registration.

**Budget:** 2 hours per point. Exceeding it makes that point ERROR (budget) and the run continues (§4.1).

**STOP** (halt the whole run and investigate) on any of these:
- a Y1, Y2 or Y6 failure;
- R4a solvable but different from the frozen Y;
- an R5 read-back mismatch;
- an independent-check or generation-check failure;
- an I1–I3 failure;
- R4a with more than one solution; any R4 failure at the paper's point;
- an accidental pre-S2-0 evaluation of a grid quantity;
- an engine disagreement;
- a pinned certificate loaded at a non-paper point.

## 8. Out of scope

- Other couplings at the new points.
- c ≠ −1/3 (S3).
- The family in which the divergence identity survives as c varies (the next stage, after S2).
- Porrati–Rahman and supergravity (S4).
- Analytic proofs.
- Causality.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
