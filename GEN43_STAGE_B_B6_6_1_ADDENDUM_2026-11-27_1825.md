# GEN43 Stage B — B6.6.1 addendum: a test-masking regression introduced by B6.6, found by the owner's run

- **Date:** 2026-11-27 18:25 CT. **Package version:** 0.7.8-stageB-B6.6.1. **Verifier:** unchanged from B6.6 (`gen43-mv/0.7.3-B6.6`).
- **Authorization:** under the owner's B6.6 approval (2026-11-27 17:08 CT); this repairs B6.6's own change.
- AI checking only, not human review.

## 1. What the owner's run found

The owner ran `planted_bug_runner.py` v1.0.2 on B6.6 (Windows, 11 workers, 40 m 32 s).

- **Result:** VERDICT **FAIL, 146/147**. **B1-16** ("C detS0 box: factor sign not required") was NOT CAUGHT.
- **Baseline:** pipeline and unit tests both passed.
- **Record:** JSON sha256 `0f709ecf954ad5773f28ff98b7c310c6a36d8dfcf74a53665f7b056ab8d29c64`.

## 2. Cause (Claude's error in B6.6)

B6.6 made the public `verify()` return INCONCLUSIVE for any certificate with `depends_on` (review item C4-1). Some handler-level tests still called `verify()` on such certificates and **expected INCONCLUSIVE or REFUTED**. With a bug planted, the handler returned CERTIFIED, the new wrapper turned that into INCONCLUSIVE, and the test still passed, so the bug was **masked**.

- **The case that surfaced:** `test_stage_b2.test_detS0_box_unproven_sign_is_inconclusive`, which used to catch B1-16.
- **Why B6.6's sweep missed it:** the sweep only switched tests that *failed* after the change. Tests whose expected verdict was not CERTIFIED kept passing, and they were exactly the ones that could be masked.

## 3. Fix

- Every handler-level test call to `verify()` is now `verify_one()`: in `test_stage_a`, `test_stage_b1`, `test_stage_b2`, `test_stage_b4` and `test_stage_b62_properties`, in addition to the B6.6 changes in `b3`, `b5`, `b6` and `b63`.
- Only `test_stage_b66_review_items` calls the public `verify()`; it tests the wrapper itself.
- No verifier or certificate code changed.

## 4. Verification (build machine)
- **Unit tests:** 226 OK.
- **Re-check of every planted bug that the unit tests (not the pipeline) must catch:** all **29 CAUGHT**, each by its named test. That is the 25 from the owner's B6.5 run plus B6-03, B6-25, B6-26 and B6-27. **B1-16 is caught again** by `test_detS0_box_unproven_sign_is_inconclusive`.
- **Stage B pipeline:** ALL PASS, 98/98. All 328 verdicts, reasons and details, and all 98 negative-control results, are identical to B6.5. Digest `e3ce751a9fdb75f3b2e832c668c00c4d82f5e1e1bc167001bd3e8bd05aa8bb2c`.
- **Stage A self-test:** ALL PASS, `31f1a6eea3f347b85131b31b53b0debf5cb9678b84eb617b153f52ee94e343f5`.

## 5. Lesson recorded
When a change can only *weaken* a verdict (CERTIFIED → INCONCLUSIVE), the tests that can be masked are those expecting a weak verdict, not those that fail. Tests that check one handler must call the single-certificate entry point. The owner's full planted-bug run caught this, and that run remains required before any release.

## 6. Owner re-run (B6.6.1)
Run the same six commands as in the B6.6 addendum §5, from the B6.6.1 folder.

Expected:
- `226 … OK (skipped=3)`
- `10/10 AGREE`
- `38/40 …`
- `9/12 … True`
- **`COMPLETE_PASS 147/147`**
- about `522/557`, with the same 35 survivors as B6.5

The B6.6 mutation scan, if it was started, should be discarded: the masking could also affect it.
