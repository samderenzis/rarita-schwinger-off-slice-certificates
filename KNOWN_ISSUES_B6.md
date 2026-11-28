# GEN43 Track B — B6 known issues (found after release, 2026-11-27 04:13 CT)

> **K1 is FIXED in B6.1** (see `GEN43_STAGE_B_B6_1_ADDENDUM_2026-11-27_0450.md`). This file is kept as the record of the issue.

## K1. `test_backslash_member` fails on Windows (test portability; checker safe)

- **Observed:** the owner's Windows run of the unit tests (Python 3.14.7, Windows 11) gave 74 tests, 1 failure, 2 skipped.
  - The failure: `test_stage_b1.BundleM0Test.test_backslash_member` returned `member_check` 'PASS' where 'FAIL' was expected.
  - On the Linux build machine all 74 tests pass.
- **Cause:** Python's `zipfile` normalizes member names on Windows. `zipfile._sanitize_filename` replaces `os.sep` (`\`) by `/` both when a zip is written and when it is read; the raw name stays in `ZipInfo.orig_filename`.
  - The test writes a member `rarita-schwinger-off-slice\x.py`. On Windows it is stored and read back as `rarita-schwinger-off-slice/x.py`, a legitimate in-bundle name, so the M0 member check passes it.
  - `bundle_m0._check_member_name` inspects `info.filename`, the normalized name.
- **Safety:**
  - On Windows a backslash traversal such as `TOP\..\evil.py` becomes `TOP/../evil.py` and is still rejected by the `..` rule.
  - Drive names such as `C:\x` keep the `:` and are rejected.
  - So no unsafe member is accepted. The difference is that Linux rejects any backslash, while Windows accepts a backslash used purely as a separator.
- **Effect on B6 results:** none.
  - The real frozen bundle has no backslash members; M0 gives 129/129 MATCH on both machines.
  - All 328 certificates, the 90 negative controls and the 133/133 planted-bug run are unaffected.
- **Fix planned for the next revision:**
  - Check `info.orig_filename` as well as `info.filename` in `_check_member_name`, so both platforms reject backslashes.
  - Build the test zip so that it holds a raw backslash on every platform.
  - It is not changed inside B6, because that would change the code covered by the owner's planted-bug run (package manifest `2907c013…`).
