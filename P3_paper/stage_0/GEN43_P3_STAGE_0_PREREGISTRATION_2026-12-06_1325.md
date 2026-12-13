# GEN43 Paper 3, plan v5.2, Stage 0 (independent re-derivation): pre-registration, version 4

- **Recorded:** v1 2026-12-06, about 12:40 CT; v2 about 13:10 CT; v3 about 13:20 CT; v4 about 13:25 CT, by Claude (builder).
  - v2 applies all 11 required changes (R1–R11) of ChatGPT's round-1 review (ACCEPT WITH CHANGES; record
    GEN43_P3_STAGE_0_REVIEW_R1_CHATGPT_2026-12-06_1253.md), and adopts its 4 optional suggestions.
  - v3 applies R12–R14 of round 2 (ACCEPT WITH CHANGES; record GEN43_P3_STAGE_0_REVIEW_R2_CHATGPT_2026-12-06_1308.md),
    and adopts its 4 optional suggestions.
  - v4 applies R15–R16 of round 3 (ACCEPT WITH CHANGES, R15 and R16 only; record
    GEN43_P3_STAGE_0_REVIEW_R3_CHATGPT_2026-12-06_1314.md), and adopts its 3 optional suggestions.
  - §15 maps each change. v1–v3 are kept unedited.
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
  Approval of this text is not authorisation to execute.
- **Plan:** Paper 3 plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md, SHA-256 ad6d02f6…97f1), minimum Paper 3:
  R → 1 → **0** → 2 → 3/4.
  - Stage R closed 2026-12-05.
  - Stage 1 closed 2026-12-06 at 12:28 CT (GEN43_P3_STAGE_1_CLOSURE_2026-12-06_1230.md).
  - Frozen parameter set: **46 points** (ratified D-R-1).
- **Review:** AI only. No human expert has reviewed this work.
- **Frozen files are not edited.** This covers:
  - runner_1.0.0;
  - the Stage 1 runner;
  - the Phase 2.1 bundle;
  - `gen43_trackb`;
  - `bhmap_defs.py`;
  - all certificates.

  Stage 0 adds new files only.
- **No feasibility run was done.** N must be blind (§5), so no model quantity has been computed for this draft. The
  only things checked while drafting are representation facts (Appendix B) and facts about the frozen code's
  structure, read from its source (§4).

## 0. Question

Two things are asked.

1. **Entry gate G0 (R16).** Do the two existing routes E1 and E2 agree on the model, as **polynomial identities** in the
   point's variables? The quantities compared are:
   - d₀;
   - the restricted characteristic polynomial;
   - a valid, invariant kernel basis on each route;
   - rank sequences at the stored typed points.
2. **Re-derivation.** Does a new derivation N, written from the paper's field equations, give the same invariants at
   all 46 frozen points? N is new code with a different arithmetic library and a different Γ representation, and it
   includes its own exact check of the divergence identity that produces S^ρ.

These are agreements of **specified invariants**, not of complete symbols. Two matrices can share a characteristic
polynomial and differ in Jordan structure. Stage 0 compares Jordan-relevant data (rank sequences) only at the stored
points.

**Stop rule (plan v5.2).** A discrepancy in the symbol, d₀, the constraint ranks or ker L halts reuse of the +r results
until it is resolved.

**Required by Stage 1** (pre-registration v4, §9; closure note §5):
- the re-derivation of model → d₀A;
- the E1/E2 comparison on the model as an entry gate.

No later classification may rely on E2 until G0 passes. A Stage 1 PASS is not evidence that E2 was validated.

## 1. The routes, and what they share

| Route | What it is | Written from |
|---|---|---|
| **E1** | `c26/e1.py`: the SymPy model `bhmap_defs.Model` (`Psym`, `Lsym`), then E1's own kernel basis and T from P B = B T | `scripts/rs_model.py` (frozen bundle) |
| **E2** | `c26/e2.py`: the verifier model `gen43_trackb.mv.g5` (Fraction arithmetic); its kernel chart `_chart` and restriction `_restricted` | the same `rs_model.py` and `audit/RESTRICTED_SYMBOL_PROOF.md` |
| **N** | new code, written from paper v2 §2–3 and §5.1; python-flint polynomials; its own Γ representation | the paper |
| **N′** | N's code run in a conjugated representation Γ′ = U Γ_N U⁻¹ | — |

**N′ is not a second derivation.** It runs the same code in another basis. It is a **basis-covariance check**: it can
catch representation-dependent implementation errors, but not a mathematical error shared with N. N and N′ are always
reported separately.

**Shared, disclosed:**
- E1 and E2 were written from the same frozen text, so their agreement is code consistency (g5.py documentation).
- N uses the same paper, which was written alongside the frozen code.
- One AI builder (Claude) wrote N and the E1/E2 wrappers.
- N shares the python-flint library with E1's point arithmetic (not with E1's SymPy model build), but no code.

N can catch transcription and code errors, and errors in the frozen code's formulas where they differ from the paper's
equations. It cannot catch an error in the model as the paper states it. ChatGPT's check of §2 against the paper is the
check on the specification. Agreement is computational cross-checking, not human verification.

## 2. Starting point: the paper's field equations (deviation D-0-1, proposed)

Plan v5.2 says "constraints derived from the action". **No quadratic action exists for this model in the frozen
sources** (S3 results record, Route 4). The paper defines the model by field equations.

**D-0-1 (needs owner ratification with this pre-registration).** Stage 0 starts from the paper's field equations and
reduction, and does not derive an action. ChatGPT round 1 answered Q1: acceptable, provided S^ρ is checked
independently (done in v2, item S9). The paper is:
- DeRenzis_2026_Jordan-block_obstruction_L2_well-posedness_charged_spin-3-2_fields_v2.pdf
- SHA-256: 41522f919bed08719fa9ec16314162ad44c1155d3896dcb3f450a4c69adbe3f3

**Provenance categories** (also used in the results record's claims table):
- **given (paper):** a definition taken as written in the paper;
- **given (frozen documentation):** a definition taken from the frozen engines' documentation, not the paper;
- **derived (N):** computed by N from given items;
- **checked:** a stated value or identity verified exactly by N;
- **compared:** an invariant compared across routes.

| # | Item | Paper | Category in N |
|---|---|---|---|
| S1 | Background M = R_t × S²(1/b₁) × S²(1/b₂); chart y = (θ₁, φ₁, θ₂, φ₂); frame e_A | §2.1 | given (paper) |
| S2 | Connection ω^A_B(e_C) | §2.1 | derived (Koszul formula from the frame; torsion-free, metric) and checked against §2.1 (K7) |
| S3 | A = −cot θ₁e² − cot θ₂e⁴; F = b₁e¹∧e² + b₂e³∧e⁴ | §2.1 | A given (paper); dA = F checked |
| S4 | Clifford algebra; Γ^{ABC} unit-weight antisymmetrised; F̸ = F_{AB}Γ^AΓ^B | §2.2 | N's representation (Appendix B); anticommutators checked |
| S5 | X_A (Pauli coefficient −⅓); Ŷ_A; c₁ = i√(3/128) | §2.2, §3.1 | given (paper); Lemma 3.1 (INT) checked as an exact identity in m, λ and a general 2-form F |
| S6 | Ω_C; (∇_Bψ)_C; (D_Bψ)_C | §2.2 | given (paper), built from the derived ω |
| S7 | R^ρ[ψ] = Γ^{ρνσ}(D_νψ)_σ, equation (1) | §2.2 | given (paper) |
| S8 | Einstein tensor G^ρ_σ | §3.2 | derived from the metric (Riemann, Ricci, scalar) and checked against the stated diagonal (K6) |
| S9 | **S^ρ and the divergence identity (3)** | §3.2 | **derived and checked on the background (R1):** see below |
| S10 | M^{ak} = Γ^{0ak}; block map T; K̃ with π′ inside M⁻¹ | §3.3 | derived: the ∂_tψ_k coefficient of R^a is read off the expanded equations; det M ≠ 0 checked |
| S11 | ψ₀ = WΦ, W = −(S⁰)⁻¹S^k; d₀ = det S⁰ | §3.3 | derived from S^ρψ_ρ = 0, using S9's S^ρ |
| S12 | R⁰ contains no ∂_t and no ψ₀ | §2.2 | checked structurally on the expanded R⁰ |
| S13 | P(ξ), L(ξ) (frame covector; P = Σ k_jK_j, no factor i) | §5.1 | derived as the first-order coefficient of K′Φ = K̃(Φ, WΦ) from the expanded equations. The displayed formula for P is **not** used to build P; it is checked against the derived P (identity F) |
| S14 | C(ξ) with L P = C L | §3.4 | derived from Proposition 3.5's C |
| S15 | Parameter map: λ = μ/(√6·m), q = (1 + ε)μ/3, θ = εμ, π′ = ½, b₁ = 1, Pauli coefficient −⅓; ray ξ′(τ) = (2τ, 0, 1 − τ², 0), r = 1 + τ² | e1.py and g5.py docstrings; the paper gives only the slice q = λ√(2/3)m, i.e. ε = 0 | **given (frozen documentation).** Used only to reproduce the frozen points. ε ≠ 0 is not presented as a paper-derived extension, and no claim beyond the 46 points rests on it |

**S9 in detail (R1).** N verifies the divergence identity on this background, exactly, and reads S^ρ off it. Proposition
3.2's general proof is not re-proved; its consequence on this background is checked independently.
- **Coordinates.** Half-angle parametrisation t_i = tan(θ_i/2): sin θ_i = 2t_i/(1 + t_i²),
  cos θ_i = (1 − t_i²)/(1 + t_i²), ∂_{θ_i} = ((1 + t_i²)/2)∂_{t_i}. Every coefficient is then a rational function of
  (t₁, t₂), and nothing depends on t or φ_i.
- **Jet variables.** ψ is represented by independent jet variables: each component ψ_{A,c} and its first and second
  derivatives in (t, t₁, φ₁, t₂, φ₂). The operators are applied to the jets by the chain rule.
- **Steps.** N forms (D + Ŷ)_A R^A[ψ] with symbolic m, λ, q, b₁, b₂, and checks:
  - (a) every coefficient of a second-derivative jet is 0;
  - (b) every coefficient of a first-derivative jet is 0;
  - (c) the remaining zeroth-order coefficients are constant (independent of t₁, t₂).

  Those constant coefficients define **S^ρ_div**.
- N also computes **S^ρ_form** from formula (3), with the derived G and the checked dA = F. It checks
  S^ρ_div = S^ρ_form exactly. N uses S^ρ_div in S11.
- If (a)–(c) fail, or the two S^ρ differ, that is a STOP for N (§8).

## 3. The new route N

- **Arithmetic.** python-flint multivariate polynomials (`fmpq_mpoly`).
  - Complex entries are stored as pairs (real part, imaginary part) over Q.
  - Rational functions are stored as numerator and denominator, with exact gcd reduction.
  - √6 and √(3/128) enter only through the exact reparametrisation lt = √6·λ, so λc₁ = i·lt/16.
- **Imports.** N imports no SymPy, no `gen43_trackb`, no `bhmap_defs`, no `c26` and no Stage 1 code (enforced in §5).
- **Representation.** N's own Γ representation (Appendix B), matched in orientation to the paper's.
- **General mode** (symbolic in m, λ, q, b₁, b₂, π′, ξ₁, …, ξ₄): S9; d₀; L(ξ); M; W; identity F; L P = C L; K5–K9.
- **Ray mode, per frozen point** (variables x, θ, τ; the point's b₂, m², μ fixed; π′ = ½):
  - **χ_full^N** = det(x·d₀ − d₀P(ξ′(τ))), 16×16, by fraction-free elimination.
  - **Restriction:** N builds a basis B_N of ker L(ξ′(τ)) by its own pivoting over Q(i)(τ) (B depends only on ξ), and
    forms T_N from P B_N = B_N T_N on a pivot row set. It checks exactly, as identities over Q(i)(τ)[θ]:
    - L B_N = 0;
    - rank B_N = 12;
    - P B_N = B_N T_N.
  - **χ_res^N** = det(x·d₀ − d₀T_N), computed two ways, which must agree as polynomials:
    - (i) directly over Q(i)(τ)[θ, x], then cleared to a polynomial; it must be a polynomial after reduction, and any
      remaining denominator is an EXACT-ARITHMETIC FAILURE;
    - (ii) by the **quotient division** of §6, I5.

## 4. Entry gate G0: E1 against E2 on the model (R16)

G0 is evaluated at each of the 46 points, **as exact polynomial identities, with no sampling grid (R2).**

**How each route's polynomials are obtained** (frozen code is called read-only, through wrappers that change only
inputs):

- **E2.** `_restricted(M)` returns the restricted symbol d₀A as polynomials in (μ, ε, τ). It also returns `pk_ok`, the
  verifier's own check K·Â = δ·N, where N is the image of the kernel chart under P. `_chart(M)` returns the kernel chart
  K = [−L₁L₂₃₄; δ·I₁₂] with δ = (1 − τ²)². From these the gate forms χ_res^E2 = det(x·d₀ − d₀A) at the point's μ.
- **E1.** E1's model `bhmap_defs.Model.Psym` is evaluated with the **symbolic** ray covector ξ′(τ) (an input to the
  frozen method, not a change to it), giving d₀P symbolic in (μ, ε, τ). The gate then forms:
  - χ_full^E1 = det(x·d₀ − d₀P);
  - **χ_res^E1 by exact quotient division:** χ_full^E1 / [d₀⁴(x² − π′²r²)²].

  The division must be exact. **Why this is the restricted characteristic polynomial:**
  - ker L is P-invariant (L P = C₁L, paper Prop. 5.1(b)), and L is onto C⁴ (rank 4).
  - So the induced map on the quotient C¹⁶/ker L ≅ C⁴ is C₁(ξ) = π′Σ_a ξ_aΓ⁰Γ^a.
  - C₁² = π′²|ξ|²I₄ and tr C₁ = 0 by the Clifford relations, so det(x − C₁) = (x² − π′²|ξ|²)².
  - For the ray, |ξ′(τ)|² = (1 + τ²)² = r².
  - Hence det(x·d₀ − d₀P) = det(x·d₀ − d₀T)·d₀⁴(x² − π′²r²)² for any matrix T of P on ker L.
  - This is paper Prop. 5.1(b)–(c), whose proof gives the same argument.
  - Failure of exact division is itself a DISCREPANCY (G0-e).

  E1's own restriction code (`e1.restricted`, its T from P B = B T) is then checked pointwise. At every stored typed
  point, and at the 3 rational sample points per frozen point listed in §5 item 2:
  - E1's own checks hold (L B = 0, rank B = 12, P B = B T);
  - det(x·d₀ − d₀T_E1) equals χ_res^E1 evaluated there.

| Check | Pass |
|---|---|
| G0-a d₀ | E1's det S⁰ equals E2's `d0`, as polynomials in (μ, ε) at the point |
| G0-b restricted characteristic polynomial | χ_res^E1 = χ_res^E2 coefficient by coefficient in (x, ε, τ), at the point's μ. Both sides are polynomials: d₀P and d₀A are polynomial by each route's own exact check (E1 raises "d0*P not polynomial"; E2 divides exactly by δ), and the quotient division is exact |
| G0-c rank sequences | E1's (T ∓ r)^j and E2's (A ∓ r)^j are equal at every stored typed point, at +r and −r |
| G0-d **E1 kernel basis and invariance** (R4) | at every stored and sample point: L B = 0, rank B = 12, P B = B T, exactly |
| G0-d′ **E2 kernel basis and invariance** (R4) | as polynomial identities in (μ, ε, τ): L K = 0 (reduces to L₁² = δI₄, checked); rank K = 12 (the lower 12×12 block is δI₁₂ with δ ≢ 0, and δ ≠ 0 for \|τ\| < 1); `pk_ok` is true, and the gate re-checks P·K = K·A exactly with its own multiplication |
| G0-e quotient structure | the exact division of χ_full^E1 by d₀⁴(x² − π′²r²)²; also L P = C₁L for E1's P and L, as a polynomial identity, with C₁ = π′Σ_a ξ_aΓ⁰Γ^a built from the paper's Γ matrices and ξ, not from P |

**What G0 establishes (R3).** E1 and E2 agree on d₀, on the restricted characteristic polynomial as a polynomial in
(x, ε, τ), on the validity and invariance of their kernel bases, and on rank sequences at the stored points. It does
**not** establish that the two restricted operators are similar at every covector.

**Branching (R9).**
1. The Z6 calibration (§7) runs first. If Z6 is not detected, **STOP**: the comparator is faulty; investigate.
2. If G0 passes: E2 may be used in every comparison below.
3. If G0 fails: record **DISCREPANCY (E1/E2)** with the exact point, check and difference.
   - No E2-dependent comparison is made, and E2 is not cleared.
   - N still runs, and is compared with E1 as a **diagnostic only**. Its results cannot clear E2 or produce AGREE.
   - The stop rule applies to every result that used E2.

## 5. Rule zero: N is blind; known answers fixed now

1. **Blind boundary (R11).**
   - **Separate folder.** N runs as a separate process from a fresh folder `n_sandbox/`, which holds only:
     - N's own source files;
     - `stored_points_coords.json`: coordinates only (point, defining polynomial, isolating interval). No types and no
       ranks.
   - **Audit hook (R14).** A Python audit hook (`sys.addaudithook`, installed before any other import) records every
     Python-level `open` event, and every `os.listdir`, `os.scandir` and `import` event, with its path.
     - **Canonicalisation.** Each path is canonicalised before it is checked: absolute path, symlinks and junctions
       resolved (`os.path.realpath`), case normalised on Windows.
     - **Allowlist.** The canonical path must lie inside one of:
       - `n_sandbox/`;
       - the Python installation's standard library and `site-packages` (for python-flint);
       - N's output folder (write only).
     - **Fails closed.** A path that cannot be canonicalised, a symlink or junction that resolves outside the
       allowlist, a path outside the allowlist, or the import of a forbidden module (SymPy, `gen43_trackb`,
       `bhmap_defs`, `c26`, Stage 1 code) **voids** N's output and is a STOP. The log of opened paths is kept in the
       output.
     - **What it shows.** The hook audits **Python file-open events only**. It is not an operating-system filesystem
       sandbox. Native code, such as a compiled extension, could in principle read a file without raising a Python
       event.
     - **python-flint (R16).** N's planned native extension is python-flint. That it reads no data files at run time
       is an **implementation assumption**: neither this pre-registration nor the Python audit hook establishes it.
       The record states it as an assumption, together with the python-flint version and the SHA-256 of its loaded
       binary files (from the environment/input manifest).
     - **How it is reported.** The record states "no forbidden Python open event was observed". It does not say that
       access was technically impossible.
     - **Log format.** Each event is logged as (event name, raw argument, canonical path or `UNRESOLVED`, verdict).
       - An `import` event logs the module name, and the file it was loaded from where the import system resolves one;
         otherwise `UNRESOLVED (built-in or frozen module)`. That is allowed only for modules of the Python standard
         library.
       - A directory event (`os.listdir`, `os.scandir`) logs the canonical directory path; the same allowlist applies.
       - Any other `UNRESOLVED` path fails closed.
   - **Digest logging.** N writes `n_invariants.json`. Its SHA-256 is printed to the owner's console and appended to
     the append-only log `runlog/stage0_run.log`. Each line carries a timestamp and the hash of the previous line, and
     the log is kept outside the output folder.
   - **Comparator.** Only after that does the comparator open E1, E2 or stored data. It re-checks the digest against
     the **first** logged value before comparing, and refuses on a mismatch (PROCESS FAILURE, as Stage 1 R17).
2. **Stored points (fixed before N runs).** The driver extracts, from the frozen reference outputs:
   - every stored typed point of C26, S1 and S2;
   - the 32 pointwise roots at b₂ = 1;
   - the 4 B0 chain points.

   **Sample points (R13).** For each frozen point, the gate takes the candidates below in order and keeps the **first
   three** at which d₀ ≠ 0 (exact). The candidates are distinct, rational, and have |τ| < 1:

   c1 (1/7, 1/5), c2 (−2/9, 1/3), c3 (3/11, −2/7), c4 (5/13, 1/9), c5 (−1/6, 2/5), c6 (4/17, −3/8), c7 (−5/19, 3/10),
   c8 (7/23, −1/4).

   - **Distinctness.** The three kept points are distinct by construction.
   - **No silent reduction.** The sample count is never reduced. If fewer than three of the 8 candidates have d₀ ≠ 0
     at a frozen point, the sample-point checks of G0-d and G0 at that point are **INCOMPLETE** (category NOT
     TESTABLE: no admissible sample), and the overall outcome cannot be AGREE. No further fallback is used.
   - **Recording.** The three points actually used are recorded for every frozen point, together with each rejected
     earlier candidate and the reason (d₀ = 0 there).

   (d₀ depends on θ and not on τ, so a candidate fails only if its θ is a root of d₀ at that point's μ.) The driver
   writes `stored_points.json`, the full records with count and digest, for the comparator, and the coordinates-only
   copy for N.
3. **Known answers** (fixed now, from paper v2; N must reproduce them):

   | Id | Quantity | Expected |
   |---|---|---|
   | K1 | det S⁰ at the witness slice (λ² = ½, m² = 823/142944, q = λ√(2/3)m, b₁ = 1, b₂ = ⅓) | 3063716808343140625 / 132101812606622109696 |
   | K2 | spectrum of P(ξ*), ξ* = (20/99, 0, 1, 0), π′ = ½ | ±101/99, each of algebraic multiplicity 6; **±101/198**, each of multiplicity 2; all real |
   | K3 | dim ker(P(ξ*) − 101/99)^j, j = 1, 2, 3 | 4, 6, 6 |
   | K4 | rank L(ξ*) | 4 |
   | K5 | L(ξ)L(ξ)† | 3\|ξ\|²I₄ (symbolic ξ) |
   | K6 | G^ρ_σ | diag(−(b₁² + b₂²), −b₂², −b₂², −b₁², −b₁²) |
   | K7 | ω | as listed in paper §2.1 |
   | K8 | λ → −λ with q → −q | S^ρ, det S⁰, P and L unchanged |
   | K9 | characteristic polynomial of P_{π′}(ξ*) (paper Prop. 5.1(c)) | (x² − r²)⁶(x² − π′²r²)², r = 101/99, for symbolic π′ |

   K2, K3, K5 and K9 are similarity- or unitary-invariant, so they do not depend on the representation. **Correction
   from v1:** v1 gave the multiplicity-2 eigenvalues as ±198/101. That was a transcription error from the PDF's text
   layer; it was found when the page was rendered for v2. Table 1 and §5.4 give ±101/198 = ±π′|ξ*|, the quotient
   eigenvalues of §4.

## 6. Invariants compared (N against E1, and against E2 if G0 passed)

| Id | Invariant | Mode | Pass |
|---|---|---|---|
| I1 | d₀ = det S⁰ | general and per point | equal as polynomials |
| I2 | rank L(ξ) = 4 for real ξ ≠ 0; L L† = 3\|ξ\|²I₄ | general | holds in N; equal across routes |
| I3 | **ker L invariance against a fixed C₁ (R12):** L P = C₁ L, where C₁(ξ) := π′Σ_a ξ_aΓ⁰Γ^a is built by N **directly from its Γ matrices and ξ**, independently of the P being tested (paper Prop. 5.1(b)) | general | holds in N; holds in N′ (reported separately); for E1 and E2, the same fixed-C₁ identity in G0-e, plus G0-d and G0-d′ |
| I3′ | Prop. 3.5's C: N derives the first-order part of 𝒞 from Prop. 3.5's formula, checks L P = C L with it, and checks C = C₁ | general | holds; **reported separately; not used by any must-detect mutant** |
| I4 | χ_full = det(x·d₀ − d₀P(ξ′(τ))) | per point | χ_full^N = χ_full^E1 |
| I5 | χ_res | per point | χ_res^N (direct) = χ_res^N (quotient division) = χ_res^E1 = χ_res^E2 |
| I6 | **crossing polynomial g (R5)** | per point | see below |
| I7a | **stage-B0 hypotheses H3, H12** | the 4 B0 points, exact in Q(i)[θ]/(p) | H3: d₀ ≠ 0; H12: the stored v, w satisfy L v = L w = 0, (P − r)v = 0, (P − r)w = v, v ≠ 0, with **N's** P and L (read, not trusted) |
| I7b | **structural hypotheses B07–B09 (R6)**, reported separately per object | per point | see below |
| I8 | rank sequences of (A ∓ r)^j at every stored typed point | pointwise, exact in the point's number field | N's equal the stored E1/E2 values at ±r |
| F | identity F: N's derived P equals the paper's displayed P formula | general | identity |

**I6, normalisation (R5).**
- **Stage 1 / ctx_free definition:** Q̂_ctx(x) := det(x·d₀ − d₀A₁₁)/d₀³ = d₀·det(x − A₁₁), with A₁₁ the 4×4 middle block
  of E2's chart, and g := Q̂(r), r = 1 + τ².
- **N's definition (basis-free, no block structure used):** since χ_res = det(x·d₀ − d₀T) = d₀¹²·det(x − T), and B09
  states d₀·det(x − A) = (x² − r²)⁴Q̂(x), N defines

  Q̂_N(x) := χ_res^N(x) / [d₀¹¹·(x² − r²)⁴],

  with both divisions exact. Equivalently, χ_res/d₀¹² = det(x − T); dividing by (x² − r²)⁴ and multiplying by d₀ gives
  Q̂.
- **Why this reproduces ctx_free:** under B07, A is block upper-triangular in E2's chart with diagonal blocks A₀₀, A₁₁,
  A₂₂. B08 and the block form give det(x − A₀₀) = det(x − A₂₂) = (x² − r²)². So
  d₀·det(x − A) = (x² − r²)⁴·d₀·det(x − A₁₁) = (x² − r²)⁴·Q̂_ctx.
- **Pass:** Q̂_N = Q̂_ctx as polynomials in (x, θ, τ); Q̂_N is even in x; g_N := Q̂_N(r) equals ctx_free's g (and its
  frozen digest). If either division is not exact, B09 fails for N (I7b).

**I7b (R6).** B07 (the block-zero pattern) and B08 (rank(A₀₀ − r) = rank(A₂₂ − r) = 2) are statements about **E2's
chart basis**. They have no meaning for a matrix in another basis.

| Object | Checks |
|---|---|
| (i) E2's chart object | B07, B08 and B09, by an **independent checker** written from the handlers' documentation (not their code); its verdicts are compared with the frozen handlers' verdicts |
| (ii) N's T_N | the **basis-invariant content**: B09 (the exact division of I6, with Q̂_N even in x); and the generic eigenspace dimensions dim ker(T_N ∓ r) over the function field Q(i)(θ, τ), which E2's B07/B08 structure predicts to be 4 at ±r. That prediction holds wherever Q̂(±r) ≢ 0, as the gate's checker confirms for E2's object |

Results for (i) and (ii) are reported separately. Agreement on (i) does not validate (ii).

Invariants are compared, not matrix entries.

**Reporting notes (round 2).**
- K2 (a numerical witness at π′ = ½) and K9 (a polynomial identity in symbolic π′) are reported separately.
- In G0-d′, L K = 0, rank K = 12 and P K = K A are reported as three separate results.
- I3 and I3′ have separate outcomes and separate timings.
- Characteristic polynomials (K2, K9, I4, I5) give algebraic multiplicities only. Jordan structure is stated only
  where rank sequences are computed (K3, I8).

**b₂ = 1** is one of the 46 points: I1–I6 and I8 (on its 32 stored roots) apply. No classification is made there; that
is Stage 2.

## 7. Comparator calibration (R7, R8)

There are two kinds of mutant. Each runs as a separate process with one exact change; nothing frozen is touched.

**Must-detect mutants.** The effect is certain by construction, so the expected verdict is a theorem, not a guess. A
different verdict is a **STOP**.

| Id | Exact mutation | Expected | Why it is certain |
|---|---|---|---|
| Z3 | in N, the π′ term of K̃ is added with the opposite sign (P_mut = P − 2π′M⁻¹T L) | **AGREE** in I1, I2, I4, I5, I6. **DISCREPANCY** in F and in I3 | Prop. 5.1(a): P_{π′} − P_{−π′} = 2π′M⁻¹TL vanishes on ker L, so the restricted symbol is unchanged. The quotient map becomes −C₁, whose characteristic polynomial (x² − π′²\|ξ\|²)² is unchanged (ChatGPT R7), so χ_full is unchanged. F fails, since 2π′M⁻¹TL ≠ 0 (M⁻¹ invertible, T injective, L ≠ 0). I3 fails against the **fixed** C₁ (R12; C₁ is built from Γ and ξ and is not affected by the mutation): L·P_mut = −C₁L ≠ C₁L, since C₁ is invertible for ξ ≠ 0 and L ≠ 0. I3′ is not part of this prediction |
| Z4 | in N's Koszul output, ω¹₂(e₂) is replaced by +b₁cot θ₁ (the stated value is −b₁cot θ₁); ω²₁(e₂) is left unchanged | **K7 reports a mismatch** at that coefficient | K7 compares with §2.1 coefficient by coefficient. Downstream invariants are recorded, not predicted |
| Z6 | in the G0 wrapper, E2's d₀A is replaced by d₀A + (d₀/7)·I₁₂ | **DISCREPANCY** in G0-b | χ_res^E2 becomes d₀¹²·det((x − 1/7) − A) = χ_res^E2(x − 1/7). A non-constant polynomial in x is never invariant under a shift (compare leading terms) |
| Z7 | `n_invariants.json` changed by one byte after its digest was logged | **PROCESS FAILURE** (the comparator refuses) | §5 item 1 |
| Z8 | in N, S⁰ is replaced by 2S⁰ in S11 | **DISCREPANCY** in I1 | d₀ becomes 16·d₀, and d₀ ≢ 0 (K1) |
| Z5 | in N's **evolution path only** (S10–S13), the ω, Ω and iqA terms of the covariant derivative are dropped. S9 is run unmutated | **AGREE** in every invariant (I1–I8, F) | these terms are zeroth order in R^a and R⁰, and S^ρ (from the unmutated S9) is unchanged, so the first-order coefficients P, L and W are unchanged |

**Sensitivity probes.** These are expected to matter, but that is not provable in advance. Outcomes are recorded as
findings, not STOPs.

| Id | Mutation | Predicted |
|---|---|---|
| Z1 | in N's X_A, the coefficient −⅓ is replaced by −¼ (in F̸Γ_A − ⅓Γ_AF̸) | DISCREPANCY in I1. Note: with the wrong coefficient, S9(a)–(c) may also fail, since Lemma 3.1 needs −⅓; that is recorded as a finding of the probe |
| Z2 | b₂ ↦ 1/b₂ in N's background | DISCREPANCY in I1 |

In mutant runs, K-check and S9 failures are expected data, not STOPs.

## 8. Order, stop rules, outcomes

**Order (with the branching of §4, R9):**
1. Environment/input manifest at start (§10).
2. Stored-point list (§5 item 2).
3. Z6, then G0. On a G0 failure, take the diagnostic branch of §4.
4. N, blind: S9, K1–K9, then `n_invariants.json` with its digest logged.
5. N′.
6. The inequivalent representation (a finding only).
7. Mutants Z1–Z5, Z7, Z8.
8. Comparator: I1–I8 and F.
9. Environment/input manifest at end; the output manifest.
10. Results record; ChatGPT review with a calibration copy (three planted errors, key in 06_StageB/PRIVATE); owner
    re-run on his PC (identical digests and identical per-point results). The owner's run record also notes the final
    `stage0_run.log` digest.

**STOP** (halt, investigate, record):
- S9 failing in the real N or N′ run;
- any K1–K9 failure in the real N or N′ run;
- a must-detect mutant with a verdict other than expected;
- N's blind boundary violated;
- any change in the environment/input manifest.

A G0 failure is not a STOP of the run. It is a DISCREPANCY with the branching of §4.

**Outcomes:**

| Outcome | Meaning | Consequence |
|---|---|---|
| **AGREE** | G0 passed; N and N′ each agree with E1 and E2 on I1–I8 and F at all 46 points; every must-detect mutant as expected | +r results may be reused by Stages 2 and 3/4, as far as these invariants go |
| **DISCREPANCY** | any invariant differs (point, invariant and difference recorded exactly) | plan stop rule: reuse of +r results halts until it is resolved; frozen records get only a dated note |
| **INCOMPLETE** | an error category (§9) prevents a required comparison | not AGREE; Stage 2 may not start |

**What AGREE means, and what it does not.** A derivation written from the paper's field equations, including its own
exact check of the divergence identity on this background, gives the same specified invariants as both existing routes
at the 46 frozen points. The two existing routes agree with each other on those invariants as polynomial identities.
AGREE does **not** mean:
- that the two routes' restricted operators are similar at every covector;
- that any Jordan type is re-classified (rank sequences are compared only at stored points);
- that the physical model is right;
- that Proposition 3.2 is proved in general (only its consequence on this background is checked);
- that the ε ≠ 0 map has a paper derivation;
- that anything holds between the frozen points;
- that the work was verified by a human.

## 9. Error categories and budget

**Error categories, never merged:**
- TIMEOUT;
- BUDGET;
- EXACT-ARITHMETIC FAILURE;
- IMPLEMENTATION ERROR;
- NOT TESTABLE (a frozen route that cannot take a step without a logic change; recorded with the reason, never
  patched).

None of these is ever a pass.

**Budget and limits:**
- **Total:** 10 hours on the reference machine.
- **Per frozen point:** 45 minutes for all its ray-mode work in one route. More than that is TIMEOUT for that point and
  route.
- **Per general-mode identity:** 2 hours, applied **separately** to each of the following (R15). More than that is
  TIMEOUT for that identity alone.
  - S9;
  - F;
  - **I3**, L P = C₁L with the fixed C₁;
  - **I3′**, Prop. 3.5's C, including the check C = C₁ (its own 2 hours, not shared with I3);
  - each of K5–K9.
- **Per mutant process:** 2 hours.

Any reduction of scope is an amendment: it needs a ChatGPT check and owner ratification before it runs.

## 10. Code and manifests (R10)

**New files only**, in `P3_phase1/Stage0_rederive/`:

| File | What it does |
|---|---|
| `n_sandbox/n_derive.py` | route N |
| `n_sandbox/n_clifford.py` | representations |
| `n_sandbox/n_jets.py` | S9 |
| `gate_g0.py` | |
| `stored_points.py` | |
| `check_b07.py` | |
| `compare0.py` | |
| `gen43_stage0.py` | driver |

The repository is `certs_now`, as in Stage 1.

**Two records:**
- **Environment/input manifest**, written at start and at end, which **must be equal**:
  - operating system;
  - Python and package versions;
  - SHA-256 of every imported module file, per process;
  - SHA-256 of every frozen input file read by the gate or comparator;
  - the paper's digest;
  - the stored-point list digest;
  - the fixed constants (U, sample points; there are no random seeds).
- **Output manifest**, written after execution, with **newly created** values:
  - SHA-256 of every output file;
  - N's open-path log;
  - every mutant result;
  - the final run-log digest.

**Miller–Rabin (plan v5.2).** A listing only, not a pass criterion: any certificate that Stages 2–3/4 will reuse and
that depends on a step covered by the disclosed Miller–Rabin mutants.

## 11. Not in Stage 0

The following are not in Stage 0:
- no new Jordan classification;
- no −r classification;
- no curve search;
- no b₂ = 1 analysis beyond the invariants;
- no flat-space limit gate (full version);
- no representation-free Clifford route (full version);
- no Stage 5 map;
- no action;
- no literature claim;
- no human verification.

## 12. Answers adopted from round 1 (former open questions)

- **Q1 (D-0-1):** accepted with R1, which is applied (S9). Owner ratification is still needed.
- **Q2:** python-flint is accepted for the minimum version. The record states:
  - N is a separate symbolic implementation from E1's SymPy model build;
  - it is not arithmetic-independent of every part of E1;
  - agreement is computational cross-checking.
- **Q3:** N′ is accepted as a basis-covariance check, worded as such (§1). The representation-free route is full
  version only.
- **Q4:** I7a (stage-B0 hypotheses H3, H12) and I7b (structural B07–B09) are kept separate, with separate reports.
- **Q5:** S15 is accepted with the scope limits in its row.

## 13. Deviations and amendments

Any change after the go-ahead is logged as D-0-n with time and reason. A change to the invariants, the known answers,
the mutants, the stop rules or the exit condition needs a ChatGPT check and owner ratification before the affected step
runs; otherwise it is disclosed as post-hoc.

## 14. Exit

Stage 0 is finished when all of the following hold:
- the outcome is recorded;
- the results record meets §4 and §6–§8, with a claims table using the provenance categories of §2;
- the owner's re-run reproduces every digest and per-point result;
- ChatGPT has reviewed the record (calibration copy first);
- the owner has accepted it.

On AGREE, Stage 2 may be pre-registered. On DISCREPANCY, the stop rule applies first.

## 15. Change log

- **v1** (12:40 CT): first draft.
- **v2:** ChatGPT round 1 (ACCEPT WITH CHANGES).

| Change | Where | What changed |
|---|---|---|
| R1 | S9 | N derives S^ρ from an exact background check of the divergence identity: jets, half-angle coordinates, cancellation of first and second derivatives, constant zeroth-order part; it is compared with formula (3) |
| R2 | §4 | no grid; E1's restricted characteristic polynomial is obtained symbolically by exact quotient division (the argument is given) and compared coefficient by coefficient; how polynomiality is ensured is stated |
| R3 | §0, §4, §8 | "whole symbols" removed; G0 and AGREE are defined as agreement of the specified invariants; non-similarity is stated as not excluded |
| R4 | §4 | G0-d and G0-d′: kernel basis and invariance checked for E1 (pointwise) and E2 (as polynomial identities) |
| R5 | §6, I6 | exact normalisation Q̂_N = χ_res/(d₀¹¹(x² − r²)⁴), with the derivation that it equals ctx_free's Q̂ |
| R6 | §6, I7b | the checker applies to E2's object; the basis-invariant content (B09, generic eigenspace dimensions) applies to N's T; reported separately |
| R7 | §7 | Z3's expected verdict corrected: AGREE on I1, I2, I4, I5, I6; DISCREPANCY on F and I3 |
| R8 | §7 | Z4 and Z6 specified exactly; mutants split into must-detect (provable) and sensitivity probes; Z8 added |
| R9 | §4, §8 | explicit branching on a G0 failure |
| R10 | §10 | environment/input manifest (start = end) separated from the output manifest |
| R11 | §1, §5 | sandbox folder, audit hook on file opens with an allowlist, opened-path log; N′ described as a basis-covariance check |

Optional suggestions, adopted:
- per-identity and per-process time limits (§9);
- the final log digest in the owner's run record (§8);
- N and N′ reported separately (§1, §6);
- a claims table with provenance categories (§2, §14).

Also new in v2:
- K2 corrected to ±101/198 (a v1 transcription error, found by Claude on rendering paper p. 13; not raised in round 1);
- K9 (paper Prop. 5.1(c));
- mutant Z8;
- the sample points in §5 item 2.

- **v3:** ChatGPT round 2 (ACCEPT WITH CHANGES; R1–R6 and R8–R10 RESOLVED; R7 and R11 PARTLY).

| Change | Where | What changed |
|---|---|---|
| R12 | §6 I3, §7 Z3 | I3 now checks L P = C₁L against a C₁ built from Γ and ξ only. Prop. 3.5's C is a separate identity, I3′, used by no must-detect mutant. Z3 is anchored to the fixed C₁. This completes R7 |
| R13 | §5 item 2 | 8 ordered candidates; the first three with d₀ ≠ 0 are kept; fewer than three is INCOMPLETE (NOT TESTABLE), with no further fallback; the selected points are recorded |
| R14 | §5 item 1 | the hook is stated to audit Python open events only (not an OS sandbox); canonical paths with symlinks and junctions resolved; it fails closed; the record says "no forbidden Python open event observed". This completes R11 |

Round-2 optional suggestions, adopted:
- K9 is reported separately from K2 (§6 note);
- the selected sample points are recorded per frozen point (§5);
- L K = 0, rank K = 12 and P K = K A are reported separately (§4);
- algebraic and geometric multiplicity are kept distinct in the record (§6 note).

- **v4:** ChatGPT round 3 (ACCEPT WITH CHANGES, R15 and R16 only; R12, R13, R7 RESOLVED; R14, R11 RESOLVED with a
  qualification).

| Change | Where | What changed |
|---|---|---|
| R15 | §9 | I3 and I3′ are named separately, each with its own 2-hour limit |
| R16 | §5 item 1 | "python-flint reads no data files" is restated as an implementation assumption that the hook cannot verify; the record gives the version and the binary digests |

Round-3 optional suggestions, adopted:
- the audit log format, including unresolved imports and directory events (§5 item 1);
- rejected sample candidates and the reason (§5 item 2);
- I3 and I3′ kept separate in results and timing (§6 note).

## Appendix B. Representations (fixed now)

σ₁ = [[0, 1], [1, 0]], σ₂ = [[0, −i], [i, 0]], σ₃ = [[1, 0], [0, −1]].

- **Paper's (E1, E2):** Γ⁰ = iσ₃⊗1, Γ¹ = σ₁⊗σ₁, Γ² = σ₁⊗σ₂, Γ³ = σ₁⊗σ₃, Γ⁴ = σ₂⊗1. Γ⁰Γ¹Γ²Γ³Γ⁴ = −i·I₄.
- **N:** Γ⁰ = i·1⊗σ₃, Γ¹ = σ₁⊗σ₁, Γ² = σ₂⊗σ₁, Γ³ = σ₃⊗σ₁, Γ⁴ = 1⊗σ₂.
  - Γ⁰Γ¹Γ²Γ³Γ⁴ = −i·I₄, the same orientation as the paper's.
  - With Γ⁴ = −1⊗σ₂ the product would be +i·I₄, the inequivalent class.
  - {Γ^A, Γ^B} = 2η^{AB} holds for both sets (checked exactly at drafting; re-checked at run time).
- **N′:** Γ′^A = U Γ_N^A U⁻¹, U = [[1, i, 0, 2], [0, 1, 1 − i, 0], [3, 0, 1, i], [0, 2, 0, 1]], det U = −6 + 17i.
- **Inequivalent (finding only):** N with Γ⁴ ↦ −Γ⁴.
