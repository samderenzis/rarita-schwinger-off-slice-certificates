# GEN43 — Round 5 adversarial review (Claude, 2026-11-29 19:30 CT)

**Who wrote this, and what it is not.** I (Claude) built most of what is reviewed here: the persistence draft, the
lemma, the companion note and checks C1–C14. So this is **not an independent review**. It is a self-audit against the
round-5 brief, plus new checks run to settle the brief's questions. I had the brief's one-line summary of ChatGPT's
round-4 findings, not ChatGPT's full text. No human has reviewed any of this. AI agreement is not human review, and
passing checks are not mathematical proof.

**Sources inspected.** These are the files in `GEN43_CHATGPT_SEND_R4D_2026-11-29_1530.zip`, plus the repository code
behind them (`gen43_trackb/mv/g5_claims.py` for B07; `B1_persistence_checks/` and `B1_h11_and_limits/` for the
scripts and results). The rendered note was read through `pdftotext -layout` and page images; main.pdf was not
re-rendered in this pass. New this round:
- **C13:** EXACT in Q(i), at the paper's witness.
- **C14:** NUM, at the four off-slice points.
- A full owner-style test run of the C4/C8/H11-LINK/C12 run kit. All 34 result lines are identical to the build logs.

---

## Part I — Executive findings (most serious first)

### F1 — GAP (serious): the "whole curve" claim rests on numerical classification

- **Where:** companion note 0.5, abstract (p. 1) and §5 (p. 4).
- **Abstract:** "Along the whole crossing curve at the witness coupling they fail only where det S⁰ = 0."
- **§5, p. 4:** "So on the real witness curve inside |τ| < 1, H3 and H12 hold at every point with d₀ ≠ 0, and the
  type is J₂ ⊕ 3J₁ except at the slice node and the triple crossings."
- **Defect.**
  - The exact part is the C3 resultants and their gcd (degree 260). These are EXACT-GEN: SymPy, one engine.
  - The step from the gcd to "rank(A − r) = 8 only where d₀ = 0" classifies each real root θ₀ and each real τ by
    singular values (`c3_exceptional_set.py`, lines 170ff.). The script itself labels this NUM. The ratio s₈/s₁ ≈ 1e-50
    at candidates, together with d₀ ≈ 4e-53, is strong evidence but not an exact rank certificate.
  - The abstract states the result without a label. §5 has an [EXACT-GEN + NUM] header, but its conclusion
    sentence is unqualified.
- **Attempted counterexample.** A real root of the gcd where d₀ ≠ 0 but every 8 × 8 minor of the three chosen
  minors vanishes. The rank could then still be 8 through a fourth minor, or below 8.
  - The three-minor gcd only gives *candidates*. A candidate where the three minors vanish but rank is 8 is
    harmless.
  - A candidate where the rank really drops and d₀ ≠ 0 would be a real exception.
  - The numerics say no such candidate exists. The proof does not.
- **Correction (wording):** "Numerically (C3: exact resultants, numerical classification of their real roots), on
  the real witness curve inside |τ| < 1 the hypotheses fail only where det S⁰ = 0 …". In the abstract: "numerically,
  along the whole crossing curve …". To make it exact, see Part VI, item 1.

### F2 — ERROR (label conflict): H11 in note §7 against the correction note

- **Where:** note §7.
- **Note §7:** "So H11 holds at the four points with one step of computer algebra."
- **Correction note:** H11 is not certified at any off-slice point.
- **Classification.** This is **an exact but non-independent symbolic derivation presented with a stronger word
  than the project's own definitions allow**. It is not a mathematically false claim.
  - CHECK 5 with symbolic q and covector is an exact SymPy identity.
  - The H11-LINK step (det S⁰, d₀·M·P_sym = B_num, L_sym = L) is exact in two engines. The engines share the model
    definition, so they are not independent derivations of the principal symbol.
  - Neither meets requirement F3 for CERTIFIED (verifier-checked, independent of the generator).
- **Replacement text:** "H11 at the four points is established by exact symbolic computation (CHECK 5 with symbolic
  charge and covector, and an exact two-engine link to the verifier's objects); it is EXACT, not CERTIFIED, and the
  two engines share the model definition."

### F3 — ERROR (counts): C10 sample and control counts are overstated

- **Where:** note §8.
- **Note:** "at 24 further points along the crossing curves" … "30 controls off the crossing show neither."
- **Fact (C10 log).** The τ = 9/100 and τ = 1/20 seeds give identical sample sequences (ε = 0.05335 … 2.61410, same
  τ to 6 digits).
  - The two seeds lie on **one** branch, the lower crossing. C5 already gave them the same range.
  - Distinct curve points: 6 + 6 + 6 = **18**, not 24.
- **Distinct controls:**

  | Source | Distinct |
  |---|---|
  | C10 curve controls | 18 of 24 listed |
  | C10 witness control | 1 |
  | C11 four-point controls (the same 4 as C9's control) | 4 |
  | C11 witness control (repeats C10's) | 0 |
  | **Total** | **23**, not 30 |

- **Correction:** "at 18 further distinct points (three branches; the 9/100 and 1/20 seeds lie on the same lower
  branch) … 23 distinct controls". Also state in §4 or §5 that the four certified points lie on **three** curve
  branches.

### F4 — GAP (serious, now largely closed): fixed time covector in C9/C11 and in the lemma

- **Where:** note §8; lemma draft.
- **Note §8:** "So no reduction in this class is strongly hyperbolic there."
- **Defect.** As the brief says, Abalos's strong hyperbolicity is existential in the time covector ω.
  - The lemma fixes B = [M; 0], which belongs to the paper's dt.
  - C9 and C11 perturb only along dt (z = r + δ). As written, they exclude strong hyperbolicity *with respect to
    dt*, not for every ω.
- **New evidence closing most of the gap:**
  - **C13 (EXACT, witness).** For a fully symbolic covector ω = (w₀, …, w₄), Abalos's matrix
    L₇(ω) = Uᴴ N(ω) W has every 3 × 3 minor identically zero. So dim ker L₇(ω) ≥ 2 for every ω. U and W are the
    left and right kernels of N(k*); they do not depend on ω, because N(ξ − λω) at the characteristic value is
    N(k*) for every ω. So at the witness, Abalos's necessary condition fails for every time covector of the
    eliminated system.
  - **C14 (NUM, four off-slice points, 60 digits).** For 6 random tilted covectors ω′ = (−1, a), a ∈ [−0.3, 0.3]⁴,
    the leading singular-value exponent of N(k* + δω′) is 2 every time. At the witness it is 2, 2.
- **What remains open.** The system is the one obtained *after* the algebraic elimination of ψ₀, which uses the
  dt-split and S⁰ invertible. A formulation that keeps ψ₀ as an unknown, or performs a different elimination, is not
  covered.
- **Correction:** "No reduction of the eliminated system (any z-independent h with hB invertible) is strongly
  hyperbolic with respect to dt at these points (Lemma). At the paper's witness the obstruction holds for every
  non-characteristic time covector of this system (C13, exact); at the four off-slice points this is supported
  numerically (C14). Formulations that retain ψ₀ are not covered."

### F5 — UNCLEAR (wording, no mathematical error): "PK = KA up to the factor δ"

- **Where:** persistence draft v2, Proposition A, step 5.
- **Draft:** "Since PK = KA up to the factor δ (B07), this gives v, w in ker L with the H12 relations."
- **What B07 certifies** (verifier `g5_claims.py`, `_restricted` and `h_g5_restricted`):
  - Let N := M⁻¹(d₀P)K and Â := rows 4..15 of N.
  - The verifier checks K Â = δ N exactly. It then defines A := Â/(δ d₀), with exact division in ray coordinates.
  - So **P K = K A exactly**: there is no leftover scalar. The δ is absorbed into the definition of A.
- **Consequences.**
  - Eigenvalues and chains transfer exactly. (A − r)a₁ = a₀ and (A − r)a₀ = 0 give (P − r)Ka₁ = Ka₀ and
    (P − r)Ka₀ = 0.
  - K = [−L₁L₂₃₄; δI₁₂] is injective whenever δ = (1 − τ²)² ≠ 0, and spans ker L there (B06). This holds on the whole
    chart |τ| < 1, independent of μ and ε, not only at the four points.
- **Correction:** "Since P K = K A exactly with A := Â/(δd₀) (B07; requires δ, d₀ ≠ 0), and K is injective with
  range ker L for |τ| < 1 (B06), …".

### F6 — GAP (wording): one fixed minor for the global argument, point-specific minors locally

- **Where:** draft v2 §4; note §4.
- **Facts (C1).** The selected 8 × 8 minors differ:
  - P₁ and P₄: columns 0,1,4,5,8,9,10,11.
  - P₂: columns 0,1,4,7,8,9,10,11.
  - P₃: columns 0,1,3,4,5,8,9,10.
  - Rows are 0,1,4,5,6,7,8,9 in every case.
- **The argument survives.**
  - Proposition B(ii) needs **one** rational polynomial h with h(P₁) ≠ 0. That is Ñ* built from P₁'s minor, and by
    Galois transitivity it then vanishes on no component.
  - Proposition B(i) uses the same N* at points of 𝒞 \ Z.
  - Local persistence (Proposition A) and the "at the witness" paragraph use each point's own minor Nᵢ.
  - Nothing requires N*(P₂) ≠ 0.
- **Correction:** define N* explicitly in §4 (P₁'s minor) and keep Nᵢ for Proposition A. ChatGPT's G2 point is right
  as a presentation gap, not as a logical gap.

### F7 — GAP: "independent exact verifier"

- **Where:** note abstract.
- **Abstract:** "certified by an independent exact verifier".
- **Defect.** The verifier is separate code with its own arithmetic. It takes the model definition (Γ's, coupling
  structure) from the same project sources, so it is not independent of the input construction.
- **Correction:** "certified by a separate exact verifier (own arithmetic, shared model definition)".

### F8 — GAP: the abstract can be read as the Main Theorem off the slice

- **Where:** note abstract.
- **Abstract:** "That paper left open whether such a chain survives off the slice. We show that it does. … The
  analytic part of the necessity lemma is used as in [1]."
- **Defect.** What is shown off the slice is H3 and H12 (the algebraic chain). The Main Theorem off the slice would
  also need:
  - H11: EXACT, not CERTIFIED (F2);
  - H6–H10 at the new parameters: AI review only, never human-checked.
- **Correction (end of abstract):** "We do not claim the paper's Main Theorem off the slice: that also needs H11
  (established here by exact symbolic computation, not certified) and the analytic hypotheses H6–H10, which have
  had AI review only."

### F9 — GAP (stale provenance)

- **Where:** draft v2 §6 says C3 and C5 are unfinished and the owner re-runs pending.
- **Status now:**
  - C3 and C5 are done: EXACT-GEN plus NUM, and NUM, respectively.
  - Both have been reproduced on the owner's PC (`OWNER_RUN_C3_C5.txt`, identical).
  - C9–C11 owner-reproduced (identical, 67 lines).
  - The C4/C8/H11-LINK/C12 run kit has passed a full test; the owner run is pending.
- **ChatGPT's round-4 G7 point** (that C3/C5 evidence was missing) is half right. The note does report C3/C5, but
  the review kit carried neither their logs nor raw data.
- **Correction:** supersede v2 with v3 (in progress); attach the C3/C5 logs to the next kit.

### F10 — Citation and numbering

- **The C11 docstring gave Abalos a wrong title.** Corrected in the B1 tree. The correct title, per the arXiv record,
  is "A necessary condition for strong hyperbolicity of general first order systems", DOI
  10.1142/S0219891619500073.
- **The brief cites "Definition 1.2, Theorem 2.2, Theorem 3.8".** I could not confirm that numbering. arXiv
  1707.05011 lists only v1, and the numbering I read there runs Theorems 2, 5, 6, 7, with Theorem 7 being the
  L₇ = U B W test. The journal version may renumber.
- **Correction:** the note should cite the theorem by its content and say which version it uses.

### F11 — UNCLEAR: C5 endpoints

- **Where:** note §5.1.
- **Note:** "0 < ε ≤ 2.6674 for τ = 9/100 and 1/20 (lower crossing; it ends at a fold at τ = 0)".
  - At the fold ∂g/∂τ = 0, so Corollary C (the implicit function theorem) does not apply at the endpoint itself.
    Proposition A does not need ∂g/∂τ, so H3 and H12 may still hold there, but that is not shown.
  - "found independently" for ε_L and ε_U: these come from the same polynomial in a different computation.
- **Correction:** "0 < ε < 2.6674 (the curve is a graph over ε up to the fold at ε_L ≈ 2.6674)". Replace "found
  independently" with "agreeing with".

### F12 — UNCLEAR: the magnetic-moment paragraph (Q10)

- **Defect.** The g-factor reading (g_L = 1, g_R = √6λm/q, slice g_R = 3) is a flat 5D Landau-level computation. The
  physical background is R × S²(1) × S²(3) with b₁ and b₂.
- **Classification:** contextual comparison only (class D). It must not be read as a statement about the curved
  model.
- **Correction:** label it "heuristic (flat 5D Landau levels, NUM)", and add one sentence saying it is not derived
  for the curved background.

---

## Part II — G1 to G9, each answered on its own

**G1 (Proposition A): NO ISSUE FOUND, after trying to break each step. Wording fix F5.**
- **Rank, two sides.** Rank ≥ 8 nearby follows from a nonzero 8 × 8 minor of the polynomial matrix d₀(A − r);
  d₀ ≠ 0 nearby by continuity. Rank ≤ 8 is B08 (R8, generic wherever d₀ and δ are nonzero).
- **Determinant identity.** d₀ det(xI − A) = (x² − r²)⁴ Q̂(x) (B09).
  - On g = 0, Q̂(r) = 0.
  - With Q̂ₓ(r) ≠ 0, the multiplicity of x = r is 4 (from (x − r)⁴) plus 1, so 5.
  - This needs r ≠ −r, i.e. r ≠ 0, true since r = 1 + τ² ≥ 1.
- **Jordan type.** Algebraic multiplicity 5 and geometric multiplicity 12 − 8 = 4 force J₂ ⊕ 3J₁.
- **Transfer.** The transfer to the 16-dimensional ker L is exact by B07 and B06 (F5).
- **Counterexample attempted:** r = −r (impossible), and a minor that is nonzero only in the chart but not
  physically (the chart is injective for |τ| < 1). Neither works.

**G2 (Proposition B): NO LOGICAL ERROR. Presentation gap F6.**
- **Ñ has rational coefficients.** It is N_R² + N_I², with N_R and N_I the real and imaginary parts of N's Q(i)
  coefficients. At real points Ñ = 0 ⟺ N = 0.
- **Galois step.** g is irreducible over Q (C6), so the components of V(g) over Q̄ form one Galois orbit. A rational
  h vanishing on one component vanishes on all. h(P₁) ≠ 0 at a smooth point P₁ (∂g/∂τ ≠ 0), which lies on exactly one
  component, so h vanishes on none.
- **Dimensions.** V(g) has pure complex dimension 2, so V(g, h) has complex dimension ≤ 1, and its real points have
  real dimension ≤ 1. So the exceptional set is closed with empty interior in every 2-dimensional smooth real piece.
- **Caveat needed and sufficient:** the result says nothing about lower-dimensional real pieces of the real crossing
  set.

**G3 (Corollaries): justified for H3 and H12 only.**
- C2 gives g(Pᵢ) = 0 and ∂_τ g(Pᵢ) ≠ 0. By the implicit function theorem, τ(μ, ε) is smooth near each Pᵢ, and
  Proposition A's open conditions persist. That gives charge intervals at fixed μ_w, and an open set in (μ, ε).
- (μ, ε) → (λ, q) at fixed m is a linear-in-λ change of variables with Jacobian (1/(√6 m))·(λ√(2/3) m) ≠ 0 for
  λ ≠ 0, so it is a local diffeomorphism.
- **Overstatement risk:** only if "open set in the coupling–charge plane" is read as anything beyond H3 and H12. Add
  "for H3 and H12" to Corollary 4.4's statement.

**G4 (C6): NO ISSUE FOUND.**
- **Restriction lemma.** If g = hk is non-trivial over Q, the top-degree parts satisfy g₁₆ = h_top·k_top. Since
  g₁₆(b) ≠ 0 for the direction b = (−3, −5, 6), both h_top(b) and k_top(b) are nonzero. So both restrictions keep
  their degrees (≥ 1), and neither can become constant.
- **Contents and denominators:** handled by Gauss's lemma (factorisation over Q).
- **Primes.** Each prime p is used only if p does not divide the leading coefficient (the script checks this, line
  73). Any factorisation over Q then reduces to one mod p with the same degrees.
- **Subset sums.** {1,2,5,8}, {1,5,10} and {3,13} have subset-sum sets intersecting only in {0, 16}, so G is
  irreducible over Q.
- **Archive:** the univariate G with its coefficients, and the factor degrees mod p, should be saved as data
  (Part IV).

**G5 (table and correction note).** The correction note's distinction between exact identities and analytic proofs
is correct.
- H5 and H10 must stay "analytic, AI-reviewed". Their algebraic inputs are machine-checked; the lemmas are not.
- H11 is EXACT, not CERTIFIED (F2). The only conflict is note §7.

**G6 (contradictions in v2).**
- Stale C3/C5 status (F9).
- The "up to the factor δ" wording (F5).
- No contradiction with the paper found.

**G7 (note referee audit).** Findings F1, F2, F3, F7, F8, F11, F12.
- §1's literature paragraph on Siahaan is fair (principal symbol k²·1; the exceptional point lies in a channel
  Hamiltonian).
- Papallo–Reall is cited for the loss-of-derivatives caveat, correctly.

**G8 (Abalos and the rectangular pencil).**
- **Hypotheses satisfied:**
  - B = [M; 0] has full column rank, since M is invertible: det M ≠ 0, exact at the witness (C12).
  - The 20 × 16 matrices are correct.
  - The six smallest of the 16 singular values of a 20 × 16 matrix are reported, which is correct.
  - z = r + δ is exactly k* + δ·dt. A real perturbation direction is enough, because the test asks about the local
    Smith form along a transverse line.
- **Scope:**
  - C9 and C11 alone address only ω = dt, and they are NUM.
  - The exact statement at the witness, for every ω, is C13.
  - At the four points, the exact statement holds for ω = dt via the lemma plus B36/C1; for other ω it is NUM (C14).
- **Label:** keep NUM for scaling fits.

**G9 (the lemma).** The identities hold exactly; I attempted every step.
- **The class.** h is any constant (z-independent) complex 16 × 20 matrix with hB invertible. It may depend on ξ
  pointwise. Pointwise in ξ, this is Abalos's reduction class.
- **What the class leaves out:**
  - reductions changing the time covector (now handled within the eliminated system by C13 and C14);
  - pseudodifferential reductions (covered pointwise in ξ, since the argument is pointwise);
  - differential constraint transformations and gauge or auxiliary fields (not covered);
  - formulations retaining ψ₀ (not covered).
- **The L₇ connection** is correct in dimensions: U is 20 × 8, B is 20 × 16, W is 16 × 4, so L₇ is 8 × 4.
  - At the four points: dim ker L₇ = 1, matching J₂ ⊕ 3J₁, with dim ker (P − r)ʲ = 4, 5, 5.
  - At the witness: dim ker L₇ = 2, matching 2J₂ ⊕ 2J₁, with 4, 6, 6. Exact by C12.
  - The two data sets are kept separate.
- **"Does not extend the Main Theorem"** is right and necessary.

---

## Part III — New mathematical results and literature

**Directly applicable (A):**
- **Kronecker structure of the 20 × 16 pencil (C13, exact at the witness; C14 numerical at the four points).**
  L M⁻¹ E = 0 exactly, so the constraint closure matrix is C = 0 at principal order.
  - Hence y(z)ᵀ = [aᵀ L M⁻¹, z aᵀ] gives four left null vectors of degree 1, and there are none of degree 0. The left
    minimal indices are (1, 1, 1, 1).
  - B has full column rank, so there are no right minimal indices and no infinite eigenvalues.
  - The regular part is 12 × 12: the restricted symbol. Its Jordan blocks at r are invariants of the pencil under
    strict equivalence.
  - This is the framework of Abalos & Reula, "On necessary and sufficient conditions for strong hyperbolicity", DOI
    10.1088/1361-6382/ab954c, arXiv:1811.05558, which treats constrained systems through the Kronecker
    decomposition of matrix pencils.
  - **This answers Q5:** no overlooked singular structure. The pencil is "regular part ⊕ 4 L₁ᵀ blocks".
- **Time-covector independence at the witness (C13):** answers Q4 for the eliminated system.

**Literature expansion: not done this round, and not padded.** The brief asked for at least five new papers. I have
not done that search, and I will not list papers I have not read. Only the two Abalos records were looked up this
round; the rest of the literature status is from earlier rounds. Recommended next targets (Part VI, item 6):
- the full text of Abalos & Reula 2020, for whether the minimal indices (1,1,1,1) plus a regular-part Jordan block give
  a sufficient-condition failure;
- the Kreiss–Ortiz and Gundlach–Martín-García analyses of constrained hyperbolicity;
- a DAE index reference for "index-1 constraint closure".

---

## Part IV — Missing data (prioritised)

| # | Item | Priority |
|---|---|---|
| 1 | Exact real-root isolation of the C3 gcd (degree 260), with an exact rank certificate at each candidate (F1) | essential for the whole-curve claim |
| 2 | C3/C5 logs and raw data (resultants, gcd coefficients) in the review kit (F9) | essential (provenance) |
| 3 | A genuine H11 certificate in the verifier (F3 requirement), or keep EXACT (F2) | essential, or a wording change |
| 4 | Exact C13-type test at the four off-slice points (number field Q(i)(θ), or ε symbolic modulo g) | useful |
| 5 | Saved raw data: C1 minors (polynomials), C6 univariate G and factor degrees, isolating intervals of the four points | useful |
| 6 | Literature expansion as above | useful |
| 7 | Human verification of H6–H10 and Theorem 4.4 | essential for any Main-Theorem claim off the slice; not available (no human reviewer) |
| 8 | Uniform constants on a charge interval (Q8) | optional. Theorem 4.4 is applied pointwise; uniformity is needed only if a uniform statement is claimed (none is). Q7: no extra regularity is needed for pointwise conclusions |

---

## Part V — Replacement text (summary)

- **Abstract:**
  - "certified by a separate exact verifier"
  - "numerically, along the whole crossing curve …"
  - add the Main-Theorem disclaimer (F8)
- **§4, Corollary 4.4:** "… on an open set of the (coupling, charge) plane, **for H3 and H12**".
- **§4, Proposition B:** define N* as P₁'s minor; Nᵢ only for Proposition A (F6).
- **§5:** label the conclusion NUM (F1); write 0 < ε < 2.6674 and "agreeing with" (F11); the four points lie on three
  branches (F3).
- **§7:** the replacement text in F2.
- **§8:** 18 distinct points and 23 distinct controls (F3); the time-covector wording and C13/C14 (F4).
- **Magnetic-moment paragraph:** heuristic label (F12).
- **Draft v2:** superseded by v3, with the F5 wording.

## Part VI — Smallest set of exact checks to close the gaps

1. **C3-exact.**
   - Input: the gcd R(θ) of degree 260 and G(θ, τ).
   - Operation: exact real-root isolation of R (Sturm or Descartes, rational intervals). For each root, isolate the
     real τ with |τ| < 1 by a resultant or subresultant, then certify the sign of d₀ and the rank of d₀(A − r) by
     interval arithmetic plus an exact rank in Q(θ₀) (minimal polynomial).
   - Expected: every rank candidate has d₀ = 0.
   - Independent check: a second engine (FLINT/Arb).
   - Failure criterion: a candidate with d₀ ≠ 0 and rank < 8.
   - Establishes: the F1 claim, exactly.
2. **C5-exact.**
   - Operation: isolate the fold roots (the resultant of G and ∂_τG), and the d₀ roots, exactly.
   - Establishes: the endpoint values as exact algebraic numbers.
3. **C13 at the four points.**
   - Operation: compute L₇(ω) for symbolic ω over Q(i)[ε]/(minimal polynomial), or with ε kept symbolic modulo g.
   - Failure criterion: a 4 × 4 minor of L₇(ω) that is not identically zero, which would mean some ω escapes the
     obstruction (at the four points the expected statement is rank L₇(ω) ≤ 3, so dim ker ≥ 1, for every ω).
   - Establishes: F4 exactly at the four points.
4. **H11 certificate.**
   - Operation: add a verifier claim type checking d₀·M·P = B_num from the verifier's own Γ construction.
   - Establishes: H11 CERTIFIED, under the F3 requirement.
5. **Archive** the raw data (Part IV, item 5).
6. **Literature pass** (Part III).

## Part VII — Release recommendation

**READY AFTER MATHEMATICAL CORRECTIONS.**
- No error was found in the mathematics of Propositions A and B, Corollaries C and D, C6 or the lemma.
- The errors are in labels, counts and scope: F1–F4 and F7–F8.
- With the Part V replacements, the note claims only what the evidence supports.
- "Ready for human expert review" is not available, since there is no human reviewer.
- Items 1 and 3 in Part VI would let the "whole curve" and the "every time covector" statements be stated exactly at
  the four points too.
