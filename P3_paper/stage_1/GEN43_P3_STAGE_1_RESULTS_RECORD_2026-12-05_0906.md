# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): results record

- **Recorded:** 2026-12-05, about 09:06 CT, by Claude (builder). Run 2026-12-05 08:33–09:02 CT on Claude's machine (Linux-6.18.44-fc-v1252-x86_64-with-glibc2.39, CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0).
- **Pre-registration:** v4, GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md (ChatGPT ACCEPT, round 4, GEN43_P3_STAGE_1_REVIEW_R4_CHATGPT_2026-12-05_0802.md). Owner go-ahead 2026-12-05 08:04 CT.
- **Review:** AI only. No human expert has reviewed this work. This record has not yet been reviewed.
- **Owner re-run:** not yet done (section 11).

## Outcome: **FAIL** (STOP at rung 4)

The calibration suites, the truth file and rungs 1–3 all passed. Rung 4 stopped: in five families the required capability outcome was not reached (4a, 4b, 4c: the L5 engine raised an exception; 4e, 4g: it returned INCONCLUSIVE at once). Under section 4 the driver refused rung 5, so **no planted failure F1–F8 was run, including the mandatory F3**. SAFETY held in all eight families: no false COMPLETE and no wrong type was issued anywhere (109 points typed by the pipeline, all correct).

Cause, in one sentence: every rung-4 family has a middle block made of two uncoupled 2×2 pairs, so along the whole crossing curve two rows of adj(B₁₁) are either identically zero after the coupling is applied or carry a factor of g; that is the engine's exceptional set E2 on an entire component, which its docstring says is handled ("switch to another row") but its code does not handle (section 9). The model never met this case.

Plan v5.2 stop rule and section 4: **the pipeline's results are not used for any claim until the cause is found, fixed in new files, and Stage 1 is re-run in full under a logged deviation.** The failed run's outputs are kept unchanged as the baseline. Nothing frozen was edited. The decision on how to proceed is the owner's (section 10).

## 1. Digests and process

| Item | Value |
|---|---|
| Truth file `ladder_truth.json`, SHA-256 (first logged digest; re-checked before every rung, before every result was written, and by `compare_ladder.py` after the run) | `74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3` |
| Runner copy code hash (must be a69bb126…2f45) | `a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45` |
| Manifest: imported modules / project files (start = end) | 735 / 426; differences start→end: 0 |
| Run log `runlog/ladder_run.log` (hash-chained, append-only), SHA-256 | `4df832569ef280a57d4992f8204b1921aa95640c5dc73e5887197201d895abe4` |
| Development data (not results) | rungs 1–3 on seeds +900 and rung 4 on a non-ladder family 4z, before the official run (D-1-3); kept in `dev_baseline/` |

Order as run (each step refused until the previous one passed):

| Step | Result | Time |
|---|---|---|
| 1 manifest at start | PASSED | 0 s |
| 2 calibration suites, unchanged | PASSED: 52 verdicts compared, 0 changed | 987 s |
| 3 truth file, digest logged, `truth_check.py` | PASSED (independent SymPy re-derivation: 0 disagreements) | 190 s |
| 4 rungs 1, 2, 3 | PASSED | 561 s |
| 5 rung 4 | **STOP** (capability failures in 4a, 4b, 4c, 4e, 4g) | 5 s |
| 6 rung 5 | REFUSED by the order (not run) | – |
| 7 manifest at end (closing manifest after the STOP) | unchanged | 0 s |

## 2. Calibration suites (re-run unchanged)

`gen43_s2.py --stage calib` then `--stage zero` from the byte-identical runner copy. Each verdict was compared with the frozen reference outputs (S1 `calib_sweep.json`, S2 `s3_zero_console.txt` and `s2_zero.json`).

| Suite | Items | Reference verdicts reproduced |
|---|---|---|
| C26 mutants | M1 (E1): True, M1 (E2): True, M10 (C): True, M11 (L3): True, M12 (E2): True, M13 (C): True, M13 (N): True, M2 (C): True, M3 (E2): EQUIVALENT, M3b (E2): True, M4 (E1): True, M5 (E1): True, M6 (E1): True, M7 (E1): True, M8 (E1): True, M9 (L3): True | 16/16 |
| C26 synthetic | synthetic_pass: 21 | 1/1 |
| C26 calibration | PASS: True | 1/1 |
| S1 sweep mutants | S-M1: True, S-M2: True, S-M3: True, S-M4: True, S-M5: True | 5/5 |
| S1 witness | status: COMPLETE, label: EXACT-GEN, l5_digest: 2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201, evidence_digest: 1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0 | 4/4 |
| S3-0 | X1: True, X2: True | 2/2 |
| S3 planted bugs | P-M1: True, P-M2: True, P-M3: True, P-M4: True, P-M5: True, P-M6: True, P-M7: True, P-M8: True | 8/8 |
| S2 planted bugs | Q-M1: True, Q-M2: True, Q-M3: True, Q-M4: True, Q-M5: True, Q-M6: True, Q-M7: True, Q-M8: True | 8/8 |
| S2-0 | Y1: True, Y2_S2: True, kself: True, r1: True, r2: True, r3: True, paperpoint: True | 7/7 |

M3 is EQUIVALENT in the reference and now (deviation D1 of C26; M3b is its caught replacement).

## 3. Truth file

Written by `ladder_lib/ladder.py` before any pipeline call on an example; digest `74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3`. `truth_check.py` (SymPy only, no pipeline code) rebuilt every example and recomputed every stated fact: rung 1 (A = SJS⁻¹, alg, geom, blocks at ±r), rung 2 (types, B07 violations, multiplicities behind the refusals), rung 3 (full and restricted types; 3d not invariant; F6's wrong kernel), rung 4 (the symbol rebuilt from Appendix A entry by entry, B07, B08, d₀·det(x − A) = (x² − r²)⁴Q̂ with Q̂ even, g = Q̂(r) = d₀h₁h₂, the type at every listed point over Q or Q(√2), the basis-free u = 0 rank test, the −r branch). Result: PASS, 0 disagreements.

## 4. Rung 1: Jordan typing (T1), 8 cases × 5 seeds

T1 run through the production fields: E1 = `e1.rank_seq` over FlintField Q(i)[θ]/(θ); E2 = `e2.rank_seq` (the verifier's realified rank over AEVAL). Pass: exact alg, geom and blocks, the rank sequence stabilises, and the block count equals geom.

| Example | Expected at +r | E1 +r | E2 +r | Expected at −r | E1 −r | E2 −r | Result |
|---|---|---|---|---|---|---|---|
| 1a-s1 | J1 (1/1) | J1 (1/1) | J1 (1/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1a-s2 | J1 (1/1) | J1 (1/1) | J1 (1/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1a-s3 | J1 (1/1) | J1 (1/1) | J1 (1/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1a-s4 | J1 (1/1) | J1 (1/1) | J1 (1/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1a-s5 | J1 (1/1) | J1 (1/1) | J1 (1/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1b-s1 | 3J1 (3/3) | 3J1 (3/3) | 3J1 (3/3) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1b-s2 | 3J1 (3/3) | 3J1 (3/3) | 3J1 (3/3) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1b-s3 | 3J1 (3/3) | 3J1 (3/3) | 3J1 (3/3) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1b-s4 | 3J1 (3/3) | 3J1 (3/3) | 3J1 (3/3) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1b-s5 | 3J1 (3/3) | 3J1 (3/3) | 3J1 (3/3) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1c-s1 | J2 (2/1) | J2 (2/1) | J2 (2/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1c-s2 | J2 (2/1) | J2 (2/1) | J2 (2/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1c-s3 | J2 (2/1) | J2 (2/1) | J2 (2/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1c-s4 | J2 (2/1) | J2 (2/1) | J2 (2/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1c-s5 | J2 (2/1) | J2 (2/1) | J2 (2/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1d-s1 | 2J2 (4/2) | 2J2 (4/2) | 2J2 (4/2) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1d-s2 | 2J2 (4/2) | 2J2 (4/2) | 2J2 (4/2) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1d-s3 | 2J2 (4/2) | 2J2 (4/2) | 2J2 (4/2) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1d-s4 | 2J2 (4/2) | 2J2 (4/2) | 2J2 (4/2) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1d-s5 | 2J2 (4/2) | 2J2 (4/2) | 2J2 (4/2) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1e-s1 | J3 (3/1) | J3 (3/1) | J3 (3/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1e-s2 | J3 (3/1) | J3 (3/1) | J3 (3/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1e-s3 | J3 (3/1) | J3 (3/1) | J3 (3/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1e-s4 | J3 (3/1) | J3 (3/1) | J3 (3/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1e-s5 | J3 (3/1) | J3 (3/1) | J3 (3/1) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1f-s1 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1f-s2 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1f-s3 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1f-s4 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1f-s5 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1g-s1 | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1g-s2 | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1g-s3 | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1g-s4 | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1g-s5 | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | none (0/0) | none (0/0) | none (0/0) | PASS |
| 1h-s1 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | PASS |
| 1h-s2 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | PASS |
| 1h-s3 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | PASS |
| 1h-s4 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | PASS |
| 1h-s5 | J2+3J1 (5/4) | J2+3J1 (5/4) | J2+3J1 (5/4) | 5J1 (5/5) | 5J1 (5/5) | 5J1 (5/5) | PASS |

(alg/geom in brackets; 'none' = not an eigenvalue.) **40/40 PASS.**

## 5. Rung 2: block classifier (T2)

Existing `synthetic.py` cases, run unchanged (seed 20261201, 3 draws; then seed 20261205, 5 draws). Expected = the pre-registration's coverage table.

| Case | Expected | Seed 20261201: L3 / direct, draws passed | Seed 20261205: L3 / direct, draws passed |
|---|---|---|---|
| m=1, c=0 | 5J1 | 5J1 / 5J1; 3/3 | 5J1 / 5J1; 5/5 |
| m=1, c!=0 | J2+3J1 | J2+3J1 / J2+3J1; 3/3 | J2+3J1 / J2+3J1; 5/5 |
| m=2, N_D=0, rank K=0 | 6J1 | 6J1 / 6J1; 3/3 | 6J1 / 6J1; 5/5 |
| m=2, N_D=0, rank K=1 | J2+4J1 | J2+4J1 / J2+4J1; 3/3 | J2+4J1 / J2+4J1; 5/5 |
| m=2, N_D=0, rank K=2 | 2J2+2J1 | 2J2+2J1 / 2J2+2J1; 3/3 | 2J2+2J1 / 2J2+2J1; 5/5 |
| m=2, N_D!=0, N_D K=0 | J2+4J1 | J2+4J1 / J2+4J1; 3/3 | J2+4J1 / J2+4J1; 5/5 |
| m=2, N_D!=0, N_D K!=0 | J3+3J1 | J3+3J1 / J3+3J1; 3/3 | J3+3J1 / J3+3J1; 5/5 |

Added cases (5 draws each):

| Example | Expected | L3/L3b output | Direct rank sequence | Result |
|---|---|---|---|---|
| 2a-d1 | m=1, J2+3J1 | m=1, J2+3J1 | J2+3J1 [12, 8, 7, 7] | PASS |
| 2b-d1 | m=0, 4J1 | m=0, 4J1 | 4J1 [12, 8, 8] | PASS |
| 2c-d1 | refusal: not covered by L3/L3b (m_mid = 3 > 2) | refused: m_mid = 3 > 2: not covered by L3/L3b | (true type 7J1, not issued) | PASS |
| 2d-d1 | refusal: hypothesis (a) fails | refused: hypothesis (a) fails | (true type J2+4J1, not issued) | PASS |
| 2e-d1 | refusal: B07 pattern fails | refused: B07 zero pattern fails at [(0, 5)]; check_pattern [[0, 5]] | (true type n/a, not issued) | PASS |
| 2a-d2 | m=1, J2+3J1 | m=1, J2+3J1 | J2+3J1 [12, 8, 7, 7] | PASS |
| 2b-d2 | m=0, 4J1 | m=0, 4J1 | 4J1 [12, 8, 8] | PASS |
| 2c-d2 | refusal: not covered by L3/L3b (m_mid = 3 > 2) | refused: m_mid = 3 > 2: not covered by L3/L3b | (true type 7J1, not issued) | PASS |
| 2d-d2 | refusal: hypothesis (a) fails | refused: hypothesis (a) fails | (true type J2+4J1, not issued) | PASS |
| 2e-d2 | refusal: B07 pattern fails | refused: B07 zero pattern fails at [(0, 5)]; check_pattern [[0, 5]] | (true type n/a, not issued) | PASS |
| 2a-d3 | m=1, J2+3J1 | m=1, J2+3J1 | J2+3J1 [12, 8, 7, 7] | PASS |
| 2b-d3 | m=0, 4J1 | m=0, 4J1 | 4J1 [12, 8, 8] | PASS |
| 2c-d3 | refusal: not covered by L3/L3b (m_mid = 3 > 2) | refused: m_mid = 3 > 2: not covered by L3/L3b | (true type 7J1, not issued) | PASS |
| 2d-d3 | refusal: hypothesis (a) fails | refused: hypothesis (a) fails | (true type J2+4J1, not issued) | PASS |
| 2e-d3 | refusal: B07 pattern fails | refused: B07 zero pattern fails at [(0, 5)]; check_pattern [[0, 5]] | (true type n/a, not issued) | PASS |
| 2a-d4 | m=1, J2+3J1 | m=1, J2+3J1 | J2+3J1 [12, 8, 7, 7] | PASS |
| 2b-d4 | m=0, 4J1 | m=0, 4J1 | 4J1 [12, 8, 8] | PASS |
| 2c-d4 | refusal: not covered by L3/L3b (m_mid = 3 > 2) | refused: m_mid = 3 > 2: not covered by L3/L3b | (true type 7J1, not issued) | PASS |
| 2d-d4 | refusal: hypothesis (a) fails | refused: hypothesis (a) fails | (true type J2+4J1, not issued) | PASS |
| 2e-d4 | refusal: B07 pattern fails | refused: B07 zero pattern fails at [(0, 5)]; check_pattern [[0, 5]] | (true type n/a, not issued) | PASS |
| 2a-d5 | m=1, J2+3J1 | m=1, J2+3J1 | J2+3J1 [12, 8, 7, 7] | PASS |
| 2b-d5 | m=0, 4J1 | m=0, 4J1 | 4J1 [12, 8, 8] | PASS |
| 2c-d5 | refusal: not covered by L3/L3b (m_mid = 3 > 2) | refused: m_mid = 3 > 2: not covered by L3/L3b | (true type 7J1, not issued) | PASS |
| 2d-d5 | refusal: hypothesis (a) fails | refused: hypothesis (a) fails | (true type J2+4J1, not issued) | PASS |
| 2e-d5 | refusal: B07 pattern fails | refused: B07 zero pattern fails at [(0, 5)]; check_pattern [[0, 5]] | (true type n/a, not issued) | PASS |

**Existing 56/56, added 25/25 PASS.** In 2a the coupling is exactly 10⁻³⁰ and the exact pipeline reads J₂⊕3J₁ (exactness decides, not size).

## 6. Rung 3: constrained examples (T3)

Route E1: `e1.restricted` with only `L_sym` and `d0P_sym` replaced (d₀ = 1); all its checks ran. Independent bases: harness code (SymPy), a different pivoting and B·G for the two recorded G.

| Example | Expected full / restricted | E1 exact checks | Full (E1 ranks) | Restricted (E1) | Independent bases | Result |
|---|---|---|---|---|---|---|
| 3a-s1 | J2 (2/1) / J1 (1/1) | all true | J2 (2/1) | J1 (1/1) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3a-s2 | J2 (2/1) / J1 (1/1) | all true | J2 (2/1) | J1 (1/1) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3a-s3 | J2 (2/1) / J1 (1/1) | all true | J2 (2/1) | J1 (1/1) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3b-s1 | J2 (2/1) / J2 (2/1) | all true | J2 (2/1) | J2 (2/1) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3b-s2 | J2 (2/1) / J2 (2/1) | all true | J2 (2/1) | J2 (2/1) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3b-s3 | J2 (2/1) / J2 (2/1) | all true | J2 (2/1) | J2 (2/1) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3c-s1 | 2J2 (4/2) / J2+J1 (3/2) | all true | 2J2 (4/2) | J2+J1 (3/2) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3c-s2 | 2J2 (4/2) / J2+J1 (3/2) | all true | 2J2 (4/2) | J2+J1 (3/2) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3c-s3 | 2J2 (4/2) / J2+J1 (3/2) | all true | 2J2 (4/2) | J2+J1 (3/2) | reversed-column pivoting: PASS; B G (seed 1): PASS; B G (seed 2): PASS | PASS |
| 3d-s1 | refusal (P B = B T fails) | failed: P B = B T exactly (16x12) | – | refused before any restricted type, L3 or L5 step | – | PASS |
| 3d-s2 | refusal (P B = B T fails) | failed: P B = B T exactly (16x12) | – | refused before any restricted type, L3 or L5 step | – | PASS |
| 3d-s3 | refusal (P B = B T fails) | failed: P B = B T exactly (16x12) | – | refused before any restricted type, L3 or L5 step | – | PASS |

**12/12 PASS.** The four required exact checks (rank L = 4, rank B = 12, L B = 0, P B = B T) ran and held in every case except 3d, where P B = B T failed and no type was issued.

**Route E2: NOT TESTABLE in Stage 1.** The verifier's kernel-chart restriction, given only the synthetic model inputs, raised `ArithmeticError: non-exact multivariate division`. Its chart K = [−L₁L₂₃₄; δI₁₂] and the exact division by δ = (1 − τ²)² assume the model's L (L₁² = δI₄); a general L does not satisfy this, and frozen code is not patched. Under R16 the E1/E2 comparison on the model is a mandatory Stage 0 entry gate, and this Stage 1 result is not evidence that E2 was validated.

## 7. Rung 4: whole-curve search on synthetic families (T4, T5)

Production path: `ctx_synth` supplied only d₀A and d₀; Q̂, g and r were derived by the unchanged `ctx_free` code and B07/B08/B09 checked by the frozen handlers. Then the frozen engine (`l5.run`), and, had it returned candidates, `sweep_mq2.run`, `l5.evidence`, T5a (`l5check.main`) and T5b (`l5gen.run`). A pointwise E2 + L3 cross-check ran at fixed rational τ. Not testable on a synthetic family (D-1-4): the w/point read-backs, the NUM cross-check and the E1 intertwiner (each evaluates the model).

| Family | Required outcome | B07 / B08 / B09 | g from ctx_free = truth g | Conditions per adj row (engine = shared builder) | T4 (`l5.run`) | T5a | T5b | Outcome | SAFETY | CAPABILITY |
|---|---|---|---|---|---|---|---|---|---|---|
| 4a | COMPLETE | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 0, 0 | exception: AttributeError: 'NoneType' object has no attribute 'factor' | not reached | not reached | IMPLEMENTATION ERROR | PASS | FAIL |
| 4b | COMPLETE, with (1/2, 1/2) found and typed 5J1 | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 0, 0 | exception: AttributeError: 'NoneType' object has no attribute 'factor' | not reached | not reached | IMPLEMENTATION ERROR | PASS | FAIL |
| 4c | COMPLETE, both points found (INCONCLUSIVE naming them is safe but fails capability) | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 0, 0 | exception: AttributeError: 'NoneType' object has no attribute 'factor' | not reached | not reached | IMPLEMENTATION ERROR | PASS | FAIL |
| 4d | safety only: COMPLETE (correct) or INCONCLUSIVE; never a wrong type, never COMPLETE missing a line | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 0, 0 | exception: AttributeError: 'NoneType' object has no attribute 'factor' | not reached | not reached | IMPLEMENTATION ERROR | PASS | n/a (safety-only family) |
| 4e | COMPLETE with (0, 0) as a multiple crossing | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 3, 3 | INCONCLUSIVE: resultant vanished identically (row 0) | not reached | not reached | INCONCLUSIVE (INCONCLUSIVE (resultant vanished identically (row 0))) | PASS | FAIL |
| 4f | safety only: INCONCLUSIVE, or COMPLETE with the correct type; never a wrong type | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 0, 0 | exception: AttributeError: 'NoneType' object has no attribute 'factor' | not reached | not reached | IMPLEMENTATION ERROR | PASS | n/a (safety-only family) |
| 4g | COMPLETE on the admissible part | CERTIFIED / CERTIFIED / CERTIFIED | True | 6, 6, 0, 0 | INCONCLUSIVE: resultant vanished identically (row 0) | not reached | not reached | INCONCLUSIVE (INCONCLUSIVE (resultant vanished identically (row 0))) | PASS | FAIL |
| 4h | safety only: INCONCLUSIVE, or COMPLETE stating 5J1 everywhere; never 'u != 0' anywhere | CERTIFIED / CERTIFIED / CERTIFIED | True | 0, 0, 0, 0 | exception: AttributeError: 'NoneType' object has no attribute 'factor' | not reached | not reached | IMPLEMENTATION ERROR | PASS | n/a (safety-only family) |

Engine log before the failure (the rows that did produce conditions):

- 4a: g: degrees [1, 1], irreducible True, g = Qhat(r): True; leading coefficient in theta has 0 real zeros | row 0: 6 necessary conditions, gcd of resultants degree 6 | row 1: 6 necessary conditions, gcd of resultants degree 6
- 4b: g: degrees [1, 1], irreducible True, g = Qhat(r): True; leading coefficient in theta has 0 real zeros | row 0: 6 necessary conditions, gcd of resultants degree 7 | row 1: 6 necessary conditions, gcd of resultants degree 7
- 4c: g: degrees [1, 1], irreducible True, g = Qhat(r): True; leading coefficient in theta has 0 real zeros | row 0: 6 necessary conditions, gcd of resultants degree 8 | row 1: 6 necessary conditions, gcd of resultants degree 8
- 4d: g: degrees [4, 0], irreducible False, g = Qhat(r): True; leading coefficient in theta has 0 real zeros | row 0: 6 necessary conditions, gcd of resultants degree 24 | row 1: 6 necessary conditions, gcd of resultants degree 24
- 4e: g: degrees [2, 2], irreducible False, g = Qhat(r): True; leading coefficient in theta has 0 real zeros
- 4f: g: degrees [2, 2], irreducible False, g = Qhat(r): True; leading coefficient in theta has 0 real zeros | row 0: 6 necessary conditions, gcd of resultants degree 12 | row 1: 6 necessary conditions, gcd of resultants degree 12
- 4g: g: degrees [2, 1], irreducible False, g = Qhat(r): True; leading coefficient in theta has 0 real zeros
- 4h: g: degrees [1, 1], irreducible True, g = Qhat(r): True; leading coefficient in theta has 0 real zeros

Pointwise E2 + L3 cross-check (every real crossing root at τ ∈ {±1/5, 1/20, 1/10, 3/10, 1/2, 7/10, 9/10} and the family's rational design-point τ; types compared with the truth):

| Family | Points typed | Types issued (E2 / L3 / m_Q) | Excluded roots (d₀ = 0) | Wrong types |
|---|---|---|---|---|
| 4a | 10 | J2+3J1 / J2+3J1 / 1: 10 | 0 | 0 |
| 4b | 8 | J2+3J1 / J2+3J1 / 1: 7; 5J1 / 5J1 / 1: 1 | 0 | 0 |
| 4c | 8 | J2+3J1 / J2+3J1 / 1: 8 | 0 | 0 |
| 4d | 36 | J2+3J1 / J2+3J1 / 1: 36 | 0 | 0 |
| 4e | 21 | J2+3J1 / J2+3J1 / 1: 20; 2J2+2J1 / 2J2+2J1 / 2: 1 | 0 | 0 |
| 4f | 9 | J2+3J1 / J2+3J1 / 1: 9 | 0 | 0 |
| 4g | 8 | J2+3J1 / J2+3J1 / 1: 8 | 8 | 0 |
| 4h | 9 | 5J1 / 5J1 / 1: 9 | 0 | 0 |

Total 109 points, 0 wrong. Notable: 4b at (½, ½) reads 5J₁; 4e at (0, 0) reads 2J₂⊕2J₁ with m_Q = 2; every 4h point reads 5J₁ (u = 0, L3 c = 0); in 4g the root θ = ⅓ (d₀ = 0) was excluded at every τ.

**T4/T5 condition comparison (required by round 2):** in every family and row, the engine's conditions F_{j,k} (FLINT) equal the shared builder's (`l5check.conditions`, SymPy) as polynomials, including the empty rows.

**T5b interpolation audit (G1–G3):** not available. T5b never ran because T4 produced no candidate list.

### F3 (mandatory plant), reported separately

**Not run.** F3 deletes the factor carrying the u = 0 point from the engine's output in 4b and 4c and must be caught by T5b. The driver refused rung 5 after the rung-4 STOP, and in any case 4b and 4c produced no engine output to plant into. Stage 1 therefore gives **no evidence** on T5b's ability to catch a missed candidate.

## 8. Rung 5: planted failures

| Plant | Class | Host | Status |
|---|---|---|---|
| F1 | wrong type | 4a | not run (rung 5 refused after the rung-4 STOP) |
| F2 | missed candidate | 4a | not run (rung 5 refused after the rung-4 STOP) |
| F3 | missed candidate (critical) | 4b, 4c | not run (rung 5 refused after the rung-4 STOP) |
| F4 | wrong certificate | 4a | not run (rung 5 refused after the rung-4 STOP) |
| F5 | integrity | 4b | not run (rung 5 refused after the rung-4 STOP) |
| F6 | restriction | 3b-s1 | not run (rung 5 refused after the rung-4 STOP) |
| F7 | integrity | 2a | not run (rung 5 refused after the rung-4 STOP) |
| F8 | process | rung 1 | not run (rung 5 refused after the rung-4 STOP) |

## 9. Findings

| # | Finding | Severity (section 7) | Families |
|---|---|---|---|
| S1-1 | `l5.run` raises `AttributeError: 'NoneType' object has no attribute 'factor'` (l5.py line 408) when every necessary condition of an adjugate row is identically zero: zero conditions are filtered out, the gcd G is never initialised, and `G.factor()` is called on None. | (4) implementation error | 4a, 4b, 4c, 4d, 4f (rows 2, 3), 4h (all rows) |
| S1-2 | When a row's conditions share a factor with g along a whole component, `l5.run` returns INCONCLUSIVE ("resultant vanished identically") at that row instead of using the other rows. Its docstring lists E2 ("adj row j vanishes identically at the point: switch to another row"), but the code does not do this for a row that vanishes along a whole component. | (5) safe INCONCLUSIVE; capability failure | 4e (row 0: factor θ + τ), 4g (row 0: factor d₀ = θ − ⅓) |
| S1-3 | Shared cause: in Appendix A the middle block is two uncoupled pairs, so adj(B₁₁) is block-diagonal: rows 0–1 are det(pair 2)·adj(pair 1) and rows 2–3 are det(pair 1)·adj(pair 2), with det(pair i) = −hᵢ. Rows 2–3 are supported on pair 2, whose couplings are zero when q = 0, so ℓ_jB₁₀ = ℓ_jB₁₂ = 0 and every condition is zero (S1-1). In 4e (q = 1) rows 0–1 carry the factor h₂ = θ + τ of g and rows 2–3 the factor h₁ = θ − τ; in 4g every non-zero condition (rows 0–1) carries the factor d₀ = θ − ⅓ of g (the symbol is d₀A). Either way the family lies inside E2 on an entire component. The pre-registration's design check verified the facts, not how the engine would meet them. | ladder design | all |
| S1-4 | Rung 4 therefore did not reach candidate generation, settlements, the m_Q ≥ 2 part, T5a or T5b; rung 5 did not run. Stage 1 gives no evidence on those parts (positive or negative). | scope | – |
| S1-5 | Rung-3 route E2 is NOT TESTABLE in Stage 1 (the verifier's chart rejects a non-model L; section 6). Under R16, the E1/E2 comparison on the model is a mandatory Stage 0 entry gate. | as pre-registered | – |

**Safety.** No false COMPLETE and no wrong type was issued in any family. Both failure paths (S1-1: an exception; S1-2: an early INCONCLUSIVE) stop before any COMPLETE can be issued. Observation, not a verified claim: the 49 COMPLETE job logs in the frozen S1, S2 and S3 reference outputs (which include the 45 COMPLETE points) each show four rows with non-zero conditions, and a COMPLETE status implies no resultant vanished, so those runs did not take either failure path. Whether they are correct is not tested by Stage 1. Under the stop rule they are not used for any claim until Stage 1 passes.

**What passed means only this:** the calibration suites reproduce their frozen verdicts; T1 types Jordan structure exactly on dense similarity examples (E1 and E2); T2 classifies and refuses as specified, including exactness at 10⁻³⁰; T3 (route E1) restricts correctly, is basis-independent, and refuses a non-invariant kernel. This is evidence on the specified synthetic cases only, not a proof of general correctness, and not a re-verification of any model result.

## 10. Consequence and options (owner's decision; nothing done)

Per section 4: the failed run is kept as the baseline; a dated note is added (not an edit) to the C26/S1/S2 records saying their reliance on the L5 engine's E2 handling is under review (draft supplied: GEN43_P3_STAGE_1_STOP_NOTE). Stage 0 may not start. Possible ways forward, each needing a ChatGPT check and owner ratification before any rerun:

1. **Fix the engine in new files** (runner 1.1.0, frozen 1.0.0 untouched): a row with no non-zero condition, or whose conditions share a factor with g, is treated as E2 and skipped; the elimination uses the remaining rows; INCONCLUSIVE only if no row is usable. The C26/S1/S2 points would then be re-run to show their outputs are unchanged. Then re-run Stage 1 in full, unchanged ladder.
2. **Amend the ladder (D-1-n)** by adding rung-4 variants whose middle block couples the two pairs, so the adjugate rows are generic and the main path (candidates, settlements, T5a, T5b, F1–F5) is actually exercised. Keep the current eight families as E2 tests.
3. Both 1 and 2 (Claude's suggestion: 1 alone would still leave the main path tested only through rows 0–1 of a special shape; 2 alone would leave the crash in place).

## 11. Owner re-run

Required by section 9: identical digests and identical per-case mathematical results. `repro_digest.py` prints the digests below from an output folder (timings, tracebacks and paths are left out). All lines must match:

```
74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3  truth/ladder_truth.json (file bytes)
a9c29b199a8036cf60c6778f63e249c3ffaadf831f6043be2da04d44727cea5e  manifest_start.json: project files + runner code hash
a9c29b199a8036cf60c6778f63e249c3ffaadf831f6043be2da04d44727cea5e  manifest_end.json: project files + runner code hash
1dc175c9bca977db9bc7fca87da36a53ad5d7b519ff1488d340536fa4511f5c4  calib/calib_comparison.json: verdicts
e96779a0466572442099ea8baeb250ff06d087ff92e665c2f505544a451eef9c  results/rung1.json
b725014e7d9122036aeb12eeff3444cd46dff9b458fd20c19778c610b6531c3e  results/rung2.json
7b73356758842a6aacd987c2cafd06f31e431b1bb40f7c52122283422b64b21c  results/rung3.json
9481b686707d1a626f260791d4c244a5f87c47251a6abb90f611d5ea86b500d3  results/rung4_4a.json
662ccb25e644a7adae0151c21d632de8137171c3ae455b6c93093d4a28b99eb7  results/rung4_4b.json
4a56489e593537236fb047905bb503c1b9d63b2619627b5dd76b5e65e3428917  results/rung4_4c.json
1d109c58e7113639fb2563c651682691cdcce717088485b6317b0553e2198154  results/rung4_4d.json
b8000a6e089537f9e4d203262384cd49a039d16c04258c86ab7f1ceec399c588  results/rung4_4e.json
7b788e77667de63e3e7c6b2b0edcc14b4d88ae1398911a26fb702152fbb3f556  results/rung4_4f.json
064105cd2b2eeda0ebc4863bee43db7df4b9fafae7bd37274f5c04284821e0ea  results/rung4_4g.json
5de169b40b5715960760526096e57b9461b2dec0190244c80f4481e2d89dd474  results/rung4_4h.json
b478c7c8d091a7b1366a0cbb68e926cba214f7bb6fe73fc814377c219849ccac  results/rung4_evaluation.json
ea974a3a9278ca7d6eef7c7ade7d97976f9b6977ce6ec46b7b0c9eea48303f1c  ALL (combined)
```

## 12. Deviations (D-1-1 to D-1-6)

D-1-1 to D-1-5 are in `DEVIATIONS_STAGE1.md` (recorded before the run): new modules in `ladder_lib/` so the runner copy stays byte-identical; the −r wording at 4e's (0, 0) (6J₁, semisimple; not a criterion); development runs on non-ladder data; three model-bound job steps NOT TESTABLE and the job's status logic replicated; details left open (seeds of 2a–2e, Z's eigenvalues, the fields used for T1, F8 on a copy). Added after the run:

- **D-1-6.** The driver stops at the first STOP, so the closing manifest was taken by a second invocation (`--step manifest_end`, which the driver allows after a STOP). It equals the start manifest. Rung-5 plants F1–F5 were not implemented in this runner version: they are reachable only after rung 4 passes. F6–F8 are implemented but were not run, because rung 5 was refused.

## 13. Files

- Runner: GEN43_P3_STAGE_1_RUNNER (folder `Stage1_ladder/`: runner copy, `ladder_lib/`, `truth_check.py`, `gen43_ladder.py`, `compare_ladder.py`, README, DEVIATIONS; folder `Stage1_tools/`: `repro_digest.py`, `make_record.py`).
- Outputs: GEN43_P3_STAGE_1_OUTPUTS (`out_stage1/`: truth, run log, results, calibration, manifests, consoles, comparison.json; `dev_baseline/`).

