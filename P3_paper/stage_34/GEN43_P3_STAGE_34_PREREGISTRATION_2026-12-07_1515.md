# GEN43 Paper 3, plan v5.2, Stage 3/4 (the −r branch and the semisimple search): pre-registration, version 1

- **Recorded:** 2026-12-07, about 15:15 CT, by Claude (builder).
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
  Approval of this text is not authorisation to execute.
- **Plan:** Paper 3 plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md). The minimum Paper 3 path is
  R → 1 → 0 → 2 → **3/4**:
  - Stage R closed 2026-12-05;
  - Stage 1 closed 2026-12-06;
  - Stage 0 closed 2026-12-07 with AGREE;
  - Stage 2 closed 2026-12-07 with CLASSIFIED (GEN43_P3_STAGE_2_CLOSURE_2026-12-07_1505.md).
- **Review:** AI only. No human expert has reviewed this work.
- **Frozen files are not edited.** This covers:
  - runner_1.0.0;
  - the Stage 0, Stage 1 and Stage 2 runners;
  - the Phase 2.1 bundle;
  - `gen43_trackb`;
  - `bhmap_defs.py`;
  - all certificates.

  Stage 3/4 adds new files only.
- **Frozen point set (D-R-1):** 46 points.
  - 45 are COMPLETE for +r: the 37 S1 couplings (including the witness) and 8 S2 points.
  - The 46th is b₂ = 1.
  - No new points.

## 0. Question and deliverable

**Plan v5.2, Stage 3/4.** Using the R0 outcome, decide two things:
- the −r branch at every frozen point;
- the semisimple search on both branches.

The search reports, per point and branch, one of four outcomes:

| Outcome | Meaning |
|---|---|
| **u-ZERO** | a certified simple crossing with u = 0, i.e. a semisimple (5J₁) simple crossing |
| **u-NONZERO** | certified u ≠ 0 at every simple crossing on the whole admissible set, i.e. every simple crossing is J₂⊕3J₁ |
| **NO CROSSINGS** | no admissible simple crossing |
| **INCONCLUSIVE** | with the reason |

- u is the L3 coupling row, defined in the Jordan-structure note GEN43_P3_INTERPRETIVE_CLARIFICATION_JORDAN_STRUCTURE.
  At a simple crossing (m_Q = 1), with H1–H4: u ≠ 0 ⟺ J₂⊕3J₁, and u = 0 ⟺ 5J₁.
- The admissible set is d₀ ≠ 0, |τ| < 1, on the real crossing set.
- **EXACT-GEN is used only with two distinct exact methods and verified certificates. No interpolation.**

**Deliverable:** a 46 × 2 table (point × branch). Each entry gives the outcome, its source, and how it was obtained:
reused, by reflection, or directly. A coverage summary is added on top of the table.

## 1. What is reused, and on what basis

| Entries | Source | Basis for reuse |
|---|---|---|
| +r at the 37 S1 couplings | S1 L5 records (`S1_sweep/reference_outputs/jobs/k00..k35, wit/l5.json`, status COMPLETE; label EXACT-GEN per the S1 record) | Stage 0 AGREE (the plan's stop rule is not triggered); file SHA-256 checked against Stage 0's frozen-input manifest |
| +r at the 8 S2 COMPLETE points | S2 records (`S2_mass_and_b2/reference_outputs/jobs/<key>/result.json`: `status` COMPLETE, `label` EXACT-GEN) | same |
| +r at b₂ = 1 | Stage 2 (CLASSIFIED; J₂⊕3J₁ at every admissible point, so u ≠ 0 by L3) | Stage 2 closure; the run digests |
| −r at the 41 points with b₂ = 1/3 | Stage R, R0 PROVED: the −r type equals the +r type at every admissible covector ("from +r by R0 (D3)") | the Stage R closure |

- Reused entries are **copied, not recomputed**. Step S checks each source file's SHA-256 against the frozen-input
  manifest of the Stage 0 run.
- The multiple-crossing entries (m_Q ≥ 2) of the +r records are carried into the table as they are, as context. They
  are not part of the semisimple-search outcome, which concerns simple crossings.

**Not yet covered:** −r at the 4 S2 b₂-axis points (b₂ = 1/5, 1/4, 1/2, 2/3, with m² = 823/142944) and at b₂ = 1. Stage
R left R0 NOT PROVED there, because they lie outside the B14 rotation certificate (b₂ = 1/3). Steps R0-C and D cover
them.

## 2. Step R0-C: the reflection for all b₂ (the separately authorised step Stage R described)

**Idea** (Stage R record §2.5):
- The half-turns in the (1, 2) and (3, 4) frame planes together send ξ ↦ −ξ.
- Their spinor factor is proportional to S_π = Γ¹Γ²Γ³Γ⁴.
- If this composite map is a symmetry of the principal symbol for all b₁ and b₂, then D2 (A(−ξ) is similar to A(ξ))
  holds at every frozen point.
- D1 (linearity) then gives D3: the −r type equals the +r type at every admissible covector.

**Maps, fixed now:**
- Frame reflection R = diag(1, −1, −1, −1, −1) on the indices ρ = 0..4.
- Spinor map S_π = Γ¹Γ²Γ³Γ⁴, in N's representation.
- Vector-spinor map Ŝ = (−I₄) ⊗ S_π on the 16 components (the vector index a = 1..4 picks up the sign −1).

**Checks.** All are exact, with b₁, b₂, m, λ̃, q, π′ and ξ₁..ξ₄ all **symbolic and independent**, using route N's
general symbol (Stage 0's `n_derive.Symbol`, unchanged):

| Id | Identity |
|---|---|
| (a) | S_π Γ^A S_π⁻¹ = R^A_A Γ^A for every A, and S_π S^ρ S_π⁻¹ = R^ρ_ρ S^ρ for every ρ. So d₀ = det S⁰ is unchanged |
| (b) | Ŝ · d₀P(ξ) = d₀P(−ξ) · Ŝ and L(−ξ) · Ŝ = S_π · L(ξ), as identities in symbolic ξ |
| (c) | d₀P and L are homogeneous of degree 1 in ξ (R0-1 and R0-2 at general b₂; B18 covered only b₂ = 1/3) |
| (d) | Ŝ and S_π are invertible (exact inverses exhibited) |

**Second route.** E1, the frozen model `bhmap_defs` (Psym and Lsym) through Stage 0's unchanged `gate_g0` code, checks
(b) and (c) exactly with symbolic ξ:
- at each of the 5 uncovered points (b₂ = 1/5, 1/4, 1/2, 2/3, 1);
- at one covered point, b₂ = 1/3, as the positive control.

The other parameters take each point's frozen values.

**Derivation if (a)–(d) hold.** This is the argument of Stage R R0-4a, unchanged:
- rank L = 4 for every real ξ ≠ 0, independently of the parameters (B01, B12: L depends only on the Γ's and ξ);
- so Ŝ maps ker L(ξ) onto ker L(−ξ);
- the induced 12 × 12 map G gives A(−ξ) = G A(ξ) G⁻¹, with d₀ unchanged (D2);
- with D1 (A(−ξ) = −A(ξ) on the common kernel), this gives D3 at every admissible covector of every frozen point.

**Outcomes:**

| Outcome | Condition | Consequence |
|---|---|---|
| **PROVED** | (a)–(d) by N, and E1 confirms (b) and (c) at all 6 values | −r = +r entry by entry at the 5 points (and again at the 41) |
| **NOT PROVED** | anything else | the 5 points need direct −r classification (Steps D and F) |

## 3. Step D: direct −r classification at b₂ = 1 (always run)

This is a direct check, independent of R0-C, at the one point where the machinery already exists.
- **Machinery:** Stage 2's line classifier (`line_classify`, `kfield`, unchanged), with the target −r instead of +r:
  - M_j = (A + r)^j, j = 1..12;
  - Smith forms by localisation, with the same certificates;
  - direct elimination at the candidate points;
  - m_Q⁻ = the multiplicity of x = −r in Q̂.
  - The **new code** is limited to a sign parameter and the wiring. It is listed in the record with its diff.
- **Crossing set:** Q̂ is even in x (I6, re-checked here exactly), so Q̂(−r) = Q̂(r) = g. The −r crossing set is
  therefore the same four lines. L-1's data are reused, and the evenness is re-checked.
- **Both routes**, E2 and N, on all four lines. Agreement is required as in Stage 2 §6.
- **Expected if R0-C is PROVED:** exactly the Stage 2 result: m_Q⁻ = 1, generic J₂⊕3J₁, E ∩ (−1, 1) = ∅. A mismatch is
  a **STOP**.
- **Boundary τ = ±1:** not classified and not claimed, as in Stage 2 (the charts degenerate there).

## 4. Step F: fallback for the 4 S2 b₂-axis points (only if R0-C is NOT PROVED)

Direct whole-curve −r classification at those points needs the S2 elimination pipeline adapted to −r. Plan v5.2 asks
for this, but it is a substantial new build. **Fixed now:** if R0-C is NOT PROVED, those 4 entries are recorded as
INCONCLUSIVE ("−r not classified: R0-C not proved; direct whole-curve −r classification needs its own
pre-registration"), and the stage closes with PARTLY COMPLETE. Nothing is adapted silently.

**Context only, never a result:** Stage 0's I8 already compared −r rank sequences by E1, E2 and N at the stored points
of those 4 points. Those data are quoted, not used.

## 5. Step S: the semisimple-search table

Step S assembles the 46 × 2 table from §1, R0-C, D and F:

| Branch, points | Outcome rule |
|---|---|
| +r, the 45 COMPLETE points | u-NONZERO when the source record's simple-crossing status is COMPLETE with no u = 0 candidate (L5); its EXACT-GEN label is quoted. u-ZERO or INCONCLUSIVE, if a record says so, is copied as it is |
| +r, b₂ = 1 | u-NONZERO from Stage 2 (on the four lines, every admissible point is a simple crossing of type J₂⊕3J₁, two routes, exact) |
| −r, the 41 points | the +r entry, "by R0 (D3)" |
| −r, the 4 S2 b₂-axis points | the +r entry "by R0-C" if PROVED; otherwise INCONCLUSIVE (§4) |
| −r, b₂ = 1 | from Step D (direct), and, if R0-C is PROVED, also "by R0-C"; the two must agree |

- **NO CROSSINGS** is used only if a source record states that no admissible simple crossing exists.
- **The label EXACT-GEN** is given only where the source certifies two distinct exact methods with verified
  certificates:
  - the S1 and S2 records;
  - Stage 2: two routes, Smith forms and direct elimination, exact;
  - Step D: the same.

  An entry obtained by reflection carries its source's label plus "via R0 or R0-C (DERIVED)".

## 6. Calibration and mutants (must-detect, fixed now)

| Id | Target | Construction | Must |
|---|---|---|---|
| RC-P | R0-C positive control | the checks (a)–(d) specialised to b₂ = 1/3 (the Stage R B14 case) | pass |
| RC-M1 | R0-C must-fail | d₀P replaced by d₀P + ξ₁ d₀ I₁₆. The added term commutes with Ŝ but is odd in ξ, so the two sides of (b) differ by 2ξ₁d₀Ŝ ≠ 0 | (b) fails |
| RC-M2 | R0-C must-fail | S_π replaced by Γ¹Γ² (one half-turn only, which does not send ξ to −ξ), with Ŝ = (−I₄) ⊗ Γ¹Γ² | (b) fails |
| C1⁻–C7⁻ | Step D calibration | Stage 2's families C1–C7, with every block at −r instead of r (target −r) and the remainder at −r − k | Stage 2's expected answers, mirrored |
| Z-A⁻ | Step D mutant, E2, line 1 | d₀A + (d₀τ/7) I₁₂. The multiplicity of −r in A + τ/7 equals that of −r − τ/7 in A. It equals −r only at τ = 0, and never r (2r = −τ/7 has no real root), so it is ≤ 2 generically and the generic rank of A_mut + r is ≥ 10, against 8 | generic rank sequence differs |
| Z-B⁻ | Step D mutant, N, line 1 | T_N + I. The multiplicity of −r in T_N + I equals that of −r − 1 = −(2 + τ²) in T_N, which is neither ±r for real τ, so it is ≤ 2 and the generic rank is ≥ 10 | generic rank sequence differs |

RC-M1 and RC-M2 are run with route N only.

## 7. Agreement, outcomes, stop rules

**Stage outcomes:**

| Outcome | Meaning |
|---|---|
| **COMPLETE** | every one of the 92 entries is u-ZERO, u-NONZERO or NO CROSSINGS, each with a source and a method |
| **PARTLY COMPLETE** | some entries INCONCLUSIVE, each with a reason (for example the Step F fallback) |

**STOP** (halt, investigate, record):
- a calibration or mutant answered wrongly;
- RC-P fails;
- route N and E1 disagree on R0-C at any of the 6 values;
- Step D disagrees with +r while R0-C is PROVED;
- E2 and N disagree in Step D;
- a reused source file's SHA-256 differs from Stage 0's manifest;
- any change to the environment or input manifest.

**What COMPLETE will mean, and what it does not.** It means a certificate-backed answer, at all 46 frozen points and
on both branches, to whether a semisimple simple crossing exists on the admissible set. It does **not** cover:
- types at the chart edge τ = ±1;
- m_Q ≥ 2 crossings beyond the existing records;
- new parameter points;
- the c-family;
- anything about the PDE;
- human verification.

## 8. Determinism, budget, records

- **Arithmetic:** exact only (python-flint; SymPy only inside the frozen E1 code). No floating point in any decision.
- **Budget:** 4 hours of wall-clock time on the reference machine with 2 workers.
  - R0-C (N) and the controls: 30 minutes.
  - E1 at 6 values: 90 minutes, 15 minutes per value. More than that is TIMEOUT, which means NOT PROVED by E1 and
    therefore Step F applies.
  - Step D: 8 jobs at 90 minutes each, run in parallel; with the Stage 2 timings, under 15 minutes in practice.
  - Step S: 5 minutes.
- **Manifests and logs:** as in Stage 2:
  - environment and input manifests at start and end;
  - an output manifest;
  - a hash-chained run log, with each result file's digest logged when it is written, before any comparison;
  - canonical reproduction digests (independent of line endings);
  - the Stage 0 and Stage 2 code, hash-pinned and unchanged.
- **Files:** new files only, in `P3_phase1/Stage34/`.
- **Review and closure:**
  - a results record with the 46 × 2 table and a claims table;
  - a ChatGPT review (calibration copy first, with the private key in 06_StageB/PRIVATE);
  - the owner's re-run with matching digests;
  - the owner's acceptance.

## 9. Not in Stage 3/4

- no new parameter points;
- no c-family (deferred to Stage 6);
- no Levi, C^∞ or Gevrey conditions, and no PDE growth;
- no boundary τ = ±1 types;
- no re-typing of the existing m_Q ≥ 2 records;
- no Paper 3 assembly (the witnesses and the coverage table for the paper are a later step);
- no comparisons (Stage 5).

## 10. Open questions for review

- **Q1.** Plan v5.2 says that if the reflection is proved, the −r results come from +r. Is R0-C, checked symbolically
  in b₁ and b₂ by N and confirmed by E1 at the 6 values, an adequate proof for the 5 uncovered points?
- **Q2.** Is the fixed fallback in §4 (INCONCLUSIVE and PARTLY COMPLETE, with a separate pre-registration for direct
  whole-curve −r) acceptable? Or must the direct −r pipeline be built in this stage regardless?
- **Q3.** Should Step D still run at b₂ = 1 if R0-C is PROVED? It is proposed as an independent cross-check.
- **Q4.** Are the calibrations and mutants (RC-P, RC-M1, RC-M2, C1⁻–C7⁻, Z-A⁻, Z-B⁻) sufficient?
- **Q5.** Is the u-NONZERO reading of the +r records right? The +r records are COMPLETE with no u = 0 candidate.
