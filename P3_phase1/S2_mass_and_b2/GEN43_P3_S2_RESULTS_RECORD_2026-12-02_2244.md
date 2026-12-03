# GEN43 Paper 3, stage S2: results record, version 1.4: other values of m and b

- **Recorded:** v1 2026-12-02 22:24 CT; v1.1 22:32 CT (round-2 fixes); v1.2 22:37 CT (round-3 fixes); v1.3 22:41 CT (round-4
  refinements); v1.4 2026-12-02 22:44 CT (round-5 wording fix). Change logs at the end. By Claude (builder).
- **Plan:** GEN43_P3_S2_PREREGISTRATION_2026-12-02_2013.md (v7, ChatGPT GO).
- **Owner decisions:**
  - Acceptance and authorisation: 2026-12-02 20:15 CT ("Proceed").
  - After attempt 1 stopped: HOLD (20:58 CT).
  - GO for the rerun: 21:28 CT ("Let Claude proceed"), after ChatGPT's GO on the fix verification.
  - Amendment A-S2-1 (the L5 early-return status rule, §6): **formally ratified after the run**, 22:31 CT ("Approve
    A-S2-1"). The behaviour itself (D-S2-17) was in the code that the 21:28 GO authorised, but that GO did not expressly
    name the status rule (§6).
  - See GEN43_P3_S2_ACCEPTANCE_2026-12-02_2224.md.
- **Code:** gen43-s2 1.0.0, code hash `a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45`. It ran from the
  preserved snapshot GEN43_P3_S2_RUNNER_2026-12-02_2123.zip.
- **Run:** 2026-12-02 21:28:43–22:18:01 CT in the builder's workspace, 2 cores.
  - **This is the builder's run only.** The owner's re-run on the 9900X has not been done. Owner-side reproducibility,
    and the v7 2-hour-per-point budget on the owner's machine, are therefore **not yet confirmed** (§7).
- **Review:** AI only (ChatGPT). No human expert has reviewed this work. Passing tests are not mathematical
  correctness.
- **Grid digest:** `f905bb497135b4eaf0652a1f21d2a66dc7d447091125f6f10672bc66468e35e8`.

## Summary

- **The successful rerun** passed every stage in order:
  - the calibration;
  - S2-0, including R1–R3 at the paper's point and all eight planted bugs;
  - the pilot;
  - the grid.
- The successful rerun had no STOP and no ERROR, and no grid point was classified NOT APPLICABLE.
  - At b₂ = 1, the L5 independent checker and the generation check were **not run** ("nothing to check"), because L5
    returned early. That is a sub-check record, not the point status NOT APPLICABLE.
  - Attempt 1 stopped in S2-0 before any grid quantity was computed (§6).
- **8 of the 9 new points are COMPLETE, with the label EXACT-GEN.** At each of them:
  - every simple crossing on the whole real crossing curve (d₀ ≠ 0, |τ| < 1) is J₂⊕3J₁ (none is semisimple);
  - the slice node is 2J₂⊕2J₁;
  - every off-slice m_Q ≥ 2 point is J₃⊕3J₁.
- **The off-slice J₃⊕3J₁ points are absent at b₂ = 1/2 and b₂ = 2/3.** At those two points the only m_Q ≥ 2 points are
  the two slice points.
- **b₂ = 1 (equal spheres) is INCONCLUSIVE.** There g is reducible over Q, and the row-0 L5 condition polynomial
  shares a factor with g. Consequently the L5 resultant vanishes identically, and the elimination cannot settle the
  point. The exact algebraic reason is in §4. It is classified INCONCLUSIVE under amendment
  A-S2-1 (§6), an extension of the v7 INCONCLUSIVE rule that was formally ratified after the run. Its R4, structure, I1–I3, R5 and
  pointwise checks all passed. The pointwise check found only J₂⊕3J₁ at its 32 roots, but that is pointwise
  information, not an L5 result.
- At every point:
  - R4 held: the divergence-operator system has a unique solution equal to the frozen Y, and the divergence identity
    holds;
  - the structure is SAME (B07, B08 and B09 certified);
  - the independent reconstruction E1 agreed with the verifier route (I1; I2 at 1225/1225 nodes; I3).

## 1. Order of work and S2-0

| Stage | Result |
|---|---|
| Calibration | The S1 calibration and S3-0 re-run on the S2 copies: X1 (C26 witness digests `2f40409e…c201`, `1cc57594…b1b0`) and X2 (P-M1..P-M8) **PASS**. Identical, timings aside, to the published S3 reference run. |
| K self-test | **PASS**: λc₁ = i√3/16; (λc₁)² = −3/256; (λc₁)⁻¹ = −16i√3/3; √6 and √2 refused; charpoly and det checked against SymPy. [K : Q(i)] = 4 at the paper's point and both development values. |
| R1 | `ctx_free` at the paper's point reproduces the pinned Q̂ (B36) and g (B20) exactly; B07, B08 and B09 CERTIFIED. **PASS** |
| R2 | The S1 witness job on `ctx_free` reproduces both C26 digests, with the read-backs OK. **PASS** |
| R3 | S1 coupling k = 15 (w = 169/10000) on `ctx_free` reproduces its S1 record: status, label, sub-statuses, rational candidate points, m_Q ≥ 2 types, Y3, and both digests (`18696909…9f9f`, `1d526ba7…f407`). **PASS** |
| Paper's point | R4 PASS (80 unknowns, rank 80, unique solution equal to the frozen Y; identity holds); structure SAME; I1 equal; I2 1225/1225; I3 both nodes; R5 E1 and E2 read-backs match. **PASS** |
| Planted bugs | Q-M1 (refused by the S2 guard), Q-M2, Q-M3 (point read-back mismatch), Q-M4, Q-M5 (B09 REFUTED), Q-M6 (altered certificate rejected, unaltered accepted), Q-M7, Q-M8 (classified ERROR): **all caught** |
| Pilot | Development values (2/5, m₀²) and (1/3, 3m₀²/2): both COMPLETE (development data only, not results) |

Y1 (regression) and Y2 (calibration): **PASS**.

## 2. The grid

w = 3m² (λ² = 1/2), b₁ = 1, c = −1/3, π′ = 1/2. m₀² = 823/142944, μ = √(3m²).

| Point (b₂, m²/m₀²) | μ | Status | Simple crossings (L5) | Slice m_Q ≥ 2: count, type, τ* | Off-slice m_Q ≥ 2: count, type, \|τ*\|, \|ε*\| | Pointwise roots |
|---|---|---|---|---|---|---|
| (1/5, 1) | 0.1314 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.0649 | 8, J₃⊕3J₁, 0.218 / 0.542, 9.48 / 10.07 | 32, all J₂⊕3J₁ |
| (1/4, 1) | 0.1314 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.0792 | 8, J₃⊕3J₁, 0.281 / 0.621, 9.72 / 10.17 | 32, all J₂⊕3J₁ |
| (1/3, 1) paper's point | 0.1314 | regression (R1–R3) | all J₂⊕3J₁ (C26, S1) | 2, 2J₂⊕2J₁, ±1/10 (exact) | 8, J₃⊕3J₁, 0.404 / 0.748, 10.13 / 10.40 (S1) | not part of the grid |
| (1/2, 1) | 0.1314 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.1212 | **0** | 32, all J₂⊕3J₁ |
| (2/3, 1) | 0.1314 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.0582 | **0** | 32, all J₂⊕3J₁ |
| (1, 1) | 0.1314 | **INCONCLUSIVE** | not settled: g reducible over Q | not computed | not computed | 32, all J₂⊕3J₁ (pointwise only) |
| (1/3, 1/4) | 0.0657 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.1043 | 8, J₃⊕3J₁, 0.413 / 0.780, 20.06 / 20.58 | 32, all J₂⊕3J₁ |
| (1/3, 1/2) | 0.0929 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.1029 | 8, J₃⊕3J₁, 0.410 / 0.769, 14.23 / 14.60 | 32, all J₂⊕3J₁ |
| (1/3, 2) | 0.1859 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.0943 | 8, J₃⊕3J₁, 0.393 / 0.709, 7.26 / 7.45 | 32, all J₂⊕3J₁ |
| (1/3, 4) | 0.2628 | COMPLETE, EXACT-GEN | all J₂⊕3J₁ | 2, 2J₂⊕2J₁, ±0.0826 | 8, J₃⊕3J₁, 0.375 / 0.640, 5.27 / 5.41 | 32, all J₂⊕3J₁ |

- **Notation.** m_Q is the multiplicity of x = r as a root of Q̂ at a crossing: m_Q = 1 is a simple crossing, and
  m_Q ≥ 2 a multiple one. It is a different quantity from the Jordan block sizes in J₂, J₃.
- The **types** are EXACT (L5 and the m_Q ≥ 2 treatment).
- The **positions** are NUM (from the corroboration step), given to 3–4 digits.
- The slice points have ε = 0 exactly.
- NUM corroboration agreed everywhere: slopes [3, 1, 1, 1] at every J₃⊕3J₁ point and [2, 2, 1, 1] at every slice
  point. No other pattern occurred.

**At every COMPLETE point:**
- the read-back w, point and λ² = 1/2 matched;
- the independent checker l5check passed;
- the generation check passed with no G-failures;
- g was irreducible over Q, and its leading θ-coefficient had no real zeros;
- the m_Q ≥ 2 treatment settled every point;
- the pointwise cross-check agreed with L5:
  - all 32 roots at the eight τ values were simple (m_Q = 1), with the E2 type equal to the L3 prediction (J₂⊕3J₁);
  - the E1 intertwiner held at the smallest root at τ = 1/10 and at τ = 1/2.

**At every grid point (all nine):**
- R4a: 320 equations, rank 80, a unique solution equal to the frozen Y. R4b holds.
- The structure: B07, B08 and B09 CERTIFIED. Q̂ is an even quartic.
- I1: X, S^ρ and d₀ are equal between the engines.
- I2: 1225/1225 nodes agree, with no θ-node replaced.
- I3: both nodes pass.
- R5: the E1 and E2 read-backs match.
- The right-hand-side degree bounds were (48, 24) at every point except b₂ = 1, where they were (26, 24) because d₀ has
  degree 2 in θ there. All are within the a priori bounds (48, 24).

## 3. The pre-registered expectations

| ID | Kind | Outcome |
|---|---|---|
| Y1 | regression | **PASS** (R1, R2, R3) |
| Y2 | calibration | **PASS** (S1 calibration, P-M1..P-M8, Q-M1..Q-M8) |
| Y3 | no prediction: status per point | 8 COMPLETE; 1 INCONCLUSIVE (b₂ = 1); none NOT APPLICABLE, STRUCTURE CHANGED or ERROR |
| Y4 | no prediction: is every simple crossing J₂⊕3J₁? | **Yes at all 8 COMPLETE points.** No semisimple simple crossing. |
| Y5 | no prediction: the m_Q ≥ 2 points | **At the 8 COMPLETE points:** slice node 2J₂⊕2J₁ (2 points) at all 8; off-slice J₃⊕3J₁ (8 points) at b₂ = 1/5, 1/4 and at all four m-axis points; **none at b₂ = 1/2 and 2/3**; no other type and no m_Q ≥ 3 point found. No corresponding conclusion is made at b₂ = 1. |
| Y6 | consistency | **PASS** at all nine points: pointwise agreement at every root at the eight τ values. The E1 intertwiner was checked at the registered test roots only (the smallest root at τ = 1/10 and at τ = 1/2); every computed residual was zero. |

The disappearance of the off-slice points between b₂ = 1/3 (present) and b₂ = 1/2 (absent) is an **observed change**
on a grid. Its location and mechanism (for example, points leaving |τ| < 1 or meeting d₀ = 0) were not computed, and
further changes between grid points could go unseen.

## 4. b₂ = 1 (equal spheres): INCONCLUSIVE

- The S1 job's L5 elimination returned "resultant vanished identically (row 0)". g is reducible over Q there (the job
  records `g_irreducible_over_Q: false`).
- It is INCONCLUSIVE under **amendment A-S2-1** (§6). v7 §4.1 defines INCONCLUSIVE as "the job ran but an L5 candidate
  is unsettled". An early return, where no candidates are produced, is not literally that case. D-S2-17 extended the
  rule after attempt 1, before the rerun. The owner ratified it formally as A-S2-1 after the run (§6). The checker and the generation check had nothing to check. The point
  read-back (b₂ = 1, m², λ² = 1/2) and the w read-back matched.
- **Post-run diagnostic (not a registered computation; context only, not a result):** at b₂ = 1, g factors over Q
  exactly as

  (2978θ² − 4467θ − 1778) · (2978θ² + 4467θ − 1778) · (τ² + 1)⁴, up to a rational constant.

  - The τ-factor τ² + 1 = r has no real roots, so it contributes no real component.
  - Each θ-quadratic has two real roots: θ ≈ −0.3268, 1.8268 and θ ≈ −1.8268, 0.3268.
  - d₀ does not depend on τ, and at b₂ = 1 it is
    d₀(θ) = 13873849163072640625/132101812606622109696 − (763140625/25860499344)·θ²,
    of degree 2 in θ (not 4). Its real roots are θ ≈ ±1.8865.
  - Exact gcds in **Q[θ]**: gcd(d₀, 2978θ² − 4467θ − 1778) = 1 and gcd(d₀, 2978θ² + 4467θ − 1778) = 1. Both θ-quadratics
    are irreducible over Q, so d₀ shares no root with either of them, and d₀ ≠ 0 on all four lines.
  - This post-run diagnostic establishes that, on the stated model and within the domain (d₀ ≠ 0, |τ| < 1), the real
    crossing set is exactly four horizontal lines θ = const. This is extra mathematical context and is **not** counted
    as a registered L5 result.
    This agrees with the 32 pointwise roots: 4 lines × 8 τ values. The L5 method is not built for this shape.
  - **Why the L5 resultant vanishes identically** (post-run diagnostic, exact):
    - L5 eliminates θ between g and each "condition" polynomial p(θ, τ) of adjugate row j. These are the non-zero
      3×3 minors that `_row_minors` forms from the diagonal blocks of B = d₀(A − r) and the row-j coupling vector.
    - In row 0, the first condition p (index 0 of the 48 conditions) has bidegree (14, 11) in (θ, τ). Its exact gcd with
      g in Q[θ, τ], normalised up to a non-zero rational constant, is
      (τ² + 1)³ · (θ² − (3/2)θ − 889/1489), which equals (τ² + 1)³ · (2978θ² − 4467θ − 1778)/2978.
    - **To reproduce:** the polynomial p in full, g, its factorisation, d₀ and every gcd are in
      GEN43_P3_S2_B2EQ1_DIAGNOSTIC_2026-12-02_2241.json. The script that produced them is
      GEN43_P3_S2_B2EQ1_DIAGNOSTIC_SCRIPT_2026-12-02_2241.py:
      - it uses the S2 runner's `c26/l5.py` (`build`, `_row_minors(Bm, 0)`, `res_tau`) and flint's exact gcd and
        factorisation;
      - it runs with `--repo <certificates repo> --runner <gen43_s2 folder> --out <json>`.
      Their SHA-256 values are in the handoff manifest.
    - So g and p share the θ-factor 2978θ² − 4467θ − 1778, a common factor of positive θ-degree in Q(τ)[θ]. That is
      exactly when Res_θ(g, p) vanishes identically.
    - Reducibility of g alone would not force this. What forces it is that this particular condition vanishes along
      a whole component (two of the four lines) of the crossing set.
  - The equal-sphere symmetry is the likely reason. That is not shown.
  - Settling b₂ = 1 needs a method for reducible g. That would be a separate pre-registered step.
- What is known at b₂ = 1:
  - R4, the structure, I1–I3 and R5 all passed;
  - the 32 pointwise roots were simple and J₂⊕3J₁ (E2 = L3);
  - the E1 intertwiner was run at b₂ = 1 too: at the smallest root at τ = 1/10 and at τ = 1/2, with every residual
    zero. That is pointwise evidence at eight τ values. It is **not** a statement about the whole curve.

## 5. Labels and limits (v7 §6)

- **Per COMPLETE point:** EXACT-GEN, with the settled S1 wording, on the stated model at that (b₂, m², w = 3m²).
  - L5's inputs are validated at that point by the independent E1 reconstruction (I1–I3).
  - The certificate-free route is confirmed against the established results by R1–R3.
  - No pinned certificate was used at a new point; the guard refuses it (Q-M1).
- **Structure and R4 facts:** EXACT, as computations on the stated model. They are not certificates.
- **Scope:** the 9 new points, one coupling each (λ² = 1/2). Nothing is claimed:
  - between grid points;
  - at other couplings;
  - at other c;
  - for b₁ ≠ 1 at the same ratio.
  The m-axis changes m and w together (w = 3m²).
- **No claims about:** strong hyperbolicity, well-posedness, the paper's Theorem 4.4 off the slice, signal speeds,
  causality, or physical viability. No novelty claim.
- **Review status:** AI review only. Passing tests, agreement between AI reviewers, and reproducibility do not establish
  mathematical correctness. A qualified human mathematical review is advisable before these findings are presented as
  independently validated.

## 6. Deviations and attempt 1

- DEVIATIONS_S2.md (GEN43_P3_S2_DEVIATIONS_2026-12-02_2224.md) lists:
  - the changes to copied files (C-1 to C-5);
  - the implementation choices fixed before the run (D-S2-1 to D-S2-15);
  - two fixes after attempt 1 (D-S2-16, D-S2-17).
- **Amendment A-S2-1 (ChatGPT round-2 fix 2; timing corrected in v1.2).**
  - The rule: an L5 early return ("resultant vanished identically", so no candidates are produced) is recorded as
    INCONCLUSIVE. The w and point read-backs (with λ² = 1/2) and the pointwise cross-check are still required, and a
    failed read-back is still a STOP.
  - It extends the v7 §4.1 wording "an L5 candidate is unsettled".
  - **Timing:**
    - 20:57: the behaviour was written as D-S2-17, after attempt 1 and before any grid point was computed.
    - 21:11–21:28: it was described in the fix-review and fix-verification documents that went to ChatGPT through
      the owner ("an early L5 stop is recorded as INCONCLUSIVE"; controller test C3).
    - 21:28: the owner's GO authorised the rerun with this code. The GO did not expressly name the status-rule
      change.
    - 22:31: the owner ratified it formally as A-S2-1, **after** the run finished (22:18) and the b₂ = 1 result was
      known.
    - So A-S2-1 is a **post-run formal ratification** of behaviour that was already implemented, disclosed and in
      the authorised code before the run. It was not an amendment explicitly approved before the results.
  - It affects only b₂ = 1. None of the 8 COMPLETE results depends on it.
- **Attempt 1** (20:37–20:56 CT, code hash `2fe4798a…a7ee9`) stopped in S2-0 before any grid point, because of two
  builder errors:
  - R3 read-back rule: it required λ² = 1/2 at the S1 coupling;
  - Q-M3: the S1 job crashed on L5's early return.
  The fixes went through owner HOLD and ChatGPT review:
  - the fix review: GO WITH FIXES;
  - the fix verification (controller tests 5/5, caller audit, unchanged calibration): GO.
  The rerun started from the start. Attempt 1 is kept as a STOP record in the outputs.
- **D-S2-17 used in the grid:** the early-return path, added after attempt 1, decided b₂ = 1. Before the rerun it was
  tested only on development values and synthetic controller records. b₂ = 1 is its first real use at an S2
  coupling. It behaved as tested:
  - INCONCLUSIVE, with no STOP;
  - read-backs OK;
  - the pointwise check ran.
- **Order of work:** no grid quantity was computed before S2-0 passed, in either attempt. The development values were
  used for testing and in the pilot, as v7 allows.

## 7. Reproducibility

- **Runner:** GEN43_P3_S2_RUNNER_2026-12-02_2123.zip. It contains the code with hash `a69bb126…2f45`,
  DEVIATIONS_S2.md, README_RUN_S2.md, and the fix and controller tests.
- **Outputs:** GEN43_P3_S2_OUTPUTS_2026-12-02_2224.zip. It contains:
  - the log, summary, manifest and stage files;
  - every task result;
  - every job's result, l5.json and gen_audit.json;
  - attempt 1;
  - the fix-test and controller-test results.
  The per-job evidence files (`l5_evidence.json`, about 1–3 MB each) are left out to keep the archive lean. Their
  SHA-256 values are in each result.json and in S2_MANIFEST.json, and the owner re-run regenerates them.
- **Builder run versus owner re-run.**
  - Everything in this record comes from the builder's run.
  - The owner's re-run on the 9900X is still to be done. It is the step that confirms reproducibility and the
    owner-machine 2-hour budget (the builder's slowest point took 204 s on 2 cores).
  - The expected first line of that run is the code hash above. The expected last lines are the grid summary and
    `S2 GRID DIGEST sha256 = f905bb49…35e8`.

## 8. What next

- Owner re-run on the 9900X, as for S1 and S3.
- b₂ = 1 needs a separate method for reducible g. That is out of S2's scope.
- The next stage in Sam's order is the family in which the divergence identity survives as c varies, then S4.

## Change log v1 → v1.1 (ChatGPT results review: round 1 calibration and round 2, both ACCEPT WITH FIXES)

| # | Fix | Where |
|---|---|---|
| R2-1 | The b₂ = 1 diagnostic now gives the exact factorisation. The τ-factor is τ² + 1, with no real roots. The θ-roots are given, and d₀ ≠ 0 on the lines (gcd 1). So the "four horizontal lines" description is established on the stated model, and it is still labelled post-run context. | §4 |
| R2-2 | The early-return status is recorded as amendment A-S2-1, an extension of the v7 INCONCLUSIVE rule, approved by the owner at 22:31 CT. It is not described as an unambiguously pre-registered case. | header, Summary, §4, §6 |
| R2-3 | Builder run and owner re-run are kept distinct. Owner-side reproducibility and the 9900X budget are not yet confirmed. | header, §7 |
| R1 | The calibration round's other points (the b₂ = 1 overclaim, the τ-factor, builder versus owner) are covered by the real record and by R2-1 to R2-3. ChatGPT found 1 of the 3 planted errors in the calibration copy. | — |

## Change log v1.1 → v1.2 (ChatGPT results review round 3: ACCEPT WITH FIXES)

| # | Fix | Where |
|---|---|---|
| R3-1 | d₀(θ) at b₂ = 1 is given explicitly. The exact gcds are in Q[θ], with each θ-quadratic (both = 1). | §4 |
| R3-2 | A-S2-1's timing is stated exactly. The behaviour was in the code the 21:28 GO authorised, but that GO did not name the rule. The 22:31 approval is a post-run formal ratification. | header, Summary, §4, §6 |
| R3-3 | The algebraic reason the L5 resultant vanishes identically: row-0 condition 0 shares the factor 2978θ² − 4467θ − 1778 with g (exact gcd in Q[θ, τ]). | §4 |
| R3-4 | The "no STOP" wording now refers to the successful rerun and mentions attempt 1. Y6 at b₂ = 1 is confirmed: the E1 intertwiner ran there with every residual zero. | Summary, §4 |
| — | AI review only, restated. Passing tests, AI agreement and reproducibility do not establish mathematical correctness. A qualified human mathematical review is advisable before presenting the findings as independently validated. | §5 |

## Change log v1.2 → v1.3 (ChatGPT results review round 4: ACCEPT WITH REFINEMENTS, 6 refinements)

| # | Refinement | Where |
|---|---|---|
| R4-1 | Y6 now says the E1 intertwiner was checked at the registered test roots only (τ = 1/10 and τ = 1/2), not at every crossing. | §3 |
| R4-2 | The summary separates the point status NOT APPLICABLE (none) from the L5 sub-checks that were not run at b₂ = 1. | Summary |
| R4-3 | The deviation log's D-S2-17 wording about "an APPLICABLE point" is clarified in a dated note. The original row is kept unchanged. | deviations log |
| R4-4 | Y5 is scoped explicitly to the 8 COMPLETE points, and m_Q is defined. | §2, §3 |
| R4-5 | The b₂ = 1 condition polynomial p is published in full, with g, d₀ and the gcds, in a diagnostic JSON file, together with the script that produced it. The gcd is stated as normalised up to a non-zero rational constant. | §4, new files |
| R4-6 | The four-lines statement is worded as a post-run diagnostic within the domain and not counted as a registered result. | §4 |

## Change log v1.3 → v1.4 (ChatGPT results review round 5: all six refinements DONE; ACCEPT WITH FIXES, 1)

| # | Fix | Where |
|---|---|---|
| R5-1 | The summary no longer implies that reducibility alone makes the resultant vanish. It now names the shared factor between the row-0 condition and g, as in §4. | Summary |

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
