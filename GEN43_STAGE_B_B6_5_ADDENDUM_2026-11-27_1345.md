# GEN43 Stage B — B6.5 addendum: owner full-run results and the mutation-scan survivors

Date: 2026-11-27 13:45 CT. Package version 0.7.6-stageB-B6.5. This builds on B6.4 (rev. 1015) and B6.4.1 (1135).
Authorization: the owner (Sam DeRenzis) authorized Python updates on 2026-11-27.
Scope: tests and tools only; no verifier logic was changed. Phase 2.1 stays frozen. No new physics stage was started. AI checking only, not human review. Passing tests ≠ mathematical correctness.

## 1. Owner runs on B6.4.1 (Windows, Ryzen 9 9900X, Python 3.14)

| Run | Result | Record |
|---|---|---|
| Unit tests | 178 run, OK, 3 skipped (symlinks), 109 s | console |
| `g5_svscaling.py` | 10/10 AGREE | console |
| `b64_mutation_check.py` | 9/12, survivors as expected | console |
| `planted_bug_runner.py` v1.0.2 | **COMPLETE_PASS 144/144**; baseline pipeline + unit tests pass; 31 m 20 s | JSON sha256 `6a8543e48fd4abdb09af4332f6960439ac7f507884e869e47c5e75bd7d79436e` |
| `mutation_scan.py` v1.0.0 | **468/556 = 84.2 %**, 88 survived | JSON sha256 `7539d7277b1f4c3a35a0ac1b4286aadea935018950b52341fd185a9de4dcb76f` |

**Planted-bug audit.**
- The JSON names the failing test for every unit-test catch: 25 catches, each by a relevant test. None depends on a test that already failed before any bug was planted.
- This is the first planted-bug run whose catches are all genuine.

**Correction to earlier statements.** The 148/160 mutation figure came from a 160-mutant sample. On all 556 mutants the score is 84.2 %. The 12 sample survivors argued equivalent at the time were only part of the picture: the unsampled mutants included real gaps, some of which could make a check unsound.

## 2. The 88 survivors

The method for each survivor:
1. read the mutated line;
2. write a targeted test where the change is observable;
3. confirm the kill by planting that exact mutant (same AST generator as `mutation_scan.py`) and running the new tests;
4. otherwise give the reason it is equivalent.

Build-machine result: **53 now KILLED, 32 EQUIVALENT, 3 UNRESOLVED.**

### 2a. Gaps that could make a check unsound (all now killed)

| Mutant | Change | Consequence if it happened | Test |
|---|---|---|---|
| interval-044, -047 | `Iv.sign()` uses ≥ / ≤ | [0, 1] reported as strictly positive | `test_sign_is_zero_when_touching_zero` |
| interval-049 | `hi < 1` | [−1, ½] reported negative | `test_sign_of_small_one_signed_intervals` |
| boxcheck-065 | D − δ → D + δ | the denominator margin is not enforced in rational containment | `test_denominator_margin_is_enforced` |
| boxcheck-073 | hi·D → hi + D | wrong upper containment test | `test_upper_bound_uses_hi_times_D` |
| linalg-060 | max → min | Krawczyk ‖I − RB‖ bound too small (used in `verifier.py`) | `test_inverse_norm_bound_takes_worst_row` |
| linalg-037, -040 | Bareiss pivot search / zero column | wrong determinant | `test_bareiss_*` |
| qsqrt-041 | sign of t uses 1 not 0 | wrong sign of a + b√d when \|t\| < 1 | `test_sign_when_square_gap_is_small` |
| numth-026 | ≥ → > at the Miller–Rabin bound | n = 3317044064679887385961981 is **composite** but passes all 13 bases; it would be called prime (`is_prime` is used in `irreducible.py`) | `test_miller_rabin_guard_at_bound` |
| poly-080 | `or` → `and` | Sturm count allowed when only one endpoint is a root | `test_count_roots_argument_checks` |
| poly-090, -092 | content / sign normalization | non-primitive or wrongly signed integer polynomial | `test_primitive_int` |

### 2b. Precision, contract and termination gaps (killed)
- **interval:** 007, 014, 024, 048.
- **boxcheck:** 008, 009, 010, 013, 017, 019, 020, 021, 022, 043, 056, 057, 058, 070, 075, 076, 077, 078, 083, 084.
- **poly:** 056, 057 (`powmod`, currently unused), 066, 078.
- **aeval:** 003 (ValueError escaped where the handlers catch AEvalError), 033, 035, 037, 038, 039, 041, 049.
- **mpoly:** 064.
- **numth:** 000, 005, 046.

Four of these kill by time-out, which the scan counts as killed: boxcheck-019 and -021 and poly-057 (infinite loops), and aeval-039 (default width 0).

### 2c. Equivalent: no observable behaviour change (32)

| Mutants | Reason |
|---|---|
| interval-023, -025 | lo = 0 or hi = 0 boundary of an even power: both branches return the same interval |
| poly-016, -022, -023, -032, -034 | result arrays are padded with extra zeros, which `norm()` strips; mul by ZERO gives ZERO either way |
| poly-058, -059, -061, -063 | the `squarefree_part` / `is_squarefree` short-cut for degree ≤ 0 or ≤ 1 gives the same result through the general branch |
| poly-070, -072 | `_sign(0)`: in a valid Sturm sequence an interior zero has neighbours of opposite sign, so the variation count is unchanged; endpoint roots are rejected first |
| poly-091, -093 | the leading integer coefficient is never 0 |
| aeval-012, -013 | `_theta_is_root_of` is only called with deg g ≥ 1 |
| aeval-044, -046 | the rational path is reached only after `is_zero` returned False, so v ≠ 0 |
| aeval-063, -066 | p_i(h(θ)) = 0 and p_i(a_i), p_i(b_i) ≠ 0, so h(θ) never equals an endpoint |
| linalg-010, -022 | `else 0` vs `else 1` only matters for an empty matrix, and then there are no rows |
| linalg-036, -038 | the extra last Bareiss step, or a search starting at the zero pivot itself, gives the same result |
| qsqrt-017, -019, -022, -024 | a = 0 or b = 0 cases return the correct sign through the other branches (checked by hand for all four sign cases) |
| qsqrt-038, -040 | t ≠ 0 always, because √d is irrational |
| numth-006 | p is never equal to the even bound 10⁷ |

### 2d. Unresolved (3)

numth-029, -036 and -037 add one or two extra squarings to the Miller–Rabin loop.
- They agree with SymPy's `isprime` on every odd n < 2,000,000, but are **not proven** equivalent.
- An extra squaring could accept a composite n with a^(n−1) ≡ −1 (mod n) for all 13 bases. No such n is known, but it is not excluded.
- Recorded as OPEN, low risk. `is_prime` is used only to choose primes for the modular irreducibility test.

## 3. Changes in B6.5
1. `gen43_trackb/tests/test_stage_b65_mutation_gaps.py`: 35 targeted tests, stdlib only, under 2 s plus about 2 s for `divisors(10¹⁴)`.
2. `tools/mutation_scan.py` v1.1.0: the detector now also runs `test_stage_b64_literature` and `test_stage_b65_mutation_gaps`. The scan is still deterministic and enumerates the same 556 mutants.
3. Version 0.7.6-stageB-B6.5. Verifier code is unchanged.

**Build machine:**
- **213 tests OK**;
- Stage B pipeline: ALL PASS, 98/98 negative controls, deterministic SHA256SUMS sha256 `5a8f011953b481883795b34eb9b34b892477e28907ee4a722df57b6bb0835369`;
- Stage A self-test: ALL PASS, `7ac8bb547170ffc85d85412dd6508aa419b60f68a9855a88efa1f6ddb09e4fca`.
- The full 556-mutant rescan was **not** run here (2-core container). The owner's run is the authoritative one.

## 4. Owner re-run (B6.5 package)

```
python -m unittest discover -s gen43_trackb/tests -t .
python tools\mutation_scan.py --workers 10
python tools\planted_bug_runner.py --zip %USERPROFILE%\Downloads\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
```

Expected:
- `Ran 213 tests ... OK (skipped=3)`.
- Mutation score about **521/556 = 93.7 %**, with the 35 survivors exactly those listed in §2c and §2d. Any other survivor is a finding.
  - The scan takes longer than before: every mutant now runs two more test files, and 4 mutants are killed only at the 300 s time-out.
- Planted-bug runner: `COMPLETE_PASS 144/144`.
- `g5_svscaling.py` and `b64_mutation_check.py` are unaffected (no source change); re-running them is optional.
