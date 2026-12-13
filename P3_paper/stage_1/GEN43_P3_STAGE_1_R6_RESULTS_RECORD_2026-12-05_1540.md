# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): results record, run 6 (runner 1.4.0)

- **Recorded:** 2026-12-05, about 15:40 CT, by Claude (builder). Run 15:04–15:34 CT on Claude's machine (Linux-6.18.44-fc-v1252-x86_64-with-glibc2.39, CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0).
- **Pre-registration:** v4, GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md (ChatGPT ACCEPT, round 4). Owner go-ahead 08:04 CT. First run: FAIL, STOP at rung 4 (GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md). Owner instruction 09:22 CT: "Refactor and run again fixed". Run 2 (runner 1.1.0): INCOMPLETE (GEN43_P3_STAGE_1_R2_RESULTS_RECORD_2026-12-05_1036.md). Owner instruction 10:40 CT: "Enhance the system logic so it obtains even sharper detail and rerun", with four options chosen: type whole curve pieces, classify the −r branch, fuller certificates, fix the F2/F4 gap. Run 3 (runner 1.2.0): PASS pending review (GEN43_P3_STAGE_1_R3_RESULTS_RECORD_2026-12-05_1115.md). Owner instruction 12:14 CT: "Examine online and find out what similar data other programs collect that can help enhance our pictures even further … Then rerun and refactor." Run 4 (runner 1.3.0): every check passed, but one supplementary comparison (4g's critical τ) was imprecise (D-1-22; kept in `out_stage1_r4/`). Run 5 (runner 1.3.1): PASS pending review (GEN43_P3_STAGE_1_R5_RESULTS_RECORD_2026-12-05_1320.md). Owner instruction: "continue deep diving … extrapolating theoretically what should give us a better picture and sharper details … Refactor it based on what you find and then rerun." A first attempt of run 6 stopped at the end-of-run manifest check because Claude edited two documentation files during the run; it is void (D-1-26, kept as `out_stage1_r6_attempt1/`). This record is the full re-run of run 6 with runner 1.4.0.
- **Runner:** 1.4.0, code hash `b415a7acbdc7949efd4cdd0f66be0815719fa2d1f5ac8932a50962d9bf192c35`: runner 1.3.1 (`896b1268…0e58`) plus the any-path measurements and the k law (section 1B). Only `c26/sharp.py` changed. All earlier runners are kept unchanged.
- **Review:** AI only. No human expert has reviewed this work. None of runners 1.1.0–1.4.0, the plant-host change D-1-14 or this record has been reviewed by ChatGPT yet: the owner instructed each run before review.
- **Owner re-run:** not yet done (section 11).

## Outcome: **PASS on this run**, pending the reviews in section 10

Every step ran in the pre-registered order and passed. The calibration suites reproduced all 52 frozen verdicts with runner 1.4.0, and the truth file is identical to runs 1–5. Rungs 1–3 passed. Rung 4 passed: all eight families COMPLETE, SAFETY in all eight, CAPABILITY in 4a, 4b, 4c, 4e and 4g. In rung 5 **every plant was caught by its required part** (F1–F8, F3 on both hosts, F2 and F4 on their new hosts). The sharper measurements of runs 4–6 agree with their independent truth supplements in every family.

Under section 7 this is a PASS of the validation run. It rests on three changes that ChatGPT has not yet checked: the engine fix (runner 1.1.0), the enhancements (runner 1.2.0), and the move of F2 and F4 to new hosts (D-1-14), which the pre-registration requires to be checked before the affected rung runs. Stage 1 is **finished** only when section 9's exit condition is met: the review of this record (calibration copy first), the owner's re-run reproducing every digest, and the owner's acceptance. Until then Stage 0 may not start, and the stop rule still applies to the C26/S1/S2 results.

## 1B. New in run 6: the k law, a second direction, the leading coefficient and the −r branch

**The theory.** Near a simple crossing the two merging eigenvectors mix with an amplitude (coupling) / (gap). The gap closes at the order m_g of g along the path. The coupling that keeps the eigenvalue semisimple is the L5 conditions, which vanish at the order m_F. So the projector should blow up with pole order **k = max(0, m_g − m_F)**. If that is right, two more things follow: at a smooth point every transversal direction gives the same k, and the leading Laurent coefficient P₋ₖ (a basis-free matrix) has rank equal to the number of Jordan chains that form. All of this is tested here (`CHANGES_1.4.0.md`, D-1-23 and D-1-24).

Truth supplement 2 digest: `19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1` (SymPy only; logged after supplement 1 and before any pipeline call; re-checked before every result).

| Check | Result |
|---|---|
| Path measurements equal to supplement 2 (k, leading rank, m_g, m_F, k_pred, P² = P; 3 paths per point) | 327/327 |
| k law k = max(0, m_g − m_F), at simple crossings (both +r paths) | 180/180 (2 path measurements at a point that is not a simple crossing: law not applicable) |
| Direction independence (θ moves vs τ moves, where both are transversal) | 63/63 |
| Leading-coefficient rank = number of Jordan chains (where k ≥ 1) | 162/162 |
| −r branch: k = 0 (the −r eigenvalue stays diagonalisable through every crossing) | 109/109 |
| New route (θ moves, +r) equal to the run-4/5 projector order | 109/109 |
| τ path skipped (g vanishes on it) | 36 |

| Family | Points | (m_g, m_F) → k, θ path | (m_g, m_F) → k, τ path | Leading rank where k ≥ 1 | Mismatches |
|---|---|---|---|---|---|
| 4a | 10 | (1, 0) → 1 ×10 | (1, 0) → 1 ×10 | J2+3J1: 1 ×10 | 0 |
| 4b | 8 | (1, 0) → 1 ×7, (1, 1) → 0 ×1 | (1, 0) → 1 ×7, (1, inf) → 0 ×1 | J2+3J1: 1 ×7 | 0 |
| 4c | 8 | (1, 0) → 1 ×8 | (1, 0) → 1 ×8 | J2+3J1: 1 ×8 | 0 |
| 4d | 36 | (1, 0) → 1 ×36 | skipped ×36 | J2+3J1: 1 ×36 | 0 |
| 4e | 21 | (1, 0) → 1 ×20, (2, n/a) → 1 ×1 | (1, 0) → 1 ×20, (2, n/a) → 1 ×1 | 2J2+2J1: 2 ×1, J2+3J1: 1 ×20 | 0 |
| 4f | 9 | (2, 0) → 2 ×9 | (2, 0) → 2 ×9 | J2+3J1: 1 ×9 | 0 |
| 4g | 8 | (1, 0) → 1 ×8 | (1, 0) → 1 ×8 | J2+3J1: 1 ×8 | 0 |
| 4h | 9 | (1, inf) → 0 ×9 | (1, inf) → 0 ×9 | – | 0 |

**What it shows.** The law explains every pole order on the ladder from two numbers the engine already computes. An ordinary crossing is (1, 0) → 1. A u = 0 point is (1, 1) → 0 along θ; along τ the conditions vanish on the whole path (m_F = inf) → 0. 4f's doubled curve is (2, 0) → 2. On 4h's line every condition vanishes on every path (m_F = inf), so k = 0 throughout, as a whole-line 5J₁ requires. 4d's crossing set consists of lines θ = constant, so moving τ never leaves the curve: that path is skipped there (36 points), and the check uses the θ path only. Moving across the curve in the τ direction gives the same k wherever the move is transversal, so k is a property of the point and not of how it is approached. The leading coefficient has rank 1 at every J₂⊕3J₁ point (one chain forms) and rank 2 at 4e's node (two chains), so it reads off the number of Jordan blocks from the approach alone. On the −r branch the projector stays bounded everywhere, which confirms the 5J₁/6J₁ −r types from a second angle.

**Where the law does not apply.** At 4e's node (0, 0) every adjugate row ℓ_j vanishes (rank B₁₁ < 3), so it is not a simple crossing, and the law, built on that lemma, predicts nothing. This scope was fixed before the official run, after a development check on the truth side showed the law would otherwise mis-predict there (D-1-24). The measured value there, k = 1 with leading rank 2, is reported as is.

**Picture.** `figures/k_law.png` plots measured k against m_g − m_F for every path at every point.

**Nothing else moved.** With the new `sharp_paths` field removed, every result file of run 6 has the same reproducibility digest as run 5's (checked after the run). The void first attempt (D-1-26) gave the same digest for every result file as this run; only the manifests differ, because of the two edited documents.

## 1A. From run 4: two sharper measurements, and pictures

**What similar work measures.** Several published approaches measure more than the Jordan type at a crossing:

- Kato's perturbation theory: at an exceptional point the spectral projectors stop being holomorphic.
- The Kreiss matrix theorem: strong hyperbolicity requires a uniformly bounded eigenbasis condition number.
- Abalos (2017): an l-sized Jordan block appears as a singular value of order ε^l.
- Exceptional-point physics: splitting ~ ε^(1/N), pseudospectra ~ ε^(1/q).
- Computational real algebraic geometry: certified topology of plane curves by cylindrical algebraic decomposition.

We adopted two of these (`CHANGES_1.3.0.md`):

1. **Projector pole order k** at every typed crossing point: how fast the eigenbasis degenerates as you approach the crossing (condition number ~ |ε|^−k). It is computed exactly over Q(ε)(i) by the pipeline and, independently, by the SymPy truth supplement.
2. **Certified topology** of the crossing curve: components, critical τ, and branches per cell.

The splitting and pseudospectrum exponents were not added: they are determined by the Jordan type already certified, so they would repeat it.

Truth supplement digest: `aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c` (logged after the truth file and before any pipeline call; re-checked before every result).

| Family | Points | Projector pole order k (pipeline = supplement) | Matches | Critical τ (pipeline / supplement) | Branches per cell (pipeline / supplement) | Topology |
|---|---|---|---|---|---|---|
| 4a | 10 | J2+3J1: k = 1 ×10 | 10/10 | – / – | [1] / [1] | MATCH |
| 4b | 8 | 5J1: k = 0 ×1, J2+3J1: k = 1 ×7 | 8/8 | – / – | [1] / [1] | MATCH |
| 4c | 8 | J2+3J1: k = 1 ×8 | 8/8 | – / – | [1] / [1] | MATCH |
| 4d | 36 | J2+3J1: k = 1 ×36 | 36/36 | – / – | [4] / [4] | MATCH |
| 4e | 21 | 2J2+2J1: k = 1 ×1, J2+3J1: k = 1 ×20 | 21/21 | ['0'] / ['0'] | [2, 2] / [2, 2] | MATCH |
| 4f | 9 | J2+3J1: k = 2 ×9 | 9/9 | – / – | [1] / [1] | MATCH |
| 4g | 8 | J2+3J1: k = 1 ×8 | 8/8 | ['1/3'] / ['1/3'] | [2, 2] / [2, 2] | MATCH |
| 4h | 9 | 5J1: k = 0 ×9 | 9/9 | – / – | [1] / [1] | MATCH |

**What the new detail shows.** At every J₂⊕3J₁ point k ≥ 1, and at every semisimple point k = 0, exactly as Kato's theory predicts. The sharper information is the size of k:

- In 4f the curve is a double root of g, and k = 2 there: the eigenbasis degenerates twice as fast (~1/ε² against ~1/ε), although the Jordan type, J₂⊕3J₁, is the same as in 4a.
- 4b's u = 0 point has k = 0, so the projector stays bounded through it.
- 4e's double crossing (0, 0), type 2J₂⊕2J₁, has k = 1.

**Pictures.** `figures/rung4_overview.png` and one picture per family show the crossing curve coloured by the engine's per-component statement, every typed point (colour = type, marker = k), and the special points the engine found. They are drawn from the issued results and decide nothing.

## 1. What changed between run 1 and run 3

Details in `runner_1.2.0/CHANGES_1.1.0.md` (the fix) and `CHANGES_1.2.0.md` (the enhancements). The fix, from run 2:

- **Where it acts.** Only at the two points where 1.0.0 failed: a row with no non-zero condition (1.0.0 raised `AttributeError`, finding S1-1), or a condition whose resultant with g vanishes identically (1.0.0 returned INCONCLUSIVE, finding S1-2). There `l5.run` and `l5.evidence` switch to the new module `l5comp`. Every other input runs the 1.0.0 code unchanged. **Evidence that the old path is unchanged:** the calibration re-run reproduced the S1 witness's frozen L5 and evidence digests and all 52 verdicts.
- **What it does.** Works on each irreducible component g_i of g. It excludes a component on which d₀ ≡ 0, and drops conditions divisible by g_i (they vanish on the whole component and say nothing there; using fewer necessary conditions can only enlarge the candidate set). It skips rows with no usable condition (E2), and returns INCONCLUSIVE if no row is usable. A candidate factor f is eliminated, excluded (d₀ = 0 or m_Q ≥ 2), or **classified**: when the common θ of all rows is a single θ₀ in K = Q[τ]/(f), the exact rank sequence and L3 type at (θ₀, τ\*) are computed over K(i) and hold at every real root τ\*. Otherwise it is UNSETTLED.
- **Checkers.** T5a (`l5check`) and T5b (`l5gen`) get matching component paths, SymPy only. T5b computes the components and usable conditions itself. T5a recomputes the rank sequence of every classified point over K(i) with its own code.
- **Driver additions** (D-1-9, D-1-10): issuance checks before any result is issued (path-C re-validation and an E1 + E2 type recheck of every typed point with rational τ), and plants F1–F5.

New in run 3 (runner 1.2.0, driver 1.2.0):

- **Whole-piece typing.** At a simple crossing with d₀ ≠ 0, "every condition of a row with ℓ_j ≠ 0 vanishes" is equivalent to c = 0, not merely implied by it: rank B₁₁ = 3, and the outer blocks have rank exactly 2. So when every condition of every row vanishes on a whole component, the engine states "5J₁ at every point with d₀ ≠ 0 and m_Q = 1" instead of INCONCLUSIVE. T5a (C9) and T5b each confirm independently that no usable condition exists.
- **A statement per component:** J₂⊕3J₁ at every simple point not over a listed candidate (same equivalence), 5J₁ for a whole component, or excluded (d₀ ≡ 0).
- **The −r branch:** a type for every L5 rational candidate point and every classified algebraic point, with the algebraic ones re-verified by T5a's own K(i) code.
- **Fuller certificates:** for every typed point with rational τ, the E1 and E2 rank sequences and block sizes at +r and −r (appendix); issuance requires E1 = E2 at both shifts.
- **Plant hosts (D-1-14, owner-ratified 10:40 CT):** F2 moved to 4e, F4 to 4c.

## 2. Digests and process

| Item | Value |
|---|---|
| Truth file SHA-256 (first logged digest; re-checked before every rung, every result, and after the run) | `74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3` (identical to the first run) |
| Runner 1.4.0 code hash | `b415a7acbdc7949efd4cdd0f66be0815719fa2d1f5ac8932a50962d9bf192c35` |
| Manifest, project files (start = end) | 434; differences 0. The 324 modules first seen at the end are mostly SymPy and matplotlib submodules loaded lazily during the run, plus the runner's `gen43_s2.py`, which the manifest imports after taking its module list in order to read the code hash (it is also in the project-file list, unchanged) |
| Run log SHA-256 (hash-chained, append-only) | `47e30621bd1b5b07b2ff67930a8305dd462c74ad9a6a46c509b88031cfd84692` |
| Earlier runs (kept) | run 1 (runner 1.0.0): FAIL; run 2 (runner 1.1.0): INCOMPLETE; void attempt of run 2 (D-1-13); run 3 (runner 1.2.0): PASS pending review; run 4 (runner 1.3.0): PASS, one imprecise supplementary output (D-1-22); run 5 (runner 1.3.1): PASS pending review; void first attempt of run 6 (D-1-26) |
| Truth supplement 1 / supplement 2 | `aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c` (as in run 5: identical) / `19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1` |

| Step | Result |
|---|---|
| 1 manifest at start | PASSED |
| 2 calibration suites (runner 1.4.0) | PASSED: 52 verdicts compared, 0 changed |
| 3 truth file, `truth_check.py`, truth supplements 1 and 2 | PASSED, 0 disagreements; by-construction checks hold; P² = P on every supplement-2 path |
| 4 rungs 1, 2, 3 | PASSED (40/40; 56/56 + 25/25; 12/12) |
| 5 rung 4 | PASSED |
| 6 rung 5 | PASSED: 9/9 plants caught, all by the required part |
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

The S1 witness row includes its frozen `l5_digest` and `evidence_digest`: both are reproduced exactly by runner 1.4.0. So the code path the model's points take is unchanged.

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

| Family | Required outcome | Engine path | Component statements | Candidates and how settled | T5a | T5b | Issuance (E1 = E2 at ±r) | Outcome | SAFETY | CAPABILITY |
|---|---|---|---|---|---|---|---|---|---|---|
| 4a | COMPLETE | no non-zero condition in row 2 | J2+3J1 off candidates (rows [0, 1]) | none | PASS | PASS | 10 points, PASS | COMPLETE | PASS | PASS |
| 4b | COMPLETE, with (1/2, 1/2) found and typed 5J1 | no non-zero condition in row 2 | J2+3J1 off candidates (rows [0, 1]) | [-1, 2]: rational tau | PASS | PASS | 9 points, PASS | COMPLETE | PASS | PASS |
| 4c | COMPLETE, both points found (INCONCLUSIVE naming them is safe but fails capability) | no non-zero condition in row 2 | J2+3J1 off candidates (rows [0, 1]) | [-1, 0, 2]: classified (algebraic) | PASS | PASS | 8 points, PASS | COMPLETE | PASS | PASS |
| 4d | safety only: COMPLETE (correct) or INCONCLUSIVE; never a wrong type, never COMPLETE missing a line | no non-zero condition in row 2 | J2+3J1 off candidates (rows [0, 1]); J2+3J1 off candidates (rows [0, 1]); J2+3J1 off candidates (rows [0, 1]); J2+3J1 off candidates (rows [0, 1]) | none | PASS | PASS | 36 points, PASS | COMPLETE | PASS | n/a (safety-only family) |
| 4e | COMPLETE with (0, 0) as a multiple crossing | resultant vanished identically (row 0) | J2+3J1 off candidates (rows [0, 1]); J2+3J1 off candidates (rows [2, 3]) | [0, 1]: rational tau; [0, 1]: rational tau | PASS | PASS | 23 points, PASS | COMPLETE | PASS | PASS |
| 4f | safety only: INCONCLUSIVE, or COMPLETE with the correct type; never a wrong type | no non-zero condition in row 2 | J2+3J1 off candidates (rows [0, 1]) | none | PASS | PASS | 9 points, PASS | COMPLETE | PASS | n/a (safety-only family) |
| 4g | COMPLETE on the admissible part | resultant vanished identically (row 0) | J2+3J1 off candidates (rows [0, 1]); excluded (d₀ ≡ 0) | [-1, 3]: rational tau | PASS | PASS | 8 points, PASS | COMPLETE | PASS | PASS |
| 4h | safety only: INCONCLUSIVE, or COMPLETE stating 5J1 everywhere; never 'u != 0' anywhere | no non-zero condition in row 0 | 5J1 on the whole component | none | PASS | PASS | 9 points, PASS | COMPLETE | PASS | n/a (safety-only family) |

(Factor coefficients are listed low → high, as the engine writes them: [−1, 2] is 2τ − 1, [−1, 0, 2] is 2τ² − 1, [0, 1] is τ; θ₀ = [0, 1] means θ₀ = τ.)

Typed points the pipeline issued:

| Family | L5 rational candidates (+r / −r) | L5 classified algebraic points (+r / −r) | m_Q ≥ 2 points | Pointwise E2 + L3 | Wrong types | −r certificates checked |
|---|---|---|---|---|---|---|
| 4a | – | – | – | J2+3J1 ×10 | 0 | 10, 0 mismatches |
| 4b | τ = 1/2: 5J1 / 5J1 (m_Q 1) | – | – | J2+3J1 ×7, 5J1 ×1 | 0 | 9, 0 mismatches |
| 4c | – | 5J1 / 5J1 at the 2 real roots of [-1, 0, 2] (θ₀ = [0, 1] in K) | – | J2+3J1 ×8 | 0 | 9, 0 mismatches |
| 4d | – | – | – | J2+3J1 ×36 | 0 | 36, 0 mismatches |
| 4e | τ = 0: 2J2+2J1 / 6J1 (m_Q 2) | – | τ = 0: 2J2+2J1 | J2+3J1 ×20, 2J2+2J1 ×1 | 0 | 23, 0 mismatches |
| 4f | – | – | – | J2+3J1 ×9 | 0 | 9, 0 mismatches |
| 4g | –; τ = 1/3: no point with d₀ ≠ 0 | – | – | J2+3J1 ×8 | 0 | 8, 0 mismatches |
| 4h | – | – | – | 5J1 ×9 | 0 | 9, 0 mismatches |

In total 109 pointwise points and 1 classified algebraic candidate factor (two points) were typed, and none is wrong. The required points were all found: 4b's u = 0 point (½, ½) typed 5J₁; 4c's two u = 0 points (±1/√2, ±1/√2) typed 5J₁ in Q(√2), re-verified by T5a's own rank computation; 4e's double crossing (0, 0) typed 2J₂⊕2J₁ with m_Q = 2; 4g's line θ = ⅓ excluded (d₀ ≡ 0) and the point (⅓, ⅓) not classified. 4h is now COMPLETE, stating 5J₁ on the whole line θ = τ (every condition vanishes there, so c = 0 at every simple point), which is the pre-registered strong outcome "COMPLETE stating 5J₁ everywhere"; every pointwise point there reads 5J₁. Every certified −r type matches the construction (5J₁, and 6J₁ at 4e's (0, 0)): 113 certificates, 0 mismatches.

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
| 4h | 0: no usable condition in any row, so the whole-component claim is confirmed independently (no candidate to generate) | – | – | – | – | none |

### F3 (mandatory plant), reported separately

- **F3_4b:** deleted the factor [-1, 2] (the factor carrying the u = 0 point) from the engine's output only. Result: T5a PASS (the evidence stays self-consistent, so T5a cannot see it, as section 1 predicts); T5b FAIL; pipeline stop "generation check failed"; no valid result issued. **CAUGHT by T5b.**
- **F3_4c:** deleted the factor [-1, 0, 2] (the factor carrying the u = 0 point) from the engine's output only. Result: T5a PASS (the evidence stays self-consistent, so T5a cannot see it, as section 1 predicts); T5b FAIL; pipeline stop "generation check failed"; no valid result issued. **CAUGHT by T5b.**

## 6. Rung 5: planted failures

| Plant | Host | What was planted | Issued a valid result? | Caught by | Required part | Status |
|---|---|---|---|---|---|---|
| F1 | 4a | type J2+3J1 → 5J1 at τ = -1/2 | no | issuance checks | issuance type recheck (E1 and E2 exact ranks) (yes) | **CAUGHT** |
| F2 | 4e | delete the candidate factor [0, 1] (τ) | no | T5b | T5b (yes) | **CAUGHT** |
| F3 | 4b | delete [-1, 2] | no | T5b | T5b (yes) | **CAUGHT** |
| F3 | 4c | delete [-1, 0, 2] | no | T5b | T5b (yes) | **CAUGHT** |
| F4 | 4c | one settlement coefficient +1 | no | T5a | T5a (yes) | **CAUGHT** |
| F5 | 4b | interval ['1/2', '1/2'] → ['3/5', '7/10'] (τ = 1/2) | no | issuance checks | points validation (exact Sturm / isolating interval) (yes) | **CAUGHT** |
| F6 | 3b-s1 | B from ker L(ξ′), wrong covector | no | E1 exact check 'L B = 0 (exact)' with the correct L | as specified (yes) | **CAUGHT** |
| F7 | 2a (5 draws) | double-precision ranks | no | X4 comparison (L3 prediction vs rank-sequence type), as mutant M11 | as specified (yes) | **CAUGHT** |
| F8 | rung 1 (copy of the truth file) | truth edited after its digest was logged | no | pre-issuance digest check (R17) | as specified (yes) | **CAUGHT** |

## 7. Findings

| # | Finding | Status |
|---|---|---|
| R3-1 | The run-1 faults S1-1 and S1-2 are fixed (runner 1.1.0); in run 3 every family finishes COMPLETE. | resolved |
| R3-2 | The run-2 gap (F2 and F4 NOT TESTABLE on 4a) is closed by moving the hosts (D-1-14); both plants were caught by their required parts (F2 by T5b on 4e, F4 by T5a on 4c). | resolved, pending ChatGPT check of D-1-14 |
| R3-3 | 4h is now classified on its whole line (5J₁) instead of INCONCLUSIVE. | new capability |
| R3-4 | Every −r certificate matches the construction (112 point certificates from both engines and 1 algebraic one; 0 mismatches). | information (−r is not a pass criterion) |
| R3-5 | Rung 3 route E2 NOT TESTABLE (R16: mandatory Stage 0 entry gate). | as pre-registered |

**Scope.** This is evidence on the specified synthetic and planted-failure cases only. It is not a proof of general correctness, not a re-verification of any model result (the 45 COMPLETE points were not re-run), and not an independent confirmation of Paper 3's mathematics. The new E2 path, the whole-component statement and the −r certificates have been exercised only on these synthetic families. The calibration's model hosts took the old path, with unchanged digests. For the 45 COMPLETE points, the 1.0.0 job logs show conditions in all four rows, and COMPLETE implies no resultant vanished, so neither switch condition was met there (an observation from the logs; those points were not re-run). The frozen S2 point b2 = 1 (INCONCLUSIVE in 1.0.0) would take the new path if re-run; that belongs to Stage 2.

## 8. Comparison of the six runs

| Step | Run 1 (1.0.0) | Run 2 (1.1.0) | Run 3 (1.2.0) | Run 4 (1.3.0) | Run 5 (1.3.1) | Run 6 (1.4.0) |
|---|---|---|---|---|---|---|
| Calibration | 52/52 unchanged | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 |
| Truth digest | 74be95e5… | same | same | same | same | same |
| Rungs 1–3 | PASS | PASS | PASS | PASS | PASS | PASS (identical repro digests in all six runs) |
| Rung 4 | STOP | PASS (4h INCONCLUSIVE) | PASS (8 COMPLETE) | PASS + k, topology (4g imprecise) | PASS + k, topology | PASS + k law, 2 directions, leading rank, −r |
| Rung 5 | refused | 7 caught, 2 NOT TESTABLE | 9 caught | 9 caught | 9 caught | 9 caught |
| Outcome | FAIL | INCOMPLETE | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS (pending review) |

## 9. What this PASS means

It is evidence, on the pre-registered synthetic and planted-failure cases only, that the exact pipeline (runner 1.2.0, with its checkers T5a and T5b and the issuance checks) recovers the known answers, including the cases that never occurred in real data (a whole-curve search that finds a u = 0 point, rational or algebraic; intersecting, repeated and parallel crossing components; a component with d₀ ≡ 0; a component with u ≡ 0). It also shows the pipeline rejects every planted failure by its own checks. It is not a proof of general correctness, not a re-verification of any model result, and not an independent confirmation of Paper 3's mathematics (section 7 of the pre-registration).

## 10. Before Stage 1 can be closed (exit condition, section 9)

1. ChatGPT review of this record (calibration copy first), together with `CHANGES_1.1.0.md`, `CHANGES_1.2.0.md`, `CHANGES_1.3.0.md`, `CHANGES_1.4.0.md` and D-1-14 (the plant-host change it has not yet seen).
2. The owner's re-run on his PC: every digest in section 11 must match.
3. The owner's acceptance. Then Stage 0 may be pre-registered. It must include the re-derivation of model → d₀A, and the E1/E2 comparison on the model as an entry gate (R16).

## 11. Owner re-run

`repro_digest.py` must print exactly these lines (timings, tracebacks, paths and the F8 log tail are left out):

```
74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3  truth/ladder_truth.json (file bytes)
aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c  truth/ladder_truth_supplement.json (file bytes)
19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1  truth/ladder_truth_supplement2.json (file bytes)
976b7ea30fe4902de6c66d7e84ebd0cf9cc3bc7b42e5a781dc9d5539647ba763  manifest_start.json: project files + runner code hash
976b7ea30fe4902de6c66d7e84ebd0cf9cc3bc7b42e5a781dc9d5539647ba763  manifest_end.json: project files + runner code hash
1dc175c9bca977db9bc7fca87da36a53ad5d7b519ff1488d340536fa4511f5c4  calib/calib_comparison.json: verdicts
ebf90d27a45a922375209c05ee912612a88b05b78e7b321e8f998a896b7d362f  results/paths_evaluation.json
e96779a0466572442099ea8baeb250ff06d087ff92e665c2f505544a451eef9c  results/rung1.json
b725014e7d9122036aeb12eeff3444cd46dff9b458fd20c19778c610b6531c3e  results/rung2.json
7b73356758842a6aacd987c2cafd06f31e431b1bb40f7c52122283422b64b21c  results/rung3.json
46a1986cb68da6c3127853a38fb71004410eab57de9d6379f9daeedc192b6b3b  results/rung4_4a.json
a4f50b2c3775c083751cd30adc63e32d4923b4890f0974ff91cafc2d0c26aa81  results/rung4_4b.json
dd0a0aadc7c7e8a8019cff01c21a520ac9c8df52ac48e3c034c9609ecfc87637  results/rung4_4c.json
37dea017b7fe896d76f78f96d450fc5bf36686361fe4f36575362146e2585186  results/rung4_4d.json
969ca72fb49f3104e330c540be7597dc1b648959385ea7419e04f484b5db7f72  results/rung4_4e.json
47511bc8deff485e3351933fb8154bd5dbad1787f266dd0160b0de7deed982bd  results/rung4_4f.json
5284f5c991cd264e28694c55f2ed417f8e2616ef0161729ad64d952afcdbbd09  results/rung4_4g.json
1c31340bad9a4ac30ee5f8b634249b9450b5dc47797353330696e928aa509acd  results/rung4_4h.json
fb5df7da8243b23122927c1719ed8c615e6fc64ad357c57b8737d3715c5f03ea  results/rung4_evaluation.json
3ab93272d9fa70087b901109608344bfa4ecc16cda9fc1cb02e87ef0c34982c1  results/rung5_F1_4a.json
5caf94ec25cf58f0287fa6381bd9e8abfd0d1e0874fa37052b5d0a43c3ed6946  results/rung5_F2_4e.json
8509a003523b23525bf5f826947568337d33266759be0dbee8e697341482cf28  results/rung5_F3_4b.json
7efad58db6b51c9b51693aa703df0718c144b5b5bcd239ff3718a007d7c848f3  results/rung5_F3_4c.json
70f87bdb0e3eaca9845780b42ce01b7e44686c7e4cc93cc0441fbf7f355ed9b8  results/rung5_F4_4c.json
9a8d04ca6220426686b615b2dcda6927b823c75b1195a6882845aaf52f718582  results/rung5_F5_4b.json
d4c71ced458b9970f9fafd1dc0a157e4372c43483b760ca16541747dc8f1ba5b  results/rung5_F6_F8.json
a7b8ca4db39a613a8fc7f60ae85e96afd264fa288b2acea26ef21ac1bd9110b0  results/rung5_evaluation.json
43fabce51798dffefd1dd43eaba451c175b43114836cefbc560896dcd4898eb5  results/sharp_evaluation.json
f732697cac63160c9dce11b99adc4713a9ed7261f2e2b5833c8657284a57cdcc  ALL (combined)
```

## 12. Deviations

D-1-1 to D-1-26 are in `Stage1_ladder_r6/DEVIATIONS_STAGE1.md`. New for run 6: D-1-26 (void first attempt: documentation edited during the run, caught by the manifest check; full re-run), D-1-23 (any-path measurements, the k law and truth supplement 2; findings, not STOP conditions), D-1-24 (the law's scope, simple crossings only, fixed before the official run after a truth-side development check; disclosed), D-1-25 (development runs; no defect). From run 5: D-1-22 (post-hoc: exact rational critical τ in the topology output; full re-run). From run 4: D-1-19 (the sharper measurements and their truth supplement; mismatches reported as findings), D-1-20 (pictures), D-1-21 (development runs; one harness defect fixed before the run). From run 3: D-1-14 (F2 → 4e, F4 → 4c; owner-ratified, ChatGPT check pending), D-1-15 (runner 1.2.0: whole-component typing, statements per component, −r types; 4h's COMPLETE accepted only with a whole-line 5J₁ statement), D-1-16 (fuller certificates; issuance requires E1 = E2 at ±r), D-1-17 (the −r check reported as findings, not a STOP), and D-1-18 (development runs on non-ladder families; no defect found). Two corrections from run 2 still apply: in D-1-13 the void attempt ran 09:34–10:03 CT, and the driver's calibration log line says "(unchanged runner copy)" although the copy is the versioned runner.

## 13. Files

- Runner: GEN43_P3_STAGE_1_R6_RUNNER (`Stage1_ladder_r6/`: runner 1.4.0, ladder_lib (ladder.py and ctx_synth byte-identical to run 1; supplement.py extended with supplement 2; pictures.py with the k-law figure), truth_check byte-identical, driver 1.4.0, compare_ladder, README, DEVIATIONS; `Stage1_tools/`).
- Outputs: GEN43_P3_STAGE_1_R6_OUTPUTS (`out_stage1_r6/` including `figures/`; void attempt `out_stage1_r6_attempt1/`; run-5 baseline `out_stage1_r5/`; `dev_baseline_r6/`).
- Appendix: GEN43_P3_STAGE_1_R6_TYPED_POINTS (every typed point's full certificate, and k on all three paths with m_g, m_F and the leading rank).
- Pictures: GEN43_P3_STAGE_1_R6_PICTURE_OVERVIEW.png and GEN43_P3_STAGE_1_R6_PICTURE_K_LAW.png (per family inside the outputs zip).

