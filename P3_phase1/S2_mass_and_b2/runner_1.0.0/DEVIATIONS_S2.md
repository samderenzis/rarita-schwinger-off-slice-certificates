# GEN43 Paper 3, stage S2: code changes and deviation log (written before the run)

- **Pre-registration:** v7, `GEN43_P3_S2_PREREGISTRATION_2026-12-02_2013.md`. ChatGPT review verdict: GO.
- **Owner acceptance:** Sam DeRenzis, 2026-12-02 20:15 CT ("Proceed", in reply to the request to accept and authorise
  S2 v7).
- **Code:** gen43-s2 1.0.0. It is the S3 code tree (gen43-s3 1.0.0, which contains gen43-sweep 1.0.0 and the C26
  runner) plus the files and changes listed below. Frozen files are not touched: the verifier `gen43_trackb` and
  `B6_audit_q_free/bhmap_defs.py` are used read-only.
- **Review:** AI only. No human has reviewed this code. Passing tests are not mathematical correctness.

## New files

| File | Role |
|---|---|
| `c26/kfield.py` | Exact arithmetic in K = Q(i, √3, m) (v7 §2.2 R5): representation, zero test, multiplication, inversion through the tower with a non-zero check on every denominator and x·x⁻¹ = 1 after every inversion, the [K : Q(i)] = 4 check, and the fixed self-test |
| `c26/ctx_free.py` | The certificate-free context `ctx_free(b2, m2)` and the B07/B08/B09 structure check at a point (v7 §2.1, §2.3) |
| `c26/s2zero.py` | E1-K at a point, I1, I2, I3, R4a/R4b with the certificate checker and the R4b witness, the R5 read-backs |
| `gen43_s2.py` | The driver: stages calib, zero, pilot, grid, in that order |

## Changes to copies of S1/S3 files (v7 §7)

| ID | File | Change |
|---|---|---|
| C-1 | `c26/common.py` | `S2_POINT` (the installed point, default none) and `PAPER_POINT`. `load_cert` refuses any pinned certificate when a non-paper point is installed ("S2 REFUSAL"). |
| C-2 | `c26/points.py` | `Ctx()` is filled from `ctx_free` when an S2 point is installed. Unchanged otherwise. |
| C-3 | `c26/e1.py` | The C26 E1 model uses the installed (b2, m2); default the paper's point. |
| C-4 | `c26/l5check.py`, `c26/l5gen.py` | A `point` argument: when given, the checker and the generation check rebuild from the **expected** (b2, m2) through `ctx_free`, not from the pinned certificates. |
| C-5 | `gen43_sweep.py` | `--point b2,m2` runs the S1 job on `ctx_free` at that point and adds the R5 point read-back from the computing context. `--compute-point` exists only for planted bug Q-M3. |

With no S2 point installed, every changed file behaves exactly as before. The calibration stage checks this: it re-runs
the S1 calibration and S3-0, including the C26 witness digests, on these copies.

## Deviations and implementation choices fixed before the run

| ID | Plan text | What the code does, and why |
|---|---|---|
| D-S2-1 | I1 compares E1's "X, Y, S^ρ and d₀" with `ctx_free`'s | E2 (the verifier model) has no Y object, so Y cannot be compared between engines. E1's frozen Y is instead required to equal the Ŷ derived in R4a (a STOP otherwise). X, S^ρ and d₀ are compared between engines as registered. |
| D-S2-2 | I1 compares "as polynomials in (θ, τ) at the fixed w" | S^ρ and d₀ are compared as θ-polynomials at fixed w; they do not depend on τ. X contains odd powers of m and cannot be written in the ray variables. It is compared in K, with the verifier's m → m and lt → √3 (lt = μ/m = √3 at w = 3m²). |
| D-S2-3 | I2: "at each node" rank L = 4, L·K = 0, rank K = 12, and L·B = 0, rank B = 12 | L, K and B depend on τ only. They are computed and checked once for each of the 25 τ values, and that check covers all 49 nodes on it. d₀·P·B = B·T and the characteristic-polynomial identity are checked at every node. |
| D-S2-4 | I2 left side det(x·d₀ − T) | E1's own d₀ (det S⁰ at the node, no inversion) is used on the left, and `ctx_free`'s d₀ on the right. I1 proves the two equal. |
| D-S2-5 | I3 "at two of those grid points" | Fixed now: (τ, θ) = (1/53, 1/7) and (12/53, 24/7). |
| D-S2-6 | R5 read-back list | E1 (from its computed X, S and P): m with its sign, b₁ and b₂ (from the θ-term of S^ρ), c and λc₁ (from the Pauli term of X), λ² = (λc₁)²/c₁², the sign of λc₁/c₁, and π′ (from P). The job's computing context (E2): b₁ and b₂ (from the Einstein part of S^ρ for the squares and the q-term for the signs), m² (from S¹), w (from g, as in S1), λ² = w/(6m²), and the q slope (from the ε-term). π′ is read from E1, because E2's restricted symbol does not depend on π′ (B07). μ > 0 is the verifier's declared ray branch and is recorded. |
| D-S2-7 | Q-M1 "caught by the guard and by the I2 check" | The guard refuses the certificate load, so the context is never built and I2 is not reached. Caught = the S2 REFUSAL is raised. |
| D-S2-8 | Q-M4 "caught by R5 and by R1/R2 at the paper's point" | Q-M4 is planted in E1, which R1 and R2 (the E2 path) do not use. It is caught by the E1 read-back (R5) and by I1. |
| D-S2-9 | Q-M6 (an altered certificate) | The S2 system at c = −1/3 has no certificate at the paper's point (it is solvable there). Q-M6 therefore builds a real certificate with the same point-general S2 code at the paper's point and c = 1/5 (an S3 development value), alters one entry, and requires the independent checker to accept the unaltered certificate and reject the altered one. |
| D-S2-10 | Q-M8 | Uses the R4a data of development value 1 if its system is solvable, else the paper's, and classifies as at a new point. Caught = ERROR. |
| D-S2-11 | §4 item 3 "the pointwise cross-check agrees with L5" | Agreement rule: every crossing root at the eight τ values is validated (paths C/N), and at every simple root (m_Q = 1) the E2 type equals the L3 prediction (where L3 applies). If the L5 job is COMPLETE with no simple non-J₂⊕3J₁ finding, the type must also be J₂⊕3J₁. Roots with m_Q ≥ 2 are recorded. The E1 intertwiner is run at the smallest root at τ = 1/10 and at τ = 1/2, in the exact field of that root. |
| D-S2-12 | Job seeds | Grid point i (in §3 order, b-axis then m-axis): 20262000 + i. Development values: 20262090 and 20262091. Q-M3: 20262099. R2 and R3 use the S1 seeds (20261201, 20262216). |
| D-S2-13 | §7 order, step 1 | "The S1 calibration and the S3 planted bugs, unchanged" is run as `gen43_s3.py --stage calib` and then `--stage zero`. This re-runs S3-0 in full, X1 (the C26 witness digests) included, on the S2 copies of the shared files. |
| D-S2-14 | §2.2 R5 degree check | The grid points' square-free parts are not computed in S2-0. Each point task recomputes its own at the start, after S2-0 has passed. The development values and the paper's point are checked in S2-0. |
| D-S2-15 | Pilot | An ERROR or a STOP at a development value stops the run (as in S3). Development values are not results. |

Any deviation found during or after the run will be added below with a time stamp. It will not be edited into the
rows above.

## Deviations recorded during the run

**Attempt 1 (2026-12-02 20:37–20:56 CT, code hash 2fe4798a…a7ee9) stopped in S2-0.** No grid point and no grid
quantity had been computed. The calibration stage passed (the S1 calibration, S3-0 with the C26 witness digests, and
P-M1..P-M8). R1, R2 (both C26 digests reproduced through `ctx_free`), the paper's point, and Q-M1, Q-M2 and Q-M4..Q-M8
passed. Two builder errors caused the STOP. The attempt is kept unchanged as a STOP record.

| ID | Recorded | What failed | Fix |
|---|---|---|---|
| D-S2-16 | 2026-12-02 20:57 CT | **R3 marked FAIL although every compared field matched the S1 k = 15 record** (status, label, the three sub-statuses, both digests, the rational candidate points, the m_Q ≥ 2 types, Y3). The job's point read-back required λ² = 1/2, but R3 runs at the S1 coupling w = 169/10000, where λ² = w/(6m²) ≠ 1/2. | The read-back now requires λ² = w/(6m²) for the job's own expected w. At an S2 point (w = 3m²) this is 1/2, and the point task now also requires the job's read-back λ² to equal 1/2 explicitly (function `job_readback_ok` in `gen43_s2.py`: the w read-back, the point read-back and λ² = 1/2 must all hold, else STOP). |
| D-S2-17 | 2026-12-02 20:57 CT | **Q-M3 not caught.** The mutant job computed at development value 2 with the w of development value 1 (λ² = 1/3 there). There g is reducible over Q, and L5 returned early (INCONCLUSIVE: "resultant vanished identically (row 0)"). The S1 job code assumed L5 always returns candidates and crashed (KeyError) before the read-back. | The S1 job (`gen43_sweep.py`) now handles L5's early return. The point is INCONCLUSIVE with the reason, the w and point read-backs still run (w from g directly), and the checker and the generation check are recorded as not applicable. At a grid point, the pointwise cross-check still runs, as §4 item 3 requires for an APPLICABLE point. A dev re-test of Q-M3 after the fix: caught (it read back b2 = 1/3, m² = 823/95296, λ² = 1/3 against the reported 2/5, 823/142944, 1/2). |

These fixes change the code hash. The run is repeated from the start (all stages) with the fixed code.

**Verification of the fixes before any rerun (after ChatGPT's fix review, GO WITH FIXES, 2026-12-02 21:13 CT).**
No code changed. Fixed code hash `a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45`.
- Fix tests `tests/test_s2_fixes.py`: 25/25 PASS.
- Controller tests `tests/test_s2_controller.py` (the real `t_point` at the development values): 5/5 PASS.
- Caller audit: `readback_matches` is called only by S2 code paths.
- The S1 calibration and S3-0 re-run on the fixed code are identical, timings aside, to attempt 1 and to the
  published S3 reference run.
