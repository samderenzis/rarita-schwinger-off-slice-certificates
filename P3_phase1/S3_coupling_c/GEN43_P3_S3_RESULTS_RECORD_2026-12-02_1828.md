# GEN43 Paper 3, stage S3: results record, version 1.3: the coupling coefficient c

- **Recorded:** 2026-12-02 18:28 CT, by Claude (builder). Versions 1 (16:59), 1.1 (18:05) and 1.2 (18:13) are
  superseded. The run
  is unchanged; §0 lists what changed.
- **Plan:** GEN43_P3_S3_PREREGISTRATION_2026-12-01_1732.md (v9). Owner acceptance and authorisation: 2026-12-01
  17:34 CT (GEN43_P3_S3_ACCEPTANCE_2026-12-01_1734.md).
- **Code:** gen43-s3 1.0.0, code hash `aa4171610f82ab860919547cd7162b5cf6c11a24004c975a3c5e4cc0462c1c11`. It is a copy of gen43-sweep 1.0.0 plus `gen43_s3.py`,
  `c26/model_c.py` and `c26/s3zero.py`. Deviations are in GEN43_P3_S3_DEVIATIONS_2026-12-02_1805.md, which is
  the revised log: deviations D-S3-1 to D-S3-7 (former I-3 is D-S3-7) and the post-hoc amendment A-1, which replaces
  interpretation I-1. Interpretation I-2 still stands. The copy `DEVIATIONS_S3.md` inside the runner zip is the
  pre-review version.
- **Run:** sandbox, clean full run (`--stage all`), 2026-12-02 16:45–16:59 CT. The owner's re-run on the 9900X is still to come.
- **Review:** AI only. No human expert has reviewed this work. Passing tests are not mathematical correctness.

## 0. Changes

**From v1.2 to v1.3** (ChatGPT round-3 review: ACCEPT WITH FIXES, one editorial fix): §3 now cites amendment A-1,
not the replaced interpretation I-1.

**From v1.1 to v1.2** (ChatGPT round-2 review of v1.1: ACCEPT WITH FIXES):
1. The header now cites the revised deviation log and amendment set.
2. The all-c statement in §1 is qualified as an observation outside the registered grid claims.
3. The post-hoc status of A-1, and the fact that D-S3-4 and D-S3-7 are deviations, are stated again in §7.
4. X4 and X5 are stated again as not evaluated, and "SAME" in §4 is defined as the factorisation shape only.

**From v1 to v1.1:**

These follow the ChatGPT calibration review of the planted-error copy (round 1). That review found 2 of the 3
planted errors: the residual sign and "y·b(c) = 0". It missed the third, a false claim in §1 that X4 was answered.
Its substantive points about the real procedure are handled here:
- **Check 2(b) at the grid values.** It is now reported per c (§4). Its handling rests on **amendment A-1**, approved
  by the owner (§4.1).
- **The checker is exact.** A post-run audit (A-S3-1) shows that the checker's test-function rows equal the runner's
  rows **identically on the chart**, not only at two points, for all 9 grid values. It also re-verifies every
  certificate on the checker's exact rows (§4.2).
- **I-3 is now classed as a deviation from the registered order (D-S3-7),** not only a disclosure.
- **The deviation log is supplied with this record** (GEN43_P3_S3_DEVIATIONS_2026-12-02_1805.md).
- **§8 is phrased more narrowly.**

## 1. Answer in one paragraph

Within the pre-registered family X_A(c) = −(m/3)Γ_A + λc₁(F̸Γ_A + c·Γ_AF̸):
- **Registered result (the 9 grid values):** a divergence operator Ŷ of the frozen form (constant 4×4 matrices)
  exists at c = −1/3 and at **none of the 8 new grid values**.
- **Observation, outside the registered grid claims (§6):** with c symbolic, the first-derivative cancellation
  system has no solution over K(c), and its single obstruction is proportional to (c + 1/3). Read literally, that
  would exclude every c ≠ −1/3, but this is not a registered result.
- At c = −1/3 there is exactly one Ŷ, and it is the frozen Y.
- So at all 8 new grid values the status is **NOT APPLICABLE**: the constraint identity that C26's method relies on
  does not exist in the frozen form there. Each value has an inconsistency certificate, re-verified by the
  independent checker.
- Consequently **the S3 question (does the Jordan defect persist at other c?) could not be evaluated** at any new
  value. X4 and X5 are **not evaluated**. NOT APPLICABLE is not evidence that the defect persists, disappears or has
  any particular structure.
- The paper's value c = −1/3 is singled out a second time: by the divergence identity, as well as by C19's l₅.

## 2. Stages and checks (all exact)

| Stage | Result |
|---|---|
| S1 calibration re-run (C26 calibration, Y1 witness digests, S-M1..S-M5) | PASS |
| S3-0b item 1, regression at −1/3: E1 X, Y, S (K-form and witness numbers); E2 X (captured from the frozen constructor), S, d₀ | all equal |
| S3-0b item 2 (X1): the S1 witness job through the parametrised engines at c = −1/3 | L5 `2f40409e…c201`, evidence `1cc57594…b1b0`: both equal C26 |
| S3-0b item 3, generic-c identity | holds with c symbolic (E1, X and Y) and at every grid c (E1 and E2) |
| L independent of c | yes at every grid c (E1 and E2) |
| [K : Q(i)] = 4 | yes (squarefree part of m² is 2·3·823·1489) |
| S3-0b item 4, intertwiner at −1/3: two rational points, (τ, θ) = (1/5, 1/7) and (1/2, −2/9) | (o) rank L = 4 on both sides, L B = L K = 0 crosswise, rank B = rank K = 12; B = K S exactly; det S ≠ 0; T_E2 S = S T_E1, residual zero |
| S3-0c at −1/3 | B07, B08, B09 CERTIFIED by the verifier's own handlers on ModelC(−1/3); Q̂ equals the pinned B36 claimed_Qhat, g equals the pinned B20 claimed_g |
| Planted bugs P-M1 .. P-M8 | all caught |
| X1, X2 | PASS |

## 3. The Ŷ derivation (§2.1)

**Route 1, c symbolic.**
- Expanding (D + Ŷ)_A R^A with the 80 unknown entries of Ŷ leaves **no second derivatives**. That cancellation was
  checked, not assumed.
- The coefficients of the first derivatives give **320 equations**. After the exact chart rewrite (D-S3-5), every
  coefficient is a constant: no cot θ or sin θ monomial survives.
- q does **not** appear in the system.
- The system is M·Ŷ = b(c):
  - M has entries in Q(i) and does not depend on c. It has rank 80, with all pivots non-zero constants.
  - b(c) = b₀ + c·b₁, with entries in K = Q(i, √3, m).
- Gauss–Jordan elimination leaves 240 residual rows r_k(c) = r0_k + c·r1_k. Of these, **26 are non-zero, and every
  one vanishes only at c = −1/3**.
- The first non-zero residual, which is the augmented pivot, is

      r(c) = −4i√3 − 12i√3·c = −12i√3·(c + 1/3).

- **Symbolic solution space: EMPTY over K(c).**

**At c = −1/3.** Here the symbolic solve is non-specialisable, because r(−1/3) = 0. The direct exact solve in K
decides:
- The system is solvable, with a unique solution (dimension 0).
- 2(a): the derived Ŷ is the frozen Y.
- 2(b): the proposed Y(−1/3) equals the derived Ŷ.
- 2(c): the divergence identity (D + Ŷ)_A R^A = S^ρψ_ρ holds on the chart (bhmap_defs.vanishes_on_chart).

**Check 2(b) for symbolic c** is not evaluable, because the derived space is empty (amendment A-1, §4.1).

**Route 2 (diagnostics only).** At c = −1/3, Y = −Γ⁰X†(Γ⁰)⁻¹. The proposed Y(c), with c real, satisfies the same
Dirac relation for every c. No charge-conjugation form matched.
- So the proposed Y(c) *is* the Dirac partner of X(c) for every c, but only at c = −1/3 is it (or any constant
  matrix) a divergence operator for R.

**Route 4.** No quadratic action exists in the frozen sources:
- `scripts/rs_model.py` contains none.
- A keyword search of the certificates repository found only prose mentions in reports and review notes. These are
  4 files that mention "Lagrangian", none of which defines one for this model.

So route 1 stands alone, as v9 provides.

## 4. Per-c results (the grid)

Every new c passed 2(d): the symbolic solve is valid there (r(c) ≠ 0), and both the symbolic and direct solution
spaces are empty. Every new c also passed conditions (i)–(iv) of §2.1:
- the read-back of c from the job's own evidence equals the reported c;
- the identities hold, and L is independent of c;
- each certificate has y·M = 0 exactly and y·b(c) ≠ 0, with y supported on 4 equations;
- the checker rebuilds the coefficients by test functions at two chart points, (θ₁, θ₂) = (π/2, π/2) and (π/3, 2π/3),
  with its own X(c). Every row matched, and the certificate was re-verified on the checker's rows.

Checks 2(b) and 2(c) at each grid value (v9 §2.2 item 5):
- **At −1/3:** both hold. The proposed Y equals the unique derived Ŷ, and the divergence identity holds.
- **At the 8 new values:** the direct solution space is empty, so neither check has an object to test. They are
  recorded as "not evaluable (no derived Ŷ)" under amendment A-1 (§4.1). Neither failed.

"SAME" in the last column means only that the B07/B08/B09 factorisation shape is reproduced. It does **not** mean
the Jordan structure is known, or the same.

| c | Status | Certificate y·b(c) (in K) | Structure (§2.3, information only at NOT APPLICABLE values) |
|---|---|---|---|
| -1 | NOT APPLICABLE (support 4; checker re-verified) | 4i√3 | SAME; Q̂ `6627d7c8`, g `bd6cf131` |
| -2/3 | NOT APPLICABLE (support 4; checker re-verified) | 4i√3 | SAME; Q̂ `2c0ebb17`, g `f9557dc9` |
| -1/2 | NOT APPLICABLE (support 4; checker re-verified) | 4i√3 | SAME; Q̂ `778adc73`, g `6a35bb72` |
| -1/3 | APPLICABLE (regression only; X1) | — | SAME; Q̂ `ad83380b`, g `b38f8c82` (= pinned B36, B20) |
| -1/4 | NOT APPLICABLE (support 4; checker re-verified) | -4i√3 | SAME; Q̂ `9a92a679`, g `bd26ae49` |
| -1/6 | NOT APPLICABLE (support 4; checker re-verified) | -4i√3 | SAME; Q̂ `d4bf6428`, g `8bd18e15` |
| 0 | NOT APPLICABLE (support 4; checker re-verified) | -4i√3 | SAME; Q̂ `e9d9ac0f`, g `bb616b6f` |
| 1/3 | NOT APPLICABLE (support 4; checker re-verified) | -4i√3 | SAME; Q̂ `4c8b2051`, g `71ef03ce` |
| 1 | NOT APPLICABLE (support 4; checker re-verified) | -8i√3 | SAME; Q̂ `0982c83c`, g `6cf6ea4a` |

The certificate values y·b(c) differ from one c to the next because the direct elimination at each c picks its own
first non-zero residual row, with its own scaling. Only the fact that y·b(c) ≠ 0 carries meaning.

Grid digest (status, direct solvability, rank M, y·b, Q̂ and g digests): `f0be30856ce8670f7dcee186f0c33278ff43a3cd000cfb494a3a4f59647396dc`.

### 4.1 Amendment A-1 (owner-approved 2026-12-02, after the run; for review)

**Wording.** "Check 2(b) (and 2(c)) compares the proposed Y(c) with a derived Ŷ(c). It applies wherever a derived
solution exists: at c symbolic if the solution space over K(c) is non-empty, and at a grid c if the direct solve
there is non-empty. Where no derived solution exists, 2(b) and 2(c) are 'not evaluable'. They are neither a pass nor
a failure. That c is then classified by the no-solution route of §2.1, conditions (i)–(iv)."

**Why.**
- v9 already says, for a grid c whose direct solve has no solution, that the c is NOT APPLICABLE once (i)–(iv) pass.
  2(b) cannot pass at such a c, because there is nothing to equal.
- So reading 2(b) as also required there would make v9's own no-solution outcome impossible.
- v9 did not foresee the symbolic case: an empty solution space over K(c). A-1 covers it the same way.

**Status.** The owner (Sam DeRenzis) approved A-1 on 2026-12-02 after the run, having seen the results. It is
therefore a **post-hoc amendment**, and it is disclosed as such for review. ChatGPT's calibration review did not
accept interpretation I-1 without an owner-approved amendment or a STOP.

### 4.2 Audit A-S3-1: the checker's rows are exact (post-run)

- **What it does.** `audit_checker_symbolic.py` (SHA-256 `e15fec6f…54dc`) repeats the checker's construction at a
  **symbolic** chart point. It uses the frozen bhmap_defs.Model with the checker's own X(c), 80 unknowns, and
  ψ = (x_k − s_k) evaluated at x = s with s symbolic.
- **What it found** (result file SHA-256 `0fbf4426…423e`):
  - For all 9 grid values, every coefficient function equals the runner's row group **identically on the chart**,
    by bhmap_defs.vanishes_on_chart: no mismatch in 4 × 100 groups per c.
  - For each of the 8 new values, the certificate gives y·M = 0 and y·b(c) ≠ 0 **on the checker's exact rows**.
- **Sensitivity.** Comparing the checker at c = 0 with the runner's rows at c = 1/10 is detected: mismatches, and the
  certificate fails.
- This audit is post-run and not part of the registered procedure. It strengthens the checker evidence; it changes
  no status.

**Structure at the new c values** is recorded for information (D-S3-6):
- B07, B08 and B09 hold with the same shape: an even quartic Q̂_c, and charpoly = (x² − r²)⁴ Q̂_c.
- The g_c differ from c to c.
- The C26 method is **not** applied there, because the status is NOT APPLICABLE.

## 5. Expectations

| ID | Result |
|---|---|
| X1 | PASS |
| X2 | PASS (P-M1 to P-M8 caught) |
| X3 | NOT APPLICABLE at all 8 new values (no prediction was made) |
| X4 | **not evaluated**: no new c is COMPLETE |
| X5 | **not evaluated** |
| X6 | no APPLICABLE new c, so no pointwise grid was run. The intertwiner residual was zero at both calibration points at −1/3. |

## 6. Labels and limits

- **EXACT**, on the parametrised model:
  - the inconsistency of the Ŷ system at each of the 8 grid values, each with a re-verified certificate;
  - the uniqueness of Ŷ at −1/3, and its equality with the frozen Y.
- **EXACT, as an observation outside the registered claim scope.** The system over K(c) has its only obstruction
  proportional to (c + 1/3). Read literally, that means no constant Ŷ of the frozen form exists for any c ≠ −1/3.
  - v9 §6 limits registered statements to the 8 grid values. This all-c reading is reported for the reviewer to
    accept or narrow; it is not a registered claim.
- **Observation, no derivation claimed.** The factor (3c + 1) is the same factor as in C19's l₅ = 2i(3c + 1)λc₁, which
  is stated in C19's own parametrisation. No link between C19's l₅ and the divergence identity is derived here.
- **Scope of NOT APPLICABLE** (v9 §2.1 and §4.1):
  - It is about a constant-matrix divergence operator of the frozen form only.
  - It does **not** say that theories with c ≠ −1/3 are inconsistent. A coordinate-dependent or differently structured
    operator, a field redefinition, or extra fields were not examined.
  - It does not say anything about their characteristic speeds, hyperbolicity or causality.
- **The S3 question is not answered.** Nothing is claimed about the Jordan defect at any c ≠ −1/3.
- Characteristic speeds are not signal speeds. No novelty claim is made.

## 7. Disclosures

- **Two builder STOPs during the run (both driver bugs; no check failed).** Their records are kept in
  `out_attempt1/S3_STOP_1_…` and `S3_STOP_2_…`:
  - the X1 job was given `--c -1/3`, which the command line read as an option, so the job never ran;
  - the per-c tasks were given `-2/7` the same way.
  - Both were fixed: `--c=-1/3`, and task arguments passed after `--`. Both STOPs were reported to the owner when
    they happened.
  - A final clean run of all stages under one code hash is the run reported here.
- **D-S3-7 (was I-3): a deviation from the registered order.** During development, before the S3-0 run, the solvability of the Ŷ system was computed at
  c = 0, −1 and 1, as well as at the development values. No Jordan, L5 or structure quantity at a grid value was
  computed before the registered run.
- **D-S3-4: a material deviation.** v9 specified a complete APPLICABLE branch (§4 items 2–3). The implementation
  stops instead if that branch is reached. It was never reached, so the 8 NOT APPLICABLE outcomes are unaffected, but
  the registered conditional workflow was not fully implemented.
- **A-1 is a post-hoc amendment.** The owner approved it after seeing the results. The work is therefore not
  described as having followed v9 unchanged: A-1, D-S3-4 and D-S3-7 are departures from it, disclosed for
  assessment.
- **The −1/3 row.** At −1/3 the status is APPLICABLE. That row is regression only: the S1 witness job reproduced the
  C26 digests (X1). No new Jordan result is claimed there.

## 8. What this suggests next (for the owner to decide; nothing here is pre-registered)

- S3 in its registered form is finished. The registered C26 procedure cannot answer the Jordan question at the new
  values, because the frozen-form divergence operator it needs does not exist there.
- That does not show that no Jordan question can be asked in this family by another method. Nor does it show that no
  suitable operator exists outside the constant-matrix ansatz.
- A meaningful version would need a different family: one in which the divergence (constraint) identity survives as
  the coupling varies. For example, a two-parameter family adjusting both terms, or the S4 constructions. That needs
  its own derivation and pre-registration.
- Optionally, a short note could derive by hand why the obstruction is proportional to (3c + 1). That would be an
  analytic step, outside the scope of the code.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
