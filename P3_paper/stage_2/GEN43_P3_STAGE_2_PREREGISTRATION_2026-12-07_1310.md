# GEN43 Paper 3, plan v5.2, Stage 2 (equal spheres, b₂ = 1, +r branch): pre-registration, version 4

- **Recorded:** v1 2026-12-07, about 12:40 CT; **v2 about 12:50 CT; **v3 about 13:00 CT; **v4 about 13:10 CT**, by Claude (builder).
  - v4 applies ChatGPT round 3 (ACCEPT WITH CHANGES, R9 only; GEN43_P3_STAGE_2_REVIEW_R3_CHATGPT_2026-12-07_1247.md).
    §12 maps the change. v1–v3 are kept unedited.
  - v3 applies ChatGPT round 2 (ACCEPT WITH CHANGES, R7–R8; GEN43_P3_STAGE_2_REVIEW_R2_CHATGPT_2026-12-07_1244.md). §11 maps
    each change. v1 and v2 are kept unedited.
  - v2 applies ChatGPT round 1 (ACCEPT WITH CHANGES, R1–R6; GEN43_P3_STAGE_2_REVIEW_R1_CHATGPT_2026-12-07_1235.md).
  - v2 also adds the extra calibration case asked for under Q4 (C7) and adopts the optional suggestions.
  - §10 maps each change. v1 is kept unedited.
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
  Approval of this text is not authorisation to execute.
- **Plan:** Paper 3 plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md), minimum Paper 3: R → 1 → 0 → **2** → 3/4.
  - Stage R closed 2026-12-05.
  - Stage 1 closed 2026-12-06.
  - Stage 0 closed 2026-12-07 at 12:07 CT with AGREE (GEN43_P3_STAGE_0_CLOSURE_2026-12-07_1210.md).
- **Review:** AI only. No human expert has reviewed this work.
- **Frozen files are not edited.** This covers:
  - runner_1.0.0;
  - the Stage 0 and Stage 1 runners;
  - the Phase 2.1 bundle;
  - `gen43_trackb`;
  - `bhmap_defs.py`;
  - all certificates.

  Stage 2 adds new files only.
- **No new parameter point.** Stage 2 works only at the frozen b₂ = 1 point: b₁ = b₂ = 1, m² = 823/142944,
  w = μ² = 3m² = 823/47648, λ² = ½, Pauli coefficient −⅓, π′ = ½.

## 0. Question

**Plan v5.2, Stage 2:** at b₂ = 1, what is the Jordan type of the restricted symbol at **every** admissible point of
the real crossing set on the +r branch? Which of those points are simple crossings, and which are not? Exit: an exact
classification, or a list of unresolved components with reasons.

**Admissible domain (plan v5.2):** d₀ ≠ 0, |τ| < 1, real points of the crossing set g = 0. The chart is the ray
ξ′(τ) = (2τ, 0, 1 − τ², 0), with r = 1 + τ² and θ = εμ, which covers the half-plane ξ₃ > 0 of the (ξ₁, ξ₃) plane.

**Definitions** (as in S1, S2 and C26):
- **m_Q** at a point is the multiplicity of x = r as a root of Q̂(x; θ, τ).
- A **simple crossing** is a point with m_Q = 1.
- The **Jordan type** at a point is read from the exact rank sequence of (A − r)^j, j = 0, 1, 2, …, of the restricted
  symbol A at that point.

**Why b₂ = 1 needs its own stage** (S2 results record, §4). The S2 elimination returned INCONCLUSIVE at b₂ = 1. There
g is reducible, and one L5 condition polynomial shares a factor with g, so the resultant vanishes identically. A
post-run diagnostic gave the exact factorisation

g ∝ (2978θ² − 4467θ − 1778) · (2978θ² + 4467θ − 1778) · (τ² + 1)⁴,

so the real crossing set in |τ| < 1 would be **four horizontal lines θ = θ_k**:
- θ ≈ −0.3268 and 1.8268, the roots of the first quadratic;
- θ ≈ −1.8268 and 0.3268, the roots of the second.

On these lines d₀ ≠ 0. Stage 2 re-derives all of this as registered computation (§3, L-1). The diagnostic itself is
context, not a result.

## 1. Routes and what they rely on

| Route | What it is | Status |
|---|---|---|
| **E2** | the verifier's restricted symbol d₀A (`ctx_free`, `gen43_trackb.mv.g5`), polynomial in (θ, τ) at the point | validated on the model at b₂ = 1 by Stage 0 (G0 PASS; I1–I8 AGREE) |
| **N** | Stage 0's route N: d₀T_N from the paper's equations (runner GEN43_P3_STAGE_0_RUNNER_2026-12-06_1630.zip, unchanged), in N's representation | validated by Stage 0 |

Both routes are used, and every classification must agree between them (§6). They share the determinant and
number-field routines written for Stage 0, as disclosed there. Their matrices are independent derivations.

## 2. What "classified" means on a line

On a line θ = θ_k, both A and T_N are matrices over the field K_k(τ), where K_k = Q(θ_k)(i) has degree 4 over Q and
θ_k is a real quadratic irrational. Exactly as in Stage 0's NF class, θ_k is fixed by its quadratic and an isolating
interval.

A line is **CLASSIFIED** when all of the following are established exactly.

1. **Generic data.**
   - The generic m_Q on the line: r is a root of Q̂ of multiplicity m_gen, as polynomials over K_k(τ).
   - The generic rank sequence of (A − r)^j over K_k(τ), and hence the generic Jordan type.
2. **The exceptional set E_k ⊂ [−1, 1]**, which is finite. It holds every real τ at which either
   - m_Q differs from m_gen, i.e. a zero of ∂_x^{m_gen}Q̂ at x = r on the line, or
   - some rank of (A − r)^j differs from its generic value.

   It is obtained from the **Smith normal form** of the matrices M_j = (d₀(A − r))^j over the principal ideal domain
   K_k[τ]: the rank of M_j at τ₀ equals the number of invariant factors that do not vanish at τ₀. Its real points are
   isolated through the norms of those polynomials down to Q[τ] (exact real-root isolation), then confirmed in the
   exact field.
3. **Exceptional points.** At every τ₀ ∈ E_k ∩ (−1, 1):
   - m_Q;
   - the rank sequence, computed **directly** by exact elimination in the field K_k(τ₀). This is a second method,
     independent of the Smith form;
   - so the Jordan type.
4. **Endpoints.** τ = ±1 are boundary points of the chart and lie outside the admissible open domain. They are
   classified exactly as in item 3 and reported separately, as boundary data, not as admissible points.

**Powers (R1).** The Smith form is computed for **every** power M_j, j = 1, …, 12, with no early stopping. E_k is the
union of the real zeros, in [−1, 1], of all invariant factors of all twelve powers, together with the m_Q zeros. At a
12×12 matrix the ranks of (A − r)^j are constant for j ≥ 12 at every point (a nilpotent part has index at most 12), so
no later power can add an exceptional point.

**Only non-zero invariant factors count (R8).** Each M_j can be generically rank-deficient, so its Smith form has
identically zero diagonal entries after the non-zero invariant factors. Those zero entries encode the generic rank
deficiency, not an exceptional rank drop, and are **excluded**. E_k is formed from the real zeros of the **non-zero**
invariant factors of each Smith form (all twelve powers), together with the m_Q zeros. E_k is therefore finite.

**Embeddings.** Every exceptional τ₀ is reported with the real embedding used:
- the minimal polynomial over Q of θ_k and its isolating interval;
- the minimal polynomial over Q of τ₀ (a factor of the norm) and its isolating interval;
- the confirmation that τ₀ is a root in **that** embedding of K_k (not just of the norm).

**Reporting.** For each line, the record gives a table: m_Q, the generic rank sequence and type, and each exceptional
τ₀ (exact description, m_Q, rank sequence, type). For a PARTLY CLASSIFIED line, it names exactly which τ-subsets or
points remain unresolved.

## 3. Steps

- **L-1. The crossing set** (re-derives the S2 diagnostic as registered computation).
  - Compute g = Q̂(r) at b₂ = 1 by both routes, and check g_N = g_E2.
  - Factor g exactly over Q.
  - Check the expected shape: two irreducible θ-quadratics times a power of (τ² + 1), times a rational constant.
  - Check g is square-free apart from the (τ² + 1) factor, which has no real points.
  - Isolate the four real roots θ_k exactly.
  - Check d₀(θ_k) ≠ 0 exactly: gcd(d₀, each quadratic) = 1 in Q[θ], and d₀ does not depend on τ.

  - The comparison is between canonicalised exact polynomials: primitive parts over Z with positive leading
    coefficient. Only the stated non-zero rational normalisation is allowed. No floating point is used.
  - **L3b disposition (R3).** The plan says to "treat any repeated factor with L3b". The only repeated factor is
    (τ² + 1)⁴. Its real locus is empty: τ² + 1 ≥ 1 for real τ. So it contributes no real point and no admissible
    component, and the L3b typing procedure, which types real points of repeated factors, has nothing to type. L-1
    checks this exactly: τ² + 1 has no real root, by Sturm count = 0. L3b is then recorded as **satisfied vacuously,
    with that proof**. L-1 also checks that the two θ-quadratics are each square-free, irreducible over Q, and coprime
    to each other. If g has any other repeated factor with real points, L3b applies to it, and that case is STRUCTURE
    DIFFERENT (below).

  **If the factorisation differs from the expected shape**, the real crossing set is a different curve. Stage 2 then
  stops, records STRUCTURE DIFFERENT, and needs a new pre-registration. It does not adapt silently.
- **L-2. Line classification** (§2) for each of the four lines, by E2 and by N separately.
- **L-3. Stored-point consistency.** The 32 stored b₂ = 1 pointwise roots (format (i): 4 lines × 8 τ values; Stage 0
  I8 reproduced them as J₂⊕3J₁) must lie on the four lines, and the line classification must give their stored types.
- **L-4. The sphere exchange** (plan v5.2: "derive the sphere exchange and how it acts on the four lines").
  - **Candidate**, fixed now: with b₁ = b₂ = 1, exchange the spheres: the frame permutation π = (1 3)(2 4), an even
    permutation, which preserves orientation.
  - **Spinor intertwiner:** a constant V with V Γ^A V⁻¹ = Γ^{π(A)}, solved exactly as in Stage 0's intertwiner.
  - **Vector-spinor map:** 𝒮 = (I₄ ⊗ V)·Π, with Π the permutation of the vector index a ↦ π(a) on the 16 components.
  - **Checks**, exact, symbolic in θ (the map leaves θ, q, μ, m and b₁ = b₂ unchanged):
    - (a) V S^ρ V⁻¹ = S^{π(ρ)} for every ρ; hence d₀ = det S⁰ is unchanged, since π fixes 0;
    - (b) 𝒮 P(ξ) 𝒮⁻¹ = P(πξ) and L(πξ) = V L(ξ) 𝒮⁻¹, as identities in symbolic ξ;
    - (c) on the ray: ξ′(τ′) = c(τ)·πξ′(τ), with τ′ = (1 − τ)/(1 + τ) and c(τ) = 2/(1 + τ)² > 0 on (−1, 1);
      r(τ′) = c(τ)·r(τ), since |πξ| = |ξ|;
    - (d) P is homogeneous of degree 1 in ξ, so d₀P(ξ′(τ′)) = c·d₀P(πξ′(τ)). This is an exact identity.
  - **Induced relation on the restricted operator (R6).** From (b), ker L(πξ) = 𝒮 ker L(ξ), so the restricted
    operator at πξ is similar, through 𝒮 restricted to ker L, to the restricted operator at ξ. With (c) and (d),

    T(θ, τ′) − r(τ′) = c(τ) · 𝒮_res (T(θ, τ) − r(τ)) 𝒮_res⁻¹

    with the same d₀ on both sides. Multiplying by the non-zero scalar c changes no rank of any power, and similarity
    changes none either. So the rank sequences, m_Q and the Jordan type at (θ, τ′) equal those at (θ, τ).
    - This is verified exactly on N's matrices: T_N(θ, τ′)·(1 + τ)² equals 2·𝒮_res T_N(θ, τ) 𝒮_res⁻¹ as an identity
      after clearing the (1 + τ) denominators, together with the same relation for r.
    - It is also checked through invariants on E2: χ_res and the rank-sequence Smith forms correspond under
      τ ↦ τ′.
  - **On the chart:** each line θ = θ_k is mapped to itself, and τ ∈ (0, 1) is mapped onto itself, with fixed point
    τ* = √2 − 1, which is verified to map to itself exactly. Points with τ ∈ (−1, 0) map outside the chart.
  - **Outcomes:**

    | Outcome | Meaning |
    |---|---|
    | PROVED | (a)–(d) and the induced relation all hold |
    | NOT PROVED | otherwise |

    Either way, all four lines are certified directly (L-2); the exchange is never used in place of a computation.
  - **If PROVED:** the classification on τ ∈ (0, 1) must be symmetric under τ ↔ (1 − τ)/(1 + τ): exceptional points
    pair up, with equal types. That is a consistency check (L-4c), and a failure is a STOP.
- **L-5. The θ → −θ pairing** (finding only; never promoted to a result, and never used to infer an uncomputed
  classification). The two quadratics are exchanged by θ → −θ. If an exact map explaining
  this is found (for example, a combination of λ → −λ, charge conjugation and the exchange), it is reported as a
  finding. Nothing depends on it, and it is not a pass criterion.

## 4. Known answers (fixed now)

| Id | Quantity | Expected | Source |
|---|---|---|---|
| A1 | the factorisation of g at b₂ = 1, up to a rational constant | (2978θ² − 4467θ − 1778)(2978θ² + 4467θ − 1778)(τ² + 1)⁴ | S2 record §4 (post-run diagnostic; GEN43_P3_S2_B2EQ1_DIAGNOSTIC_2026-12-02_2241.json) |
| A2 | d₀ at b₂ = 1 | 13873849163072640625/132101812606622109696 − (763140625/25860499344)θ²; no τ dependence | same |
| A3 | the stored pointwise types | J₂⊕3J₁ at all 32 stored roots | S2 record §4; Stage 0 I8 |

**A mismatch with A1 or A2 is a STOP** (L-1), investigated before anything else. A mismatch with A3 is a DISCREPANCY,
reported with the point.

## 5. Calibration (must-detect, fixed now; R2)

**Construction**, exact and reproducible. For each family, A(τ) = P·B(τ)·P⁻¹ with d₀ = 1 and target r(τ) = 1 + τ².
- **P** is the fixed constant integer matrix P = R·(I + N). N has ones on the first superdiagonal, and R is the
  order-reversing permutation, so det P = ±1 and P⁻¹ is an integer matrix. P hides the block structure. Because P is
  constant and unimodular, A stays polynomial in τ, and no det S factor appears.
- **B(τ)** is block-diagonal: the blocks at r listed below, followed by a diagonal remainder (R7):

  | Families | Dimensions used by the listed blocks | Remainder (exact diagonal entries) |
  |---|---|---|
  | C1, C4, C5, C6, C7 | 5 (J₂-type 2×2 block + three 1×1) | 7 entries: r + 1, r + 2, …, r + 7 |
  | C2, C3 | 6 (3×3 block + three 1×1) | 6 entries: r + 1, r + 2, …, r + 6 |

  The remainder entries (R9):
  - are mutually distinct, so each is simple **within the remainder**;
  - never equal r, for any τ;
  - in C3, never equal the 3×3 block's third eigenvalue r + τ − 3/2 on [−1, 1];
  - in C2, the block's third eigenvalue r + τ + 2/5 equals the remainder entry r + 1 at τ = 3/5. There the full matrix
    has the eigenvalue r + 1 with multiplicity 2. This is a non-target collision: it does not affect the eigenvalue r,
    its eigenspace or its Jordan type, and τ = 3/5 is not an expected exceptional point for the target r.
  So every B(τ) is exactly 12 × 12, and the remainder never contributes to the eigenvalue r.
- **Run-time verification.** For every family, the characteristic polynomial of A is checked exactly at run time
  against the product of its blocks' characteristic polynomials. So is the algebraic multiplicity of r, generically and
  at the stated point.

| Id | Blocks of B(τ) at eigenvalue r (the rest is diag(r + 1, …)) | Generic | At τ₀ | Expected E ∩ (−1, 1) |
|---|---|---|---|---|
| C1 | [[r, τ − 1/3], [0, r]] ⊕ r ⊕ r ⊕ r | J₂⊕3J₁ (multiplicity 5) | at τ₀ = 1/3 the J₂ splits: **5J₁** (semisimple), multiplicity 5 | {1/3}, type 5J₁ |
| C2 | [[r, 1, 0], [0, r, 1], [0, 0, r + (τ + 2/5)]] ⊕ r ⊕ r ⊕ r; the third diagonal entry is a simple eigenvalue that meets r only at τ₀ = −2/5 | J₂⊕3J₁ (multiplicity 5; the 3×3 block has eigenvalues r, r and r + τ + 2/5) | at τ₀ = −2/5 the block is a single J₃: **J₃⊕3J₁**, multiplicity 6 | {−2/5}, type J₃⊕3J₁, m jump 5 → 6 |
| C3 | as C2 with τ + 2/5 replaced by τ − 3/2 | J₂⊕3J₁ | the jump is at 3/2, outside | ∅ (3/2 is not reported as admissible) |
| C4 | as C1 over K = Q(√3)(i), with τ − 1/3 replaced by τ − (√3 − 1)/2; √3 is the root of θ² − 3 in [1, 2] | J₂⊕3J₁ | 5J₁ at τ₀ = (√3 − 1)/2 ≈ 0.366 | {(√3 − 1)/2}, type 5J₁ |
| C5 | [[r, 1], [0, r]] ⊕ r ⊕ r ⊕ r | J₂⊕3J₁ | — | ∅ |
| C6 | as C1 with τ − 1/3 replaced by τ − 1 | J₂⊕3J₁ | 5J₁ at the endpoint τ = 1 | ∅ in the open domain; τ = 1 reported as boundary data |
| **C7** (norm filtering, Q4) | as C4, but with the **other** embedding: √3 is the root of θ² − 3 in [−2, −1], so the zero is at τ₀ = (−√3 − 1)/2 ≈ −1.366, outside | J₂⊕3J₁ | the norm (τ − (√3 − 1)/2)(τ + (√3 + 1)/2) has the real root ≈ 0.366 **inside** (−1, 1), which is **extraneous** in this embedding | ∅: the extraneous root must be rejected by the exact-field confirmation |

**Mutants on the real data** (after calibration, at line 1 only; R5). Each is fully specified, and each must be
detected by a registered comparison: the generic rank sequence or m_Q in §6. A full-matrix comparison is not used.
- **Z-A.** E2's matrix is replaced by d₀A + (d₀·τ/7)·I₁₂. Then A_mut = A + (τ/7)I, so
  χ_mut(x) = χ(x − τ/7), and the multiplicity of r in A_mut equals that of r − τ/7 in A.
  - On the line, the eigenvalues of A are r (multiplicity 5), −r (multiplicity 5) and ±s (the other two roots of the
    even quartic Q̂). This is established by B07/B09 at b₂ = 1 (Stage 0) and re-checked in L-2.
  - r − τ/7 equals r only at τ = 0. It never equals −r on (−1, 1), since 2r = τ/7 has no real solution. So r − τ/7 has
    generic multiplicity at most 2 (if it equals ±s).
  - Hence the generic rank of A_mut − r is at least 10, while for A − r it is 8 (generic J₂⊕3J₁, re-checked in L-2).
    The **generic rank sequence comparison detects Z-A by construction**.
- **Z-B.** Let T_N denote N's normalised restricted matrix (its d₀-scaled matrix divided by d₀). T_N is replaced by T_N + I, so χ_mut(x) = χ(x − 1).
  - The multiplicity of r in T_N + I equals that of r − 1 = τ² in T_N.
  - τ² ≠ r always. τ² ≠ −r for real τ. So that multiplicity is generically at most 2, and the generic rank of
    T_N + I − r is at least 10, not 8. Detected by the same registered comparison.

## 6. Agreement, outcomes, stop rules

**Per line, CLASSIFIED requires** E2 and N to agree on all of the following:
- the generic m_Q and rank sequence;
- the exceptional set E_k, as exact real algebraic numbers, compared by their minimal polynomials over Q and their
  isolating intervals;
- m_Q and the rank sequence at every exceptional point;
- for each route, agreement between the Smith form and the direct-elimination ranks.

| Outcome | Meaning |
|---|---|
| **CLASSIFIED** (all four lines) | exact classification of b₂ = 1 on +r: for each line, the generic type plus the finite list of exceptional points and their types; the simple crossings are named; endpoints reported |
| **PARTLY CLASSIFIED** | some lines CLASSIFIED, others UNRESOLVED with reasons: TIMEOUT, BUDGET, EXACT-ARITHMETIC FAILURE, ROUTE DISAGREEMENT |
| **STRUCTURE DIFFERENT** | L-1 finds a different crossing set; new pre-registration needed |

**STOP** (halt, investigate, record):
- a calibration family answered wrongly;
- an A1 or A2 mismatch;
- a mutant not detected;
- L-4c failing when the exchange is PROVED;
- any change to the environment/input manifest.

**What CLASSIFIED will mean, and what it does not.** It means that every admissible point of the real crossing set at
the single frozen b₂ = 1 point has an exact Jordan type, agreed by two validated routes. It does **not** cover:
- −r at b₂ = 1 (Stage 3/4);
- other b₂ or couplings;
- anything about the PDE (well-posedness);
- human verification.

## 7. Determinism, budget, records

- **Arithmetic:** exact only. python-flint plus Stage 0's G and NF classes. No floating point anywhere in a decision.
  Floating values may appear in a report only as labels, such as "θ ≈ −0.3268".
- **Budget (R4):** 8 hours of **wall-clock** time on the reference machine.
  - The work is 8 jobs: 4 lines × 2 routes. They run in parallel, up to the number of workers. The builder has 2;
    the owner runs with 20.
  - Each job is limited to 90 minutes of wall-clock time; more than that is TIMEOUT for that line and route. With 2
    workers, the worst case is 8 × 90 min / 2 = 6 hours.
  - Calibration, L-1, L-3 and L-4 share the remaining 2 hours.
  - A worker that finishes early takes the next queued job. No job is given extra time because another finished
    early.
- **Manifests and logs:** as in Stage 0:
  - an environment/input manifest at start, which must equal the one at end;
  - an output manifest;
  - an append-only, hash-chained run log;
  - reproduction digests, with line endings normalised to LF before hashing, which carries D-0-4 forward.
- **Files:** new files only, in `P3_phase1/Stage2_b2eq1/`.
- **Review and closure:**
  - a results record, with a claims table;
  - a ChatGPT review, calibration copy first, with the private key in 06_StageB/PRIVATE;
  - the owner's re-run, with matching digests;
  - the owner's acceptance.

**Status.** Review is AI only. A successful run and two agreeing routes do not constitute independent human
mathematical verification.

## 8. Not in Stage 2

The following are not in Stage 2:
- no −r;
- no new parameter points;
- no use of the exchange in place of direct certification;
- no claims beyond the single b₂ = 1 point;
- no PDE claims.

## 9. Open questions for review

- **Q1.** Is the Smith-normal-form route over K_k[τ], with direct elimination at exceptional points as the second
  method, adequate for "exact classification" on a line? Or do you require a different second method?
- **Q2.** Should τ = ±1 be classified as boundary data, as proposed, or left out?
- **Q3.** Is the sphere-exchange candidate (π = (1 3)(2 4) with the chart map τ′ = (1 − τ)/(1 + τ)) the right object for
  the plan's "derive the sphere exchange"?
- **Q4.** Are the calibration families C1–C6 sufficient?

## 10. Change log v1 → v2

ChatGPT round 1: ACCEPT WITH CHANGES.

| Change | Where | What changed |
|---|---|---|
| R1 | §2 | all twelve powers are computed, with no early stopping; the argument that j ≥ 12 adds nothing |
| R2 | §5 | explicit constructions (P = R(I + N) unimodular, block B(τ), d₀ = 1); C1 corrected to 5J₁; C2's multiplicity jump explained; characteristic polynomials verified at run time |
| R3 | §3, L-1 | the L3b disposition: (τ² + 1)⁴ has an empty real locus (Sturm check), so L3b is satisfied vacuously; any other repeated real factor is STRUCTURE DIFFERENT |
| R4 | §7 | the budget is wall-clock time with 8 parallel jobs at 90 min each and an 8-hour total; the worker rule is stated |
| R5 | §5 | Z-A and Z-B specified exactly (diagonal shifts), with proofs that the generic rank comparison detects them |
| R6 | §3, L-4 | the induced relation on ker L, the restricted operator, r and d₀ with the scale c(τ) > 0; θ unchanged; verified exactly |
| Q4 | §5 | C7 added: an extraneous norm root in the other embedding, which must be rejected |

Optional suggestions, adopted:
- a per-line table;
- exact isolating intervals and embeddings;
- the exact fixed-point check;
- L-5 kept as findings only;
- the AI-only statement;
- canonicalised polynomial comparison in L-1;
- unresolved τ-subsets named for PARTLY CLASSIFIED.

## 11. Change log v2 → v3

ChatGPT round 2: ACCEPT WITH CHANGES (R1, R3–R6 resolved; R2 partly; new R7, R8).

| Change | Where | What changed |
|---|---|---|
| R7 (completes R2) | §5 | the remainder of each B(τ) is given per family: 7 entries r + 1…r + 7 for C1/C4/C5/C6/C7, 6 entries r + 1…r + 6 for C2/C3; never equal to r, so every calibration matrix is exactly 12 × 12 |
| R8 | §2 | E_k uses only the **non-zero** invariant factors; identically zero Smith entries (generic rank deficiency) are excluded |
| Notation | §5 Z-B | T_N defined once as N's normalised restricted matrix |

## 12. Change log v3 → v4

ChatGPT round 3: ACCEPT WITH CHANGES (R7, R8 resolved; new R9).

| Change | Where | What changed |
|---|---|---|
| R9 | §5 | the simplicity claim is qualified: remainder entries are distinct and simple within the remainder and never equal r; the C2 collision of r + τ + 2/5 with r + 1 at τ = 3/5 is stated as a non-target multiplicity-2 eigenvalue that does not affect r |
