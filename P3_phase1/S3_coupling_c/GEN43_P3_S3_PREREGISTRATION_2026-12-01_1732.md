# GEN43 Paper 3: stage S3 pre-registration, version 9: the coupling coefficient c

- **Recorded:** 2026-12-01 17:32 CT, by Claude (builder). Nothing for S3 has been computed: no parametrised model
  exists, and no result at any c ≠ −1/3 has been seen.
- **Status:** a PROPOSAL. Approving this plan does not authorise running it. No S3 code is written before Sam accepts
  it after review.
- **Review:** AI only (ChatGPT, Perplexity). No human expert has reviewed this work. Passing tests are not
  mathematical correctness.
- **Builds on:**
  - S1 (results record v4, release P3-S1, DOI 10.5281/zenodo.24732872);
  - C26 (results record v1.2 and Addendum A);
  - B1 check C19 (certificates repository, `B1_constraint_cone/`).
- **Rules unchanged:**
  - the frozen Phase 2.1 bundle stays as it is;
  - no commit or push by Claude;
  - the evidence labels;
  - characteristic speeds are not signal speeds (no causality claims);
  - the Main Theorem off the slice stays a hypothesis;
  - nothing here is a physics claim about which coupling is "correct".

## Changes from version 8 (ChatGPT review of v8: GO WITH FIXES, wording only)

| # | Fix | Where in v9 |
|---|---|---|
| 1 | Every direct solve is done in exact arithmetic **in K**, with c set to its exact rational value; "exact rationals" is no longer used for the solve | §2.1 items 1 and 2(d), outcomes |
| 2 | The generic notation Q(i, √·)(c) is replaced by K(c) | §2.1 item 1 |
| 3 | Scope line: the derivation tests for a constant-matrix divergence operator of the frozen form only, not every coordinate-dependent operator; the identities hold on the coordinate patch, not only at chosen points | §2.1 item 1 (ansatz bullet) |

## History: changes from version 7 (ChatGPT review of v7: GO, with one precision suggestion; Sam chose to write it in first)

| # | Change | Where in v8 |
|---|---|---|
| 1 | Name the one exact coefficient field in which the symbolic and direct solution spaces are built and compared | §2.1 item 1 (new "Exact field" bullet) |
| 2 | The recorded pivot/denominator list covers the augmented system [M \| b] and every expression used to build the particular solution and the null-space basis | §2.1 item 2(d) |
| 3 | State the ansatz explicitly: Ŷ_A are constant matrices (as the frozen Y is), and coordinate-dependent coefficients are matched monomial by monomial | §2.1 item 1 |

No check, outcome, grid value or stop rule changed.

## History: changes from version 6 (ChatGPT review of v6: GO WITH FIXES, 1 clarification)

| # | Reviewer's fix | Where in v7 |
|---|---|---|
| 1 | Compare the symbolic and direct solves as exact **solution spaces** (a family is compared as a space, not as one member), and do this at **every** grid c, whether or not either solve reports no solution. Any disagreement where the symbolic solve is valid, including "symbolic finds solutions, direct finds none", is an ERROR. | §2.1, new item 2(d); the no-solution outcome now refers to it |

## History: changes from version 5 (ChatGPT review of v5: GO WITH FIXES, 1 fix)

| # | Reviewer's fix | Where in v6 |
|---|---|---|
| 1 | Symbolic-vs-direct agreement is required only where the symbolic solve is valid at that c. If a pivot, denominator or leading coefficient vanishes there, the symbolic result is marked non-specialisable, and the direct exact solve decides. A rank drop at an exceptional c may legitimately give solutions the generic solve does not have. | §2.1 outcomes, items (i)–(ii) (merged) |

## History: changes from version 4 (ChatGPT review of v4: GO WITH FIXES, 3 narrow fixes)

| # | Reviewer's fix | Where in v5 |
|---|---|---|
| 1 | Prove dim ker L = 12: check rank L = 4 exactly at every compared point, not only L·B = L·K = 0 and rank 12 | §2.2 item 4 (o) |
| 2 | Route 4: an action's formal adjoint is compared with Ŷ only after deriving why they should agree; otherwise the relation is reported as unresolved, not a contradiction | §2.1 item 4 and the outcomes |
| 3 | "No solution" at a grid c counts as NOT APPLICABLE only after implementation and specialisation errors are ruled out, with the symbolic and per-c systems checked against each other | §2.1 outcomes (new procedure) |
| — | Wording: "first-derivative cancellation condition" replaces "plays the role of integration by parts" | §2.1 item 1 |

## History: changes from version 3 (ChatGPT review of v3: GO WITH FIXES)

| # | Reviewer's amendment | Where in v4 |
|---|---|---|
| 1 | Derive Ŷ(c) from the frozen field equation itself (index structure, the integration-by-parts analogue, coefficient conjugation, signs), for symbolic c. The three matrix conjugations become diagnostics only. If none matches, derive the right relation instead of declaring Y invalid. | §2.1 (rewritten) |
| 2 | Record L B = 0, L K = 0 and rank B = rank K = 12 at every compared point; the intertwiner is required only where both engines are compared | §2.2 item 4 |
| 3 | arXiv:2611.30225: describe its exceptional point precisely, as not a classification of any principal symbol; record the confirmed JHEP version of arXiv:2512.10001 | §0.1 (both checked against arXiv and Springer) |
| 4 | List exactly what the independent checker rebuilds; name every runner-generated object and what checks it; do not say "everything" | §2.4 (new table) |

What the frozen source shows, and why §2.1 is now built on it:
- The frozen definitions (`bhmap_defs.py`) contain **no action**. They define the field operator
  R^ρ = Γ^{ρνσ}(D_ν ψ)_σ, with D containing X, and a divergence operator (D + Ŷ)_A, with Ŷ = Y, written so that
  (D + Ŷ)_A R^A is algebraic in ψ (= S^ρ ψ_ρ).
- So the defining property of Ŷ in this model is that **identity**, not a Hermitian or charge-conjugation adjoint.
  v1–v3 called Y "the adjoint form" without checking that. v4 derives Ŷ(c) from the identity directly.

## History: changes from version 2 (ChatGPT review of v2: GO WITH FIXES)

| # | Reviewer's required change | Where in v3 |
|---|---|---|
| 1 | Verify the formal-adjoint relation for Y(c), not only the divergence identity | §2.1 (S3-0a), §2.2 item 5; §7 stop rule |
| 2 | Verify the basis map is invertible and the matrix relation holds exactly at every c | §2.2 item 4 (an exact intertwiner S; see the correction below) |
| 3 | Specify m, λ, c₁ completely, with branches and sources | new §1.1 |
| 4 | State the l₅ result in C19's own parametrisation; the DPW map is unverified | §0, §0.1 |
| 5 | Explicit per-c statuses; an adjoint/divergence disagreement is a STOP, not NOT APPLICABLE | §4.1, §7 |
| 6 | Verify the literature, add the recent spin-3/2 papers, keep the claim modest, add a comparison table | §0.1 (each reference checked against its arXiv listing) |
| — | Reviewer clarifications: symbol-level conclusions only; EXACT-X is a computational check, not model validation; every derived object rebuilt from A_c | §0, §2.3, §6 |

**Correction of a v1/v2 error.** v1 and v2 said E1 and E2 give "the same 12×12 matrix A_c up to the documented
basis map that C26 used". That was inaccurate:
- C26 has no fixed basis map between the engines. Each engine builds its own exact basis of ker L. E1 uses a
  pivot-row basis B; E2 uses the kernel chart K_k.
- Each engine verifies its own restricted matrix exactly: E1 checks P B = B T in full.
- The two engines were compared only through **similarity invariants**: the power traces tr(T^k) for k = 1..12, and
  the rank sequences of (T ∓ r)^j.

v3 keeps those invariants and adds an **explicit exact intertwiner** between the two bases (§2.2 item 4). This is
stronger than v2's claim, and it is what the reviewer asked for.

## 0. Why this question

GEN43's Pauli coupling has one fixed structure coefficient. In both engines it is hard-coded:

    X_A = −(m/3) Γ_A + λ c₁ (F̸ Γ_A + c · Γ_A F̸),   with c = −1/3,

and the divergence-side partner Ŷ = Y (called "the adjoint form" in v1–v3; see §2.1) is

    Y_A = −(m/3) Γ_A + λ c₁ (Γ_A F̸ + c · F̸ Γ_A),   with c = −1/3.

These appear in:
- `B6_audit_q_free/bhmap_defs.py`, lines 39–40 (`self.X`, `self.Y`);
- the verifier `gen43_trackb/mv/g5.py`, lines 146–151. This builds X only; E2 does not use Y.

**How c reaches the symbol.** c enters X_A. X_A enters S^ρ through the commutator terms ½ Γ^{abρ}[X_a, X_b]. So c
reaches d₀ = det S⁰ and the principal symbol P(ξ), and hence A_c. The constraint symbol L(ξ) is built from Γ^{0jk}
and ξ only, so it does **not** depend on c. Neither does q.

**What C19 found** (EXACT-GEN; stated in **C19's own parametrisation**). C19 took c as a symbol in this one-parameter
family and wrote the coupling in a five-coefficient form, which it labels (l₁…l₅):

    (l₁…l₅) = λc₁ · (8, 3c−1, 2(3c−1), 1−3c, 2i(3c+1)).

In that form:
- the degree-of-freedom conditions C19 checks hold identically in c;
- the coefficient C19 labels l₅ vanishes if and only if c = −1/3.

C19's labels follow DPW's notation. The exact map from C19's normalisation onto DPW's original conventions has
**not** been derived or checked (§0.1). So nothing here identifies C19's l₅, or any grid value of c, with a specific
DPW model.

So −1/3 is special in one exact sense, inside C19's parametrisation. S3 asks whether it is special for the
obstruction.

> **The S3 question.** At the paper's m, λ, b and the witness coupling, for coefficients c other than −1/3: does the
> Jordan defect at the light-cone crossings persist? The defect is J₂⊕3J₁ on ker L at every simple crossing (C26).
> Or are there values of c at which some or all crossings become semisimple?

**What the answer means.**
- The conclusion concerns only **this reduced principal symbol** (A_c on ker L) and its eigenspaces at the crossings,
  on this background, at this coupling.
- If the defect disappears at some c, that is a candidate direction within this family. It is **not** evidence of
  strong hyperbolicity of the full system, of a well-posed Cauchy problem, of causal propagation, or of a cure of the
  field theory. Those would need separate work.
- If the defect persists at every c tested, the obstruction is not an artefact of the one textbook coefficient, at the
  8 values tested.

**What this question is not.** It is not a test of the Porrati–Rahman or supergravity cures (stage S4). Those need an
all-orders G(F), T(F) completion or the KMNS mapping derivation. Neither is representable in this linear-in-F
family, and neither is attempted here.

### 0.1 Prior work

This is a selective search: arXiv, journal pages and Physics Stack Exchange, on 2026-12-01. It is not a literature
review. Each arXiv entry below was checked against its arXiv listing for title and authors. A journal reference is
given only where the listing shows one.

**Foundational:**
- **Johnson–Sudarshan**, Ann. Phys. 13 (1961) 126. The minimally coupled charged spin-3/2 field is inconsistent at
  the canonical level.
- **Velo–Zwanziger**, Phys. Rev. 186 (1969) 1337. The minimally coupled equations have characteristic surfaces
  outside the light cone in external fields.
- **Madore–Tait**, Commun. Math. Phys. 30 (1973) 201, and **Madore**, Phys. Lett. B 55 (1975) 217. Shock-wave
  (characteristic) analysis of interacting higher-spin equations; including gravity in an Einstein–Maxwell
  background changes the characteristic surfaces.
- **Deser–Pascalutsa–Waldron (DPW)**, Phys. Rev. D 62 (2000) 105031, hep-th/0003011.
  - The general non-minimally coupled charged massive spin-3/2 model, with coefficients l₁…l₅.
  - In flat space with constant fields, every member they examine has a critical field strength beyond which
    propagation is pathological.
- **Deser–Waldron**, hep-th/0112182 (2002). Gravitational coupling gives causality bounds for charged massive
  spin 3/2.
- **Porrati–Rahman**, Phys. Rev. D 80 (2009) 025009, arXiv:0906.1432. Non-minimal couplings, non-polynomial in F,
  that propagate only physical modes inside the light cone in a constant background. This is outside the S3
  family (stage S4).

**Recent:**
- **Benakli–Daniel–Ke**, arXiv:2302.06630 (DOI 10.1007/JHEP03(2023)212). Charged massive spin 3/2 and spin 2
  from the first massive level of the open superstring, in a constant background; the equations include extra
  lower-spin fields.
- **Delplanque–Skvortsov**, arXiv:2406.14148 (DOI 10.1007/JHEP08(2024)173). An action for a massive spin-3/2 field
  in a constant background, related to the chiral approach.
- **Benakli**, arXiv:2512.10001 (2025). Effective equations of motion for massive spin 2 and spin 3/2 with generic
  g, in constant backgrounds, organised as an EFT in powers of F; algebraic consistency is restored perturbatively.
  - Published: JHEP 2026, issue 2, article 193, DOI 10.1007/JHEP02(2026)193, 18 February 2026. This was confirmed on
    the Springer page; the arXiv listing does not yet show it.
  - Its EFT coefficient (written c_{Δ,3/2} by the reviewer) is a different operator in a different formulation. It
    is **not** GEN43's c.
  - The reviewer reports that its strong-hyperbolicity appendix concerns the spin-2 system; that was not checked
    here.
- **Phys. Rev. D DOI 10.1103/qpnl-91n5** and **arXiv:2606.17139** ("Planck mass gravitinos in Einstein–Maxwell
  backgrounds"). The consistency bound for charged massive spin 3/2 once Einstein–Maxwell gravity is included.
- **Siahaan**, arXiv:2611.30225 (2026). A different charged spin-3/2 model (chiral Feshbach–Villars), not the
  Rarita–Schwinger system.
  - Its abstract says the covariant characteristics are lightlike in smooth backgrounds.
  - It reports that at g = 2, at the critical field |qB| = m²/2, each chiral block develops a **second-order
    exceptional point**. That concerns its Hamiltonian / Landau-level spectral problem, which the abstract keeps
    separate from hyperbolicity.
  - It is **not** a classification of the Jordan structure of any principal symbol, and not of GEN43's.

**Hyperbolicity background:**
- **Frauendiener**, J. Math. Phys. (1995), "On spin-3/2 systems in Ricci flat space-times". The massless spin-3/2 system in Dirac form splits into a symmetric
  hyperbolic evolution system plus constraints. The constraints propagate if and only if the background is an
  Einstein space.
- Standard definitions: strong hyperbolicity requires a diagonalisable principal symbol with real eigenvalues; a
  non-trivial Jordan block means it fails. These are standard in the well-posedness literature (for example
  arXiv:0805.0068, arXiv:1705.04370).

**Forums.** Physics Stack Exchange and nLab have general discussions of the Velo–Zwanziger problem and spin-3/2
consistency. None addresses diagonalisability of this symbol. They are background only and support no claim here.

**Comparison (what each work studies):**

| Work | Field variables | Background | Coupling family | Approximation | Object studied | Jordan structure classified? |
|---|---|---|---|---|---|---|
| Velo–Zwanziger 1969 | RS ψ_μ | flat, external EM | minimal | none | characteristic surfaces | no |
| DPW 2000 | RS ψ_μ | flat, constant EM | non-minimal, linear in F (l₁…l₅) | none | DoF, unitarity, characteristic determinant | no |
| Porrati–Rahman 2009 | RS ψ_μ | flat, constant EM | non-polynomial in F | constant field | causal propagation, DoF | no |
| Delplanque–Skvortsov 2024 | massive spin 3/2 (chiral link) | flat, constant EM | their own action | constant field | consistent action | not reported |
| Benakli 2025/JHEP 2026 | projected spin-3/2 EFT | flat, constant EM | generic g, EFT operators | perturbative in F | algebraic consistency | not reported |
| Siahaan 2026 (2611.30225) | chiral Feshbach–Villars spin 3/2 (not RS) | flat, constant magnetic | g-dependent, its own model | none stated | spectrum (Landau levels), characteristics | second-order exceptional point in its spectral problem; **not** a principal-symbol Jordan classification |
| Einstein–Maxwell papers (2606.17139 etc.) | RS ψ_μ + gravity | Einstein–Maxwell | minimal / mild non-minimal | various | characteristic cone, mass bounds | no |
| **GEN43 S3** | RS ψ_A on ℝ×S²×S² | curved, parallel magnetic F | linear in F, one parameter c | **none (exact)** | **Jordan structure of A_c on ker L at light-cone crossings** | **yes (the question)** |

"Not reported" means the parts checked here do not report it. It does not mean the work was shown not to contain it.

**How this bears on S3.**
- DPW's result concerns characteristic speeds and hyperbolicity at a critical field strength in flat space. S3 asks
  whether a specific reduced symbol is diagonalisable at the light-cone crossings, on this curved background, at one
  fixed coupling. So DPW does not settle S3.
- None of the works found classifies the Jordan structure of this symbol.
- Neither DPW nor any other work found implies the S3 outcome in either direction (X4 makes no prediction).
- **No novelty claim is made.** A selective search is not evidence of novelty.

## 1. Scope

Varies: c, at the pre-fixed values in §3. Everything else is held fixed (§1.1).

Fixed:
- the witness coupling w = μ² = 823/47648 (one coupling only);
- the ray ξ′(τ) = (2τ, 0, 1−τ², 0), r = 1+τ²;
- the domain d₀ ≠ 0, |τ| < 1. d₀ is recomputed at each c, because it depends on c.

Other couplings, other backgrounds, and the c-continuum are later steps. Each needs its own pre-registration.

### 1.1 Complete model inputs (all exact; c is the only varied parameter)

| Input | Value | Source (frozen; read only) |
|---|---|---|
| Gamma matrices Γ^A, A = 0..4 | Γ⁰ = iσ₃⊗1, Γ¹ = σ₁⊗σ₁, Γ² = σ₁⊗σ₂, Γ³ = σ₁⊗σ₃, Γ⁴ = σ₂⊗1 | `bhmap_defs.py` lines 11–12 |
| metric η | (−1, 1, 1, 1, 1); Γ_A = η_A Γ^A | `bhmap_defs.py` line 13 |
| background F_AB | F₁₂ = −F₂₁ = b₁, F₃₄ = −F₄₃ = b₂ | `bhmap_defs.py` line 34 |
| b₁, b₂ | 1, 1/3 | paper; C26 `e1.py` docstring |
| m | m = +√(823/142944), so m² = 823/142944 (branch m > 0) | paper; C26 `e1.py` `_model()` |
| c₁ | i·√(3/128) = i√6/16 | `bhmap_defs.py` line 33 |
| λ | λ = μ/(√6·m), branch λ > 0; at the witness, λ² = w/(6m²) = 1/2, so λ = 1/√2 | `g5.py` lines 13–16; C26 `e1.py` |
| λc₁ | i·√6·λ/16 = i·μ/(16m); at the witness, i√3/16 | `g5.py` lines 146–147 (lamc1 = i·lt/16, lt = √6·λ) |
| μ | μ = √w = √(823/47648) > 0 (branch μ > 0) | S1 witness |
| q | (1 + ε)·μ/3, with ε = θ/μ. θ is the crossing variable solved for, not an input. ε = 0 is the slice. | `g5.py` line 153; C26 `e1.py` |
| π′ | 1/2 | paper; C26 `e1.py` |
| κ | 1 | `bhmap_defs.py` line 29 (docstring) |
| **c** | **the grid of §3** (−1/3 is the frozen value) | this plan |

The paper's own relations (q = λ√(2/3)·m on the slice, μ = √6·m·λ) are unchanged. c does not enter any of these
inputs.

## 2. Stage S3-0: the parametrised model (must pass before any c ≠ −1/3 is read)

### 2.1 S3-0a. Two parametrisations and the derivation of Ŷ(c)

Both parametrisations are new files. The frozen verifier and `bhmap_defs.py` are never edited.
- **E2-c:** a copy of the verifier's X_A builder with c an exact rational (`Fraction`).
- **E1-c:** a copy of `bhmap_defs`' X and Y with c an exact SymPy Rational.
  - Proposed form: Y_A(c) = −(m/3)Γ_A + λc₁(Γ_A F̸ + c·F̸Γ_A). It is accepted only if it equals the derived Ŷ(c).

**Deriving Ŷ(c) (rewritten in v4).** Ŷ(c) is derived, not proposed and then tested.

1. **Primary route: from the frozen field equation, with c symbolic.**
   - Take the frozen operator definitions as text: R^ρ = Γ^{ρνσ}(D_ν ψ)_σ, (D_B ψ)_C as in `bhmap_defs.py` lines
     65–68, and the divergence operator (D + Ŷ)_A V^A as in lines 74–78. Include the frame connection ω, the spin
     connection Ω, the gauge term iqA, the index raising and lowering by η, and the index interchange in Γ^{ρνσ}.
   - Treat Ŷ_A (A = 0..4) as five unknown **constant** 4×4 matrices: 80 unknown entries. This is an ansatz; the frozen
     Y is constant in the chart. The frame and spin connections bring in cot θ₁ and cot θ₂. Every identity is imposed
     coefficient by coefficient in the monomials of cot θ₁ and cot θ₂, treated as independent indeterminates, so
     the system has constant coefficients. The resulting identities hold on the whole coordinate patch, not only at
     chosen coordinate values. Scope: this tests for a constant-matrix divergence operator of the frozen form only,
     not for every conceivable coordinate-dependent operator; NOT APPLICABLE is stated within that scope.
   - **Exact field.** All symbolic and direct solves, and their comparison, are done in one field:
     - K = Q(i, √3, m), with m² = 823/142944, μ = √3·m (so μ² = w = 823/47648) and λc₁ = i·μ/(16m) = i√3/16;
     - c is adjoined as an indeterminate, K(c), for the symbolic solve, and set to its exact rational grid value for the
       direct solve, which is done in exact arithmetic in K.
     - Elements are stored in a fixed basis of K over Q(i): {1, √3, m, √3·m}, with rational real and imaginary parts.
       The code checks exactly that [K : Q(i)] = 4, i.e. that m² is not a square in Q(i, √3).
     - q (which carries θ) does not enter the first-derivative cancellation condition. If the derivation shows that
       it does, θ is adjoined as a further indeterminate, and this is recorded as a deviation.
   - Expand (D + Ŷ)_A R^A for X = X(c), c symbolic. Collect the coefficient of every first derivative e_N(ψ_S).
     The second derivatives cancel by the antisymmetry of Γ^{ANS}; this cancellation is itself checked, not assumed.
   - Require every first-derivative coefficient to vanish identically (the **first-derivative cancellation
     condition**). This is an exact coefficient cancellation, not integration by parts. It gives a linear system for
     Ŷ over K(c) (K is defined in the next bullet).
   - Solve it exactly. Record the solution space: unique, empty, or a family, with its dimension.
2. **What must hold.**
   - (a) At c = −1/3 the solution space contains the frozen Y (`bhmap_defs.py` line 40), entry by entry.
   - (b) For symbolic c, the derived solution equals the proposed Y(c) = −(m/3)Γ_A + λc₁(Γ_A F̸ + c·F̸Γ_A).
     If the solution space is a family, the proposed Y(c) must lie in it, and the record states which member is
     used and why.
   - (c) The algebraic remainder (D + Ŷ(c))_A R^A then equals S^ρ(c)ψ_ρ, with S^ρ(c) built from X(c) as in
     `bhmap_defs.py` lines 49–52. This is the divergence identity, now checked with c symbolic and at every grid c.
   - (d) **Symbolic/direct consistency, at every grid c** (new in v7; it applies whatever either solve finds).
     - At each grid c, the linear system is also solved directly, in exact arithmetic in K, with c set to its exact
       rational value.
     - Every denominator, pivot and leading coefficient used in the symbolic solve is evaluated at that c. The
       recorded list covers the whole augmented system [M | b]: every pivot of its fraction-free row reduction over
       K[c], and every denominator in the expressions that build the particular solution and the null-space basis.
       Each is stored as a polynomial in c with coefficients in K, and its zeros are compared exactly with the grid.
     - **If none vanishes**, the symbolic solve is valid at that c, and the two solution spaces must be equal as exact
       affine spaces. Both are written as particular solution + span(null-space basis); both empty counts as equal.
       Equality is checked by: equal dimension; the symbolic particular solution, specialised, satisfies the direct
       system; and every specialised symbolic null vector lies in the direct null space, and conversely.
     - Any mismatch is an **ERROR**. That includes the symbolic solve giving solutions while the direct solve gives
       none, and the reverse.
     - **If any vanishes**, the symbolic result is recorded as **non-specialisable at this c**, and no agreement is
       required. A rank drop can legitimately change the solution space there. The direct exact solve in K then
       decides for that c.
     - The result of (d) is recorded at every grid c: valid and equal, or non-specialisable.
3. **Secondary route: diagnostics only.** The three matrix conjugations of v3 are tested at c = −1/3 and with c
   symbolic, and whichever matches is recorded. These are the Dirac form Γ⁰X_A†(Γ⁰)⁻¹, the charge-conjugation form
   CX_AᵀC⁻¹, and their combination, each with a sign or phase η ∈ {±1, ±i}. They are **not** assumed to exhaust the
   possibilities. A match, or no match, does not decide anything; route 1 decides.
4. **If an action is found.** The frozen source `scripts/rs_model.py` and the paper text are searched for a quadratic
   action. If one exists, the formal adjoint of its field operator is derived from it as well, with spinor
   conjugation, index raising and lowering and interchange, complex conjugation of coefficients, integration by
   parts, and the sign or phase of the bilinear.
   - An action's formal adjoint and the divergence-side Ŷ are different constructions. They are compared only after
     a derivation establishes, from the action and the field equation, that they should be the same operator.
   - If that derivation succeeds and they still differ: STOP and investigate.
   - If no such derivation is found, the relationship is reported as **unresolved**. That is neither a contradiction
     nor a STOP; route 1 decides.
   - If no action exists in the frozen sources, the record says so, and route 1 stands alone.
5. **Write-up.** The derivation is written as a short note with the exact solve attached. It is AI-written and
   AI-reviewed only.

**Outcomes (decided at S3-0, before any grid value is read):**
- 2(a) fails, so the frozen Y is not in the derived solution space at −1/3: **STOP**. Either the derivation or the
  reading of the frozen code is wrong. Investigate; the plan is revised and re-reviewed.
- 2(b) fails, so the proposed Y(c) is not the derived one: **STOP** (a builder error). Ŷ(c) is then defined as the
  derived solution, and S3-0 is re-run. This is never a result about the Jordan defect.
- Route 4 disagrees with route 1 after a derivation that they should agree: **STOP**, and investigate. Without that
  derivation, the relationship is reported as unresolved (item 4).
- Any 2(d) mismatch at any grid c: **ERROR**, investigated before anything at that c is classified.
- The direct solve has **no solution** at some grid c. This is **not** classified straight away. First all of these
  must hold:
  - (i) **2(d) passed at this c.** Either the symbolic solve is valid there and is also empty, or it is recorded as
    non-specialisable.
  - (ii) the direct exact solve in K is the one that decides.
  - (iii) **An inconsistency certificate.** For a direct solve with no solution, a certificate is produced and
    re-verified independently: an exact left-null vector y with y·M = 0 and y·b ≠ 0, for the system M·Ŷ = b. The
    checker rebuilds M and b from X(c) itself.
  - (iv) **No implementation error.** The same system at c = −1/3 must be solvable and contain the frozen Y
    (check 2(a)). The planted bugs P-M1 to P-M8 must have been caught.

  Only if (i)–(iv) all pass is that c **NOT APPLICABLE**, reported with the certificate. If any of them fails, it is
  an **ERROR** and is investigated; it is never a mathematical non-existence result. NOT APPLICABLE says nothing about
  the model beyond the absence of a divergence operator of this form.
- 2(c) fails at some c while 2(a) and 2(b) hold: **NOT APPLICABLE** at that c, reported.

### 2.2 S3-0b. Exact regression at c = −1/3 and identities at every c

All of these must hold exactly. Any failure is a STOP.
1. **Regression.** E2-c(−1/3) equals the frozen verifier's X_A, entry by entry, for every A. E1-c(−1/3) equals
   `bhmap_defs`' X and Y, entry by entry. The compared matrices are written out and recorded, not just their digests.
2. **Digests.** The S1 code run at c = −1/3 through the parametrised engines reproduces the C26 witness digests: L5
   `2f40409e…c201` and evidence `1cc57594…b1b0`. The exact objects entering each digest (the files and their
   canonical serialisation) are listed in the record, so a match states what was compared.
3. **Generic-c identity** (at every grid c, and with c symbolic): X_A(c) − X_A(−1/3) = λc₁(c + 1/3)·Γ_A F̸ exactly,
   in both engines. The Y counterpart, Y_A(c) − Y_A(−1/3) = λc₁(c + 1/3)·F̸ Γ_A, is checked in E1.
4. **Basis intertwiner (new in v3).** It replaces v2's "documented basis map".
   - Each engine exposes its exact basis of ker L(ξ): E1's B (16×12) and E2's chart K (16×12). If E2's chart is not
     exposed by the frozen code, a new wrapper recomputes it from the same definition.
   - L(ξ) does not depend on c (§0), so the bases do not either. That independence is itself checked: L is recomputed
     at every grid c and compared entry by entry.
   - At every ξ where both engines are compared (E2 alone at points where E1 is not run needs no intertwiner):
     - (o) verify exactly: rank L = 4 (so dim ker L = 16 − 4 = 12); L·B = 0 and L·K = 0; rank B = rank K = 12.
       Together these prove that B and K are both bases of the whole of ker L. C26's E1 already checks rank L = 4;
       v5 requires it on both sides and records it;
     - (i) solve B = K·S exactly for the 12×12 matrix S;
     - (ii) verify B = K·S in full (16×12);
     - (iii) verify det S ≠ 0 exactly (the invertibility certificate);
     - (iv) verify T_E2 · S = S · T_E1 exactly; this residual must be the zero matrix.
   - Recorded: the checks (o), S, det S, and the residual. The intertwiner is accepted only if (o) passes and the
     residual is zero. A singular S, or a non-zero residual, is a **validation failure (STOP)**. It
     is never a result about the Jordan structure.
   - The C26 similarity invariants (power traces k = 1..12; rank sequences of (T ∓ r)^j) are also kept, as before.
5. **Ŷ(c) and the divergence identity, at every grid c.** These are the §2.1 checks 2(b) and 2(c) evaluated at each
   grid value. They are in addition to the symbolic-c derivation, not a replacement for it. The outcomes are as in
   §2.1. A disagreement between the checks is never silently classified.

### 2.3 S3-0c. Re-deriving everything C26 takes from certificates

At c = −1/3, C26 takes these from the pinned B-certificates:
- the block pattern (B07);
- the rank bound rank(A − r) ≤ 8 (B08);
- the factorisation charpoly = (x² − r²)⁴ Q̂ (B09);
- the crossing polynomial g = Q̂(r) (B20).

At each grid c, all four are **recomputed exactly** from A_c, as polynomials in θ and τ at the fixed w. They are
checked as exact identities in the same basis and conventions the pointwise analysis uses: E2's chart, with the
intertwiner of §2.2 item 4 linking it to E1.

**Every derived object the C26/S1 pipeline uses is rebuilt from A_c at that c.** That includes d₀(c), Q̂_c, g_c,
Q′_c, the L5 elimination inputs, and the E1-exclusion certificate data (D-S4). **No pinned C26 polynomial,
certificate or digest is reused at any c ≠ −1/3.** The code enforces this: the S3 driver refuses to load a C26/B
certificate unless c = −1/3, and a planted test (P-M6) checks that refusal.

- If the factorisation has the same shape (a quartic Q̂_c), the C26/S1 machinery applies with g_c = Q̂_c(r).
- If the shape changes (for example a different power of (x² − r²), or a different degree of Q̂), that c is
  **STRUCTURE CHANGED**. It is reported with the new factorisation, and the C26 method is not applied there.

### 2.4 S3-0d. Planted bugs for the parametrisation

All must be caught before the grid is read.
- **P-M1:** c is ignored in one engine (the −1/3 left hard-coded). Caught by the generic-c identity (§2.2 item 3).
- **P-M2:** the sign of c is flipped in one engine. Caught by the intertwiner residual (§2.2 item 4) and the identity.
- **P-M3:** c multiplies the wrong term (F̸Γ_A instead of Γ_A F̸). Caught by the identity.
- **P-M4:** c is passed as a float. Caught by an exactness type check and the identity.
- **P-M5:** a job computes at a different c from the one it reports. Caught by a read-back of c from the job's own
  evidence, as S1 read back w, and by the independent checker rebuilding from the expected c.
- **P-M6 (new):** a pinned C26 certificate is loaded at c ≠ −1/3. Caught by the driver's refusal (§2.3).
- **P-M7 (new):** Y(c) built with c on the wrong term (Γ_A F̸ + c·F̸Γ_A swapped). Caught by §2.1 check 2(b).
- **P-M8 (new):** E2's basis is replaced by a different (still valid) basis of ker L without updating S. Caught by
  B = K·S failing (§2.2 item 4 (ii)). This shows the intertwiner check is live.

**Independent checker coverage (v4: listed exactly; "everything" is not claimed).** The checker (SymPy only; no
python-flint and no runner code) reads only the expected c, the expected w and the §1.1 inputs. It never accepts a
runner-supplied matrix or coefficient as an input. It does compare its own results with the runner's evidence.

| Object | Checker rebuilds it independently? | If not, what checks it |
|---|---|---|
| X(c), Ŷ(c), S^ρ(c) | yes | — |
| d₀(c) = det S⁰(c) | yes | — |
| A_c (restricted symbol on ker L, along the ray) | yes | — |
| charpoly factorisation (x² − r²)⁴·Q̂_c, and Q̂_c | yes (factorisation recomputed and multiplied back) | — |
| g_c = Q̂_c(r) and its leading coefficient in θ (no real zeros) | yes | — |
| Q′_c(r) factor | yes | — |
| the conditions F_{j,k} (adj rows, 3×3 minors, real and imaginary parts, same order) | yes | — |
| the row polynomials G_j (resultant/gcd elimination) | **no**: runner-generated (python-flint) | (1) the independent generation check G1–G4 (`l5gen`: a different method, random combinations with exact resultants by evaluation and interpolation, through which every real candidate root must be accounted for); (2) the checker's spot check of gcd = 1 at three rational τ₀ (not a proof); (3) the exact factor check content·∏ factor^mult = G_j |
| the factorisation of G_j, irreducibility, real-root counts in (−1, 1) | yes (exact; Sturm) | — |
| the settlement certificates Σ u_i P_i = d in Q[τ]/(f)[θ] | yes (re-verified exactly) | — |
| the D-S4 exclusion: d₀(c) = q·d, and the E1 exclusion certificate d₀·Q′(r) = q·d | yes (re-verified exactly, with d₀(c) and Q′_c rebuilt) | — |
| the m_Q ≥ 2 certificates d = s·g + t·F_mq, g = (g/d)·d, F_mq = (F_mq/d)·d | yes (re-verified exactly) | — |
| the classification of rational-τ points (from the point pipeline) | **no**: runner-generated | the C26-style pointwise grid at that c (§4 item 3), with E1 and the intertwiner at a fixed subset |

The G_j row is the one known gap. It is the same in S1, and it is stated in the results record as it was there.

The S1 calibration is re-run unchanged first: the C26 synthetic tests, mutants M1–M13 and M3b, and S-M1 to S-M5.
These are regression tests only; P-M1 to P-M8 are the S3-specific calibration.

## 3. The c grid (fixed now; no selection afterwards)

**c ∈ {−1, −2/3, −1/2, −1/3, −1/4, −1/6, 0, 1/3, 1}**: 9 values, 8 of them new. (Unchanged from v1; the review found
it sound.)

| c | Why it is in the grid |
|---|---|
| −1 | F̸Γ_A − Γ_AF̸ = [F̸, Γ_A], the pure commutator |
| −2/3, −1/2 | between the commutator and the paper's value |
| −1/3 | the paper's value: regression only (§2) |
| −1/4, −1/6 | the near side of −1/3 |
| 0 | no Γ_AF̸ term at all |
| 1/3 | mirror of the paper's value |
| 1 | {F̸, Γ_A}, the anticommutator |

**Development values (not results; for debugging and the feasibility pilot only):** c = −2/7 and c = 1/5, both off the
grid.

## 4. What runs at each grid c

1. §2.2 items 3–5 and §2.3, giving APPLICABLE, NOT APPLICABLE or STRUCTURE CHANGED.
2. **If APPLICABLE:** the S1 per-coupling job at the witness coupling, with every derived object rebuilt at that c
   (§2.3). It includes, unchanged:
   - the L5 elimination (completeness rule; INCONCLUSIVE on any unsettled candidate);
   - the m_Q ≥ 2 classification (`sweep_mq2.py`);
   - the E1 exclusion (D-S4), with its certificate recomputed at that c;
   - the independent SymPy checker, rebuilding from the expected c and w;
   - the independent generation check with G1–G4;
   - NUM corroboration.
3. **Also, if APPLICABLE:** a C26-style pointwise grid at that c: τ ∈ {1/20, 1/10, 1/5, 3/10, 1/2, 7/10, 9/10} and the
   mirror −1/5. Every real crossing root goes through the exact point pipeline (E2 + L3, plus E1 at a fixed subset,
   with the intertwiner check), as an independent cross-check of L5(c).
4. **Per-c record:**
   - the status (§4.1);
   - the factorisation found;
   - the derived Ŷ(c) solution space and the diagnostic conjugation matches;
   - the intertwiner S, det S and residuals;
   - the L5 status;
   - the types of all simple-root points;
   - the m_Q ≥ 2 points (count, types, slice or off-slice);
   - the read-back c and w;
   - the digests, and the list of objects each digest covers.

### 4.1 Per-c status (exactly one per c; a mathematical outcome is never mixed with a failure)

| Status | Meaning | Kind |
|---|---|---|
| COMPLETE | the registered analysis ran to the end; the L5 result and the classifications are settled | outcome |
| INCONCLUSIVE | the analysis ran, but could not settle the mathematical question (for example, an unsettled L5 candidate) | outcome |
| NOT APPLICABLE | no divergence operator Ŷ(c) of the frozen form exists, or the divergence identity's remainder is not S^ρ(c)ψ_ρ (§2.1), so the C26 analysis does not apply at this c. This says nothing about the model at that c beyond that; it does not exclude c physically. | outcome |
| STRUCTURE CHANGED | the factorisation shape differs from C26's, so the C26 analysis is not applied; the new structure is reported | outcome |
| ERROR | a computation or implementation failure, including any timeout or budget stop | failure: investigate |

- A timeout, or the 2-hour budget stop, is ERROR. It is **never** converted into a mathematical conclusion.
- The STOP conditions of §7 halt the whole run before any status is assigned.

## 5. Pre-registered expectations

| ID | Expectation | Kind |
|---|---|---|
| X1 | §2.2 regression at c = −1/3: matrices identical; both C26 witness digests reproduced; the frozen Y lies in the derived Ŷ solution space (§2.1 check 2(a)) | known regression check; failure is a STOP |
| X2 | §2.4: P-M1 to P-M8 all caught | calibration; failure is a STOP |
| X3 | For each new c: its status (§4.1) | **no prediction** |
| X4 | For each COMPLETE c: whether every simple-root crossing in the domain is J₂⊕3J₁, or some are semisimple | **no prediction.** C19's l₅ result (in C19's parametrisation) singles out −1/3, but no derivation links it to the coupling row of L3. DPW and the other prior work (§0.1) concern different questions or models. Neither persistence nor disappearance is implied. Both are reportable. |
| X5 | For each COMPLETE c: the number and types of real m_Q ≥ 2 points | **no prediction** |
| X6 | For each APPLICABLE c: the pointwise grid agrees with L5(c), and every intertwiner residual is zero | consistency check; a failure is a STOP |

## 6. Labels and limits

- **Per c:** L5 gets the same label as in S1 (EXACT-GEN, with the settled wording), but only on the c-parametrised
  model. That model is new code. It is validated by the S3-0 regression, the identities, the Ŷ derivation and the
  intertwiner, not by an earlier certificate.
- **EXACT-X:** the structure facts at c ≠ −1/3 are exact computations in two implementations of the same stated
  model. Their agreement is an **independent computational check**. It is not independent validation of the model, of
  the paper's derivation, or of the Ŷ derivation, which is itself AI-written. The two engines share the stated model,
  so their agreement cannot validate the derivation of that model.
- **Scope of statements:** the 8 new c values, at one coupling only, for this reduced symbol. Nothing is claimed
  between grid values of c, at other couplings, or for other m, b₁, b₂.
- **No claims about:**
  - strong hyperbolicity of the full system;
  - well-posedness;
  - signal speeds or causality;
  - the physical viability of any c;
  - other formulations (EFT, chiral, string-derived) or generic-g models.
- **No novelty claim** (§0.1).
- **Characteristic speeds are not signal speeds.**

## 7. Engine, budget and stop rules

**Code (all new files; nothing frozen is edited):**
- `c26/model_c.py`: E1-c and E2-c, the Ŷ derivation solve and the diagnostics, the identities, the intertwiner, and the structure
  re-derivation.
- `gen43_s3.py`: the driver. It reuses the S1 sweep layer (jobs, read-back, cache, completeness, summary), with c as
  the job parameter. It refuses to load pinned certificates when c ≠ −1/3.

**Feasibility pilot first,** at the development values only. It measures the cost of recomputing the characteristic
polynomial of A_c and its factorisation. At c = −1/3 this was done once, in Stage B, so its cost in the current code is
unknown.
- If one c takes more than 2 hours on the owner's 9900X: stop and report (status ERROR for budget). The plan would
  then be revised and re-reviewed, for example to compute the factorisation once with c symbolic.
- Pilot results are development data only.

**Runs:** the sandbox pilot, then the full grid in the sandbox, then the owner's re-run on the 9900X.

**STOP** (halt the whole run and investigate) on any of these:
- an X1, X2 or X6 failure;
- the §2.1 derivation failing 2(a) or 2(b), or route 4 disagreeing with route 1 after a derivation that they should
  agree;
- a singular intertwiner, or a non-zero intertwiner residual;
- a read-back mismatch of c or w;
- an independent-check failure;
- an engine disagreement;
- a pinned certificate loaded at c ≠ −1/3.

NOT APPLICABLE, STRUCTURE CHANGED and INCONCLUSIVE are outcomes; they are reported. ERROR is a failure; it is
investigated, and never reported as an outcome.

**Order after Sam's acceptance:**
1. Write `model_c.py` and the driver.
2. Run the S1 calibration again.
3. The §2.1 Ŷ derivation (symbolic c); the §2.2 regression; P-M1 to P-M8.
4. The feasibility pilot (development c values).
5. The grid.
6. Results record, then review with a planted-error calibration copy (key to 06_StageB/PRIVATE).

## 8. Out of scope

- Couplings other than the witness.
- Other m, b₁, b₂ (stage S2).
- Porrati–Rahman and supergravity (stage S4).
- Simulations (stage S5).
- Statements between grid c values.
- Nonlinear-in-F couplings.
- Analytic proofs.
- Causality.
- The full 16×16 operator's well-posedness.
- Deriving the DPW normalisation map (possible later; not needed for S3).

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
