# GEN43 Paper 3, plan v5.2, Stage 3/4 (the −r branch and the semisimple search): results record, run 1, version 2

- **Recorded:** 2026-12-08, about 18:30 CT, by Claude (builder).
- **Version 2** follows ChatGPT's round-1 review (2026-12-08): ACCEPT WITH CHANGES on the record, and on A1. Changes from v1 (1600):
  - B01 and B12 are named explicitly in R0-C link 5;
  - a deviation chronology is added (§6);
  - the G4-b schema is given (§6);
  - the digest normalisation rules are stated (§1).
  
  The outcome, the data and the numbers are unchanged.
- **Pre-registration:** GEN43_P3_STAGE_34_PREREGISTRATION_2026-12-07_1740.md (v8).
  - ChatGPT ACCEPT: 2026-12-07 17:06.
  - Owner ratification, verbatim, 17:07 CT: "I ratify the Stage 3/4 pre-registration v8 (2026-12-07_1740), including R0-C, and authorise the Stage 3/4 run."
- **Runner:** gen43-stage34 1.0.0, in GEN43_P3_STAGE_34_RUNNER_2026-12-08_1600.zip. The code was frozen before the run: the SHA-256 of every file was taken at 13:22 CT and is unchanged after the run. The only file added since is README_RUN.md, which is not code.
- **Run:**
  - 2026-12-08 13:22–15:13 CT; wall clock 6667 s, 4 workers on a 2-core machine;
  - CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0, Linux.
- **Review:** AI only. No human expert has reviewed this work.
- **Owner re-run:** not yet done (§10).

## Outcome: **PARTLY COMPLETE** (registered outcome)

| Part | Result |
|---|---|
| Manifest start: 478 frozen inputs = Stage 0's frozen-input manifest; Stage 0 code (15 files) and Stage 2 code (10 files) pinned and unchanged; pinned Stage 0 / Stage 2 results = their output manifests | PASS |
| **R0-C** (route N proof, E1 at 6 values) | **PROVED**; all seven links hold |
| RC-P, RC-M1, RC-M2 | all MATCH (RC-M2's registered witness reproduced) |
| **Step D** (−r at b₂ = 1, both routes, 4 lines) | 4/4 DONE-AGREE; −r = J₂⊕3J₁, m_Q⁻ = 1, E ∩ (−1, 1) = ∅; equal to Stage 2's +r line by line and route by route |
| C1⁻–C7⁻ | 7/7 MATCH |
| Z-A⁻ (E2), Z-B⁻ (N) | both MATCH (detected) |
| **Step S reuse gate** | **25 of 45 PASS; 21 FAIL** (all for the reasons in §6: the gate text of v8 does not fit three record formats; no disagreement found) |
| 46 × 2 table | u-NONZERO 25 + 25; **INCONCLUSIVE 21 + 21**; no u-ZERO; no NO SIMPLE CROSSINGS |
| STOP conditions | none |
| Manifest end against start | equal |

The 21 INCONCLUSIVE points are **k00, k15, k18–k35 and the witness** (both branches). The run produced this outcome as registered, and it stands.

§7 gives post-run diagnostics, **not registered**. They show that every failure comes from three places where the gate text of v8 does not match the format of the frozen records; none comes from a disagreement. Amendment A1 (separate file, now version 2: GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1830.md) proposes the corrected checks and a re-run. That is for review and for the owner to decide.

## 1. Run digests (from the append-only, hash-chained run log)

| Item | SHA-256 |
|---|---|
| manifest_env_start.json | `fe6da91a2acae195e158edb57ab060615a7254858b9481cbd6d7e97da053628a` |
| r0c.json | `ecddca3abc05900a89e6061774080daa28801e7be603dd329448a413491b173f` |
| r0c_N.json | `7523e2787f51d160e34cc202ec4a2b93230c0ceac26bfbaf90ebfb8e10ff4c84` |
| ROUTE E2 / ROUTE N (Step D) | `500667c5664c693743ad5de5a2cfe07ff4c437e0ef8bfbe478620dbd1443103d` / `f0e1b5e15966cdae8d7b8304da317a897669a5d9b1b387c96f7c1a4cd81e3f63` |
| stepd_comparison.json | `67265977a0500c88ecc847b07f1ced4c77013de82e60ee2ac2cfed72deebce28` |
| gate.json | `66a8f2aac77c66d945f4758ab300f29e3b8d107543aeb2e9094f1f35655eb6a2` |
| table.json | `22599acfec39d3644771ce996324b11fe5912be41f3b1e97f4cd8fd8c1072910` |
| manifest_output.json (387 files) | `dac521cb63be602d62fd46c90a5b66744d929a823dab76d86a1da1ef478cb01e` |
| Run log | 595 lines; final line SHA-256 `a0e4e35e2536fab0f5bebdf0a3452a5a8c12bd8082e0e8f9442a18656f3a1ec2` |
| Reproduction digest ALL (tools/repro_digest34.py, 265 JSON files. Rules: each JSON file is parsed and re-serialised with sorted keys and no whitespace, so line endings and indentation do not matter. Keys named `seconds` or `modules`, and every key containing `NUM`, are removed at every depth. Manifests, logs and state.json are excluded. Each file is hashed, and ALL is the SHA-256 of the sorted lines `hash  path`) | `35344407b04f96a243a20f15b7914b4695d0f21852d0070e48082fb11bcf6a37` |

The line-by-line digests for the owner's re-run are in REPRO_DIGESTS_RUN1.txt, inside the outputs zip.

## 2. Step R0-C (§2): PROVED

**Route N** is Stage 0's general symbol. b₁, b₂, m, λ̃, q, π′ and ξ₁..ξ₄ are all symbolic and independent. S9 holds: no second- or first-order terms, and the zeroth-order part is constant.

| Link (R22) | Check | Result |
|---|---|---|
| 1 | (a) S_πΓ^A − R_AΓ^AS_π for A = 0..4; S_πS^ρ − R_ρS^ρS_π for ρ = 0..4 (S_π constant, so this is S_πΓS_π⁻¹ = RΓ times S_π) | all 10 residuals zero |
| 2 | (b) Ŝ·d₀P(ξ) − d₀P(−ξ)·Ŝ (16 × 16); L(−ξ)·Ŝ − S_π·L(ξ) (4 × 16) | both zero |
| 3 | (c) monomials of every entry of d₀P and of L with ξ-degree ≠ 1 | 0 and 0 |
| 4 | (d) S_π·S_π⁻¹ − I₄, Ŝ·Ŝ⁻¹ − I₁₆ (inverses exhibited by exact Gauss–Jordan) | both zero |
| 5 | kernel preservation (v8 steps 1–2). **B01 and B12** (v8's labels for: rank L = 4 for every real ξ ≠ 0, independently of the parameters, because L depends only on the Γ's and ξ) are established here directly on route N: LL† = 3(ξ₁² + ξ₂² + ξ₃² + ξ₄²)·I₄ exactly (r0c_N.json, `LLdag`: scalar_times_I4 true, diagonal / \|ξ\|² = 3), so rank L = 4 and dim W = 12 for every real ξ ≠ 0. **The L identity** L(−ξ)Ŝ = S_πL(ξ) (link 2) together with (c) then gives: Ŝ maps W(ξ) onto W(−ξ) (Ŝ invertible, link 4) | holds |
| 6 | induced similarity: B03 (LP = C₁L, Stage 0's identity_I3) true; (b)'s P part; d₀ = det S⁰ unchanged by (a) | holds |
| 7 | type equality (steps 4–5 of §2): A(ξ) is similar to −A(ξ), so the rank sequences at ±r coincide | holds |

**Route E1** uses the frozen `bhmap_defs` through Stage 0's `gate_g0`. It works in its own representation, with symbolic ξ, and m² = 823/142944 throughout. It checks (a)–(d) in full: 10 residuals for (a), 2 for (b), the homogeneity terms for (c), and 2 for (d).

| b₂ | 1/5 | 1/4 | 1/2 | 2/3 | 1 | 1/3 (control) |
|---|---|---|---|---|---|---|
| (a)–(d) all zero | yes | yes | yes | yes | yes | yes |
| seconds | 5.7 | 5.6 | 5.5 | 5.7 | 4.4 | 5.6 |

**Controls (R23)**, all on route N:

| Test | Observed | Registered expectation | Verdict |
|---|---|---|---|
| RC-P (b₁ = 1, b₂ = 1/3) | (a)–(d) all zero | pass | MATCH |
| RC-M1 (d₀P + ξ₁d₀I₁₆) | (b) P part fails: 16 non-zero entries (one per row, = 2ξ₁d₀ times the entry of Ŝ); (a), (c), (d) and the L part of (b) still zero | (b) fails | MATCH |
| RC-M2 (S_π → Γ¹Γ²) | (a) fails for A = 3, 4 and ρ = 3, 4; (b) fails for P (64 entries) and L (16 entries, entry (0, 2) = 2ξ₃ − 2iξ₄). Witness at ξ = (0, 0, 1, 0): L residual 8 non-zero entries, entry (0, 2) = 2; true S_π gives 0 | (b) fails, witness reproduced | MATCH |

**Consequence:** the −r type equals the +r type at every admissible covector at all 46 points, at the 5 uncovered points by R0-C and at the 41 by R0 (D3).

## 3. Step D (§3): direct −r classification at b₂ = 1

- **Route objects.** The fresh E2 and N objects (d₀, d₀A, χ_res, Q̂, g) are equal to Stage 2's pinned ones, so Stage 2's four lines (L-1) apply.
- **Evenness.** Q̂ is even in x. The re-check counted 0 odd monomials in each route.
- **Code diff.** The new classifier code is Stage 2's `mq_poly` and `classify` with the sign threaded through. It is printed by `tools/stepd_diff.py` (42 lines): the expansion point becomes x = sign·r, and the shift becomes A − sign·r.

**Calibration (R23).** All families run on the shared classifier with target −r. Each mirrored family is A⁻ = −A_C, so every block sits at −r and the remainder at −r − k.

| Id | Generic (m) | E ∩ (−1, 1): point, type, m | Endpoints −1 / 1 | Extraneous rejected | Smith = direct | Verdict |
|---|---|---|---|---|---|---|
| C1⁻ | J₂⊕3J₁ (5) | 1/3, 5J₁, 5 | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes | MATCH |
| C2⁻ | J₂⊕3J₁ (5) | −2/5, J₃⊕3J₁, 6 | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes | MATCH |
| C3⁻ | J₂⊕3J₁ (5) | ∅ | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes | MATCH |
| C4⁻ | J₂⊕3J₁ (5) | (√3 − 1)/2 (root of x² + x − ½ in [383805/1048576, 191903/524288]), 5J₁, 5 | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes | MATCH |
| C5⁻ | J₂⊕3J₁ (5) | ∅ | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes | MATCH |
| C6⁻ | J₂⊕3J₁ (5) | ∅ | J₂⊕3J₁ / **5J₁** (boundary data) | 0 | yes | MATCH |
| C7⁻ | J₂⊕3J₁ (5) | ∅ | J₂⊕3J₁ / J₂⊕3J₁ | **1** (≈ 0.366, root of x² + x − ½, rejected) | yes | MATCH |

**Lines (8 jobs, 203–259 s each):**

| Line (θ ≈) | m_Q⁻ (generic) | Generic rank sequence of (A + r)^j | Generic type | E ∩ (−1, 1) | Boundary data τ = −1 / 1 | E2 = N | = Stage 2 (+r) | Step D status |
|---|---|---|---|---|---|---|---|---|
| 1 (−1.8269) | 1 | 12, 8, 7, 7, …, 7 | J₂⊕3J₁ | ∅ | 5J₁ / 5J₁ (chart artifact, not claimed) | yes | yes | DONE-AGREE |
| 2 (−0.3268) | 1 | same | J₂⊕3J₁ | ∅ | same | yes | yes | DONE-AGREE |
| 3 (0.3268) | 1 | same | J₂⊕3J₁ | ∅ | same | yes | yes | DONE-AGREE |
| 4 (1.8269) | 1 | same | J₂⊕3J₁ | ∅ | same | yes | yes | DONE-AGREE |

- The invariant factors of M₁ = A + r are 1 (×7) and τ² − 1, as at +r in Stage 2.
- Smith = direct at every point and endpoint.
- No extraneous norm roots.

**Mutants (R23):**

| Mutant | Real generic ranks | Mutant generic ranks | Expected | Verdict |
|---|---|---|---|---|
| Z-A⁻ (E2, d₀A + (d₀τ/7)I₁₂, line 1) | 12, 8, 7, 7, … | 12, 12, 12, … | differs (rank of A + r ≥ 10) | MATCH |
| Z-B⁻ (N, T_N + I, line 1) | 12, 8, 7, 7, … | 12, 12, 12, … | differs | MATCH |

Since R0-C is PROVED, Step D was required to agree with +r. It does.

## 4. Step S: G4-f, the 45 frozen-runner re-runs

- **Commands.** Each was built as v8 R18 registers it and is recorded verbatim, with paths redacted, in g4f_commands.json. No `--y2` was passed.
- **Process.** All 45 ran with return code 0 and no TIMEOUT, at 410–700 s each under contention.
- **Digests.** In **all 45 jobs**, the fresh `l5_digest`, `evidence_digest` and `gen_audit_digest` equal the recorded ones. The fresh `l5check_pass` is true and `l5check_fails` is empty.
- **Field-by-field comparison.**
  - The fresh `l5.json` and `gen_audit.json` equal the originals (except `seconds`) in all 45.
  - The fresh `result.json` equals the original in 41. In 4 (k00, k15, k20, k35), the original has one more field, `Y2`, which the fresh one lacks (§6, D-34-2).
- **NUM fields.** No NUM field differed anywhere.

## 5. Step S: G1–G4-e

| Check | Result over the 45 sources |
|---|---|
| G1: complete folder contents; 148 files, each = its SHA256SUMS line; the 54 that the Stage 0 manifest lists = that manifest; witness `evidence_digest` = SHA-256 of C26 l5_evidence.json | 45/45 pass |
| Recorded seed = seed_of(job) (S1) | 37/37 |
| G2: readback flags, w = frozen w, S2 `point_expected` = frozen (b₂, m²) | 45/45 |
| G3: every required field present with its value | 45/45 |
| G4-a: 12 generation lines per record, 4 row lines "…: 0 -> OK", degrees ≤ bounds | 45/45 |
| G4-b (by entry kind, D-34-1) | 45/45; **literal v8 reading fails in 45/45** (§6) |
| G4-c: every `settled_by` one of the four strings, exactly; E1 list matched both ways | 45/45; string counts 47, 69, 73, 26 (as v8 recorded) |
| G4-d: rational settlements re-classified by route N | **26/45**: 114 entries checked, ranks and types equal where checked; **19 fail** (§6, D-34-3 and D-34-4) |
| G4-e: the 26 "excluded (E1)" candidates matched (full-factor rule, from regenerated evidence) | 26/26 matched exactly one settled, typed `mQ_ge2` entry |

## 6. Why 21 points failed, and the deviations

| Id | What v8 says | What the records hold | Effect in run 1 |
|---|---|---|---|
| **D-34-1** (decided before the run, owner's "Continue" 2026-12-08) | G4-b: all 12 `G_audit` entries carry G1, G1_Phi_nonzero, G1_deg_theta_Phi_ge_1 | Per row: 2 resultant-combination entries (with the G1 flags) and 1 gcd entry (with `G4_gcd_nonzero`, no G1 flags) | Applied by kind; passes 45/45. The literal reading would fail all 45 |
| **D-34-2** (found in the run) | R18: S1 command "Nothing else is passed: no `--y2`" | The frozen S1 driver (gen43_sweep.py lines 337–339 and 569–572) passed `--y2` for k00, k15, k20, k35 (`Y2_K`); the job then adds one field `Y2` (the C26-grid regression check) | Fresh `result.json` lacks `Y2` at those 4: G4-f fails there. The digests are equal |
| **D-34-3** (found in the run) | G4-d: T₂ = the τ in `rational_candidates`; T₁ = T₂ | The records also have `rational_candidates_without_points` (written by runner_1.0.0 c26/l5.py line 488, and read by l5check.py line 217 and l5gen.py line 135): a rational τ with no real crossing root with d₀ ≠ 0. In k18–k35 that list is ["0"] and `rational_candidates` is empty | T₁ = {0} ≠ T₂ = ∅: G4-d fails at 18 points |
| **D-34-4** (found in the run) | G4-d: `interval` isolates one root "with p ≠ 0 at both ends" | Witness, τ = ±1/10: p = θ, interval [0, 0], an exact rational root | the literal check fails at the witness (2 entries) |

Deviation chronology:

| Id | When | Who decided | Effect on the registered outcome |
|---|---|---|---|
| D-34-1 | before the run (owner's answer just before 13:22 CT; code hashed and run started 13:22:45) | owner ("Continue" to the builder's recommendation) | none: applied as disclosed; literal result reported alongside |
| D-34-2 | found in the run (the 4 jobs ran 13:42–15:03 CT; flagged by the gate, 15:13 CT) | none; reported | 4 points INCONCLUSIVE |
| D-34-3 | found in the run (G4-d and the gate, 15:13 CT) | none; reported | 18 points INCONCLUSIVE (2 also under D-34-2) |
| D-34-4 | found in the run (G4-d and the gate, 15:13 CT) | none; reported | 1 point INCONCLUSIVE |

The G4-b schema as applied (D-34-1), per record: rows j = 0..3 × combinations c = 1, 2 (8 entries, each with G1, G1_Phi_nonzero, G1_deg_theta_Phi_ge_1, G4_resultant_nonzero, extra_point_check true) and one gcd entry per row (4 entries, G4_gcd_nonzero true). That makes 12. The frozen code that writes these is quoted in GEN43_P3_STAGE_34_A1_CODE_EVIDENCE_2026-12-08_1830.md, E1.

The failing points per cause:

| Cause | Points |
|---|---|
| D-34-2 only | k00, k15 |
| D-34-3 only | k18, k19, k21–k34 |
| D-34-2 and D-34-3 | k20, k35 |
| D-34-4 | wit |

That makes 21. No failure has any other cause. Every other check passed at those points, including all digests, G1, G3, G4-a/b/c/e and the 114 G4-d re-classifications elsewhere.

## 7. Post-run diagnostics (NOT registered; they do not change the outcome)

Scripts and outputs are in GEN43_P3_STAGE_34_DIAGNOSTICS_2026-12-08_1600.zip. They used the frozen runner and the unchanged Stage 0 and Stage 3/4 code. No code of the run was edited.

| Diagnostic | Result |
|---|---|
| D-34-2: re-run k00, k15, k20, k35 with exactly the frozen driver's command (the R18 command plus `--y2`) and compare by the G4-f rule | 4/4: `result.json`, `l5.json` and `gen_audit.json` equal the originals on every field except `seconds`; all three digests equal; l5check passes |
| D-34-3: k18–k35, τ₀ = 0: route N's g(θ, 0) factored over Q; real roots of each factor counted (Sturm); factors where d₀ ≡ 0 noted | 18/18: T₁ = T₂ ∪ `rational_candidates_without_points`; no real crossing root with d₀ ≠ 0 at τ = 0 |
| D-34-4: witness, τ = ±1/10, p = θ, root θ = 0 | p(0) = 0, g(0, ±1/10) = 0, d₀(0) ≠ 0 exactly; route N's rank sequence equals the recorded one; type 2J₂⊕2J₁, m_Q = 2 (the slice node, not a simple crossing) |

With these readings, all 45 sources would pass the gate, and the table would be COMPLETE. **This is a diagnostic statement, not a result.** Amendment A1 registers the readings, and a re-run under A1 would make them a result.

## 8. The 46 × 2 table (run 1, as registered)

- Every row is on the ray chart, with d₀ ≠ 0 and −1 < τ < 1. **The chart edge τ = ±1 is excluded.**
- Coverage:
  - +r: 25 u-NONZERO, 21 INCONCLUSIVE.
  - −r: the same 25 and 21.
  - Methods for +r: REUSED 45, REUSED (Stage 2) 1.
  - Methods for −r: R0 41, R0-C 4, DIRECT + R0-C 1.
- Per-row source files with their SHA-256 are in table.json; G1 is in gate.json.
- Labels:
  - A passing reused entry: "EXACT-GEN (source); rational settlements re-verified (G4-d); certificates regenerated and re-checked by the independent checker (G4-f)".
  - −r entries carry the same label plus "via R0 (DERIVED)" or "via R0-C (DERIVED)".
  - b₂ = 1, −r: "EXACT-GEN (Step D …); also via R0-C (DERIVED), agreeing", with Step D status DONE-AGREE on lines 1–4.

| # | Point | b₂ | m² | w | +r outcome (method) | −r outcome (method) | Gate |
|---|---|---|---|---|---|---|---|
| 1 | S1_k00 | 1/3 | 823/142944 | 1/100 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-f: fresh result.json lacks `Y2` (D-34-2) |
| 2 | S1_k01 | 1/3 | 823/142944 | 2601/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 3 | S1_k02 | 1/3 | 823/142944 | 169/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 4 | S1_k03 | 1/3 | 823/142944 | 2809/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 5 | S1_k04 | 1/3 | 823/142944 | 729/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 6 | S1_k05 | 1/3 | 823/142944 | 121/10000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 7 | S1_k06 | 1/3 | 823/142944 | 196/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 8 | S1_k07 | 1/3 | 823/142944 | 3249/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 9 | S1_k08 | 1/3 | 823/142944 | 841/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 10 | S1_k09 | 1/3 | 823/142944 | 3481/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 11 | S1_k10 | 1/3 | 823/142944 | 9/625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 12 | S1_k11 | 1/3 | 823/142944 | 3721/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 13 | S1_k12 | 1/3 | 823/142944 | 961/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 14 | S1_k13 | 1/3 | 823/142944 | 3969/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 15 | S1_k14 | 1/3 | 823/142944 | 256/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 16 | S1_k15 | 1/3 | 823/142944 | 169/10000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-f: fresh result.json lacks `Y2` (D-34-2) |
| 17 | S1_k16 | 1/3 | 823/142944 | 1089/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 18 | S1_k17 | 1/3 | 823/142944 | 4489/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 19 | S1_k18 | 1/3 | 823/142944 | 289/15625 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 20 | S1_k19 | 1/3 | 823/142944 | 4761/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 21 | S1_k20 | 1/3 | 823/142944 | 49/2500 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-f: fresh result.json lacks `Y2` (D-34-2); G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 22 | S1_k21 | 1/3 | 823/142944 | 5041/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 23 | S1_k22 | 1/3 | 823/142944 | 324/15625 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 24 | S1_k23 | 1/3 | 823/142944 | 5329/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 25 | S1_k24 | 1/3 | 823/142944 | 1369/62500 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 26 | S1_k25 | 1/3 | 823/142944 | 9/400 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 27 | S1_k26 | 1/3 | 823/142944 | 361/15625 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 28 | S1_k27 | 1/3 | 823/142944 | 5929/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 29 | S1_k28 | 1/3 | 823/142944 | 1521/62500 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 30 | S1_k29 | 1/3 | 823/142944 | 6241/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 31 | S1_k30 | 1/3 | 823/142944 | 16/625 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 32 | S1_k31 | 1/3 | 823/142944 | 6561/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 33 | S1_k32 | 1/3 | 823/142944 | 1681/62500 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 34 | S1_k33 | 1/3 | 823/142944 | 6889/250000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 35 | S1_k34 | 1/3 | 823/142944 | 441/15625 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 36 | S1_k35 | 1/3 | 823/142944 | 289/10000 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-f: fresh result.json lacks `Y2` (D-34-2); G4-d: T₁ ≠ T₂, τ = 0 under `rational_candidates_without_points` (D-34-3) |
| 37 | S1_wit | 1/3 | 823/142944 | 823/47648 | INCONCLUSIVE (REUSED) | INCONCLUSIVE (R0) | FAIL: G4-d: exact root θ = 0 with interval [0, 0] at τ = ±1/10 (D-34-4) |
| 38 | S2_b2=1_5_m2=823_142944 | 1/5 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 39 | S2_b2=1_4_m2=823_142944 | 1/4 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 40 | S2_b2=1_2_m2=823_142944 | 1/2 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 41 | S2_b2=2_3_m2=823_142944 | 2/3 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 42 | S2_b2=1_3_m2=823_571776 | 1/3 | 823/571776 | 823/190592 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 43 | S2_b2=1_3_m2=823_285888 | 1/3 | 823/285888 | 823/95296 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 44 | S2_b2=1_3_m2=823_71472 | 1/3 | 823/71472 | 823/23824 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 45 | S2_b2=1_3_m2=823_35736 | 1/3 | 823/35736 | 823/11912 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 46 | S2_b2=1_m2=823_142944 | 1 | 823/142944 | 823/47648 | u-NONZERO (REUSED (Stage 2)) | u-NONZERO (DIRECT + R0-C) | Stage 2 pinned |

## 9. Claims

| Claim | Status in run 1 |
|---|---|
| R0-C: at every frozen point and every admissible covector on the chart, the −r Jordan type equals the +r type | PROVED (route N, symbolic in all parameters; E1 at 6 values) |
| b₂ = 1, −r: every admissible point on the four lines is a simple crossing of type J₂⊕3J₁ (u ≠ 0), two routes, exact | yes (Step D) |
| u-NONZERO (no semisimple simple crossing) on both branches at the 25 gate-passing points and at b₂ = 1 | yes |
| The same at k00, k15, k18–k35 and the witness | **not claimed in run 1** (INCONCLUSIVE; see §7 and A1) |
| Not covered | τ = ±1; m_Q ≥ 2 beyond the records; new points; the c-family; the PDE; human verification |

## 10. What is next

- **The owner's decision:**
  - (a) accept run 1 as PARTLY COMPLETE;
  - (b) or, recommended, review and ratify Amendment A1, then run 2 under A1 (code 1.1.0, the full pipeline).
- The owner's re-run with digest comparison is to be done on whichever run is presented for acceptance.
- ChatGPT round 1 (calibration copy, 2026-12-08):
  - Found 2 of the 3 planted errors: the settled_by counts and the k35 listing. It missed the third: C2⁻'s multiplicity 6, written as 5 in the copy.
  - Raised B01/B12 reporting as an additional item; addressed in v2.
  - Verdicts: record ACCEPT WITH CHANGES; A1 ACCEPT WITH CHANGES; run 1's PARTLY COMPLETE ACCEPT.
- Round 2: this real record.
- **The review is AI only.** It audits documents and the code excerpts supplied. It is not independent mathematical validation, and no human expert has reviewed this work.
