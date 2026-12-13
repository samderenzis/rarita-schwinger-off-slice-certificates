# GEN43 Paper 3, plan v5.2, Stage 0 (independent re-derivation): pre-registration, version 1

- **Recorded:** 2026-12-06, about 12:40 CT, by Claude (builder).
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
  Approval of this text is not authorisation to execute.
- **Plan:** Paper 3 plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md, SHA-256 ad6d02f6…97f1), minimum Paper 3:
  R → 1 → **0** → 2 → 3/4.
  - Stage R closed 2026-12-05 (GEN43_P3_STAGE_R_CLOSURE_2026-12-05_0632.md).
  - Stage 1 closed 2026-12-06 at 12:28 CT (GEN43_P3_STAGE_1_CLOSURE_2026-12-06_1230.md).
  - Frozen parameter set: **46 points** (ratified D-R-1).
- **Review:** AI only. No human expert has reviewed this work.
- **Frozen files are not edited.** This covers:
  - runner_1.0.0 (S2);
  - the Stage 1 runner;
  - the Phase 2.1 bundle;
  - the verifier package `gen43_trackb`;
  - `bhmap_defs.py`;
  - all certificates.

  Stage 0 adds new files only.
- **No feasibility run was done.** The new derivation must be blind (§5), so no model quantity has been computed for
  this draft. The budget in §9 is therefore an estimate.

## 0. Question

Two things are asked.

1. Do the two existing routes to the restricted symbol agree on the model itself, and not only at sampled points? This
   is the entry gate G0 (R16).
2. Does a **new derivation**, written from the paper's equations rather than from the frozen code, give the same
   invariants as the existing routes at all 46 frozen points? The invariants are:
   - d₀ = det S⁰;
   - the constraint ranks;
   - ker L invariance;
   - the characteristic polynomials;
   - the crossing polynomial g;
   - the structural hypotheses;
   - rank sequences at the stored typed points.

**Stop rule (plan v5.2).** A discrepancy in the symbol, d₀, the constraint ranks or ker L halts reuse of the +r results
until it is resolved.

**Required by Stage 1 (§9 of its pre-registration v4; closure note §5):**
- the re-derivation of the one declared bypass, model → d₀A;
- the E1/E2 comparison on the model as an entry gate, because rung 3 route E2 was NOT TESTABLE (R16).

No later classification may rely on E2 until G0 passes. A Stage 1 PASS is not evidence that E2 was validated.

## 1. Why the routes so far are not independent

| Route | What it is | Source it was written from |
|---|---|---|
| **E1** | `c26/e1.py`: the SymPy model `bhmap_defs.Model`, its `Psym` and `Lsym`, then the kernel basis and the restricted matrix T computed by E1's own code | `scripts/rs_model.py` (frozen bundle) |
| **E2** | `c26/e2.py`: the verifier's model `gen43_trackb.mv.g5` (Fraction arithmetic) and its kernel chart `_restricted` | the same `rs_model.py`, plus `audit/RESTRICTED_SYMBOL_PROOF.md` |
| **N (new)** | Stage 0's derivation from the paper's text (§2), in new code, with a different arithmetic library and a different Γ representation | paper v2, §2–3 and §5.1 |

The g5 module's own documentation states that E1 and E2 were "written from the same frozen text, so they share its
inputs: agreement between them is code consistency, not independent confirmation". Their earlier agreements (the C26
grid, X4 and X8) therefore test code consistency only.

N is the first route that does not read `rs_model.py`, `bhmap_defs.py` or `gen43_trackb`.

**Independence that N does not have, stated now:**
- N uses the same paper, which was itself written alongside the frozen code.
- N is written by the same AI builder (Claude) who wrote E1 and E2's wrappers.

So N can catch:
- transcription and code errors;
- an error in the frozen code's *formula* for P where the paper's derivation differs from it.

N cannot catch an error in the physics model as stated in the paper. ChatGPT's review of §2 against the paper is the
check on the specification itself.

## 2. Starting point: the paper's equations, not an action (proposed deviation D-0-1)

Plan v5.2 says "constraints derived from the action". **No quadratic action exists for this model in the frozen
sources** (S3 results record, Route 4: none in `rs_model.py`; the only mentions of "Lagrangian" are in prose). The paper
also defines the model by its field equations, not by an action.

**D-0-1 (proposed, needs the ChatGPT check and owner ratification with this pre-registration).** Stage 0 starts from
the field equations and the reduction as written in the paper:
- File: DeRenzis_2026_Jordan-block_obstruction_L2_well-posedness_charged_spin-3-2_fields_v2.pdf
- SHA-256: 41522f919bed08719fa9ec16314162ad44c1155d3896dcb3f450a4c69adbe3f3

Deriving an action is not attempted. It is not needed for the invariants compared here.

**Specification items and their provenance.** "Given" means a definition taken as written. "Derived" means N computes
it, and compares it with the stated value where the paper states one.

| # | Item | Paper location | In N |
|---|---|---|---|
| S1 | Background M = R_t × S²(1/b₁) × S²(1/b₂), round metrics; chart y and frame e_A | §2.1 | given |
| S2 | Connection coefficients ω^A_B(e_C) | §2.1 | **derived** from the frame by the Koszul formula (torsion-free, metric), compared with §2.1 |
| S3 | Gauge potential A = −cot θ₁ e² − cot θ₂ e⁴ and dA = F, with F = b₁e¹∧e² + b₂e³∧e⁴ | §2.1 | A given; **dA = F checked** |
| S4 | Clifford algebra: η, {Γ^A, Γ^B} = 2η^{AB}, Γ^{ABC} unit-weight antisymmetrised | §2.2 | **N's own representation** (§3), anticommutators checked |
| S5 | X_A = −(m/3)Γ_A + λc₁(F̸Γ_A − ⅓Γ_AF̸), c₁ = i√(3/128); Ŷ_A as in §3.1 | §2.2, §3.1 | given; **Lemma 3.1 (INT) checked** as an exact identity |
| S6 | Ω_C = ¼ω_{AB}(e_C)Γ^AΓ^B; (∇_Bψ)_C and (D_Bψ)_C | §2.2 | given (built from derived ω) |
| S7 | Field equations R^ρ[ψ] = Γ^{ρνσ}(D_νψ)_σ, (1) | §2.2 | given |
| S8 | Einstein tensor G^ρ_σ | §3.2 | **derived** from the metric (Riemann, Ricci, scalar), compared with diag(−(b₁² + b₂²), −b₂², −b₂², −b₁², −b₁²) |
| S9 | S^ρ, formula (3), with ∇X = 0 and dA = F on the background | §3.2 | computed from (3) with derived G and checked dA. Proposition 3.2 itself is taken as proved in the paper, not re-proved here |
| S10 | M^{ak} = Γ^{0ak}; the block map T; K̃; the π′ term inside M⁻¹ | §3.3 | **derived**: the coefficient of ∂_tψ_k in R^a is read off the expanded equations, and det M ≠ 0 is checked exactly |
| S11 | Elimination ψ₀ = WΦ, W = −(S⁰)⁻¹S^k; d₀ = det S⁰ | §3.3, Lemma 3.3 | derived from S^ρψ_ρ = 0 |
| S12 | Constraint R⁰ = Γ^{0jk}(D_jψ)_k: no ∂_t, no ψ₀ | §2.2 | **checked structurally** on the expanded R⁰ |
| S13 | Principal symbols P(ξ) and L(ξ) (frame covector ξ = E(y)ᵀk; P = Σ k_j K_j, no factor i) | §5.1 | **derived** as the first-order coefficient of the reduced operator K′Φ = K̃(Φ, WΦ), formed from the expanded equations. The displayed formula for P is **not** used to build P; it is checked against the derived P as a separate identity (F-check) |
| S14 | C(ξ) in L P = C L (the principal part of C in Proposition 3.5) | §3.4 | derived from Proposition 3.5's C |
| S15 | Parameter map to the frozen points: λ = μ/(√6·m), q = (1 + ε)μ/3, θ = εμ, π′ = 1/2, b₁ = 1, c = −1/3; ray ξ′(τ) = (2τ, 0, 1 − τ², 0), r = 1 + τ² | frozen engine documentation (e1.py, g5.py docstrings); the Pauli slice q = λ√(2/3)m (paper (2)) is ε = 0 | given. **Provenance: frozen documentation, not the paper** (lower independence; stated in the results record) |

## 3. The new route N

- **Arithmetic.** python-flint multivariate polynomials (`fmpq_mpoly`). Each entry is stored as a pair (real part,
  imaginary part) over Q in the symbolic variables, and √6 and √(3/128) are handled by the exact reparametrisation of S15.
  - N imports **no SymPy, no `gen43_trackb`, no `bhmap_defs`, no `c26` module and no Stage 1 code**. The driver checks
    `sys.modules` at the end of N's process and voids N's output if any of them was imported.
  - python-flint is also used by E1 (number-field arithmetic) and by the L5 engine. So N shares a library with E1 but
    no code. This is the "separate computer-algebra system" of the plan **only in the sense of a different library from
    the SymPy model build**. It is not a different language or system (open question Q2, §12).
- **Γ representation (N).** A representation different from the paper's, with the tensor factors swapped (Appendix B):
  - it is fixed now;
  - {Γ^A, Γ^B} = 2η^{AB} is checked exactly;
  - the orientation (the product Γ⁰Γ¹Γ²Γ³Γ⁴) is matched to the paper's, since the paper notes an inequivalent choice
    exists (Γ⁴ → −Γ⁴).
- **Second representation (N′).** N is repeated in the representation Γ′^A = U Γ_N^A U⁻¹, with the fixed exact
  U of Appendix B (dense, Gaussian-rational, det U ≠ 0). Every invariant must agree between N and N′.
  - The **inequivalent** representation (Γ⁴ → −Γ⁴) is run once more and reported as a finding, matching the paper's §5.4
    statement. It is not a pass criterion.
  - A representation-free Clifford route (plan v5.2, "second") is **full version only** and not part of this stage.
- **Symbolic scope (plan: "symbolic in b, q, μ, preferred").**
  - **General mode:** d₀, L(ξ), M, W, the F-check and the identity L P = C L, as polynomial identities in
    (m, λ, q, b₁, b₂, π′, ξ₁, …, ξ₄). The √ factors enter through the reparametrisation (lt = √6·λ).
  - **Ray mode, per frozen point:** the characteristic polynomials and g, in (x, θ, τ), with the point's (b₂, m², μ)
    fixed and π′ = 1/2.
- **Restriction in N.** N builds a basis of ker L(ξ′(τ)) by its own method:
  - pivoting chosen by N, over the fraction field of Q(i)[τ];
  - T is formed from P B = B T;
  - L B = 0, rank B = 12 and P B = B T are checked exactly.

  It does not use E1's or E2's kernel charts.

## 4. Entry gate G0: E1 against E2 on the model (R16)

G0 runs first. **Nothing after G0 uses E2 unless G0 passes.** At each of the 46 frozen points:

| Check | E1 | E2 | Pass |
|---|---|---|---|
| G0-a d₀ | det S⁰ from `bhmap_defs` (as E1 uses it) | `ctx.d0` | equal as polynomials in (μ, ε) at the point's (b₂, m²) |
| G0-b restricted characteristic polynomial χ_res(x; θ, τ) = det(x·d₀ − d₀T) | E1 at rational (θ, τ) grid points (E1 is pointwise) | E2's symbolic d₀A | equal at every grid point, on a grid of size (deg_θ + 2) × (deg_τ + 2). The degree bounds are taken from E2's symbolic polynomial. One extra row and column checks the bounds, so equality as polynomials follows |
| G0-c rank sequences | E1's (T ∓ r)^j | E2's (A ∓ r)^j | equal at every stored typed point (§6, I8), at +r and −r |
| G0-d kernel dimension | rank L = 4, dim ker L = 12 | the kernel chart's 12 columns | equal |

The grid's rational (θ, τ) points avoid d₀ = 0 and |τ| = 1 (checked).

**E2 mutant control (Z6, §7).** One entry of E2's d₀A is perturbed in a wrapper only (frozen code untouched). G0-b must
report DISCREPANCY.

**If G0 fails:** the outcome is DISCREPANCY (E2). The stop rule applies to every result that used E2. Stage 0 still runs
N against E1 and reports it, but nothing is cleared for reuse.

## 5. Rule zero: N is blind, and known answers are fixed now

1. **Blind derivation.** N runs in its own process, which opens **no** frozen output, certificate or reference file.
   - It writes `n_invariants.json`.
   - Its SHA-256 is printed to the owner's console and appended to the append-only run log `stage0_run.log`. Each line
     carries a timestamp and the hash of the previous line, and the log is kept in `runlog/`, outside the output folder.
   - Only then may the comparator open E1, E2 or any stored value.
   - Before comparing, the comparator re-checks the digest against the **first** logged value. On a mismatch it refuses
     and records PROCESS FAILURE (as Stage 1 R17).
2. **The stored-point list is fixed before N runs.** The driver extracts, from the frozen reference outputs:
   - every stored typed point of C26, S1 and S2;
   - the 32 pointwise roots at b₂ = 1;
   - the 4 B0 chain points.

   It writes the list with its count and digest to `stored_points.json`, which N reads only for coordinates
   (point, field, interval), never types or ranks. Types and ranks are read by the comparator after N's digest is logged.
3. **Known answers (fixed now, from paper v2 Table 1 and §2–3; N must reproduce them).**

   | Id | Quantity | Expected |
   |---|---|---|
   | K1 | det S⁰ at the witness slice (λ² = 1/2, m² = 823/142944, q = λ√(2/3)m, b₁ = 1, b₂ = 1/3) | 3063716808343140625 / 132101812606622109696 |
   | K2 | spectrum of P(ξ*), ξ* = (20/99, 0, 1, 0), π′ = 1/2 | ±101/99, each of algebraic multiplicity 6; ±198/101, each of multiplicity 2; all real |
   | K3 | dim ker(P(ξ*) − 101/99)^j, j = 1, 2, 3 | 4, 6, 6 |
   | K4 | rank L(ξ*) | 4 |
   | K5 | L(ξ)L(ξ)† | 3\|ξ\|²I₄ for all ξ (symbolic) |
   | K6 | G^ρ_σ | diag(−(b₁² + b₂²), −b₂², −b₂², −b₁², −b₁²) (symbolic b₁, b₂) |
   | K7 | ω | as listed in §2.1 |
   | K8 | λ → −λ with q → −q | S^ρ, det S⁰, P, L unchanged (paper §2.2) |

   **Caution on K2/K3.** Table 1 does not state which representation the scripts used for its witness point. Since K2
   and K3 are similarity invariants, the representation does not matter. A failure of K1–K8 is a STOP for N (§8),
   investigated before any comparison is read.

## 6. Invariants compared (N against E1, and against E2 if G0 passed)

| Id | Invariant | Mode | Pass |
|---|---|---|---|
| I1 | d₀ = det S⁰ | general (symbolic) and at each point | equal as polynomials |
| I2 | rank L(ξ) = 4 for real ξ ≠ 0; L L† = 3\|ξ\|²I₄ | general | identity holds in N; E1 and E2 values equal |
| I3 | ker L invariance: L P = C L with N's derived C | general | identity holds in N (and in N′) |
| I4 | full characteristic polynomial χ_full(x; θ, τ) = det(x·d₀ − d₀P(ξ′(τ))) of the 16×16 symbol | ray, per point | N equals E1 (`bhmap_defs` Psym, evaluated on the G0 grid scheme), π′ = 1/2 |
| I5 | restricted characteristic polynomial χ_res (12×12) | ray, per point | N equals E1 and E2 |
| I6 | crossing polynomial g: N divides χ_res by (x² − r²)⁴ exactly (B09 form), giving Q̂ and g = Q̂(r) | ray, per point | equal to ctx_free's g (frozen digests); constructed without the middle-block determinant that ctx_free uses |
| I7a | **B0 hypotheses** (stage B0): H3, d₀ ≠ 0 at the 4 B0 points; H12, the stored chain v → w satisfies L v = L w = 0, (P − r)v = 0, (P − r)w = v, v ≠ 0 | at the 4 points, exact in Q(i)[θ]/(p) | holds with N's P and L (new code; the stored v, w are read, not trusted) |
| I7b | **structural hypotheses B07–B09** of the classification (block pattern; rank(A₀₀ − r) = rank(A₂₂ − r) = 2; d₀·det(x − A) = (x² − r²)⁴Q̂(x), Q̂ even) | E2 chart object, per point | an independent checker written from the handlers' documentation (not their code) agrees with the frozen handlers' verdicts |
| I8 | rank sequences of (A ∓ r)^j at every stored typed point (§5 item 2) | pointwise, exact in the point's number field | N's equal the stored E1/E2 values at +r and −r |
| F | F-check: N's derived P equals the paper's displayed formula for P | general | identity |

Invariants are compared, not matrix entries (plan v5.2). N's P is in a different representation and basis.

**b₂ = 1** is one of the 46 points: I1–I6 and I8 (on its 32 stored roots) apply there. No classification is made at
b₂ = 1; that is Stage 2.

## 7. Comparator calibration (planted discrepancies, expected verdicts fixed now)

The comparator must show it can see a difference. Each mutant is run as a separate N process with one change; nothing
frozen is touched.

| Id | Mutant | Expected verdict | Reason (fixed in advance) |
|---|---|---|---|
| Z1 | Pauli coefficient ⅓ → ¼ in N's X_A | DISCREPANCY in I1 (and onward) | X enters S^ρ through ½Γ[X, X] |
| Z2 | b₂ ↦ 1/b₂ in N's background | DISCREPANCY in I1 | b₂ enters F and G |
| Z3 | π′ term sign flipped in N | DISCREPANCY in I4; **AGREE** in I1, I2, I5, I6 | P_{π′} − P_{π″} vanishes on ker L (paper Prop. 5.1(a)), so the restricted symbol is π′-independent |
| Z4 | Koszul sign error in N's ω (one term) | K7 reports a mismatch (I1 onward recorded, not predicted) | the derived ω no longer equals §2.1 |
| Z5 | connection and gauge terms dropped from N's **covariant derivative only** (curvature still from the correct ω) | **AGREE** in every invariant | they are zeroth-order in the equations and S^ρ is computed from (3), so the principal data are unchanged |
| Z6 | E2's d₀A perturbed in one entry (wrapper) | DISCREPANCY in G0-b | — |
| Z7 | `n_invariants.json` edited after its digest was logged | PROCESS FAILURE (comparator refuses) | §5 item 1 |

In mutant runs, K-check failures are expected data, not STOPs. A mutant whose expected DISCREPANCY or mismatch is not
reported (Z1, Z2, Z4, Z6), or whose expected AGREE fails (Z3, Z5), is a **STOP**. It is investigated before any real comparison is accepted.

## 8. Order, stop rules, outcomes

**Order.** The driver refuses each step until the previous one has passed.
1. Manifest at start (§10).
2. Stored-point list (§5 item 2).
3. Gate G0, including Z6.
4. N, blind: K1–K8 checks, then `n_invariants.json` with its digest logged.
5. N′ (second representation); the inequivalent representation as a finding.
6. Mutants Z1–Z5 and Z7.
7. Comparator: I1–I8, F.
8. Manifest at end, which must equal the start.
9. Results record; ChatGPT review with a calibration copy (three planted errors, key in 06_StageB/PRIVATE); owner
   re-run on his PC (identical digests and identical per-point results).

**STOP** (halt, investigate, record):
- any K1–K8 failure in the real N or N′ run;
- any Z1–Z7 verdict other than expected;
- G0 failure (the stop rule for E2-dependent results);
- N's process importing a forbidden module;
- any manifest change.

**Outcomes:**

| Outcome | Meaning | Consequence |
|---|---|---|
| **AGREE** | G0 passed; N and N′ agree; every invariant I1–I8 and F agrees at all 46 points | +r results may be reused by Stages 2 and 3/4 (as far as these invariants go) |
| **DISCREPANCY** | any invariant differs; documented with the exact point, invariant and difference | plan stop rule: reuse of +r results halts until it is resolved; no edit of frozen records, only a dated note |
| **INCOMPLETE** | an error category (§9) prevents a required comparison | not AGREE; Stage 2 may not start |

**What AGREE means, and what it does not.** AGREE means that a derivation written from the paper's equations, in new
code and another representation, gives the same invariants as both existing routes at the 46 frozen points, and that
the existing routes agree with each other as whole symbols. It does **not** mean:
- that the physical model is right;
- that Proposition 3.2 is re-proved (S9 takes it from the paper);
- that any Jordan type is re-classified (I8 compares rank sequences at stored points only);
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

**Budget.** 8 hours total on the reference machine; any single point over 45 minutes is TIMEOUT. If the general-mode
identities exceed the budget, the outcome is INCOMPLETE. Any reduction of scope is an amendment: it needs a ChatGPT
check and owner ratification before it runs.

## 10. Code, manifest, determinism

**New files only**, in `P3_phase1/Stage0_rederive/`:

| File | What it does |
|---|---|
| `n_derive.py` | route N; no forbidden imports |
| `n_clifford.py` | representations of Appendix B |
| `gate_g0.py` | E1/E2 on the model; imports the frozen code read-only |
| `stored_points.py` | |
| `compare0.py` | |
| `check_b07.py` | independent B07–B09 checker |
| `gen43_stage0.py` | driver |

**Manifest at start and end:**
- operating system;
- Python and package versions;
- SHA-256 of every imported module file, per process;
- seeds (none are random: U and the grid are fixed);
- the stored-point list digest;
- every output digest.

The repository is `certs_now`, as in Stage 1.

**Miller–Rabin (plan v5.2).** The record lists any certificate that Stages 2–3/4 will reuse and that depends on a step
covered by the disclosed Miller–Rabin mutants. This is a listing only; it is not a pass criterion.

## 11. Not in Stage 0

The following are not in Stage 0:
- no new Jordan classification;
- no −r classification;
- no curve search;
- no b₂ = 1 analysis beyond the invariants;
- no flat-space limit gate (full version);
- no Stage 5 map;
- no action;
- no literature claim;
- no human verification.

## 12. Open questions for review

- **Q1 (D-0-1).** Starting from the paper's field equations instead of an action. Is that acceptable as the meaning of
  "re-derivation" here?
- **Q2.** Is python-flint (with no SymPy) an adequate "separate computer-algebra system", given that E1 also uses flint
  for point arithmetic? The alternative is a separate CAS such as Maxima or Giac. That costs the owner an extra install
  on Windows and an extra dependency in his re-run.
- **Q3.** The representation-free Clifford route is deferred to the full version; N′ (a conjugated representation) is
  used instead in the minimum version. Is that acceptable?
- **Q4.** "B0 hypotheses" in plan v5.2 is read as **both** the stage-B0 hypotheses H3 and H12 (I7a) **and** the
  structural hypotheses B07–B09 (I7b). Is either reading wrong?
- **Q5.** Is S15 (the parameter map taken from the frozen documentation) acceptable, given that the paper gives only the
  slice (ε = 0)?

## 13. Deviations and amendments

Any change after the go-ahead is logged as D-0-n with time and reason. A change to the invariants, the known answers,
the mutants, the stop rules or the exit condition needs a ChatGPT check and owner ratification before the affected step
runs; otherwise it is disclosed as post-hoc.

## 14. Exit

Stage 0 is finished when all of the following hold:
- the outcome is recorded;
- the results record meets §6–§8;
- the owner's re-run reproduces every digest and per-point result;
- ChatGPT has reviewed the record (calibration copy first);
- the owner has accepted it.

On AGREE, Stage 2 (b₂ = 1) may be pre-registered. On DISCREPANCY, the stop rule applies first.

## Appendix B. Representations (fixed now)

σ₁ = [[0, 1], [1, 0]], σ₂ = [[0, −i], [i, 0]], σ₃ = [[1, 0], [0, −1]].

- **Paper's representation (E1, E2):** Γ⁰ = iσ₃⊗1, Γ¹ = σ₁⊗σ₁, Γ² = σ₁⊗σ₂, Γ³ = σ₁⊗σ₃, Γ⁴ = σ₂⊗1.
- **N:** Γ⁰ = i·1⊗σ₃, Γ¹ = σ₁⊗σ₁, Γ² = σ₂⊗σ₁, Γ³ = σ₃⊗σ₁, Γ⁴ = 1⊗σ₂.
  - The orientation is matched to the paper's: Γ⁰Γ¹Γ²Γ³Γ⁴ = −i·I₄ in both.
  - With Γ⁴ = −1⊗σ₂ the product would be +i·I₄, which is the inequivalent class.
  - Checked exactly when this draft was written (a representation check only; no model quantity): both sets satisfy
    {Γ^A, Γ^B} = 2η^{AB}.
  - N re-checks this at run time.
- **N′:** Γ′^A = U Γ_N^A U⁻¹ with U = [[1, i, 0, 2], [0, 1, 1−i, 0], [3, 0, 1, i], [0, 2, 0, 1]]. det U = −6 + 17i ≠ 0
  (checked at drafting and again at run time).
- **Inequivalent (finding only):** N with Γ⁴ ↦ −Γ⁴.
