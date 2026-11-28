# GEN43 Stage B — B6.6 addendum: review items fixed

- **Date:** 2026-11-27 17:30 CT.
- **Package version:** 0.7.7-stageB-B6.6. **Verifier:** `gen43-mv/0.7.3-B6.6`.
- **Authorization:** the owner (Sam DeRenzis) approved B6.6 on 2026-11-27 17:08 CT ("I approve all actions", in reply to the B6.6 proposal in the Stage B review record).
- **Scope:**
  - the items carried forward by the AI review: `GEN43_STAGE_B_REVIEW_RECORD_2026-11-27_1715.md`;
  - one verifier API change (C4-1);
  - three defensive checks;
  - tests;
  - one NUM tool;
  - documentation.
- **Not in scope:** no certificate, generator or physics result changed. Phase 2.1 stays frozen, and no new physics stage was started (B0, B1, B7, B8 and B10 still need their own authorization).
- AI checking only, not human review. Passing tests ≠ mathematical correctness.

## 1. Changes

| Item | Change | Files |
|---|---|---|
| **C4-1** (medium) | **`verify()` is dependency-safe.** A certificate with a non-empty `depends_on` is no longer returned CERTIFIED by `verify()` alone. It is returned INCONCLUSIVE, with the reason "dependencies not checked by verify(): use verify_batch / verify_all", and `details.own_checks_verdict = CERTIFIED`. The former function is kept, unchanged, as **`verify_one()`**. `verify_batch()` and the negative controls use it, so pipeline outputs are unchanged. | `mv/verifier.py`, `stageb/run.py`; tests that check one handler in isolation now call `verify_one` (`test_stage_b3`, `b5`, `b6`, `b63`) |
| **P2-1** | The meaning of the verdicts is documented: REFUTED refutes the *certificate* (a claimed identity or a claimed sub-proof), not necessarily the mathematical property. | `mv/verifier.py` docstring, `README_STAGE_B.md` |
| **P2-4** | `prove_nonneg` raises ValueError if the polynomial's number of variables ≠ the box dimension. | `mv/boxcheck.py` |
| **P2-6** | `d0_sign` must be the integer 1 (`True` or `1.0` → ERROR). | `mv/g5_claims_b6.py` |
| **P2-8** | `_power_ranks` requires an n × n matrix. | `mv/g5_claims_b6.py` |
| **C4-2** | An exact (not sampled) monotonicity test: each det S⁰ zero branch is ε_k(μ) = α_k μ + β_k/μ, and both magnitudes have negative derivative on [1/10, 17/100]. It matches the auditor's f₁, f₂. Plus 0 < fraction ≤ 1 and E > 0 for every B6 strip. | `tests/test_stage_b66_review_items.py` |
| **P1-1** | A NUM test: spectrum of P(ξ) = spectrum of P(ρ₁, 0, ρ₂, 0) at random covectors (B14 reduction). | same |
| **P1-12** | A NUM tool, `tools/g5_crossing_curve.py`, plus a test: the Jordan structure along the light-cone crossing curve (§2). | `tools/`, test file |
| **R-1** | `README_STAGE_B.md` rewritten for B6.6. | `README_STAGE_B.md` |
| — | Planted bugs: B6-03's pattern updated to the strengthened line; new **B6-25** (`verify()` certifies with unchecked dependencies), **B6-26** (dimension mismatch accepted) and **B6-27** (non-square matrix accepted). Total 147 (A 51, B 96). | `tools/planted_bug_check_b.py`, `tools/RUNNER_README.txt` |
| — | Mutation scan v1.2.0: the detector adds `test_stage_b66_review_items`. 557 mutants (boxcheck +1: the new dimension check, killed). | `tools/mutation_scan.py` |

## 2. New NUM result: the Jordan block persists along the crossing curve (P1-12)

- **Setup:** at μ = μ_w = √(823/47648), π′ = 0, for τ ∈ {1/50, 1/20, 1/10, 3/20, 1/5, 3/10, 2/5, 1/2, 3/5, 7/10}, the real roots ε of the crossing condition Q̂(x = 1 + τ², μ_w, ε, τ) = 0 were found, using the certified Q̂. At each root, the singular-value slopes of P − (λ* + d)·1 were computed (60 digits).
- **Result:** **38/40 off-slice crossings show J2 ⊕ 3J1.** The other 2 are one merged crossing at τ = 1/10, ε = 0 (the Pauli slice) with pattern [2, 2, 1, 1], i.e. J2 ⊕ J2 ⊕ 2J1. This agrees with the paper's on-slice witness structure, as reported by the P3 literature check from the owner's preprint.
- **Reading:** the non-diagonalizability found at the 4 certified B36 points is not isolated. In the sampled range it holds along the crossing curve. This is NUM, not proof.
- **The witness itself is reproduced:** the τ = 1/10 entries include the certified B36 point ε ≈ 9.95787 and the on-slice witness.
- Owner-machine output is to be recorded; build-machine output is in `reference_outputs/b66_build_machine/`.

## 3. Wording errata (supersede earlier documents where they conflict; earlier files are kept unedited)

| Where | Earlier wording | Corrected wording |
|---|---|---|
| Release record 1545 §2 (C4-3, P1-6) | "τ = 0 double roots (B37) and zero-speed points (B41): semisimple" | "semisimple **at the 3 + 3 certified points**; not over whole surfaces" |
| Review prompts and summaries (P1-1) | "directions reduced to one ray" | "every covector reduced to the one-parameter family ξ′(τ), τ ∈ [0, 1], by B14 rotation equivariance (DERIVED)" |
| Summaries (P1-4, P1-5) | "not strongly hyperbolic" (unscoped) | "the frozen-coefficient principal symbol is not diagonalizable at 4 certified points (3 inside the certified real-root boxes), hence not strongly hyperbolic there; NUM: the same along the sampled crossing curve" |
| B6.4 addendum L1 (P3-2) | the identity attributed to arXiv:2606.17139 eq. 15 | the identity is due to **Deser–Waldron, hep-th/0112182 §2.1** (just before eq. 8); also used in 2606.17139 eqs. 14–16 |
| `README_STAGE_B.md` (R-1) | revision B6.3, 145 tests, owner run PENDING | rewritten for B6.6 |
| B6.5 addendum §1 / release record (P1-10) | "144/144 planted bugs" as evidence of correctness | planted bugs show the verifier **catches faults** (author-written plus an automatic scan); they do not show the certificates are correct |

## 4. Verification (build machine, Linux, Python 3.13)

| Check | Result |
|---|---|
| Unit tests | **226 OK** (213 + 13 new) |
| Stage B pipeline | **ALL PASS**: 328/328 CERTIFIED, 98/98 negative controls, digest `10fb3f8cb0b22a431160ca76fa7eb6f783085f7e62df6ca5bdc7fc38f53b9665` |
| **Verdicts vs B6.5** | **All 328 certificate verdicts, reasons and details, and all 98 negative-control results, are identical to B6.5.** Only the version strings changed. |
| Stage A self-test | ALL PASS, `66a0c50fc52bf935dd139fa1dad436d37b7f7709c09aa7281428a5d1a44c2dc1` |
| Planted bugs | all 147 patterns apply exactly once; B6-03, B6-25, B6-26, B6-27 confirmed CAUGHT (by `test_d0_sign_must_be_int_one`, `test_verify_does_not_certify_with_unchecked_dependencies`, `test_prove_nonneg_rejects_dimension_mismatch`, `test_power_ranks_needs_square_n_matrix`) |
| New mutation site | boxcheck-007 (`!=` → `==` in the dimension check): KILLED |
| `b64_mutation_check.py` | 9/12, survivors as expected |
| `g5_crossing_curve.py` | 38/40 J2 ⊕ 3J1, 2 on-slice J2 ⊕ J2 ⊕ 2J1 |

The full planted-bug run (147) and mutation scan (557) are for the owner's machine.

## 5. Owner re-run (B6.6)

```
python -m unittest discover -s gen43_trackb/tests -t .
python tools\g5_svscaling.py --json sv_out.json
python tools\g5_crossing_curve.py --json cc_out.json
python tools\b64_mutation_check.py --json b64mut_out.json
python tools\planted_bug_runner.py --zip %USERPROFILE%\Downloads\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
python tools\mutation_scan.py --workers 10
```

Expected:
- `226 … OK (skipped=3)`
- `10/10 AGREE`
- `38/40 crossings show J2 + 3J1`
- `9/12 … True`
- `COMPLETE_PASS 147/147` (B6 27/27)
- about `522/557`, with the same 35 survivors as B6.5
