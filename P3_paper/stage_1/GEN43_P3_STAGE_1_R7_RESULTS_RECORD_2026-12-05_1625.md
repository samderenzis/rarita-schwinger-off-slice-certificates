# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): results record, run 7 (runner 1.5.0)

- **Recorded:** 2026-12-05, about 16:25 CT, by Claude (builder). Run 15:50–16:20 CT on Claude's machine (Linux-6.18.44-fc-v1252-x86_64-with-glibc2.39, CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0).
- **Pre-registration:** v4, GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md (ChatGPT ACCEPT, round 4). Owner go-ahead 08:04 CT. First run: FAIL, STOP at rung 4 (GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md). Owner instruction 09:22 CT: "Refactor and run again fixed". Run 2 (runner 1.1.0): INCOMPLETE (GEN43_P3_STAGE_1_R2_RESULTS_RECORD_2026-12-05_1036.md). Owner instruction 10:40 CT: "Enhance the system logic so it obtains even sharper detail and rerun", with four options chosen: type whole curve pieces, classify the −r branch, fuller certificates, fix the F2/F4 gap. Run 3 (runner 1.2.0): PASS pending review (GEN43_P3_STAGE_1_R3_RESULTS_RECORD_2026-12-05_1115.md). Owner instruction 12:14 CT: "Examine online and find out what similar data other programs collect that can help enhance our pictures even further … Then rerun and refactor." Run 4 (runner 1.3.0): every check passed, but one supplementary comparison (4g's critical τ) was imprecise (D-1-22; kept in `out_stage1_r4/`). Run 5 (runner 1.3.1): PASS pending review (GEN43_P3_STAGE_1_R5_RESULTS_RECORD_2026-12-05_1320.md). Owner instruction: "continue deep diving … extrapolating theoretically what should give us a better picture and sharper details … Refactor it based on what you find and then rerun." A first attempt of run 6 stopped at the end-of-run manifest check because Claude edited two documentation files during the run; it is void (D-1-26, kept as `out_stage1_r6_attempt1/`). Run 6 (runner 1.4.0, full re-run): PASS pending review (GEN43_P3_STAGE_1_R6_RESULTS_RECORD_2026-12-05_1540.md). Owner instruction 15:41 CT: "examine our weakest data and refer to online sources to see what's available, then upgrade this to enhance those areas … Refactor after you do this." This record is run 7, a full run with runner 1.5.0.
- **Runner:** 1.5.0, code hash `ccbaf9d9587c68f3e4b4e5c1bd787abb70b61c0e12bb9eb03b1d5a760df6fe78`: runner 1.4.0 (`b415a7ac…2c35`) plus k on whole curve pieces, k at the algebraic u = 0 points and a diagonal path (section 1C). Only `c26/sharp.py` changed. All earlier runners are kept unchanged.
- **Review:** AI only. No human expert has reviewed this work. None of runners 1.1.0–1.5.0, the plant-host change D-1-14 or this record has been reviewed by ChatGPT yet: the owner instructed each run before review.
- **Owner re-run:** not yet done (section 11).

## Outcome: **PASS on this run**, pending the reviews in section 10

Every step ran in the pre-registered order and passed. The calibration suites reproduced all 52 frozen verdicts with runner 1.5.0, and the truth file is identical to runs 1–6. Rungs 1–3 passed. Rung 4 passed: all eight families COMPLETE, SAFETY in all eight, CAPABILITY in 4a, 4b, 4c, 4e and 4g. In rung 5 **every plant was caught by its required part** (F1–F8, F3 on both hosts, F2 and F4 on their new hosts). The sharper measurements of runs 4–7 agree with their independent truth supplements in every family.

Under section 7 this is a PASS of the validation run. It rests on three changes that ChatGPT has not yet checked: the engine fix (runner 1.1.0), the enhancements (runner 1.2.0), and the move of F2 and F4 to new hosts (D-1-14), which the pre-registration requires to be checked before the affected rung runs. Stage 1 is **finished** only when section 9's exit condition is met: the review of this record (calibration copy first), the owner's re-run reproducing every digest, and the owner's acceptance. Until then Stage 0 may not start, and the stop rule still applies to the C26/S1/S2 results.

## 1C. New in run 7: the weakest data, upgraded

**Where the data was weakest after run 6** (`CHANGES_1.5.0.md`):

1. 4c's two u = 0 points, the most important points on the ladder, had no k and no law check, because their coordinates are irrational (±1/√2).
2. k existed only at sample points on eight fixed τ lines; nothing was stated for a curve piece as a whole.
3. The direction check ran on only 63 of 109 points: it skipped all of 4d (moving τ never leaves those curves) and all of 4f (no direction has m_g = 1 on a doubled curve).

**What the literature offers.** Local Smith forms analyse a polynomial matrix one prime factor at a time (Wilkening and Yu). Here a prime is a curve component c, and the valuation of the projector along c is k at the generic point of that whole piece. The same valuation works over a number field K = Q(√2), which reaches the irrational points exactly. Newton-diagram (Lidskii–Vishik–Lyusternik) theory is the general tool for non-simple points; it was not built, because the ladder has one such point and a simpler branch rule can be checked there instead.

Truth supplement 3 digest: `d1b084bc3b2935580c9d71824ee912b3b3f2eea42cda93118a2a7d2ab70fbcde` (SymPy only; logged after supplements 1 and 2, before any pipeline call; re-checked before every result).

| Check | Result |
|---|---|
| Whole-component k (+r and −r) equal to supplement 3 | 26/26 |
| Generic k law on each component, k = max(0, mult − m_F) | 12/12 |
| 4c's algebraic u = 0 points (k, leading rank, law, −r) equal to supplement 3 | 2/2 (law 2/2) |
| Diagonal path equal to supplement 3 | 109/109 |
| Direction independence over all transversal paths (θ, τ, diagonal) | 109/109 |
| Leading-rank rule on the diagonal path | 46/46 |
| Sampled points whose k equals their component's k | 107/108 (exceptions 1, each explained by the pointwise law: 1/1) |
| Node: k equals the largest k of its branches | 1/1 |

| Family | Each curve piece: k (+r) — law mult − m_F → k | −r | Algebraic points | Exceptions (θ, τ): k vs piece |
|---|---|---|---|---|
| 4a | -tau + theta = 0: k = 1 — 1 − 0 → 1 | 0 | – | none |
| 4b | -tau + theta = 0: k = 1 — 1 − 0 → 1 | 0 | – | (1/2, 1/2): 0 vs 1 (m_F at the point 1, on the piece 0) |
| 4c | -tau + theta = 0: k = 1 — 1 − 0 → 1 | 0 | 5J1 at the real roots of ['-1', '0', '2'] (θ₀ = ['0', '1'] in K): k = 0, leading rank 4, law 1 − 1 → 0; −r k = 0 | none |
| 4d | theta - 3/4 = 0: k = 1 — 1 − 0 → 1; theta - 1/4 = 0: k = 1 — 1 − 0 → 1; theta + 1/4 = 0: k = 1 — 1 − 0 → 1; theta + 3/4 = 0: k = 1 — 1 − 0 → 1 | 0, 0, 0, 0 | – | none |
| 4e | -tau + theta = 0: k = 1 — 1 − 0 → 1; tau + theta = 0: k = 1 — 1 − 0 → 1 | 0, 0 | – | none |
| 4f | -tau + theta = 0: k = 2 — 2 − 0 → 2 | 0 | – | none |
| 4g | -tau + theta = 0: k = 1 — 1 − 0 → 1; theta - 1/3 = 0: excluded (d₀ = 0) | 0, 0 | – | none |
| 4h | -tau + theta = 0: k = 0 — 1 − inf → 0 | 0 | – | none |

**What it shows.** k is now known for every curve piece as a whole, not just at samples. Each piece's value is fixed by the law at the generic level: an ordinary piece has k = 1 (1 − 0); 4f's doubled piece has k = 2 (2 − 0); 4h's line has k = 0 because every condition vanishes on it (m_F = inf). The sampled points agree with their piece except at the u = 0 points, where the coupling vanishes one order faster than on the rest of the piece. There k drops to 0, and the pointwise law accounts for this. The same happens at 4c's irrational u = 0 points, now measured exactly over Q(√2): k = 0 with leading rank 4 (bounded projector), law 1 − 1 → 0. On this ladder, the special points the engine looks for are exactly the points where k drops below its piece's value (factor [−1, 0, 2] is 2τ² − 1; θ₀ = [0, 1] means θ₀ = τ). At 4e's node, k = 1 is the larger of its two branches' values. This is one data point, recorded as an observation, not a rule. The −r projector stays bounded on every piece.

**Nothing else moved.** With the new fields (`sharp_whole`; the diagonal path, 3-path check and component list inside `sharp_paths`) removed, every result file of run 7 has the same reproducibility digest as run 6's (checked after the run). Supplements 1 and 2 are byte-identical to run 6's.

**Picture.** `figures/k_whole_curve.png` shows each family's pieces with their k, the algebraic points and the exceptions.

## 1B. From run 6: the k law, a second direction, the leading coefficient and the −r branch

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
| Runner 1.4.0 code hash | `ccbaf9d9587c68f3e4b4e5c1bd787abb70b61c0e12bb9eb03b1d5a760df6fe78` |
| Manifest, project files (start = end) | 435; differences 0. The 324 modules first seen at the end are mostly SymPy and matplotlib submodules loaded lazily during the run, plus the runner's `gen43_s2.py`, which the manifest imports after taking its module list in order to read the code hash (it is also in the project-file list, unchanged) |
| Run log SHA-256 (hash-chained, append-only) | `d9178ec15199f5554fe9805e7dfbeb096882d54b6cd41c63e63c939cf2557804` |
| Earlier runs (kept) | run 1 (runner 1.0.0): FAIL; run 2 (runner 1.1.0): INCOMPLETE; void attempt of run 2 (D-1-13); run 3 (runner 1.2.0): PASS pending review; run 4 (runner 1.3.0): PASS, one imprecise supplementary output (D-1-22); run 5 (runner 1.3.1): PASS pending review; void first attempt of run 6 (D-1-26); run 6 (runner 1.4.0): PASS pending review |
| Truth supplement 1 / supplement 2 | `aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c` (as in run 5: identical) / `19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1` (as in run 6: identical) |
| Truth supplement 3 | `d1b084bc3b2935580c9d71824ee912b3b3f2eea42cda93118a2a7d2ab70fbcde` |

| Step | Result |
|---|---|
| 1 manifest at start | PASSED |
| 2 calibration suites (runner 1.5.0) | PASSED: 52 verdicts compared, 0 changed |
| 3 truth file, `truth_check.py`, truth supplements 1, 2 and 3 | PASSED, 0 disagreements; by-construction checks hold; P² = P on every supplement-2 and supplement-3 projector |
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

The S1 witness row includes its frozen `l5_digest` and `evidence_digest`: both are reproduced exactly by runner 1.5.0. So the code path the model's points take is unchanged.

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

## 8. Comparison of the seven runs

| Step | Run 1 (1.0.0) | Run 2 (1.1.0) | Run 3 (1.2.0) | Run 4 (1.3.0) | Run 5 (1.3.1) | Run 6 (1.4.0) | Run 7 (1.5.0) |
|---|---|---|---|---|---|---|---|
| Calibration | 52/52 unchanged | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 |
| Truth digest | 74be95e5… | same | same | same | same | same | same |
| Rungs 1–3 | PASS | PASS | PASS | PASS | PASS | PASS | PASS (identical repro digests in all seven runs) |
| Rung 4 | STOP | PASS (4h INCONCLUSIVE) | PASS (8 COMPLETE) | PASS + k, topology (4g imprecise) | PASS + k, topology | PASS + k law, 2 directions, leading rank, −r | PASS + k per curve piece, k at algebraic points, 3 directions |
| Rung 5 | refused | 7 caught, 2 NOT TESTABLE | 9 caught | 9 caught | 9 caught | 9 caught | 9 caught |
| Outcome | FAIL | INCOMPLETE | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS (pending review) |

## 9. What this PASS means

It is evidence, on the pre-registered synthetic and planted-failure cases only, that the exact pipeline (runner 1.2.0, with its checkers T5a and T5b and the issuance checks) recovers the known answers, including the cases that never occurred in real data (a whole-curve search that finds a u = 0 point, rational or algebraic; intersecting, repeated and parallel crossing components; a component with d₀ ≡ 0; a component with u ≡ 0). It also shows the pipeline rejects every planted failure by its own checks. It is not a proof of general correctness, not a re-verification of any model result, and not an independent confirmation of Paper 3's mathematics (section 7 of the pre-registration).

## 10. Before Stage 1 can be closed (exit condition, section 9)

1. ChatGPT review of this record (calibration copy first), together with `CHANGES_1.1.0.md`, `CHANGES_1.2.0.md`, `CHANGES_1.3.0.md`, `CHANGES_1.4.0.md`, `CHANGES_1.5.0.md` and D-1-14 (the plant-host change it has not yet seen).
2. The owner's re-run on his PC: every digest in section 11 must match.
3. The owner's acceptance. Then Stage 0 may be pre-registered. It must include the re-derivation of model → d₀A, and the E1/E2 comparison on the model as an entry gate (R16).

## 11. Owner re-run

`repro_digest.py` must print exactly these lines (timings, tracebacks, paths and the F8 log tail are left out):

```
74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3  truth/ladder_truth.json (file bytes)
aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c  truth/ladder_truth_supplement.json (file bytes)
19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1  truth/ladder_truth_supplement2.json (file bytes)
b8cf8e388cb9223ba290335704eec48b24724a6c159153f3b236117aa95f1eaf  manifest_start.json: project files + runner code hash
b8cf8e388cb9223ba290335704eec48b24724a6c159153f3b236117aa95f1eaf  manifest_end.json: project files + runner code hash
1dc175c9bca977db9bc7fca87da36a53ad5d7b519ff1488d340536fa4511f5c4  calib/calib_comparison.json: verdicts
ebf90d27a45a922375209c05ee912612a88b05b78e7b321e8f998a896b7d362f  results/paths_evaluation.json
e96779a0466572442099ea8baeb250ff06d087ff92e665c2f505544a451eef9c  results/rung1.json
b725014e7d9122036aeb12eeff3444cd46dff9b458fd20c19778c610b6531c3e  results/rung2.json
7b73356758842a6aacd987c2cafd06f31e431b1bb40f7c52122283422b64b21c  results/rung3.json
745b712aae92b462c5c64d47ac2b09fde73e2c126e284e0c8486a31a64efefb7  results/rung4_4a.json
e8776482688c5a98b188410f09bf13b53cace92e7d2979267b4abfe6bc53728b  results/rung4_4b.json
c13f409fe90945554503d9356779c89c5a2183d8ab5306bdeb684ce696a84997  results/rung4_4c.json
ea00e03c0b66851f596222947bf4c496bfb5cb3030ee3328e339e026a6090555  results/rung4_4d.json
5802f3ea40667315a1159ff898315eb8d15066595a492604a51e6bca7789ffd7  results/rung4_4e.json
48acba5ff1905f05636c8d4f76cf29bd4c81f03f926bf8be8cadcbc498755dcb  results/rung4_4f.json
a2aa02ca67f0345528d9f359c2f682ad2114ef44bf4625b461f0b3dddfc9b755  results/rung4_4g.json
a86339c25d62edd69ca4e8c1739b55f069fb936682bd6b6b73227f6ab2c934bb  results/rung4_4h.json
fb5df7da8243b23122927c1719ed8c615e6fc64ad357c57b8737d3715c5f03ea  results/rung4_evaluation.json
b7d1772d04626c4cc6847c6212c35f8d1685a0571502f0e33d6d65c4c0a7913d  results/rung5_F1_4a.json
00be2ea767aaa56b02e50c1f616cd2dbf938abb67110d837e528716939c918e6  results/rung5_F2_4e.json
18fa61232ba5aa5a01f3db188fb7fa8c76b356b89f0b8389c3f316251cf9b804  results/rung5_F3_4b.json
e98a52e7ab5dfb76901ef59a3d229c4d9b9f0ab0d768792a2bf416bd31a3fef6  results/rung5_F3_4c.json
36ea02eef2dcb523f0a030f0711a0a6a6cab6193ffa8f6b01acced4bae150797  results/rung5_F4_4c.json
d9ac291858bc6e99b4037018c981b7d2bc13237345bd08530318690d5ad27134  results/rung5_F5_4b.json
d4c71ced458b9970f9fafd1dc0a157e4372c43483b760ca16541747dc8f1ba5b  results/rung5_F6_F8.json
a7b8ca4db39a613a8fc7f60ae85e96afd264fa288b2acea26ef21ac1bd9110b0  results/rung5_evaluation.json
43fabce51798dffefd1dd43eaba451c175b43114836cefbc560896dcd4898eb5  results/sharp_evaluation.json
9e81efacf8c40522384f178797840c7337ecb29c72ef087442f384e3fe5eaf27  results/whole_evaluation.json
ee1917835f10360416aec291ad2a59d6f08f723f584b2e1143b91918a4f203c7  ALL (combined)
```

## 12. Deviations

D-1-1 to D-1-29 are in `Stage1_ladder_r7/DEVIATIONS_STAGE1.md`. New for run 7: D-1-27 (whole-component k, algebraic points, diagonal path and truth supplement 3; findings, not STOP conditions), D-1-28 (the 3-path direction rule "least m_g", chosen after a truth-side check showed m_g = 1 covers nothing on 4f; disclosed), D-1-29 (development runs; no defect). From run 6: D-1-26 (void first attempt: documentation edited during the run, caught by the manifest check; full re-run), D-1-23 (any-path measurements, the k law and truth supplement 2; findings, not STOP conditions), D-1-24 (the law's scope, simple crossings only, fixed before the official run after a truth-side development check; disclosed), D-1-25 (development runs; no defect). From run 5: D-1-22 (post-hoc: exact rational critical τ in the topology output; full re-run). From run 4: D-1-19 (the sharper measurements and their truth supplement; mismatches reported as findings), D-1-20 (pictures), D-1-21 (development runs; one harness defect fixed before the run). From run 3: D-1-14 (F2 → 4e, F4 → 4c; owner-ratified, ChatGPT check pending), D-1-15 (runner 1.2.0: whole-component typing, statements per component, −r types; 4h's COMPLETE accepted only with a whole-line 5J₁ statement), D-1-16 (fuller certificates; issuance requires E1 = E2 at ±r), D-1-17 (the −r check reported as findings, not a STOP), and D-1-18 (development runs on non-ladder families; no defect found). Two corrections from run 2 still apply: in D-1-13 the void attempt ran 09:34–10:03 CT, and the driver's calibration log line says "(unchanged runner copy)" although the copy is the versioned runner.

## 13. Files

- Runner: GEN43_P3_STAGE_1_R7_RUNNER (`Stage1_ladder_r7/`: runner 1.5.0, ladder_lib (ladder.py and ctx_synth byte-identical to run 1; supplement.py extended with supplement 3; pictures.py with the whole-curve figure), truth_check byte-identical, driver 1.5.0, compare_ladder, README, DEVIATIONS; `Stage1_tools/`).
- Outputs: GEN43_P3_STAGE_1_R7_OUTPUTS (`out_stage1_r7/` including `figures/`; run-6 baseline `out_stage1_r6/`; `dev_baseline_r7/`).
- Appendix: GEN43_P3_STAGE_1_R7_TYPED_POINTS (every typed point's full certificate; k on the θ, τ and diagonal paths and on −r, with m_g, m_F and the leading rank).
- Pictures: GEN43_P3_STAGE_1_R7_PICTURE_OVERVIEW.png, ..._K_LAW.png and ..._K_WHOLE_CURVE.png (per family inside the outputs zip).

