# GEN43 Stage B — B6.4.1 addendum: owner run results, the B6-13 finding, runner v1.0.2

Date: 2026-11-27 11:35 CT. Package version 0.7.5-stageB-B6.4.1. Read this together with the B6.4 addendum (rev. 1015).
Authorization: the owner (Sam DeRenzis) authorized Python updates on 2026-11-27.
Phase 2.1 stays frozen. No new physics stage was started. AI checking only, not human review. Passing tests ≠ mathematical correctness.

## 1. Owner runs on the B6.4 package (rev. 1015), Windows, Ryzen 9 9900X, Python 3.14

| Run | Owner result | Expected |
|---|---|---|
| Unit tests | 174 run, OK, 3 skipped, 107 s | 174 OK |
| `g5_svscaling.py` | 10/10 AGREE, slopes identical to the build machine | 10/10 |
| `b64_mutation_check.py` | 9/12 killed; same kills, same 3 equivalent survivors | 9/12 |
| `planted_bug_runner.py` v1.0.1 | **143/144, FAIL: B6-13 not caught**; 27 min wall; JSON sha256 `b67746e8dff1138583671844f7936bddf5671d92dfa8d6f94fe29da237cc9d09` | 144/144 |

The 3 skips are the symlink tests (2 in Stage A, 1 in B6.3), which need administrator rights on Windows. They are expected.

## 2. The B6-13 finding

- **Mutant B6-13** starts the zero-speed rank sequence at A² instead of A.
- **Why the current tests can't see it.** At every real zero-speed point the root x = 0 is semisimple, so rank A = rank A² and the output ([12, 10, 10]) is identical. The handler is right; no test exercised it on a Jordan case. This is a coverage gap.
- **Why the owner's B6 run (0420 package) said CAUGHT.** That run used runner v1.0.1, whose baseline checked only the pipeline, not the unit tests. On Windows, the 0420 unit tests had one failure before any bug was planted: K1, `test_backslash_member`, fixed in B6.1. So every mutant that survived the pipeline was reported "caught by unit tests". The run's own JSON shows which ones were false:
  - real unit-test catches show `failures=2` or more (the real failure plus K1);
  - **B6-04 and B6-13 show `failures=1`**, i.e. K1 alone, so they were false catches.
- **Correction to the record.** That run's "133/133" was **131 genuine catches plus 2 false ones.**
  - B6-04 is now genuinely caught by the pipeline, thanks to the B6.2 negative controls (owner's B6.4 run: CAUGHT, 128 s).
  - B6-13 was not caught until this fix.

## 3. Fixes (B6.4.1)

1. **`mv/g5_claims_b6.py`.** The rank-sequence loop was moved, line for line, into a new `_power_ranks(cm, Am, n)` helper. Behaviour is unchanged; the Stage B deterministic output hash was identical before and after the move (`f8a9990e…` with both at version 0.7.4). After the version bump the hash is `c6e677e0f628605a9fe77e1b0cd8611f56061679576745c0a216bc1356a26490`, because the package version is recorded in the run manifest.
2. **4 new tests** (`TestZeroSpeedPowerRanks` in `test_stage_b64_literature.py`). Planted Jordan matrices over Q(√2):
   - J2(0) ⊕ invertible gives [4, 3, 2, 2];
   - √2·J3(0) gives [3, 2, 1, 0, 0];
   - a semisimple zero gives [3, 1, 1];
   - i·J2(0) ⊕ √2 gives [3, 2, 1, 1].

   With B6-13 planted, 3 of the 4 fail. The fourth, the semisimple case, cannot fail by construction.
3. **`tools/planted_bug_runner.py` v1.0.2.**
   - The baseline now requires the unit tests to pass as well as the pipeline; otherwise VERDICT: ERROR.
   - Every unit-test catch records the names of the failing tests (`failing_tests`, in both JSON and CSV), so a catch can be audited.
   - Build machine: B6-13 is CAUGHT by `test_jordan_block_at_zero`, `test_jordan_block_of_size_three` and `test_jordan_block_with_imaginary_entry`. The baseline unit tests passed (150 run, 4 skipped in the package-only snapshot).
4. **`tools/RUNNER_README.txt`** updated: 144 mutants, B6 24/24, the v1.0.2 baseline rule, and `failing_tests`.

## 4. Build-machine results (B6.4.1)

- Full unit suite: **178 tests OK**.
- `b64_mutation_check.py`: **9/12, survivors as expected**.
- Stage B pipeline: **STAGE B CHECKS ALL PASS**, negative controls 98/98.
- `g5_svscaling.py`: unchanged code, 10/10 earlier.

## 5. Owner re-run (B6.4.1 package)

From the extracted folder:

```
python -m unittest discover -s gen43_trackb/tests -t .
python tools\g5_svscaling.py --json sv_out.json
python tools\b64_mutation_check.py --json b64mut_out.json
python tools\planted_bug_runner.py --zip %USERPROFILE%\Downloads\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
python tools\mutation_scan.py --workers 10
```

Expected:
- `Ran 178 tests ... OK (skipped=3)`
- `10/10 AGREE`
- `9/12 killed; survivors as expected: True`
- `VERDICT: COMPLETE_PASS   144/144 caught`, with B6 24/24. The baseline now takes a few minutes longer because it also runs the unit tests.
- The mutation scan's modules are unchanged by B6.4.1.
