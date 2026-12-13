# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): results record, run 10 (runner 1.7.0, Amendment A-1)

- **Revision 1 (2026-12-06, 12:00 CT):** wording only, per ChatGPT's run-10 review (ACCEPT WITH CHANGES, one required change): the host audit in section 1F is no longer attributed to ChatGPT, and the run-9/run-10 manifest comparison is listed file by file. No run, result or digest changed.
- **Recorded:** 2026-12-06, about 11:50 CT, by Claude (builder). Run 11:04–11:40 CT on Claude's machine (Linux-6.18.44-fc-v1252-x86_64-with-glibc2.39, CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0).
- **Pre-registration:** v4, GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md (ChatGPT ACCEPT, round 4). Owner go-ahead 08:04 CT. First run: FAIL, STOP at rung 4 (GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md). Owner instruction 09:22 CT: "Refactor and run again fixed". Run 2 (runner 1.1.0): INCOMPLETE (GEN43_P3_STAGE_1_R2_RESULTS_RECORD_2026-12-05_1036.md). Owner instruction 10:40 CT: "Enhance the system logic so it obtains even sharper detail and rerun", with four options chosen: type whole curve pieces, classify the −r branch, fuller certificates, fix the F2/F4 gap. Run 3 (runner 1.2.0): PASS pending review (GEN43_P3_STAGE_1_R3_RESULTS_RECORD_2026-12-05_1115.md). Owner instruction 12:14 CT: "Examine online and find out what similar data other programs collect that can help enhance our pictures even further … Then rerun and refactor." Run 4 (runner 1.3.0): every check passed, but one supplementary comparison (4g's critical τ) was imprecise (D-1-22; kept in `out_stage1_r4/`). Run 5 (runner 1.3.1): PASS pending review (GEN43_P3_STAGE_1_R5_RESULTS_RECORD_2026-12-05_1320.md). Owner instruction: "continue deep diving … extrapolating theoretically what should give us a better picture and sharper details … Refactor it based on what you find and then rerun." A first attempt of run 6 stopped at the end-of-run manifest check because Claude edited two documentation files during the run; it is void (D-1-26, kept as `out_stage1_r6_attempt1/`). Run 6 (runner 1.4.0, full re-run): PASS pending review (GEN43_P3_STAGE_1_R6_RESULTS_RECORD_2026-12-05_1540.md). Owner instruction 15:41 CT: "examine our weakest data and refer to online sources to see what's available, then upgrade this to enhance those areas … Refactor after you do this." Run 7 (runner 1.5.0): PASS pending review (GEN43_P3_STAGE_1_R7_RESULTS_RECORD_2026-12-05_1625.md), reproduced exactly by the owner (all 30 digest lines). Owner instruction 19:34 CT: "examine the weaker areas of this and possible expansions, review online sources, see what we can learn. Then upgrade and rerun." Run 8 (runner 1.6.0): PASS pending review (GEN43_P3_STAGE_1_R8_RESULTS_RECORD_2026-12-05_2030.md). Owner instruction 20:31 CT: "Examine this carefully, determine where the data can be expanded and where it can be refined, then upgrade and rerun it." Run 9 (runner 1.7.0): PASS pending review (GEN43_P3_STAGE_1_R9_RESULTS_RECORD_2026-12-05_2120.md). ChatGPT reviewed run 9 on 2026-12-06: ACCEPT WITH CHANGES, 9 required changes, all 3 planted calibration errors found (D-1-38). Amendment A-1 (plant hosts) was checked by ChatGPT (ACCEPT) and ratified by the owner at 11:03 CT, prospectively for run 10 onward (D-1-39). This record is run 10: a full run with runner 1.7.0 and no engine or driver code change (D-1-40), made to satisfy A-1 and to carry the review's corrections.
- **Runner:** 1.7.0, code hash `5e00712c34e3916cdca8f32197a538fa649d61b845210f3174646dcb895dc52f`, byte-identical to run 9, as is the driver `gen43_ladder.py`. The validation engine judged by the pre-registered criteria is the E2 handling introduced in runner 1.1.0–1.2.0 (component-wise E2, whole-component typing, checkers T5a and T5b, issuance checks). Runners 1.3.0–1.7.0 added only supplementary measurements, which are compared with SymPy truth supplements, and driver steps; they are findings, not pass criteria.
- **Review:** AI only. No human expert has reviewed this work. ChatGPT reviewed runners 1.1.0–1.7.0 and the run-9 record (ACCEPT WITH CHANGES) and Amendment A-1 (ACCEPT). ChatGPT reviewed this run-10 record: ACCEPT WITH CHANGES (one wording change, made in revision 1; all 3 planted calibration errors found).
- **Owner re-run:** not yet done (section 11).

## Outcome: **PASS on this run**, pending the reviews in section 10

Every step ran in the pre-registered order and passed. The calibration suites reproduced all 52 frozen verdicts with runner 1.7.0, and the truth file is identical to runs 1–8. Rungs 1–3 passed. Rung 4 passed: all eight families COMPLETE, SAFETY in all eight, CAPABILITY in 4a, 4b, 4c, 4e and 4g. In rung 5 **every plant was caught by its required part** (F1–F8, F3 on both hosts, F2 and F4 on their new hosts). The sharper measurements of runs 4–9 agree with their independent truth supplements in every family.

Under section 7 this is a PASS of the validation run. It is the first run whose rung 5 complies with the pre-registration as amended: F2 and F4 ran on the hosts of Amendment A-1, which ChatGPT checked and the owner ratified before this run (section 1F). Runs 3–9 remain a protocol deviation for those two plants (D-1-14) and are not counted. Stage 1 is **finished** only when section 9's exit condition is met: the review of this record (calibration copy first), the owner's re-run reproducing every digest, and the owner's acceptance. Until then Stage 0 may not start, and the stop rule still applies to the C26/S1/S2 results.

## 1F. Run 10: Amendment A-1 and the run-9 review

**Amendment A-1** (`AMENDMENT_A1.md`, D-1-39). Plant F2 is hosted on 4e: the candidate factor τ of the double crossing at (θ, τ) = (0, 0) is deleted, and T5b must reject the deletion before any result is issued (R11). Plant F4 is hosted on 4c: one coefficient of the settlement certificate for 2τ² − 1 is altered, and T5a must catch it. Defects, catchers and the pass rule are as in v4. ChatGPT checked A-1 on 2026-12-06 (ACCEPT WITH CLARIFICATIONS, then ACCEPT). The owner ratified it at 11:03 CT, prospectively for run 10 onward. A-1 takes precedence over the original host entries left in the unchanged truth file.

**Run 10 host-execution audit** (requested by ChatGPT in its A-1 check; performed by Claude from the run's own files. ChatGPT has not inspected the driver source; the owner can check the hash against `Stage1_ladder_r10/gen43_ladder.py` in the runner zip):

- The driver's table, quoted from `Stage1_ladder_r10/gen43_ladder.py`: `RUNG5_SUB = [("F1", "4a"), ("F2", "4e"), ("F3", "4b"), ("F3", "4c"), ("F4", "4c"), ("F5", "4b")]`
- SHA-256 of that file: `9c5eded09d0881d3d428fc6e426987c954b49ae53ca279b016cff24962ad3bfc`. Manifest at start: `9c5eded09d0881d3d428fc6e426987c954b49ae53ca279b016cff24962ad3bfc`; at end: `9c5eded09d0881d3d428fc6e426987c954b49ae53ca279b016cff24962ad3bfc` (all three equal).
- F2 on 4e: CAUGHT by T5b; required part T5b: yes; issued a valid result: no.
- F4 on 4c: CAUGHT by T5a; required part T5a: yes; issued a valid result: no.

**Results versus run 9 (a verified artifact comparison).** Every result and truth file has the same reproducibility digest as run 9's (all lines other than the two manifest lines; compare `out_stage1_r9/REPRO_DIGESTS.txt` with `out_stage1_r10/REPRO_DIGESTS.txt`). File-by-file comparison of the two start manifests: added `stage1/AMENDMENT_A1.md`; removed none; changed `stage1/DEVIATIONS_STAGE1.md`, `stage1/README_RUN_STAGE1.md`, `stage1/runner_1.7.0/CHANGES_1.3.0.md`, `stage1/runner_1.7.0/CHANGES_1.4.0.md`, `stage1/runner_1.7.0/CHANGES_1.6.0.md`. Every differing file is documentation (.md), and the runner code hash is identical. So the corrections changed words, not results.

**The run-9 review's required changes** (D-1-38), all made in this record and as dated qualifications appended to `CHANGES_1.3.0.md`, `CHANGES_1.4.0.md` and `CHANGES_1.6.0.md`; no engine code changed:

1. Section 1D's totals now count only X1–X5.
2. The runner description (header and section 9) separates the validation engine from runner 1.7.0's supplementary measurements and driver steps.
3. D-1-14 is resolved prospectively by A-1 and this run.
4. **k and semisimplicity.** k = 0 at semisimple points holds for the measured approach (the θ path on the ladder), not as a pointwise equivalence. X6 has a semisimple point (5J₁) with k = 1 along the tangent. k belongs to a point *and an approach*.
5. **Status of the k law.** At a simple crossing, along a specified analytic path, k = max(0, m_g − m_F) is a strongly supported conjecture for this construction (1023 paths in 11 cells, no failure), not a theorem. A proof needs an exact local form P(ε) = N(ε)/D(ε) + H(ε) with ord D = m_g and the least valuation of N equal to m_F. The missing step is that the least numerator valuation equals the least valuation of the L5 conditions, with no cancellation in the leading pole.
6. **Leading-coefficient rank = number of Jordan chains** is a verified property of this construction, not a general theorem.
7. **Topology.** What is certified is projection-cell information: the components, the exact critical τ in (−1, 1) and the branch count in each open cell, matched with SymPy. It is not the complete global real-curve topology (critical-fibre root structure, multiplicities and branch incidences are not certified).
8. The extension families X1–X9 and the branch rule at non-simple points are findings only, never acceptance criteria.
9. **Synthetic, not the model.** Nothing in this record is a claim about the real model: not its crossing-curve geometry (that it is not all lines is an expectation), not its Kreiss condition (X6 is a synthetic counterexample to an inference, not evidence about the model), and not the 45 historical results.

## 1E. From run 9: the law tested where gap and coupling vanish together

**Where the data was thin after run 8.** Tabulating every law test by cell (m_g, m_F) showed that almost all had a coupling that does not vanish (m_F = 0): 337 in (1, 0) and 67 in (2, 0). The cells where the gap and the coupling vanish together, where the law makes its most specific predictions, were nearly empty: 3 tests in (1, 1), none in (2, 1), (2, 2), (3, 1) or (3, 2). Points that are not simple crossings had no rule. And k was measured along at most three fixed directions and the tangent.

**What was built** (`CHANGES_1.7.0.md`). (R1) A direction sweep: k with the law along six fixed directions and every tangent, at every sampled point. (R2) The law tabulated by cell. (R3) A branch rule at non-simple points (the largest, over the curve pieces through the point, of their order along the path minus their generic coupling order), checked as an observation. Four more extension families (X6–X9, not pre-registered, findings only), each built to hit an empty cell: a coupling zero crossing a parabola, a double coupling zero, and a coupling zero at a cusp, once simple and once double. Truth: supplement 5 (`3954456af4d9…`) and the extension supplement's part s5, SymPy only, written before any pipeline call.

| Cell (m_g, m_F) | Law predicts k | Paths | As predicted | k measured |
|---|---|---|---|---|
| (1, 0) | 1 | 817 | 817 | [1] |
| (1, 1) | 0 | 17 | 17 | [0] |
| (1, 2) | 0 | 8 | 8 | [0] |
| (1, inf) | 0 | 50 | 50 | [0] |
| (2, 0) | 2 | 113 | 113 | [2] |
| (2, 1) | 1 | 6 | 6 | [1] |
| (2, 2) | 0 | 6 | 6 | [0] |
| (2, inf) | 0 | 3 | 3 | [0] |
| (3, 0) | 3 | 1 | 1 | [3] |
| (3, 1) | 2 | 1 | 1 | [2] |
| (3, 2) | 1 | 1 | 1 | [1] |
| **all** | | **1023** | **1023** | |

| Check | Result |
|---|---|
| Ladder sweep paths vs supplement 5 | 654/654 (110 skipped: the path stays on its line) |
| Extension sweep paths vs the extension supplement | 489/489 |
| Extension families COMPLETE / types correct / special points found / mismatches | 9/9 / 195/195 / 8/8 / 0 |
| Branch rule at non-simple points (4e's node, X5's tacnode) | 10/10 |

Branch rule rows (family, θ, τ, direction, m_g, predicted, measured): X5 (0, 0) [0, 1]: 4, 2 → 2; X5 (0, 0) [1, -1]: 2, 1 → 1; X5 (0, 0) [1, 0]: 2, 1 → 1; X5 (0, 0) [1, 1]: 2, 1 → 1; X5 (0, 0) [1, 2]: 2, 1 → 1; X5 (0, 0) [2, 1]: 2, 1 → 1; 4e (0, 0) [0, 1]: 2, 1 → 1; 4e (0, 0) [1, 0]: 2, 1 → 1; 4e (0, 0) [1, 2]: 2, 1 → 1; 4e (0, 0) [2, 1]: 2, 1 → 1.

**What it shows.** The law now holds in every cell the families reach, including the ones it was never tested in: where the coupling vanishes once along a path whose gap closes twice, k = 1; twice and twice, k = 0; once and three times (at a cusp), k = 2; twice and three times, k = 1. The most notable case is X6: at its u = 0 points the matrix is diagonalisable (5J1), yet approached along the curve's tangent the projector blows up with k = 1. A Jordan type at a point therefore does not settle how the eigenbasis behaves nearby; k along each direction does. This bears directly on uniform diagonalisability (the Kreiss condition) in later stages. At the two non-simple points the branch rule matched every measured direction, but with only two such points it is an observation, not a law. The m_g = 3 cells rest on one path each (the cusps' tangents): they agree with the law but are thin.

**Nothing else moved.** With the new `sweep` field removed, every result file shared with run 8 has the same reproducibility digest as run 8's, except `rung4x_evaluation.json`, which now covers nine families and the sweep (checked after the run). X1–X5's own result files are unchanged apart from the new field.

**Picture.** `figures/law_coverage.png`: the law by cell.

## 1D. From run 8: curved crossing curves (the extension families)

**The weakest area after run 7.** Every curve in the pre-registered ladder is a straight line. So the engine had never seen a curved piece, a piece that does not factor into lines (which puts irrational points on every sampled τ line), a cusp or a tangential crossing, or a coupling that varies with τ. The real model's crossing curves are expected not to be all lines; that is an expectation, not a finding.

**What the literature says.** Along a line through an exceptional point, the local behaviour changes when the line is tangent to the exceptional set (the Puiseux order drops; e.g. arXiv:2306.04044). Cusps of exceptional curves are where higher-order coalescence is found (same source; arXiv:2507.15762). The engine's k law, k = max(0, m_g − m_F), makes a sharp prediction here: along a tangent the gap closes faster (m_g = contact order ≥ 2), so k should rise with the contact order. This was untested, because on a straight line a tangent path never leaves the curve.

**What was built** (`CHANGES_1.6.0.md`). Five extension families X1–X5: a parabola, an irreducible circle, a cusp, a coupling whose zero line touches the parabola (u = 0 at a point of tangency), and a tacnode (two parabolas tangent, both blocks crossing). They are not pre-registered and are findings only. Their truth is written and digest-logged before any pipeline call (EXT TRUTH `a0db9948e5b5…`), and every listed type is re-derived by SymPy (extension truth re-check (SymPy rank sequences at every listed point): PASS (25 points)). They run as `rung4x` after rung 5 and cannot change the Stage 1 outcome. New measurements: the tangent cone at every rational sampled point and k along each tangent line, and k at irrational sampled points, over Q(θ₀)(ε)(i). Truth for these: the extension supplement (`a8ab61f8f527…`) and supplement 4 for the ladder (`872ef77df1e7…`), both SymPy only.

| Check (extension families X1–X5; rows marked X1–X9 are totals over all nine) | Result |
|---|---|
| Families COMPLETE | 5/5 |
| Every issued Jordan type vs a SymPy rank sequence at the point | 103/103 |
| Special points found with their type (X4's tangential u = 0 point, X5's tacnode) | 2/2 |
| Mismatches with the extension supplement (all measurements) | 0 |
| Tangent cones / tangent paths equal to the supplement (X1–X9) | 72/72 / 72/72 |
| **k law along tangent lines** (X1–X9; contact order m_g ≥ 2 on 72 paths) | **71/71** where applicable (1 not applicable) |
| Irrational sampled points equal to the supplement (X1–X9; type, k, leading rank, law, −r) | 52/52 (26 factors; law 52/52) |
| Paths θ, τ, θ on −r / diagonal and whole pieces, vs the supplement (X1–X9) | 216/216 / 72/72, pieces 20/20 (generic law 10/10) |
| Ladder: tangent cones / irrational sampled points vs supplement 4 | 109/109 (every ladder tangent path stays on its line: 110 skipped) / 0/0 |

| Family | Outcome | Types | Special | Curve pieces: k | k along the tangent (θ, τ, direction, m_g, m_F → k_pred, measured k) — first rows |
|---|---|---|---|---|---|
| X1 | COMPLETE | 11/11 correct | 0/0 found | -tau**2 + theta = 0: k = 1 | (1/25, -1/5) along [2, -5]: 2, 0 → 2, k = 2; (0, 0) along [0, 1]: 2, 0 → 2, k = 2; (1/400, 1/20) along [1, 10]: 2, 0 → 2, k = 2 |
| X2 | COMPLETE | 27/27 correct | 0/0 found | tau**2 + theta**2 - 1/2 = 0: k = 1 | (-7/10, 1/10) along [1, 7]: 2, 0 → 2, k = 2; (7/10, 1/10) along [1, -7]: 2, 0 → 2, k = 2; (-1/2, 1/2) along [1, 1]: 2, 0 → 2, k = 2 |
| X3 | COMPLETE | 32/32 correct | 0/0 found | -tau**3 + theta**2 = 0: k = 1 | (0, 0) along [0, 1]: 3, 0 → 3, k = 3; (-1/8, 1/4) along [3, -4]: 2, 0 → 2, k = 2; (1/8, 1/4) along [3, 4]: 2, 0 → 2, k = 2 |
| X4 | COMPLETE | 10/10 correct | 1/1 found | -tau**2 + theta = 0: k = 1 | (1/25, -1/5) along [2, -5]: 2, 0 → 2, k = 2; (1/400, 1/20) along [1, 10]: 2, 0 → 2, k = 2; (1/100, 1/10) along [1, 5]: 2, 0 → 2, k = 2 |
| X5 | COMPLETE | 23/23 correct | 1/1 found | -tau**2 + theta = 0: k = 1; tau**2 + theta = 0: k = 1 | (-1/25, -1/5) along [2, 5]: 2, 0 → 2, k = 2; (1/25, -1/5) along [2, -5]: 2, 0 → 2, k = 2; (0, 0) along [0, 1]: 4, None → None, k = 2 |
| X6 | COMPLETE | 13/13 correct | 2/2 found | -tau**2 + theta = 0: k = 1 | (1/4, -1/2) along [1, -1]: 2, 1 → 1, k = 1; (1/25, -1/5) along [2, -5]: 2, 0 → 2, k = 2; (1/400, 1/20) along [1, 10]: 2, 0 → 2, k = 2 |
| X7 | COMPLETE | 13/13 correct | 2/2 found | -tau**2 + theta = 0: k = 1 | (1/4, -1/2) along [1, -1]: 2, 2 → 0, k = 0; (1/25, -1/5) along [2, -5]: 2, 0 → 2, k = 2; (1/400, 1/20) along [1, 10]: 2, 0 → 2, k = 2 |
| X8 | COMPLETE | 33/33 correct | 1/1 found | -tau**3 + theta**2 = 0: k = 1 | (0, 0) along [0, 1]: 3, 1 → 2, k = 2; (-1/8, 1/4) along [3, -4]: 2, 0 → 2, k = 2; (1/8, 1/4) along [3, 4]: 2, 0 → 2, k = 2 |
| X9 | COMPLETE | 33/33 correct | 1/1 found | -tau**3 + theta**2 = 0: k = 1 | (0, 0) along [0, 1]: 3, 2 → 1, k = 1; (-1/8, 1/4) along [3, -4]: 2, 0 → 2, k = 2; (1/8, 1/4) along [3, 4]: 2, 0 → 2, k = 2 |

**What it shows.**

- **The engine handles curved curves.** Every type it issued on the curved families is right, including at irrational points, at the cusp and at the tacnode, and it found both special points.
- **The k law survives a much harder test.** On the straight-line ladder, m_g above 1 came only from a doubled factor (4f). Along the tangent of a curved piece the contact order is 2, and k = 2. Along the tangent at the cusp it is 3, and k = 3. In every applicable case k = m_g − m_F, now with m_g coming from geometry rather than from a doubled factor. So k is not direction-independent in general: it is the same for every transversal direction (sections 1B and 1C), and along a tangent it equals the contact order minus the coupling order.
- **At X4's tangential u = 0 point**, moving along the tangent stays on the line p = 0, so the coupling vanishes identically (m_F = inf) and k = 0, as the law says.
- **At the tacnode** (both blocks crossing, 2J₂⊕2J₁), the law does not apply; the measured k along the common tangent is reported as is.

**Nothing else moved (run 8 vs run 7).** With the new fields removed, every result file shared with run 7 had the same reproducibility digest; supplements 1–3 were byte-identical. Run 9 vs run 8: see section 1E.

**Picture.** `figures/ext_families.png`: each curved family with k across the curve (colour) and k along the tangent (t2, t3).

## 1C. From run 7: the weakest data, upgraded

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

**The theory.** Near a simple crossing the two merging eigenvectors mix with an amplitude (coupling) / (gap). The gap closes at the order m_g of g along the path. The coupling that keeps the eigenvalue semisimple is the L5 conditions, which vanish at the order m_F. So the projector should blow up with pole order **k = max(0, m_g − m_F)**. If that is right, two more things follow: at a smooth point every transversal direction gives the same k, and the leading Laurent coefficient P₋ₖ (a basis-free matrix) has rank equal to the number of Jordan chains that form (a verified property of this construction, not a general theorem; section 1F). All of this is tested here (`CHANGES_1.4.0.md`, D-1-23 and D-1-24).

Truth supplement 2 digest: `19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1` (SymPy only; logged after supplement 1 and before any pipeline call; re-checked before every result).

| Check | Result |
|---|---|
| Path measurements equal to supplement 2 (k, leading rank, m_g, m_F, k_pred, P² = P; 3 paths per point) | 327/327 |
| k law k = max(0, m_g − m_F), at simple crossings (both +r paths) | 180/180 (2 path measurements at a point that is not a simple crossing: law not applicable) |
| Direction independence (θ moves vs τ moves, where both are transversal) | 63/63 |
| Leading-coefficient rank = number of Jordan chains (where k ≥ 1; this construction) | 162/162 |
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
| Runner 1.4.0 code hash | `5e00712c34e3916cdca8f32197a538fa649d61b845210f3174646dcb895dc52f` |
| Manifest, project files (start = end) | 439; differences 0. The 335 modules first seen at the end are mostly SymPy and matplotlib submodules loaded lazily during the run, plus the runner's `gen43_s2.py`, which the manifest imports after taking its module list in order to read the code hash (it is also in the project-file list, unchanged) |
| Run log SHA-256 (hash-chained, append-only) | `dc09f4ffd5b31d8a5d89fbea62f8ddaec3d9b8a05a7bb8486bdeda64cd87e5ef` |
| Earlier runs (kept) | run 1 (runner 1.0.0): FAIL; run 2 (runner 1.1.0): INCOMPLETE; void attempt of run 2 (D-1-13); run 3 (runner 1.2.0): PASS pending review; run 4 (runner 1.3.0): PASS, one imprecise supplementary output (D-1-22); run 5 (runner 1.3.1): PASS pending review; void first attempt of run 6 (D-1-26); run 6 (runner 1.4.0): PASS pending review; run 7 (runner 1.5.0): PASS pending review, reproduced by the owner; run 8 (runner 1.6.0): PASS pending review |
| Truth supplement 1 / supplement 2 | `aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c` (as in run 5: identical) / `19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1` (as in run 6: identical) |
| Truth supplement 3 | `d1b084bc3b2935580c9d71824ee912b3b3f2eea42cda93118a2a7d2ab70fbcde` (as in run 7: identical) |
| Extension truth / extension supplement (X1–X9) / supplement 4 / supplement 5 | `a0db9948e5b53a2101140de0294559287151fc9ed2a0a1d842220f2b1b779379` / `a8ab61f8f5270dea62965a39bd50ab5c97c5bfe8e3e96bd23f5ff09c99a2b357` / `872ef77df1e7f36b13e4ec66fbccbaf8ef7650acf760575145ef3f41ae7acf18` / `3954456af4d9cdf5481bec507e5e6e13e3a59fb3cc09170f798f7b400b073039` |

| Step | Result |
|---|---|
| 1 manifest at start | PASSED |
| 2 calibration suites (runner 1.7.0) | PASSED: 52 verdicts compared, 0 changed |
| 3 truth file, `truth_check.py`, truth supplements 1–5, extension truth and supplement | PASSED, 0 disagreements; extension types re-derived by SymPy; P² = P on every supplement projector |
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

The S1 witness row includes its frozen `l5_digest` and `evidence_digest`: both are reproduced exactly by runner 1.7.0. So the code path the model's points take is unchanged.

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
| R3-2 | The run-2 gap (F2 and F4 NOT TESTABLE on 4a) is closed by moving the hosts, now under Amendment A-1 (checked and ratified before this run); both plants were caught by their required parts (F2 by T5b on 4e, F4 by T5a on 4c). Runs 3–9 used these hosts before the check (D-1-14) and are not counted. | resolved under A-1 (run 10) |
| R3-3 | 4h is now classified on its whole line (5J₁) instead of INCONCLUSIVE. | new capability |
| R3-4 | Every −r certificate matches the construction (112 point certificates from both engines and 1 algebraic one; 0 mismatches). | information (−r is not a pass criterion) |
| R3-5 | Rung 3 route E2 NOT TESTABLE (R16: mandatory Stage 0 entry gate). | as pre-registered |

**Scope.** This is evidence on the specified synthetic and planted-failure cases only. It is not a proof of general correctness, not a re-verification of any model result (the 45 COMPLETE points were not re-run), and not an independent confirmation of Paper 3's mathematics. The new E2 path, the whole-component statement and the −r certificates have been exercised only on these synthetic families. The calibration's model hosts took the old path, with unchanged digests. For the 45 COMPLETE points, the 1.0.0 job logs show conditions in all four rows, and COMPLETE implies no resultant vanished, so neither switch condition was met there (an observation from the logs; those points were not re-run). The frozen S2 point b2 = 1 (INCONCLUSIVE in 1.0.0) would take the new path if re-run; that belongs to Stage 2.

## 8. Comparison of the ten runs

| Step | Run 1 (1.0.0) | Run 2 (1.1.0) | Run 3 (1.2.0) | Run 4 (1.3.0) | Run 5 (1.3.1) | Run 6 (1.4.0) | Run 7 (1.5.0) | Run 8 (1.6.0) | Run 9 (1.7.0) | Run 10 (1.7.0, A-1) |
|---|---|---|---|---|---|---|---|---|---|---|
| Calibration | 52/52 unchanged | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 | 52/52 |
| Truth digest | 74be95e5… | same | same | same | same | same | same | same | same | same |
| Rungs 1–3 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS (identical repro digests in all ten runs) |
| Rung 4 | STOP | PASS (4h INCONCLUSIVE) | PASS (8 COMPLETE) | PASS + k, topology (4g imprecise) | PASS + k, topology | PASS + k law, 2 directions, leading rank, −r | PASS + k per curve piece, k at algebraic points, 3 directions | PASS + tangent cones, irrational sampled points | PASS + direction sweep, law by cell, branch rule | PASS (as run 9) |
| Rung 5 | refused | 7 caught, 2 NOT TESTABLE | 9 caught (D-1-14) | 9 caught (D-1-14) | 9 caught (D-1-14) | 9 caught (D-1-14) | 9 caught (D-1-14) | 9 caught (D-1-14) | 9 caught (D-1-14) | 9 caught, compliant under A-1 |
| Extension (findings) | – | – | – | – | – | – | – | X1–X5, section 1D | X1–X9, sections 1D–1E | X1–X9 (as run 9) |
| Outcome | FAIL | INCOMPLETE | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS (pending review) | PASS, reviewed: ACCEPT WITH CHANGES | PASS (pending review) |

## 9. What this PASS means

It is evidence, on the pre-registered synthetic and planted-failure cases only, that the validation engine (the E2 handling of runners 1.1.0–1.2.0 with its checkers T5a and T5b and the issuance checks, executed in this run as part of runner 1.7.0, whose later additions are supplementary measurements and driver steps only) recovers the known answers, including the cases that never occurred in real data (a whole-curve search that finds a u = 0 point, rational or algebraic; intersecting, repeated and parallel crossing components; a component with d₀ ≡ 0; a component with u ≡ 0). It also shows the pipeline rejects every planted failure by its own checks. It is not a proof of general correctness, not a re-verification of any model result, and not an independent confirmation of Paper 3's mathematics (section 7 of the pre-registration).

## 10. Before Stage 1 can be closed (exit condition, section 9)

1. ChatGPT review of this record (calibration copy first), together with `AMENDMENT_A1.md`, `CHANGES_1.1.0.md` to `CHANGES_1.7.0.md` (with the 2026-12-06 qualifications) and the deviation log (D-1-38 to D-1-40 new).
2. The owner's re-run on his PC: every digest in section 11 must match.
3. The owner's acceptance. Then Stage 0 may be pre-registered. It must include the re-derivation of model → d₀A, and the E1/E2 comparison on the model as an entry gate (R16).

## 11. Owner re-run

`repro_digest.py` must print exactly these lines (timings, tracebacks, paths and the F8 log tail are left out):

```
74be95e54be2d11d1c48a5c1de9c8dd77375f50821ab7d33699c693542e963d3  truth/ladder_truth.json (file bytes)
aa679be90c24572f6fa7951c39ee8c0cc838f72ba2cf806ac9d09af5283e435c  truth/ladder_truth_supplement.json (file bytes)
19f49ecf08b67e735b9b3e97da08685a61b50460b1e4536d45bd5c2e468a51d1  truth/ladder_truth_supplement2.json (file bytes)
d1b084bc3b2935580c9d71824ee912b3b3f2eea42cda93118a2a7d2ab70fbcde  truth/ladder_truth_supplement3.json (file bytes)
872ef77df1e7f36b13e4ec66fbccbaf8ef7650acf760575145ef3f41ae7acf18  truth/ladder_truth_supplement4.json (file bytes)
a0db9948e5b53a2101140de0294559287151fc9ed2a0a1d842220f2b1b779379  truth/extension_truth.json (file bytes)
a8ab61f8f5270dea62965a39bd50ab5c97c5bfe8e3e96bd23f5ff09c99a2b357  truth/extension_supplement.json (file bytes)
3954456af4d9cdf5481bec507e5e6e13e3a59fb3cc09170f798f7b400b073039  truth/ladder_truth_supplement5.json (file bytes)
b38e8d8e905d4a6463fc3b328841257ceda702ba803957127f1c52a29b6774a2  manifest_start.json: project files + runner code hash
b38e8d8e905d4a6463fc3b328841257ceda702ba803957127f1c52a29b6774a2  manifest_end.json: project files + runner code hash
1dc175c9bca977db9bc7fca87da36a53ad5d7b519ff1488d340536fa4511f5c4  calib/calib_comparison.json: verdicts
eedf86def2b60d7756cd4372667991b9549c1e5b0109e610a498eeb65d20da03  results/law_coverage.json
ebf90d27a45a922375209c05ee912612a88b05b78e7b321e8f998a896b7d362f  results/paths_evaluation.json
e96779a0466572442099ea8baeb250ff06d087ff92e665c2f505544a451eef9c  results/rung1.json
b725014e7d9122036aeb12eeff3444cd46dff9b458fd20c19778c610b6531c3e  results/rung2.json
7b73356758842a6aacd987c2cafd06f31e431b1bb40f7c52122283422b64b21c  results/rung3.json
a110a3460f361f5fecdaf4c792b2e8caca756e8f7406d18dfcb5e3bcd9f91e61  results/rung4_4a.json
d4dff26728b42e6cc3f685fbccb5066d2a2f87438ac8e9576a2eaca5063c0b48  results/rung4_4b.json
f4f45244f557e7ece58df11ed8e289c5387df72f7227f6e9fdb7445a2fdad41f  results/rung4_4c.json
a898edbf21a970c20732b9dee4a120f32bb404bfeb9505ef7a64f7d0cbbd9b97  results/rung4_4d.json
333f6feb6814e7f100966205c7752688e2d66fe38d1a54349fb39c3f54a07a8a  results/rung4_4e.json
ebf3b8f7fa6b5ab0496dc32bf2e31d84136af7e376c231bd941c84ddfd864e73  results/rung4_4f.json
7a7a1159cc94dec4a330efcac313f80bf53b4b0519c93c1f6d31c901eeb83ffb  results/rung4_4g.json
79c0401c7da8cee25319dbed869f502f5d62a38ca92faa63e2f58697a4bae4a6  results/rung4_4h.json
4dd51fa6277f6dc3d543e9bd062b1fb891dbdb564814e079d3a656854c13d3ff  results/rung4_X1.json
6b37a510d3fd4cade8959c181986a84d4ee67fadd744fb38babbc7d80982e41a  results/rung4_X2.json
e54478b5cf1cc70b8f4ee44289b792ae52023f04ef00393a18f992ba16f23024  results/rung4_X3.json
0e205b8259cd7963ab881eb3d36949ec4a49a02316d442ac5be14f93eb40af4a  results/rung4_X4.json
967cf0fb6d9effd30459e02936213839697da4bd5a881e970ed6018e7209c005  results/rung4_X5.json
861587c7ce7052b933cb0ff4635d0261c2da5b4f55ccf79a02216841d2eac69c  results/rung4_X6.json
bbfdbe1411108d204a77c8ef7e9396934e4b72ed3bf052e5fadcbc4193be97e1  results/rung4_X7.json
04d0972dc19fafefabdb1a4fe2041a2afdd3c5f656301273c931b37d575d0539  results/rung4_X8.json
eb7855b2c48b96a08aee56a7395ca06c6ef01cca7157fd8c6fae9d00b9f4ae38  results/rung4_X9.json
fb5df7da8243b23122927c1719ed8c615e6fc64ad357c57b8737d3715c5f03ea  results/rung4_evaluation.json
7b9b11318553f5e30bf7f45cd06c8b9b203cd3859afa24c81083dc7524a2fd47  results/rung4x_evaluation.json
79a38f9aaff85f7b7cdff5de29d2d2d4b511a3f673b80bc0184d48fa5ac63276  results/rung5_F1_4a.json
bc0a17ec8fb5b0a99614e6c3175b94f74187c207a03e46eca01e9c970a484c25  results/rung5_F2_4e.json
d2ec725e280c92230e37afaf7cb5162a01a95945846d77a60fdcd485f98285f3  results/rung5_F3_4b.json
38ae6b980f3bcc810c56c1a53ea2fd334264ab9eefce5f44deb7ef9e4e59431c  results/rung5_F3_4c.json
d9ef22b636d92b6036591f0e398007199e102cedebeb12b54aa9b4d15bba3dc1  results/rung5_F4_4c.json
48f9094b9ae8b77431191f4676e126b3f1ac6ce2c9a987e22a4c0aa577eb51a2  results/rung5_F5_4b.json
d4c71ced458b9970f9fafd1dc0a157e4372c43483b760ca16541747dc8f1ba5b  results/rung5_F6_F8.json
a7b8ca4db39a613a8fc7f60ae85e96afd264fa288b2acea26ef21ac1bd9110b0  results/rung5_evaluation.json
43fabce51798dffefd1dd43eaba451c175b43114836cefbc560896dcd4898eb5  results/sharp_evaluation.json
925b3a65e77095c4e29b53a8aeb3c406c6d85da907dbd64b3ea3e1c8ce62894e  results/sweep_evaluation.json
97b98a66c93e23ae73887617773d6861403fd0d75a82a6c58e8875ff1be1e633  results/tangent_evaluation.json
9e81efacf8c40522384f178797840c7337ecb29c72ef087442f384e3fe5eaf27  results/whole_evaluation.json
3e591f91a4da8d67ef3bbe398db06903125ad8bf42f6559bead1d382015abd5c  ALL (combined)
```

## 12. Deviations

D-1-1 to D-1-40 are in `Stage1_ladder_r10/DEVIATIONS_STAGE1.md`. New for run 10: D-1-38 (ChatGPT's run-9 review: ACCEPT WITH CHANGES; changes 1, 2, 4–9 made as documentation), D-1-39 (Amendment A-1: F2 on 4e, F4 on 4c; ChatGPT ACCEPT; owner-ratified 11:03 CT for run 10 onward; runs 3–9 stay a deviation), D-1-40 (run 10: no engine or driver code change). From run 9: D-1-35 (extension families X6–X9 for the empty law cells; findings only), D-1-36 (direction sweep, law by cell, branch rule as an observation; supplement 5), D-1-37 (development runs; no defect); the README now names certs_now as the repository. From run 8: D-1-30 (extension families X1–X5 and step rung4x; not pre-registered; findings only), D-1-31 (tangent cones, tangent paths, irrational sampled points; supplement 4 and the extension supplement), D-1-32 (evaluator: irrational critical τ matched by factor and interval; found in development), D-1-33 (X3's cusp is not an m_Q = 2 point; truth design corrected after a dev run on a dev cusp; disclosed), D-1-34 (development runs; no engine defect). From run 7: D-1-27 (whole-component k, algebraic points, diagonal path and truth supplement 3; findings, not STOP conditions), D-1-28 (the 3-path direction rule "least m_g", chosen after a truth-side check showed m_g = 1 covers nothing on 4f; disclosed), D-1-29 (development runs; no defect). From run 6: D-1-26 (void first attempt: documentation edited during the run, caught by the manifest check; full re-run), D-1-23 (any-path measurements, the k law and truth supplement 2; findings, not STOP conditions), D-1-24 (the law's scope, simple crossings only, fixed before the official run after a truth-side development check; disclosed), D-1-25 (development runs; no defect). From run 5: D-1-22 (post-hoc: exact rational critical τ in the topology output; full re-run). From run 4: D-1-19 (the sharper measurements and their truth supplement; mismatches reported as findings), D-1-20 (pictures), D-1-21 (development runs; one harness defect fixed before the run). From run 3: D-1-14 (F2 → 4e, F4 → 4c; owner-ratified, made without the required prior ChatGPT check; resolved prospectively by A-1, D-1-39), D-1-15 (runner 1.2.0: whole-component typing, statements per component, −r types; 4h's COMPLETE accepted only with a whole-line 5J₁ statement), D-1-16 (fuller certificates; issuance requires E1 = E2 at ±r), D-1-17 (the −r check reported as findings, not a STOP), and D-1-18 (development runs on non-ladder families; no defect found). Two corrections from run 2 still apply: in D-1-13 the void attempt ran 09:34–10:03 CT, and the driver's calibration log line says "(unchanged runner copy)" although the copy is the versioned runner.

## 13. Files

- Runner: GEN43_P3_STAGE_1_R10_RUNNER (`Stage1_ladder_r10/`: runner 1.7.0 (byte-identical code to run 9), AMENDMENT_A1.md, ladder_lib (ladder.py and ctx_synth byte-identical to run 1; ladder_ext.py new; supplement.py extended with supplement 4 and the extension supplement and supplement 5; pictures.py with the extension and law-coverage figures), truth_check byte-identical, driver 1.7.0, compare_ladder, README, DEVIATIONS; `Stage1_tools/`).
- Outputs: GEN43_P3_STAGE_1_R10_OUTPUTS (`out_stage1_r10/` including `figures/`).
- Amendment: GEN43_P3_STAGE_1_AMENDMENT_A1_2026-12-06_1115.md (ratified).
- Appendix: GEN43_P3_STAGE_1_R10_TYPED_POINTS (every typed point's full certificate; k on the θ, τ and diagonal paths and on −r, with m_g, m_F and the leading rank).
- Pictures: GEN43_P3_STAGE_1_R10_PICTURE_LAW_COVERAGE.png, ..._EXT_FAMILIES.png, ..._K_WHOLE_CURVE.png, ..._K_LAW.png and ..._OVERVIEW.png (per family inside the outputs zip).

