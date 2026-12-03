# Paper 3, Phase 1: C26, the S1 coupling sweep, S2 and S3

**Pre-registered. AI review only (ChatGPT, Perplexity); no human expert has reviewed it.** Claude (Anthropic) built
it; Sam DeRenzis (owner) authorised every stage and re-ran all four computations (C26, S1, S2, S3) on his own PC with identical digests.
Passing tests are not mathematical correctness. Characteristic speeds are not signal speeds (no causality claims).
Whether the paper's Theorem 4.4 extends off the slice remains a hypothesis.

## What was asked

B1 left one item open (C26): what is the Jordan structure where the constraint cone meets the light cone, away from
the witness point? Two steps answered it on the stated model (G-5, frozen definitions shared with the earlier
repositories), each with its own pre-registration, adversarial AI review, a calibration copy with planted errors, and
an owner re-run. A third step, S3 (2026-12-02), asked whether the answer depends on the Pauli structure coefficient c;
see the S3 rows below. A fourth, S2 (2026-12-02), repeated the analysis at other values of the background parameter b₂
and of the mass; see the S2 rows.

**Interpretive note (2026-12-02).** Why these Jordan types occur, and exactly what the computations cover, is set out
in a separate, dated note, [`Jordan_structure_note/`](Jordan_structure_note/): by lemma L3, J₂⊕3J₁ at a simple
crossing is the same statement as "the inter-block coupling u is non-zero" there. The note changes no result, label or
scope; it was accepted by both AI reviewers (six rounds). In the L3 proof file and in older text the coupling row is
called c; the note calls it u, because c also names the Pauli structure coefficient of S3.

## Results

Labels:
- **EXACT** = exact computation at stated points.
- **EXACT-GEN** = candidate completeness independently confirmed by two exact implementations using different
  methods, with the settlement certificates independently verified (EXACT-X on the same stated mathematical model).
- **NUM** = numerics, never the basis of a classification.

| Result | Status |
|---|---|
| **C26-L3 / L3b:** at a light-cone crossing with d₀ ≠ 0, the Jordan type on ker L is decided by one coupling row u (called c in the proof file): J₂⊕3J₁ if u ≠ 0, semisimple if u = 0; at m_Q = 2 points the type follows from N_D, rank K and N_D·K (lemmas with proofs; hypothesis (a) is automatic) | DERIVED (proofs in `C26/GEN43_P3_C26_L3_PROOF_2026-12-01_0914.md`), checked against the direct rank sequence at every point |
| **C26 grid:** 127 crossing points in 36 cells at 5 couplings: every simple-root point is J₂⊕3J₁ (96 of them new predictions at the 4 non-witness couplings); the witness node is 2J₂⊕2J₁ | EXACT (two engines on the same model) |
| **C26-L5:** on the whole crossing curve at the witness coupling (d₀ ≠ 0, \|τ\| < 1) there is **no semisimple point**; the 8 triple crossings (ε ≈ ±10.13298, ±10.39692) are **J₃⊕3J₁** | EXACT-GEN (Addendum A); J₃ type exact over the extension field, NUM corroboration |
| **S1 sweep:** the same L5 analysis at 37 pre-fixed couplings (μ = 0.100 … 0.170, step 0.002, plus the witness): all 37 COMPLETE; at every one, no simple-root crossing is semisimple (all J₂⊕3J₁); every off-slice m_Q ≥ 2 point is J₃⊕3J₁ | EXACT-GEN at each of the 37 sampled couplings |
| S1: off-slice triple crossings (8 points) present for μ ≥ 0.124, absent for μ ≤ 0.122; the slice node (2J₂⊕2J₁, 2 points) present for 0.128 ≤ μ ≤ 0.162 | EXACT counts at sampled couplings; changes bracketed between grid points: (0.122, 0.124), (0.126, 0.128), (0.162, 0.164) — observed changes only |
| **S2** (other b₂ and m; one coupling each, λ² = 1/2, w = 3m², b₁ = 1, c = −1/3): at 9 pre-registered points (b₂ ∈ {1/5, 1/4, 1/2, 2/3, 1} at m² = m₀²; m²/m₀² ∈ {1/4, 1/2, 2, 4} at b₂ = 1/3), **8 are COMPLETE**: at each, every simple crossing on the whole real crossing curve (d₀ ≠ 0, \|τ\| < 1) is J₂⊕3J₁, the slice node is 2J₂⊕2J₁, and every off-slice m_Q ≥ 2 point is J₃⊕3J₁ | EXACT-GEN at each of the 8 COMPLETE points |
| S2: the off-slice J₃⊕3J₁ points are **absent at b₂ = 1/2 and 2/3** (present at b₂ = 1/5, 1/4, 1/3 and at all four m-axis points) | EXACT at the grid points; an observed change, location and mechanism not computed |
| S2: **b₂ = 1 (equal spheres) is INCONCLUSIVE**: g is reducible over Q and shares a factor with a row-0 L5 condition, so the L5 resultant vanishes identically; the 32 pointwise roots there are J₂⊕3J₁ (pointwise only). Status under amendment A-S2-1, ratified by the owner at 22:31 CT, after the run ended at 22:18 CT | INCONCLUSIVE (a post-run diagnostic of g is in `S2_mass_and_b2/audit/`, context only) |

| **S3** (the Pauli structure coefficient c; X_A(c) = −(m/3)Γ_A + λc₁(F̸Γ_A + cΓ_AF̸); the paper's value is −1/3): at the witness coupling and the 9 pre-fixed values c ∈ {−1, −2/3, −1/2, −1/3, −1/4, −1/6, 0, 1/3, 1}, a divergence operator Ŷ of the frozen form (constant matrices) exists only at −1/3 (unique, equal to the frozen Y); at the other 8 the first-derivative cancellation system (320 equations, 80 unknowns, rank 80) is inconsistent | EXACT at the 9 grid values: per-c inconsistency certificates (y M = 0, y b(c) ≠ 0), re-verified by an independent checker, also identically on the chart (audit A-S3-1) |
| S3: consequently the C26 method does not apply at the 8 new values (status NOT APPLICABLE); **the Jordan question there was not evaluated** | X4, X5 not evaluated |
| S3 observation (outside the registered claims): with c symbolic the system has no solution over K(c), and its single obstruction is −12i√3 (c + 1/3); the factor (3c + 1) also appears in C19's l₅ (no link derived) | EXACT computation, reported as an observation only |

**Not shown by S3:** the Jordan structure at any c ≠ −1/3; that theories with c ≠ −1/3 are inconsistent (only a
constant-matrix divergence operator of the frozen form was examined); anything about other couplings or between grid
values. S3 used one post-hoc, owner-approved amendment (A-1: check 2(b) is "not evaluable" where no derived operator
exists) and has seven disclosed deviations (D-S3-1–D-S3-7, including out-of-order solvability evaluations at three
grid values during development and a guarded, never-reached APPLICABLE branch). See its results record and deviation
log.

**Not shown by S2:** anything at b₂ = 1 beyond its pointwise roots; anything between the 9 points; other couplings, b₁
or c; the mechanism of the observed change between b₂ = 1/3 and 1/2. S2 used one amendment ratified after the run
(A-S2-1; 22:31 CT, the run ended at 22:18 CT) and has the deviations D-S2-1–D-S2-17; its first attempt stopped on two builder errors before any grid point
(see its results record).

**Not shown:** anything between grid couplings; exact transition locations or their mechanism; other m, b₁, b₂ or
coupling structures; strong hyperbolicity or the Main Theorem; signal speeds or causality; the full 16×16 operator.

## Digests (both runs, build machine and owner PC)

| Run | Digest |
|---|---|
| C26 grid (runner 1.0.0–1.3.0) | `c9631626bfe45fbd222e43636ba2b9917020f894ec79b4bd83444f2802c23b0a` |
| C26-L5 record | `2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201` |
| C26-L5 evidence | `1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0` |
| S1 GRID DIGEST (37 couplings) | `0ee5305c131a53ec67316616d95dfb9463c43070ea7b35aa94e89e8fa52d2a54` |
| S1 code hash (gen43-sweep 1.0.0) | `e6673cd9ad77052141e84dd4ea93d82ebd68a725057d4fedea6ca941f4874c72` |
| S2 GRID DIGEST (9 points in b₂ and m) | `f905bb497135b4eaf0652a1f21d2a66dc7d447091125f6f10672bc66468e35e8` |
| S2 code hash (gen43-s2 1.0.0) | `a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45` |
| S3 GRID DIGEST (9 values of c) | `f0be30856ce8670f7dcee186f0c33278ff43a3cd000cfb494a3a4f59647396dc` |
| S3 code hash (gen43-s3 1.0.0) | `aa4171610f82ab860919547cd7162b5cf6c11a24004c975a3c5e4cc0462c1c11` |

## How to re-run

Needs Python 3.10+, `python-flint`, `sympy`, `mpmath`. Both runners read this repository read-only (the verifier
package `gen43_trackb.mv` and `B6_audit_q_free/bhmap_defs.py`) and check the certificate hashes first. From the
repository root (Windows paths shown):

```
python P3_phase1\C26\runner_1.3.0\run_c26.py --repo . --out out_c26 --stage all --workers 8
python P3_phase1\S1_sweep\runner_1.0.0\gen43_sweep.py --repo . --out out_sweep --stage all --workers 8
python P3_phase1\S3_coupling_c\runner_1.0.0\gen43_s3.py --repo . --out out_s3 --stage all --workers 8
python P3_phase1\S2_mass_and_b2\runner_1.0.0\gen43_s2.py --repo . --out out_s2 --stage all --workers 8
```

S2 prints `S1 calibration + S3-0 (X1) + P-M1..P-M8 (X2): PASS`, `Y1 PASS, Y2 (Q-M1..Q-M8) PASS`, the pilot, the grid
(8 COMPLETE, b₂ = 1 INCONCLUSIVE) and the S2 GRID DIGEST above (about 31 minutes with 20 workers, including the
calibration re-runs).

S3 prints `S1 calibration: PASS`, `X1 PASS, X2 PASS`, the grid (−1/3 APPLICABLE, the other 8 NOT APPLICABLE) and the
S3 GRID DIGEST above (about 8–15 minutes, most of it the S1 calibration re-run).

Expected: the C26 runner prints the three C26 digests, `L5 CHECK PASS`, `L5 GENERATION CHECK PASS` and `L5 COMPLETE`.
The sweep prints `CALIB PASS`, `Y2 PASS`, `COMPLETE 37` and the GRID DIGEST above. Time on a 12-core desktop: about
2 minutes (C26) and 20 minutes (sweep, 20 workers).

## Layout

| Folder | Contents |
|---|---|
| `C26/` | pre-registration v3, results record v1.2, L3/L3b/L5 proofs v1.1, Addendum A (independent candidate generation) |
| `C26/runner_1.3.0/` | the C26 runner (Claude-written) |
| `C26/reference_outputs/` | the build-machine run: digests, calibration, anchors, controls, grid, L5 record, L5 evidence, deviations (per-point cache omitted; re-running recreates it) |
| `C26/owner_runs/`, `S1_sweep/owner_runs/` | the owner's console logs (paths redacted, so their hashes differ from the private archive) |
| `C26/review/`, `S1_sweep/review/` | every ChatGPT and Perplexity reply. Each results review was first run on a calibration copy with 3 planted errors: C26, 3/3 found; S1, 2/3 found (it missed a changed count). The copies and answer keys are not published. |
| `S1_sweep/` | pre-registration v3 and results record v4 |
| `S1_sweep/runner_1.0.0/` | gen43_sweep.py and the c26 package with the five documented changes D-S1–D-S5 (`DEVIATIONS.md`); the C26 witness results are reproduced exactly |
| `S1_sweep/reference_outputs/` | the build-machine sweep: log, calibration, Y2, summary, and per coupling `result.json`, `gen_audit.json` (G1–G4 audit) and `l5.json` (per-coupling evidence files omitted; their SHA-256 is in each `result.json`) |
| `S3_coupling_c/` | pre-registration v9, owner acceptance, results record v1.3, deviation log (D-S3-1–D-S3-7, amendment A-1) |
| `S3_coupling_c/runner_1.0.0/` | gen43-s3 1.0.0: a copy of gen43-sweep 1.0.0 plus `gen43_s3.py`, `c26/model_c.py`, `c26/s3zero.py` (`DEVIATIONS_S3.md` there is the pre-review copy) |
| `S3_coupling_c/reference_outputs/` | the build-machine run: log, calibration, S3-0, pilot, grid, summary, manifest, per-task results and evidence (inconsistency certificates, X(c) evidence); the S1-calibration sub-run and pickles omitted (re-running recreates them; their SHA-256 are in `S3_MANIFEST.json`) |
| `S3_coupling_c/attempt1_stops/` | the two builder STOP records of the first attempt (driver argument bugs; sandbox paths redacted) |
| `S3_coupling_c/audit/` | post-run audit A-S3-1: the checker's rows equal the runner's identically on the chart (not part of the registered run) |
| `S3_coupling_c/owner_runs/`, `S3_coupling_c/review/` | the owner's console log and re-run record; every ChatGPT reply (pre-registration v2–v9, results R1 calibration – R4). The S3 calibration copy found 2/3 planted errors (it missed an overclaim); the copy and its answer key are not published. |
| `S2_mass_and_b2/` | pre-registration v7, owner acceptance, results record v1.4, deviation log, the two fix documents, runner gen43-s2 1.0.0 with its tests, reference outputs, attempt 1, fix-test results, the b₂ = 1 diagnostic, the owner re-run record and ChatGPT's round-6 reply. The other ChatGPT replies to S2 were not kept in the project archive (see its README); the calibration copy and its answer key are not published |
| `Jordan_structure_note/` | the interpretive note (version 6), its acceptance record, and every ChatGPT and Perplexity reply (rounds 1–6) |
| `C26/README.md`, `S1_sweep/README.md` | pointers to the note (the frozen records are unchanged) |
| `S1_sweep/audit/` | the post-hoc check that d divides g and every row-0 condition (18/18), outside the pre-registered run and not independent |

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
