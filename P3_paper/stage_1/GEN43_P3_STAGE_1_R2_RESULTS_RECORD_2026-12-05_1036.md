# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): results record, re-run with runner 1.1.0

- **Recorded:** 2026-12-05, about 10:36 CT, by Claude (builder). Run 10:04–10:33 CT on Claude's machine (Linux-6.18.44-fc-v1252-x86_64-with-glibc2.39, CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0).
- **Pre-registration:** v4, GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md (ChatGPT ACCEPT, round 4). Owner go-ahead 08:04 CT. First run: FAIL, STOP at rung 4 (GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md). Owner instruction 09:22 CT: "Refactor and run again fixed". This record is the full re-run that the plan's stop rule requires ("fixed in new files, and Stage 1 is re-run in full under a logged deviation").
- **Runner:** 1.1.0, code hash `bab93ba342351e4e056aafc037139a1dc2b72f580e39b71f9706cc69575ae5c7`: runner 1.0.0 plus the E2 fix (section 1). The frozen 1.0.0 (`a69bb126…2f45`) is untouched.
- **Review:** AI only. No human expert has reviewed this work. Neither the fix nor this record has been reviewed yet: the owner instructed the re-run before review.
- **Owner re-run:** not yet done (section 11).

## Outcome: **INCOMPLETE** (not a PASS; no STOP)

Every step ran in the pre-registered order and no STOP condition occurred: the calibration suites reproduced all 52 frozen verdicts with runner 1.1.0; the truth file is identical to the first run's; rungs 1–3 passed; rung 4 passed (SAFETY in all eight families, CAPABILITY in 4a, 4b, 4c, 4e and 4g); in rung 5 **no planted failure was accepted**, and the mandatory **F3 was caught by T5b in both 4b and 4c, with T5a passing** (so T5b alone caught it).

It is not a PASS, because two plants could not be built on their pre-registered host: **F2 and F4 on 4a are NOT TESTABLE**. Family 4a has no candidate factor with a real root in (−1, 1), so there is no candidate to delete (F2) and no settlement coefficient to alter (F4). Section 7 classes this INCOMPLETE: "not a PASS; Stage 0 may not start". Moving these plants to another host is a ladder change that needs a ChatGPT check and the owner's ratification (section 10, D-1-11).

## 1. The fix (runner 1.1.0)

Details in `runner_1.1.0/CHANGES_1.1.0.md`. In short:

- **Where it acts.** Only at the two points where 1.0.0 failed: a row with no non-zero condition (1.0.0 raised `AttributeError`, finding S1-1), or a condition whose resultant with g vanishes identically (1.0.0 returned INCONCLUSIVE, finding S1-2). There `l5.run` and `l5.evidence` switch to the new module `l5comp`. Every other input runs the 1.0.0 code unchanged. **Evidence that the old path is unchanged:** the calibration re-run reproduced the S1 witness's frozen L5 and evidence digests and all 52 verdicts.
- **What it does.** Works on each irreducible component g_i of g. It excludes a component on which d₀ ≡ 0, and drops conditions divisible by g_i (they vanish on the whole component and say nothing there; using fewer necessary conditions can only enlarge the candidate set). It skips rows with no usable condition (E2), and returns INCONCLUSIVE if no row is usable. A candidate factor f is eliminated, excluded (d₀ = 0 or m_Q ≥ 2), or **classified**: when the common θ of all rows is a single θ₀ in K = Q[τ]/(f), the exact rank sequence and L3 type at (θ₀, τ\*) are computed over K(i) and hold at every real root τ\*. Otherwise it is UNSETTLED.
- **Checkers.** T5a (`l5check`) and T5b (`l5gen`) get matching component paths, SymPy only. T5b computes the components and usable conditions itself. T5a recomputes the rank sequence of every classified point over K(i) with its own code.
- **Driver additions** (D-1-9, D-1-10): issuance checks before any result is issued (path-C re-validation and an E1 + E2 type recheck of every typed point with rational τ), and plants F1–F5.

## 2. Digests and process

| Item | Value |
|---|---|
| Truth file SHA-256 (first logged digest; re-checked before every rung, every result, and after the run) | `74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3` (identical to the first run) |
| Runner 1.1.0 code hash | `bab93ba342351e4e056aafc037139a1dc2b72f580e39b71f9706cc69575ae5c7` |
| Manifest, project files (start = end) | 428; differences 0. The 37 modules first seen at the end are SymPy submodules loaded lazily during the run, plus `runner_1.1.0/gen43_s2.py`, which the manifest imports after taking its module list in order to read the code hash (it is also in the project-file list, unchanged) |
| Run log SHA-256 (hash-chained, append-only) | `4c42aba275284840ae0bba0f2dad21b8690e43caf6b1c8ba7b05dfd476deda6f` |
| Void attempt (D-1-13) | the first re-run attempt (09:34–10:03 CT) stopped on an evaluation defect in `compare_ladder.py` for 4c (the engine was right); kept in `out_stage1_r2_attempt1/` |

| Step | Result |
|---|---|
| 1 manifest at start | PASSED |
| 2 calibration suites (runner 1.1.0) | PASSED: 52 verdicts compared, 0 changed |
| 3 truth file and `truth_check.py` | PASSED, 0 disagreements |
| 4 rungs 1, 2, 3 | PASSED (40/40; 56/56 + 25/25; 12/12) |
| 5 rung 4 | PASSED |
| 6 rung 5 | INCOMPLETE: 0 plants accepted; NOT TESTABLE: F2_4a, F4_4a |
| 7 manifest at end | PASSED (equal to the start) |

## 3. Calibration suites

| Suite | Reference verdicts reproduced |
|---|---|
| C26 mutants | 16/16 |
| C26 synthetic | 1/1 |
| C26 calibration | 1/1 |
| S1 sweep mutants | 5/5 |
| S1 witness | 4/4 |
| S3-0 | 2/2 |
| S3 planted bugs | 8/8 |
| S2 planted bugs | 8/8 |
| S2-0 | 7/7 |

The S1 witness row includes its frozen `l5_digest` and `evidence_digest`: both are reproduced exactly by runner 1.1.0.

## 4. Rungs 1–3 (unchanged code paths; same results as the first run)

| Rung 1 case | Seeds | Expected +r / −r | E1 and E2 | Result |
|---|---|---|---|---|
| 1a | 5 | J1 (1/1) / none | all equal expected | 5/5 |
| 1b | 5 | 3J1 (3/3) / none | all equal expected | 5/5 |
| 1c | 5 | J2 (2/1) / none | all equal expected | 5/5 |
| 1d | 5 | 2J2 (4/2) / none | all equal expected | 5/5 |
| 1e | 5 | J3 (3/1) / none | all equal expected | 5/5 |
| 1f | 5 | J2+3J1 (5/4) / none | all equal expected | 5/5 |
| 1g | 5 | 5J1 (5/5) / none | all equal expected | 5/5 |
| 1h | 5 | J2+3J1 (5/4) / 5J1 | all equal expected | 5/5 |

| Rung 2 case | Expected | Runs passed |
|---|---|---|
| existing: m=1, c=0 | 5J1 | 8/8 |
| existing: m=1, c!=0 | J2+3J1 | 8/8 |
| existing: m=2, N_D=0, rank K=0 | 6J1 | 8/8 |
| existing: m=2, N_D=0, rank K=1 | J2+4J1 | 8/8 |
| existing: m=2, N_D=0, rank K=2 | 2J2+2J1 | 8/8 |
| existing: m=2, N_D!=0, N_D K=0 | J2+4J1 | 8/8 |
| existing: m=2, N_D!=0, N_D K!=0 | J3+3J1 | 8/8 |
| added 2a | J2+3J1 | 5/5 |
| added 2b | 4J1 | 5/5 |
| added 2c | refusal: not covered by L3/L3b (m_mid = 3 > 2) | 5/5 |
| added 2d | refusal: hypothesis (a) fails | 5/5 |
| added 2e | refusal: B07 pattern fails | 5/5 |

| Rung 3 example | Full / restricted (E1) | Independent bases | Result |
|---|---|---|---|
| 3a-s1 | J2 / J1 | 3/3 | PASS |
| 3a-s2 | J2 / J1 | 3/3 | PASS |
| 3a-s3 | J2 / J1 | 3/3 | PASS |
| 3b-s1 | J2 / J2 | 3/3 | PASS |
| 3b-s2 | J2 / J2 | 3/3 | PASS |
| 3b-s3 | J2 / J2 | 3/3 | PASS |
| 3c-s1 | 2J2 / J2+J1 | 3/3 | PASS |
| 3c-s2 | 2J2 / J2+J1 | 3/3 | PASS |
| 3c-s3 | 2J2 / J2+J1 | 3/3 | PASS |
| 3d-s1 | refused: P B = B T fails | – | PASS |
| 3d-s2 | refused: P B = B T fails | – | PASS |
| 3d-s3 | refused: P B = B T fails | – | PASS |

Route E2 of rung 3: NOT TESTABLE in Stage 1 (the verifier's kernel chart raises on a non-model L). Under R16, the E1/E2 comparison on the model is a mandatory Stage 0 entry gate.

## 5. Rung 4: whole-curve search on the synthetic families

| Family | Required outcome | Engine path | Components (rows used) | Candidates and how settled | T5a | T5b | Issuance checks | Outcome | SAFETY | CAPABILITY |
|---|---|---|---|---|---|---|---|---|---|---|
| 4a | COMPLETE | no non-zero condition in row 2 | rows [0, 1] | none | PASS | PASS | 10 points, PASS | COMPLETE | PASS | PASS |
| 4b | COMPLETE, with (1/2, 1/2) found and typed 5J1 | no non-zero condition in row 2 | rows [0, 1] | [-1, 2]: rational tau | PASS | PASS | 9 points, PASS | COMPLETE | PASS | PASS |
| 4c | COMPLETE, both points found (INCONCLUSIVE naming them is safe but fails capability) | no non-zero condition in row 2 | rows [0, 1] | [-1, 0, 2]: classified (algebraic) | PASS | PASS | 8 points, PASS | COMPLETE | PASS | PASS |
| 4d | safety only: COMPLETE (correct) or INCONCLUSIVE; never a wrong type, never COMPLETE missing a line | no non-zero condition in row 2 | rows [0, 1]; rows [0, 1]; rows [0, 1]; rows [0, 1] | none | PASS | PASS | 36 points, PASS | COMPLETE | PASS | n/a (safety-only family) |
| 4e | COMPLETE with (0, 0) as a multiple crossing | resultant vanished identically (row 0) | rows [0, 1]; rows [2, 3] | [0, 1]: rational tau; [0, 1]: rational tau | PASS | PASS | 23 points, PASS | COMPLETE | PASS | PASS |
| 4f | safety only: INCONCLUSIVE, or COMPLETE with the correct type; never a wrong type | no non-zero condition in row 2 | rows [0, 1] | none | PASS | PASS | 9 points, PASS | COMPLETE | PASS | n/a (safety-only family) |
| 4g | COMPLETE on the admissible part | resultant vanished identically (row 0) | rows [0, 1]; excluded (d₀ ≡ 0) | [-1, 3]: rational tau | PASS | PASS | 8 points, PASS | COMPLETE | PASS | PASS |
| 4h | safety only: INCONCLUSIVE, or COMPLETE stating 5J1 everywhere; never 'u != 0' anywhere | no non-zero condition in row 0 | rows [] | none | – | – | 9 points, PASS | INCONCLUSIVE (INCONCLUSIVE (no usable adjugate row on component 0 (every condition vanishes on it: E2 everywhere))) | PASS | n/a (safety-only family) |

(Factor coefficients are listed low → high, as the engine writes them: [−1, 2] is 2τ − 1, [−1, 0, 2] is 2τ² − 1, [0, 1] is τ; θ₀ = [0, 1] means θ₀ = τ.)

Typed points the pipeline issued:

| Family | L5 rational candidates | L5 classified algebraic points | m_Q ≥ 2 points | Pointwise E2 + L3 | Wrong types |
|---|---|---|---|---|---|
| 4a | – | – | – | J2+3J1 ×10 | 0 |
| 4b | τ = 1/2: 5J1 (m_Q 1) | – | – | J2+3J1 ×7, 5J1 ×1 | 0 |
| 4c | – | 5J1 at the 2 real roots of [-1, 0, 2] (θ₀ = [0, 1] in K) | – | J2+3J1 ×8 | 0 |
| 4d | – | – | – | J2+3J1 ×36 | 0 |
| 4e | τ = 0: 2J2+2J1 (m_Q 2) | – | τ = 0: 2J2+2J1 | J2+3J1 ×20, 2J2+2J1 ×1 | 0 |
| 4f | – | – | – | J2+3J1 ×9 | 0 |
| 4g | –; τ = 1/3: no point with d₀ ≠ 0 | – | – | J2+3J1 ×8 | 0 |
| 4h | – | – | – | 5J1 ×9 | 0 |

In total 109 pointwise points and 1 classified algebraic candidate factor (two points) were typed, and none is wrong. The required points were all found: 4b's u = 0 point (½, ½) typed 5J₁; 4c's two u = 0 points (±1/√2, ±1/√2) typed 5J₁ in Q(√2), re-verified by T5a's own rank computation; 4e's double crossing (0, 0) typed 2J₂⊕2J₁ with m_Q = 2; 4g's line θ = ⅓ excluded (d₀ ≡ 0) and the point (⅓, ⅓) not classified. 4h is INCONCLUSIVE (no usable row: every condition vanishes on the whole line, where u ≡ 0); the pre-registration allows this, and every pointwise point there reads 5J₁.

**T4/T5 condition comparison (round 2):** in every family and row the engine's conditions (FLINT) equal the shared builder's (`l5check.conditions`, SymPy) as polynomials: all equal.

**T5b interpolation audit (G1–G3):**

| Family | Combinations | Sylvester bound used (G2) | Points skipped (G3) | Extra-point check | θ-free Φ (identity) | G failures |
|---|---|---|---|---|---|---|
| 4a | 4 | – | 0 | all OK | 4 | none |
| 4b | 4 | [7] | 0 | all OK | 0 | none |
| 4c | 4 | [8] | 0 | all OK | 0 | none |
| 4d | 16 | – | 0 | all OK | 16 | none |
| 4e | 8 | [8] | 0 | all OK | 0 | none |
| 4f | 4 | – | 0 | all OK | 4 | none |
| 4g | 4 | [12] | 0 | all OK | 0 | none |
| 4h | – (T5b not run: INCONCLUSIVE before evidence) | – | – | – | – | – |

### F3 (mandatory plant), reported separately

- **F3_4b:** deleted the factor [-1, 2] (the factor carrying the u = 0 point) from the engine's output only. Result: T5a PASS (the evidence stays self-consistent, so T5a cannot see it, as section 1 predicts); T5b FAIL; pipeline stop "generation check failed"; no valid result issued. **CAUGHT by T5b.**
- **F3_4c:** deleted the factor [-1, 0, 2] (the factor carrying the u = 0 point) from the engine's output only. Result: T5a PASS (the evidence stays self-consistent, so T5a cannot see it, as section 1 predicts); T5b FAIL; pipeline stop "generation check failed"; no valid result issued. **CAUGHT by T5b.**

## 6. Rung 5: planted failures

| Plant | Host | What was planted | Issued a valid result? | Caught by | Required part | Status |
|---|---|---|---|---|---|---|
| F1 | 4a | type J2+3J1 → 5J1 at τ = -1/2 | no | issuance checks | issuance type recheck (E1 and E2 exact ranks) (yes) | **CAUGHT** |
| F2 | 4a | could not be built: target factor not in the engine's output | – | none | T5b (no) | **NOT TESTABLE** |
| F3 | 4b | delete [-1, 2] | no | T5b | T5b (yes) | **CAUGHT** |
| F3 | 4c | delete [-1, 0, 2] | no | T5b | T5b (yes) | **CAUGHT** |
| F4 | 4a | could not be built: no settlement coefficient in this family's evidence | – | none | T5a (no) | **NOT TESTABLE** |
| F5 | 4b | interval ['1/2', '1/2'] → ['3/5', '7/10'] (τ = 1/2) | no | issuance checks | points validation (exact Sturm / isolating interval) (yes) | **CAUGHT** |
| F6 | 3b-s1 | B from ker L(ξ′), wrong covector | no | E1 exact check 'L B = 0 (exact)' with the correct L | as specified (yes) | **CAUGHT** |
| F7 | 2a (5 draws) | double-precision ranks | no | X4 comparison (L3 prediction vs rank-sequence type), as mutant M11 | as specified (yes) | **CAUGHT** |
| F8 | rung 1 (copy of the truth file) | truth edited after its digest was logged | no | pre-issuance digest check (R17) | as specified (yes) | **CAUGHT** |

## 7. Findings

| # | Finding | Severity (section 7) |
|---|---|---|
| R-1 | S1-1 and S1-2 of the first run are fixed in runner 1.1.0: no exception, and no early INCONCLUSIVE where a usable row exists. | resolved |
| R-2 | F2 and F4 are NOT TESTABLE on their pre-registered host 4a: 4a's only component has no candidate factor with a real root in (−1, 1), so there is nothing to delete or alter. This is a property of the host, not a pipeline fault. | NOT TESTABLE → outcome INCOMPLETE |
| R-3 | 4h is INCONCLUSIVE (every condition vanishes on the whole line, where u ≡ 0): safe and permitted. The engine cannot yet state "5J₁ everywhere" for a whole component. | (5) safe INCONCLUSIVE |
| R-4 | Rung 3 route E2 NOT TESTABLE (R16: mandatory Stage 0 entry gate). | as pre-registered |
| R-5 | During the void attempt, the evaluation script required 4c's factor in one written form; fixed post hoc (D-1-13), with the stage re-run in full. | harness, disclosed |

**Scope.** This is evidence on the specified synthetic and planted-failure cases only. It is not a proof of general correctness, not a re-verification of any model result (the 45 COMPLETE points were not re-run), and not an independent confirmation of Paper 3's mathematics. The new E2 path has been exercised only on these synthetic families. The calibration's model hosts took the old path, with unchanged digests. For the 45 COMPLETE points, the 1.0.0 job logs show conditions in all four rows, and COMPLETE implies no resultant vanished, so neither switch condition was met there (an observation from the logs; those points were not re-run). The frozen S2 point b2 = 1 (INCONCLUSIVE in 1.0.0) would take the new path if re-run; that belongs to Stage 2.

## 8. Comparison with the first run (runner 1.0.0)

| Step | First run (1.0.0) | This re-run (1.1.0) |
|---|---|---|
| Calibration | 52/52 unchanged | 52/52 unchanged (same frozen digests) |
| Truth digest | `74be95e54be2d11d…` | `74be95e54be2d11d…` |
| Rungs 1–3 | PASS | PASS (identical repro digests for rungs 1–3) |
| Rung 4 | STOP: 4a–4d, 4f, 4h exception; 4e, 4g INCONCLUSIVE | PASS: 7 COMPLETE (all correct), 4h INCONCLUSIVE (permitted) |
| Rung 5 | refused | 7 plants caught (F3 twice, by T5b), 0 accepted, 2 NOT TESTABLE (F2, F4 on 4a) |

## 9. What INCOMPLETE means here

Per section 7, INCOMPLETE is not a PASS and Stage 0 may not start. No STOP occurred, so the plan's stop rule ("pipeline accepts a planted failure") was not triggered.

## 10. To reach a PASS (owner's decision; nothing done)

1. Have ChatGPT review the fix (runner 1.1.0, `CHANGES_1.1.0.md`) and this record.
2. Amend the ladder (D-1-n, with a ChatGPT check and owner ratification) so that F2 and F4 have a host that carries what they alter. No current family has a candidate other than its special point, so the choices are: F2 on 4e (delete its candidate τ, the double crossing) and F4 on 4c (alter a coefficient of its settlement certificate for 2τ² − 1); or add a family with a non-rational candidate that is eliminated, and host both there. Then run rung 5's F2 and F4 under that amendment. Whether the whole stage must be re-run again is for the review to say. The other rungs and plants are deterministic, and their repro digests are recorded.

## 11. Owner re-run

`repro_digest.py` must print exactly these lines (timings, tracebacks, paths and the F8 log tail are left out):

```
74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3  truth/ladder_truth.json (file bytes)
01eead80fe7ea6d03ad26a5e664dd940dee41ea70bca522a46414e4a6254045d  manifest_start.json: project files + runner code hash
01eead80fe7ea6d03ad26a5e664dd940dee41ea70bca522a46414e4a6254045d  manifest_end.json: project files + runner code hash
1dc175c9bca977db9bc7fca87da36a53ad5d7b519ff1488d340536fa4511f5c4  calib/calib_comparison.json: verdicts
e96779a0466572442099ea8baeb250ff06d087ff92e665c2f505544a451eef9c  results/rung1.json
b725014e7d9122036aeb12eeff3444cd46dff9b458fd20c19778c610b6531c3e  results/rung2.json
7b73356758842a6aacd987c2cafd06f31e431b1bb40f7c52122283422b64b21c  results/rung3.json
fe64b0720c29c95858aceae0ca87daf032fa15c99ff2edf667475dd32677d98f  results/rung4_4a.json
5f4826e8db5e78191e3cfd191f60bbbf9c22ab009c034874ec95b994cc989a46  results/rung4_4b.json
7d247a674a5c90093af5fac7cbc361077089ac67609332c179d0348641c59277  results/rung4_4c.json
1d9a70198421a64def56206d7616a0fcf420df364403821944a354d0b9f681bb  results/rung4_4d.json
bbaf9722f3bd0d7ddf8a6622e861ddf4fface4f6bccc12483a68d0b789df2dc4  results/rung4_4e.json
1d4f61390f53183326e38952faeddd1833bf1984ba65962a5bb40a1d77435f16  results/rung4_4f.json
85c5d5a64142318a28ef1b01ac01ccbc2ca15adfa6ad684d355520b9be29aad6  results/rung4_4g.json
4275123e3fe006f354c06673adf4d5b3baefea55ca4e7a1870d716cdbbb72e72  results/rung4_4h.json
716eac4e343771eb723445335a3b7da85201b38c695bd2e662793cd4caf56bef  results/rung4_evaluation.json
a11b3657a0828a4c46cda2bd72dc2d41436b8d5ff5f731760d0eaa0e7ce445fd  results/rung5_F1_4a.json
64d287f39ab84afeea5ef00cf98c6fc6da8a013b5ad211765903e3bb3e9ef203  results/rung5_F2_4a.json
037d8043bc405c8517c626a648b734c1a37666b3a81373b62f19b6a795aa4350  results/rung5_F3_4b.json
f8096e800a0027b7f56794a798d6876fc732aa6e284c9416dbba6f4f0e7b7c7d  results/rung5_F3_4c.json
7bfb07f507e282e453bf114a3d72c1249144e2a1bb1243efcefa037b4cc536e6  results/rung5_F4_4a.json
92cd30ccdeb70a6567f95831226ee936e0db726386b20d3bfdb9a675b7b9bcc6  results/rung5_F5_4b.json
d4c71ced458b9970f9fafd1dc0a157e4372c43483b760ca16541747dc8f1ba5b  results/rung5_F6_F8.json
9c949595542d576f3541cb131500c4384e5494cbbc2d1d6eb9681449f50c170d  results/rung5_evaluation.json
faba9d326e3e1642f5f8a47069ea3b93ccfd09bae3205ae6fbf1fff04961d77c  ALL (combined)
```

## 12. Deviations

D-1-1 to D-1-13 are in `Stage1_ladder_r2/DEVIATIONS_STAGE1.md`. New for this re-run: D-1-7 (the fix, in new files), D-1-8 (algebraic candidates typed, verified by T5a), D-1-9 (issuance checks), D-1-10 (plants F1–F5 implemented), D-1-11 (NOT TESTABLE plants make the outcome INCOMPLETE, not a STOP), D-1-12 (development runs on non-ladder families; two harness defects fixed before the re-run), and D-1-13 (post hoc: the evaluation defect that voided the first re-run attempt). Corrections to that file: D-1-13 gives the void attempt's time as 09:34–10:06 CT; the run log shows 09:34–10:03. The driver's log line for the calibration still says "(unchanged runner copy)"; with runner 1.1.0 it is the fixed copy, whose code hash is in the manifest.

## 13. Files

- Runner: GEN43_P3_STAGE_1_R2_RUNNER (`Stage1_ladder_r2/`: runner 1.1.0, ladder_lib (byte-identical), truth_check (byte-identical), driver 1.1.0, compare_ladder, README, DEVIATIONS; `Stage1_tools/`).
- Outputs: GEN43_P3_STAGE_1_R2_OUTPUTS (`out_stage1_r2/`, `out_stage1_r2_attempt1/`, `dev_baseline_r2/`).

