# GEN43 Paper 3, plan v5.2, Stage 2 (equal spheres, b₂ = 1, +r branch): pre-registration, version 1

- **Recorded:** 2026-12-07, about 12:40 CT, by Claude (builder).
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

The powers M_j are taken up to j = 12, or until the generic rank sequence and the sequence at every point of E_k have
both stabilised (ρ_j = ρ_{j+1}), whichever comes first.

## 3. Steps

- **L-1. The crossing set** (re-derives the S2 diagnostic as registered computation).
  - Compute g = Q̂(r) at b₂ = 1 by both routes, and check g_N = g_E2.
  - Factor g exactly over Q.
  - Check the expected shape: two irreducible θ-quadratics times a power of (τ² + 1), times a rational constant.
  - Check g is square-free apart from the (τ² + 1) factor, which has no real points.
  - Isolate the four real roots θ_k exactly.
  - Check d₀(θ_k) ≠ 0 exactly: gcd(d₀, each quadratic) = 1 in Q[θ], and d₀ does not depend on τ.

  **If the factorisation differs from the expected shape**, the real crossing set is a different curve. Stage 2 then
  stops, records STRUCTURE DIFFERENT, and needs a new pre-registration. It does not adapt silently.
- **L-2. Line classification** (§2) for each of the four lines, by E2 and by N separately.
- **L-3. Stored-point consistency.** The 32 stored b₂ = 1 pointwise roots (format (i): 4 lines × 8 τ values; Stage 0
  I8 reproduced them as J₂⊕3J₁) must lie on the four lines, and the line classification must give their stored types.
- **L-4. The sphere exchange** (plan v5.2: "derive the sphere exchange and how it acts on the four lines").
  - **Candidate**, fixed now: with b₁ = b₂ = 1, exchange the spheres: the frame permutation π = (1 3)(2 4), an even
    permutation, which preserves orientation.
  - **Spinor intertwiner:** a constant V with V Γ^A V⁻¹ = Γ^{π(A)}, solved exactly as in Stage 0's intertwiner.
  - **Checks**, exact and symbolic in θ:
    - V S^ρ V⁻¹ = S^{π(ρ)};
    - (I₄ ⊗ V)·Π·P(ξ)·Π⁻¹·(I₄ ⊗ V)⁻¹ = P(πξ), with Π the block permutation of the vector-spinor index;
    - the same for L.
  - **Consequence on the chart:** ξ′(τ′) = (2/(1 + τ)²)·πξ′(τ) with τ′ = (1 − τ)/(1 + τ). So the exchange keeps each
    line θ = θ_k fixed and maps τ ∈ (0, 1) onto itself, with fixed point τ* = √2 − 1. Points with τ ∈ (−1, 0) map
    outside the chart.
  - **Outcomes:**

    | Outcome | Meaning |
    |---|---|
    | PROVED | every exact check holds |
    | NOT PROVED | a check fails |

    Either way, all four lines are certified directly (L-2); the exchange is never used in place of a computation.
  - **If PROVED:** the classification on τ ∈ (0, 1) must be symmetric under τ ↔ (1 − τ)/(1 + τ). That is a
    consistency check (L-4c), and a failure is a STOP.
- **L-5. The θ → −θ pairing** (finding only). The two quadratics are exchanged by θ → −θ. If an exact map explaining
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

## 5. Calibration (must-detect, fixed now)

The line classifier (§2: Smith form, the exceptional set, direct ranks at exceptional points) is calibrated on
synthetic families before any b₂ = 1 data are read. Each family has a known answer by construction. A wrong answer is a
**STOP**.

| Id | Family (12×12, polynomial in τ, built as S(τ)·J(τ)·S(τ)⁻¹·det S) | Known answer |
|---|---|---|
| C1 | generic J₂⊕3J₁ at eigenvalue r, with an off-diagonal entry that vanishes at τ₀ = 1/3, giving 4J₁ there (semisimple) | generic J₂⊕3J₁; E = {1/3}; type at 1/3 is 4J₁ |
| C2 | generic J₂⊕3J₁ with a J₃⊕3J₁ point at τ₀ = −2/5 (an algebraic multiplicity jump) | E = {−2/5}; J₃⊕3J₁ there |
| C3 | generic J₂⊕3J₁ with the only exceptional zero at τ₀ = 3/2, outside the domain | E ∩ (−1, 1) = ∅; τ₀ = 3/2 not reported as admissible |
| C4 | C1, but over Q(√3)(i) with τ₀ = (√3 − 1)/2, so that τ₀ is not rational | E = {(√3 − 1)/2}; 4J₁ there |
| C5 | no exceptional point at all | E = ∅ |
| C6 | an exceptional point at the endpoint τ = 1 | reported as boundary data only |

**Mutants on the real data** (after calibration, at line 1 only):
- **Z-A:** E2's d₀A with one entry perturbed by d₀·τ/7. Expected: the E2/N agreement check reports a DISCREPANCY.
- **Z-B:** N's T_N replaced by T_N + d₀·I. The eigenvalue shift moves r. Expected: L-1 or the line check reports that
  r is no longer a root.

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
- **Budget:** 6 hours on the reference machine. Each line has 90 minutes per route; more than that is TIMEOUT for that
  line.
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
