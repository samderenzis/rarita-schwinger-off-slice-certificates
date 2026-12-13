# GEN43 Paper 3, plan v5.2, Stage 3/4: results record, RUN 2 (under v8 as amended by A1 v4), version 2

- **Recorded:** 2026-12-08, about 21:00 CT, by Claude (builder).
- **Version 2:** 2026-12-09, about 14:45 CT. It follows ChatGPT's round-1 review of the calibration copy, which found all 3 planted errors and gave ACCEPT WITH CHANGES. Three things are added:
  - §2a: R23 individual reporting of every control, calibration and mutant, with the exact RC-M1 and RC-M2 residuals and the Z-A⁻ and Z-B⁻ rank sequences.
  - §2b: the 22 A1 tests individually, with the SHA-256 of each per-test record.
  - The planted errors are not in this real record; its values were already correct.
  
  The outcome and the data are unchanged.
- **Registration:**
  - GEN43_P3_STAGE_34_PREREGISTRATION_2026-12-07_1740.md (v8), as amended by GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1915.md (A1 v4).
  - ChatGPT round 3: A1 ACCEPT WITH CHANGES, "acceptable for owner ratification after the two documentary corrections". A1 v4 made those corrections.
  - Owner ratification, verbatim, 2026-12-08 18:44 CT: "I ratify Amendment A1 v4 (GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1915.md) to the Stage 3/4 pre-registration v8, and authorise Stage 3/4 run 2 under v8 as amended by A1 v4."
- **Runner:** gen43-stage34 1.1.0, in GEN43_P3_STAGE_34_RUNNER_V110_2026-12-08_2100.zip. The SHA-256 of every file was taken before the run, and every file was unchanged after it.
- **Run 2:**
  - 2026-12-08 18:47:20 – 20:37:20 CT; wall clock 6600 s, 4 workers on a 2-core machine;
  - CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0, Linux;
  - fresh output folder; run 1's outputs untouched.
- **Review:** AI only. No human expert has reviewed this work. A COMPLETE run establishes that the registered computational checks pass within their stated scope. It does not validate the GEN43 physics.
- **Owner re-run:** not yet done (§9).

## History (stated first, as A1 §3 requires)

- **Run 1** (1.0.0, under v8, 2026-12-08 13:22–15:13 CT) ended **PARTLY COMPLETE**: 25 of 45 reused points passed the reuse gate, and 21 were INCONCLUSIVE. Its record, GEN43_P3_STAGE_34_RESULTS_RECORD_2026-12-08_1830.md (v2), was **accepted by ChatGPT in round 2** and stands unchanged. **This run does not alter run 1's outcome.**
- **Amendment A1** was written after run 1 and after its diagnostics. It went through three review rounds (v1 1600, v2 1830, v3 1900, v4 1915). It changes only how four gate checks read the frozen record formats:
  - A1-1: G4-b by entry kind.
  - A1-2: G4-f with the frozen driver's `--y2`.
  - A1-3: the without-points list, under the frozen checker's own rule, after an exact route N / frozen g, d₀ equivalence.
  - A1-4: exact rational roots.
- **Code change 1.0.0 → 1.1.0.** These files changed: `stepS.py`, `stepS_g4d.py`, the driver (version string, the amendment name, and the evidence path passed to G4-d) and the new `tools/a1_tests.py`. The gate's own comparison flags were renamed so that their key names no longer contain "NUM" (A1 §3). The Stage 0 code, the Stage 2 code and the pinned results are unchanged.

| File (1.1.0) | SHA-256 |
|---|---|
| gen43_stage34.py | `0bc2ca7f4d39b56047b2cb60805a727d1c4596be064dfd915bc56335d8654788` |
| stepS.py | `d98662b155daeabf3f7605297b6e639c6820fd72a1f4e1f484977e5f04ed71a3` |
| stepS_g4d.py | `eb4a71b7725dc890965e837f0152d7e48ffc22ccc3872bbd7f2b6f39126c3384` |
| tools/a1_tests.py | `4a40bfd9a2eb62d8089839e660714d339198c87d94f11d51887310e3a6b1e49f` |

- **Before the run.**
  - Rehearsal of 1.1.0 at non-frozen points only (S2 b₂ = 2/5; S2 (1/3, 823/95296); b₂ = 1 with m² = 1/100): all steps passed, and the G4-d equivalence held (c_g = c_d0 = 1).
  - The rehearsal copy differs from the frozen 1.1.0 only in the rehearsal patches (non-frozen points) and the amendment name in the driver's PREREG string.
  - The A1 tests were re-run fresh after ratification (`a1_tests.json` with 22 summaries): **22/22 MATCH**, SHA-256 `1f4881429aed2a582209bd5a46c0fef54f18f4909a0756768f4586b4370b4520`, identical to the reviewed archive.
  - The 7 per-test G4-d records are archived beside it, in GEN43_P3_STAGE_34_RUN2_A1_TESTS_2026-12-08_2100.zip.

## Outcome: **COMPLETE**

| Part | Result |
|---|---|
| Manifest start: 478 frozen inputs = Stage 0's manifest; Stage 0 code (15 files), Stage 2 code (10 files) and the pinned results (18) unchanged | PASS |
| R0-C (route N proof; E1 at 6 values) | **PROVED** (as in run 1) |
| RC-P, RC-M1, RC-M2 | all MATCH |
| Step D (−r at b₂ = 1, 4 lines, both routes) | 4/4 DONE-AGREE; −r = J₂⊕3J₁, m_Q⁻ = 1, no exceptional point in (−1, 1); = Stage 2's +r |
| C1⁻–C7⁻, Z-A⁻, Z-B⁻ | all MATCH |
| **A1 §3: R0-C and Step D reproduction digests = run 1's** | **35/35 files equal** (r0c*, route_*, calib_*, line_*, mutant_*, stepd_*) |
| G4-f: 45 frozen-runner re-runs | 45/45 return code 0, no TIMEOUT; all digests equal; all field comparisons pass |
| G1–G4-e, under A1 | **45/45 PASS** |
| 46 × 2 table | **u-NONZERO 46 + 46; no INCONCLUSIVE, no u-ZERO, no NO SIMPLE CROSSINGS** |
| STOP conditions | none |
| Manifest end against start | equal (0 differences) |

## 1. Run digests

| Item | SHA-256 |
|---|---|
| manifest_env_start.json | `4ae1af7f62cfcc9089f1ae22578dd380f409e80ac645b337f3cf818b68d235c5` |
| r0c.json | `ecddca3abc05900a89e6061774080daa28801e7be603dd329448a413491b173f` (byte-identical to run 1's) |
| stepd_comparison.json | `67265977a0500c88ecc847b07f1ced4c77013de82e60ee2ac2cfed72deebce28` (byte-identical to run 1's) |
| gate.json | `bc96edaf3ca82b95d2b5e77046b094a016ed7b551b28af077d0fa70162dbfa29` |
| table.json | `69fcdfaafce603603998dde6a18665cea7958ef827dcc87517c95de1d8165c1d` |
| manifest_output.json (387 files) | `d7c4eb4b08c9dfb708eedaf6f3e9f95dfd54c4ebf0b828d272c95045f97c8d6b` |
| Run log | 595 lines; final line SHA-256 `421b56ded2b918c211c5be844e9b0c3ae24f165bd7f513d96eb0021f4af9a5b5` |
| **Reproduction digest ALL** (tools/repro_digest34.py, 265 JSON files; rules in run 1 record v2 §1) | **`2d17ef42ff40542033f5e283593c0d0f199609c852f900868a290525111701a6`** |

**Keys removed by the digest rule** (inventory, as ChatGPT suggested in round 2): `seconds` everywhere, `modules` (the 2 route files), and in the regenerated job records `mQ_ge2_NUM_E1_model`, `mQ_ge2_NUM_quadratic` and `mQ_ge2_NUM_other`. The NUM keys are floating-point corroboration that no decision uses. In 1.1.0 no other key contains "NUM".

The line-by-line digests are in REPRO_DIGESTS_RUN2.txt, in the outputs zip.

## 2. R0-C and Step D

The run-1 record v2, §2–§3 (all numbers), applies unchanged: these outputs are digest-equal to run 1's (35/35). In summary:
- **R0-C is PROVED.** All seven links hold. B01/B12 come from LL† = 3|ξ|²I₄. E1 holds at b₂ = 1/5, 1/4, 1/2, 2/3, 1 and 1/3.
- **The controls** RC-P, RC-M1 and RC-M2 all MATCH, and RC-M2's registered witness is reproduced.
- **The calibrations** C1⁻–C7⁻ all MATCH. C2⁻ is −2/5, J₃⊕3J₁, multiplicity 6.
- **Step D:** 4 lines × 2 routes DONE-AGREE. The −r result is J₂⊕3J₁ with m_Q⁻ = 1 and no exceptional point in (−1, 1), equal to Stage 2's +r. Both mutants were detected.

## 2a. Controls, calibrations and mutants, individually (v8 R23)

All of these are in the run-2 outputs, and each file is digest-equal to run 1's.

**R0-C controls (route N):**

| Test | Route | Registered expectation | Observed | Verdict |
|---|---|---|---|---|
| RC-P (b₁ = 1, b₂ = 1/3 substituted) | N | (a)–(d) hold | all residuals zero (10 for (a), 2 for (b), 2 for (d)); (c) 0 and 0 non-homogeneous terms | MATCH |
| RC-M1 (d₀P → d₀P + ξ₁d₀I₁₆) | N | (b) fails | (b) P part: **16 non-zero entries**; first entry (0, 0) = ξ₁ × (a polynomial in m, λ̃, q, b₁, b₂). Exactly, the residual matrix **= 2ξ₁d₀·Ŝ**, verified after the run (one non-zero entry per row, Ŝ₀₀ = 1). (a), (c), (d) and the L part of (b) are all zero | MATCH |
| RC-M2 (S_π → Γ¹Γ²) | N | (b) fails; witness at ξ = (0, 0, 1, 0): L residual entry (0, 2) = 2 | (a) fails for Γ³ and Γ⁴ (4 entries each; first entries (0, 1) = 2i and 2) and for S³, S⁴ (4 each). (b) P part: **64** non-zero entries, first (0, 1) = ξ₃·(…) − iξ₄·(…). (b) L part: **16** non-zero entries, first **(0, 2) = 2ξ₃ − 2iξ₄**. **Witness** at ξ = (0, 0, 1, 0): Γ¹Γ² gives **8 non-zero entries, entry (0, 2) = 2**; the true S_π gives 0 | MATCH |

**Mirrored calibrations.** Shared classifier, target −r, family A⁻ = −A_C. The registered expectations are v8 §6's, applied at −r.

| Id | Registered expectation | Observed: generic (m), E ∩ (−1, 1), endpoints −1 / 1, extraneous | Verdict |
|---|---|---|---|
| C1⁻ | J₂⊕3J₁ (5); 1/3: 5J₁, 5 | J₂⊕3J₁ (5); 1/3 (exact): 5J₁, m 5; J₂⊕3J₁ / J₂⊕3J₁; none | MATCH |
| C2⁻ | J₂⊕3J₁ (5); −2/5: J₃⊕3J₁, 6 | J₂⊕3J₁ (5); −2/5 (exact): J₃⊕3J₁, m 6; J₂⊕3J₁ / J₂⊕3J₁; none | MATCH |
| C3⁻ | J₂⊕3J₁ (5); none | J₂⊕3J₁ (5); ∅; J₂⊕3J₁ / J₂⊕3J₁; none | MATCH |
| C4⁻ | J₂⊕3J₁ (5); (√3 − 1)/2: 5J₁, 5 | J₂⊕3J₁ (5); root of x² + x − ½ in [383805/1048576, 191903/524288]: 5J₁, m 5; J₂⊕3J₁ / J₂⊕3J₁; none | MATCH |
| C5⁻ | J₂⊕3J₁ (5); none | J₂⊕3J₁ (5); ∅; J₂⊕3J₁ / J₂⊕3J₁; none | MATCH |
| C6⁻ | J₂⊕3J₁ (5); none in (−1, 1); boundary data at 1: 5J₁ | J₂⊕3J₁ (5); ∅; J₂⊕3J₁ / **5J₁**; none | MATCH |
| C7⁻ | J₂⊕3J₁ (5); none; 1 extraneous norm root rejected | J₂⊕3J₁ (5); ∅; J₂⊕3J₁ / J₂⊕3J₁; **1** extraneous (root of x² + x − ½, rejected) | MATCH |

In all seven, χ equals the product of the blocks, and Smith = direct.

**Step D mutants** (line 1, b₂ = 1):

| Mutant | Route | Registered expectation | Real generic rank sequence of (A + r)^j, j = 0..12 | Mutant generic rank sequence | Verdict |
|---|---|---|---|---|---|
| Z-A⁻ (d₀A + (d₀τ/7)I₁₂) | E2 | sequence differs; rank of A + r ≥ 10 | 12, 8, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7 | 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12 | MATCH |
| Z-B⁻ (T_N + I) | N | the same | 12, 8, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7 | 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12 | MATCH |

## 2b. The A1 tests, individually (A1 §2)

- **When and how:** run fresh after ratification (2026-12-08, before run 2), with code 1.1.0, on the non-frozen S2 job b₂ = 2/5 and on synthetic polynomials.
- **Archive:** `a1_tests.json` (22 summaries), SHA-256 `1f4881429aed2a582209bd5a46c0fef54f18f4909a0756768f4586b4370b4520`.

| Test | Input (construction) | Expected | Observed | Verdict |
|---|---|---|---|---|
| T-A1-0 | G4-d on the unmodified non-frozen record (with equivalence) | PASS | PASS | MATCH |
| T-A1-1a | unmodified gen_audit | PASS | PASS | MATCH |
| T-A1-1b | combination entry with extra_point_check = false | FAIL | FAIL | MATCH |
| T-A1-1c | gcd entry with G4_gcd_nonzero = false | FAIL | FAIL | MATCH |
| T-A1-1d | one G_audit entry removed | FAIL | FAIL | MATCH |
| T-A1-2a | fresh re-run vs its record | PASS | PASS | MATCH |
| T-A1-2b | record with one extra field (Y2) | FAIL | FAIL | MATCH |
| T-A1-3 | τ = 0 (real crossing roots, d₀ ≠ 0) moved to the without-points list | FAIL | FAIL | MATCH |
| T-A1-4a | degenerate interval [x, x] with p(x) ≠ 0 | FAIL | FAIL | MATCH |
| T-A1-4b | degenerate interval with quadratic p | FAIL | FAIL | MATCH |
| T-A1-5a | τ in both lists | FAIL | FAIL | MATCH |
| T-A1-5b | duplicate τ in the without-points list | FAIL | FAIL | MATCH |
| T-A1-6a | factor product, all factors | equal (PASS) | PASS | MATCH |
| T-A1-6b | factor product, one factor left out | not equal (FAIL) | FAIL | MATCH |
| T-A1-6c | factor_table product check | PASS | PASS | MATCH |
| T-A1-7a | g = p⁵(θ² + 1), d₀ = p (p = θ − ½) | reject (FAIL) | FAIL | MATCH |
| T-A1-7b | g = p⁴(θ² + 1), d₀ = p | accept (PASS) | PASS | MATCH |
| T-A1-7c | g = p(θ² + 1), d₀ = p | accept (PASS) | PASS | MATCH |
| T-A1-8a | d₀ ≡ 0, g with a real root | reject (FAIL) | FAIL | MATCH |
| T-A1-8b | d₀ ≡ 0, g = θ² + 1 | accept (PASS) | PASS | MATCH |
| T-A1-8c | g ≡ 0 | reject (FAIL) | FAIL | MATCH |
| T-A1-9 | frozen evidence g with one coefficient changed | FAIL | FAIL | MATCH |

**22/22 MATCH.** The per-test G4-d records, archived beside a1_tests.json in GEN43_P3_STAGE_34_RUN2_A1_TESTS_2026-12-08_2100.zip, folder `a1test_run2/`:

| Record | SHA-256 |
|---|---|
| g4d_pos.json (T-A1-0) | `12c10215e44e85cc607036b06120e7075390567afb2a2271179ee53d5e121ac9` |
| g4d_t3.json (T-A1-3) | `3d9d4670c962a8ccea3bc003bfba59a85fdd4e29a83ad65e1b79c010f178d90a` |
| g4d_t4a.json (T-A1-4a) | `2d54ee2668b47215c8b48a308cb70ac408ddb22b932c17b550d7e4a2d023f762` |
| g4d_t4b.json (T-A1-4b) | `70c3e78ff0bbcb9354e1b5959e8b23516c073f4b26fe43849d27f2afd48f1ef9` |
| g4d_t5a.json (T-A1-5a) | `2b1ca912eaa56f3a2e9a3a64555218671f12bbee1d30380260ae1fdbef30e399` |
| g4d_t5b.json (T-A1-5b) | `d233a5433984d3e65c1bd9e1c4ba364ebc9cfdf172518196b4d8586c942494e1` |
| g4d_t9.json (T-A1-9) | `852a4a9c7071e76852836d9326c96459fa51592e31299cf1ab7603cad0bee803` |

The other 15 tests call gate functions directly and write no separate record.

## 3. G4-f under A1-2

The five disclosures that A1 §3 requires for A1-2:

| # | Item | Content |
|---|---|---|
| 1 | v8 command (R18) | `python <runner>/gen43_sweep.py --job --repo REPO --jobdir JD --w W --mu MU --key KEY --seed SEED` (S2 jobs add `--point "b2,m2"`); "nothing else is passed" |
| 2 | Frozen driver's command (A1-2) | the same, plus `--y2` for the Y2_K jobs (gen43_sweep.py `Y2_K = (0, 15, 20, 35)`, lines 337–339, 569–572); verbatim per job in g4f_commands.json |
| 3 | Affected jobs | S1_k00, S1_k15, S1_k20, S1_k35 (exactly these four have `--y2` in g4f_commands.json) |
| 4 | Regenerated `Y2` field | present in all four fresh result.json |
| 5 | Comparison | all four: result.json, l5.json and gen_audit.json equal the originals except `seconds` and NUM fields; l5_digest, evidence_digest and gen_audit_digest equal; fresh l5check passes |

All 45 jobs: return code 0, no TIMEOUT, every digest equal, and 0 NUM fields differing.

## 4. G1–G4-e under A1 (45 sources)

| Check | Result |
|---|---|
| G1 (148 files = SHA256SUMS; 54 = Stage 0 manifest; witness evidence digest = C26) | 45/45 |
| Seeds = seed_of(job) | 37/37 |
| G2, G3, G4-a | 45/45 each |
| G4-b by entry kind (A1-1): 8 combination entries with 5 flags each, plus 4 gcd entries | 45/45 (the v8 literal reading fails 45/45, as in run 1) |
| G4-c (settled_by strings; E1 list both ways) | 45/45; counts 47, 69, 73, 26 |
| **G4-d (A1-3, A1-4)** | **45/45**, as follows |
| · equivalence: route N's g and d₀ = the frozen pipeline's (regenerated evidence), exactly, bivariate | 45/45, both with constant 1 |
| · T₁ = T₂ (`rational_candidates` ∪ `rational_candidates_without_points`), no overlap, no duplicates | 45/45 |
| · rational_candidates entries re-classified by route N (ranks and type equal) | 114/114 entries |
| · degenerate intervals (A1-4): witness, τ = ±1/10, p = θ, [0, 0] | 2/2: p(0) = 0, g(0, τ₀) = 0, d₀(0) ≠ 0; ranks equal; 2J₂⊕2J₁, m_Q = 2 |
| · without-points τ (A1-3, the frozen checker's rule): k18–k35, τ₀ = 0 | 18/18 accepted. In every one, g(θ, 0) = c·q₁·q₂ with two irreducible quadratics (each with multiplicity 1 in g and 0 in d₀) and no real root at all. rest = g/gcd(g, d₀⁴) has 0 real roots; the factor product re-multiplies to g |
| G4-e (26 E1 candidates, full-factor rule) | 26/26 |

## 5. The 46 × 2 table (run 2)

- **Domain.** Every row is on the ray chart, with d₀ ≠ 0 and −1 < τ < 1. **The chart edge τ = ±1 is excluded.**
- **Sources.** The per-row source files with their SHA-256 are in table.json.
- **Labels:**
  - a reused entry: "EXACT-GEN (source); rational settlements re-verified (G4-d); certificates regenerated and re-checked by the independent checker (G4-f)";
  - −r entries: the same, plus "via R0 (DERIVED)" or "via R0-C (DERIVED)";
  - b₂ = 1, −r: DIRECT (Step D, EXACT-GEN) + R0-C, agreeing.
- **Coverage:**
  - +r: 46 u-NONZERO;
  - −r: 46 u-NONZERO;
  - methods for +r: REUSED 45, REUSED (Stage 2) 1;
  - methods for −r: R0 41, R0-C 4, DIRECT + R0-C 1.

| # | Point | b₂ | m² | w | +r outcome (method) | −r outcome (method) | Gate |
|---|---|---|---|---|---|---|---|
| 1 | S1_k00 | 1/3 | 823/142944 | 1/100 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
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
| 16 | S1_k15 | 1/3 | 823/142944 | 169/10000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 17 | S1_k16 | 1/3 | 823/142944 | 1089/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 18 | S1_k17 | 1/3 | 823/142944 | 4489/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 19 | S1_k18 | 1/3 | 823/142944 | 289/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 20 | S1_k19 | 1/3 | 823/142944 | 4761/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 21 | S1_k20 | 1/3 | 823/142944 | 49/2500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 22 | S1_k21 | 1/3 | 823/142944 | 5041/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 23 | S1_k22 | 1/3 | 823/142944 | 324/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 24 | S1_k23 | 1/3 | 823/142944 | 5329/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 25 | S1_k24 | 1/3 | 823/142944 | 1369/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 26 | S1_k25 | 1/3 | 823/142944 | 9/400 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 27 | S1_k26 | 1/3 | 823/142944 | 361/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 28 | S1_k27 | 1/3 | 823/142944 | 5929/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 29 | S1_k28 | 1/3 | 823/142944 | 1521/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 30 | S1_k29 | 1/3 | 823/142944 | 6241/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 31 | S1_k30 | 1/3 | 823/142944 | 16/625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 32 | S1_k31 | 1/3 | 823/142944 | 6561/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 33 | S1_k32 | 1/3 | 823/142944 | 1681/62500 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 34 | S1_k33 | 1/3 | 823/142944 | 6889/250000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 35 | S1_k34 | 1/3 | 823/142944 | 441/15625 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 36 | S1_k35 | 1/3 | 823/142944 | 289/10000 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 37 | S1_wit | 1/3 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 38 | S2_b2=1_5_m2=823_142944 | 1/5 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 39 | S2_b2=1_4_m2=823_142944 | 1/4 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 40 | S2_b2=1_2_m2=823_142944 | 1/2 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 41 | S2_b2=2_3_m2=823_142944 | 2/3 | 823/142944 | 823/47648 | u-NONZERO (REUSED) | u-NONZERO (R0-C) | PASS |
| 42 | S2_b2=1_3_m2=823_571776 | 1/3 | 823/571776 | 823/190592 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 43 | S2_b2=1_3_m2=823_285888 | 1/3 | 823/285888 | 823/95296 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 44 | S2_b2=1_3_m2=823_71472 | 1/3 | 823/71472 | 823/23824 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 45 | S2_b2=1_3_m2=823_35736 | 1/3 | 823/35736 | 823/11912 | u-NONZERO (REUSED) | u-NONZERO (R0) | PASS |
| 46 | S2_b2=1_m2=823_142944 | 1 | 823/142944 | 823/47648 | u-NONZERO (REUSED (Stage 2)) | u-NONZERO (DIRECT + R0-C) | Stage 2 pinned; Step D DONE-AGREE ×4 |

## 6. Claims

| Claim | Status |
|---|---|
| At all 46 frozen points, on the ray chart with d₀ ≠ 0 and −1 < τ < 1, on both branches (+r and −r): no semisimple simple crossing (u ≠ 0 at every simple crossing; every simple crossing has type J₂⊕3J₁) | **yes, under v8 + A1 v4** (exact; EXACT-GEN sources re-verified; −r by R0 (41), by R0-C (4) and directly at b₂ = 1) |
| R0-C: −r type = +r type at every admissible covector, all frozen points | PROVED |
| Not covered | τ = ±1 (chart edge); m_Q ≥ 2 points beyond what the records classify; points other than the 46; the c-family; the PDE; human verification; the physical interpretation of GEN43 |

## 7. Deviations in run 2

None.

Two points are disclosed instead of being deviations:
1. The rehearsal ran on the 1.1.0 code before the driver's PREREG string was updated to name A1 v4 (§History).
2. README_RUN.md, which is not code, is to be updated for 1.1.0 for the owner's re-run.

## 8. Relation to the plan

Stage 3/4 is the last stage of the plan v5.2 minimum path (R → 1 → 0 → 2 → 3/4). Run 2's COMPLETE outcome meets the plan's finish line for Stage 3/4, **subject to** ChatGPT's review of this record, the owner's re-run, and the owner's acceptance.

## 9. What is next

1. ChatGPT review:
   - Round 1 (calibration copy, 2026-12-09) found all 3 planted errors: 141 → 114, k25 → k20, and R0 40 / R0-C 5 → 41 / 4. Verdict ACCEPT WITH CHANGES, all documentary; addressed in v2.
   - Round 2: this real record.
2. The owner's re-run of run 2 with 1.1.0. The ALL digest must equal `2d17ef42ff40542033f5e283593c0d0f199609c852f900868a290525111701a6`.
3. The owner's acceptance, then the Stage 3/4 closure note. After that comes the Paper 3 write-up.
