# GEN43 Paper 3, Stage 3/4: Amendment A1 to pre-registration v8 (proposed), version 2

- **Recorded:** 2026-12-08, about 18:30 CT, by Claude (builder).
- **Version 2** follows ChatGPT's round-1 review: A1 ACCEPT WITH CHANGES; A1-1 and A1-2 accepted subject to code verification.
- **Changes from v1 (1600):**
  - A1-3 now says exactly what exhaustive factorisation means.
  - The code evidence is supplied (GEN43_P3_STAGE_34_A1_CODE_EVIDENCE_2026-12-08_1830.md).
  - The T-A1 tests must be run and archived, with their results, before run 2.
  - Run 2's record must show the v8 command, the frozen driver's command and the comparison.
  - Freeze and no-further-change rules are added (§3).
- **Amends:** GEN43_P3_STAGE_34_PREREGISTRATION_2026-12-07_1740.md (v8). v8 is kept unedited.
- **Status:** NOT AUTHORISED. It needs a ChatGPT ACCEPT and then the owner's ratification. Approval is not authorisation to execute.
- **Written after run 1.** This amendment comes from run 1's results record (GEN43_P3_STAGE_34_RESULTS_RECORD_2026-12-08_1600.md, §6–§7). The builder had seen run 1's gate failures and the diagnostics before writing it, and says so plainly.
  - Run 1 stands as recorded: PARTLY COMPLETE.
  - A1 changes only how four gate checks read the record formats. Each new reading follows the frozen runner's own code and its own independent checker, cited below.
  - A1 does not loosen any check that run 1 passed.

## 1. Changes

| Id | v8 text | A1 text | Basis in the frozen code |
|---|---|---|---|
| A1-1 (G4-b) | "12 entries (4 rows × 3 checks), each with G1 = true, G1_Phi_nonzero = true, G1_deg_theta_Phi_ge_1 = true" | 12 entries: per row j = 0..3, exactly one entry per resultant combination c = 1, 2, each with G1, G1_Phi_nonzero, G1_deg_theta_Phi_ge_1, G4_resultant_nonzero and extra_point_check all true; and exactly one gcd entry with G4_gcd_nonzero = true. Rest of G4-b unchanged | the entry kinds written by runner_1.0.0's generation audit (the gcd entry has no G1 flags) |
| A1-2 (G4-f, S1 command) | "Nothing else is passed: no `--y2`, no `--mutant`" | For the four `Y2_K` jobs k00, k15, k20, k35, the command is the R18 command **plus `--y2`**, as the frozen S1 driver built it; for every other S1 job, unchanged. No `--mutant` anywhere | gen43_sweep.py `Y2_K = (0, 15, 20, 35)` (line 40), `run_job(..., y2=True)` appends `--y2` (lines 337–339), `stage_grid` runs the Y2_K jobs with y2=True (lines 569–572) |
| A1-3 (G4-d, T₂) | T₂ = the τ values in `rational_candidates`; T₁ = T₂ | T₂ = the τ values in `rational_candidates` ∪ `rational_candidates_without_points`; T₁ = T₂, with the same bijection and duplicate rules. **New required check** for each τ₀ in `rational_candidates_without_points` (and not in `rational_candidates`):
- g(θ, τ₀) is computed from route N's own Q̂(r) (Stage 0 code), and must not be identically zero.
- It is factored **completely** over Q (exact; python-flint `fmpq_poly.factor`), as c · ∏ pᵢ^eᵢ.
- The product is **re-multiplied and must equal g(θ, τ₀) exactly**. This proves no factor is missing.
- For **every** irreducible pᵢ (all of them, whatever their multiplicity eᵢ), the number of distinct real roots is counted exactly by Sturm's theorem over the whole real line.
- Every pᵢ with at least one real root must satisfy d₀(θ, τ₀) ≡ 0 mod pᵢ, by exact polynomial division.
- So there is no real crossing root with d₀ ≠ 0 over τ₀.
- The record lists each pᵢ, eᵢ, its real-root count and the divisibility result.
- No floating point is used anywhere.
- A τ₀ in both lists means INCONCLUSIVE, and so does a duplicate τ₀ within a list | runner_1.0.0 c26/l5.py line 488 writes the list; the independent checker l5check.py line 217 and l5gen.py line 135 read it as part of the rational set |
| A1-4 (G4-d, exact roots) | "`interval` isolates exactly one real root of p (Sturm count 1, p ≠ 0 at both ends)" | As before for a proper interval (lo < hi). For a **degenerate interval [x, x]** with x rational: p must be linear with p(x) = 0 exactly; then g(x, τ₀) = 0 and d₀(x) ≠ 0 are checked exactly, and the rank sequence and type are checked as for every entry | the records write an exact rational root as a degenerate interval (witness, τ = ±1/10, θ = 0) |

Everything else in v8 stands unchanged. That covers the other checks, the outcome rules, the STOP rules, the budget, R0-C, Step D, the controls and the labels.

## 2. Must-fail tests for the changed checks (run before the official run 2, at non-frozen or synthetic inputs)

| Test | Construction | Must |
|---|---|---|
| T-A1-1 | a non-frozen S2 record's gen_audit with one combination entry's `extra_point_check` = false, or a gcd entry's `G4_gcd_nonzero` = false, or one entry removed | G4-b fails |
| T-A1-2 | the dev re-run of a non-frozen job compared against a copy of its record with an added extra field | G4-f fails (extra field) |
| T-A1-3 | a non-frozen record's l5.json with τ₀ = 0 moved from `rational_candidates` to `rational_candidates_without_points` while g(θ, 0) has real roots with d₀ ≠ 0 there | G4-d fails (real crossing root over a "without points" τ) |
| T-A1-4 | an entry with a degenerate interval [x, x] where p(x) ≠ 0, and one where the linear p is replaced by a quadratic | G4-d fails both |
| T-A1-5 | a τ₀ listed in both `rational_candidates` and `rational_candidates_without_points`; a duplicate τ₀ in the second list | G4-d fails both |
| T-A1-6 | the factor-product re-multiplication check with one factor removed from the product (direct unit test of the check) | detected |

Each test is **executed**. Its input, the observed result and MATCH or MISMATCH are archived in the run-2 rehearsal outputs (`a1_tests.json`, with SHA-256) and quoted in the run-2 record. A MISMATCH in any test stops run 2 before it starts.

The existing G4-d tamper tests (wrong interval, wrong ranks, duplicate entry) are kept.

## 3. Run 2

- **Freeze.** A1 v2, as ratified, is final for run 2. No gate change of any kind is made during or after run 2 except by a separately reviewed and ratified amendment. Run 1's record and outputs are kept unchanged and are never overwritten; run 2 writes to a new output folder and a new record.
- **Code.** gen43-stage34 1.1.0. Only `stepS.py` (G4-b, G4-f command), `stepS_g4d.py` (A1-3, A1-4) and the driver version string change. The diff is quoted in the run-2 record. The Stage 0 and Stage 2 code and the pinned results are unchanged.
- **Scope.** The full pipeline is re-run from manifest_start, in a fresh output folder. R0-C and Step D are re-run unchanged; their reproduction digests must equal run 1's. A difference there is a STOP.
- **Rehearsal.** At the non-frozen S2 jobs b₂ = 2/5 and (1/3, 823/95296) only, plus the T-A1 tests, before the official run.
- **Outcome.** Run 2's table replaces run 1's only if the owner accepts run 2. Both records are kept.
- **Disclosure in run 2's record.**
  - Run 1, its outcome and this amendment's history are stated up front.
  - For A1-2, the record shows: (1) the v8 command; (2) the frozen driver's command (with `--y2`); (3) the four affected jobs; (4) the regenerated `Y2` field; and (5) the exact comparison result.
- **Owner re-run.** The owner re-runs run 2 on his own machine before acceptance. The reproduction digests must match.
- **Scope of any success.** A COMPLETE run 2 establishes that the registered computational checks passed within their stated scope. It does not validate the GEN43 physics as a whole.

## 4. Question for review (round 2)

Given the code evidence (E1–E4), are A1-1 to A1-4 faithful readings of the frozen records and code? Do the round-1 changes (exhaustive factorisation, executed tests, freeze, disclosure) meet the conditions you set? Is A1 v2 acceptable for ratification?
