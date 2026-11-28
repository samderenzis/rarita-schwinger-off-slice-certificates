# GEN43 Track B — Stage B, revision B6.1 (fix addendum)

> **B6.1 (superseded by B6.3, which contains all B6.1 changes).**

- **Written:** 2026-11-27, by Claude. **Not human-verified.** AI agreement is not human review.
- **Owner instruction (2026-11-27 04:15 CT, verbatim):** *"lets fix it i'll rerun the thing i guess right?"*. This refers to known issue K1 in `KNOWN_ISSUES_B6.md`.
- **Scope:**
  - One verifier-side fix, one test change, one new planted bug, and a runner usability fix.
  - No certificate, claim handler or mathematical result changed.
  - The frozen bundle is still read only through the M0 record. Nothing was committed or pushed.

## 1. What changed

| File | Change | Why |
|---|---|---|
| `gen43_trackb/stageb/bundle_m0.py` | The member-name check now also inspects `ZipInfo.orig_filename` (the raw name in the zip), not only `ZipInfo.filename` | On Windows, Python's `zipfile` turns `\` into `/` in `filename`, so a backslash member passed the check there but failed it on Linux (K1). Both platforms now reject backslashes |
| `gen43_trackb/tests/test_stage_b1.py` | `zip_bytes` stores member names exactly as given on every platform (it sets `ZipInfo.filename` after construction). New test `test_raw_name_checked` simulates a safe normalized name with a backslash raw name | Makes `test_backslash_member` platform-independent and tests the new check directly |
| `tools/planted_bug_check_b.py` | New planted bug B6-14: "M0 raw zip name (orig_filename) not checked" | A check that no test can trip is untested |
| `tools/planted_bug_runner.py` | v1.0.1: stops with `zip not found: …` if the `--zip` file does not exist | v1.0.0 reported this as a baseline FAIL (§6a of the B6 report) |
| `gen43_trackb/__init__.py` | Version `0.7.1-stageB-B6.1` | — |

## 2. Checks on the build machine (Linux, Python 3.13)

- **`stageb --regenerate`:** 328 certificates CERTIFIED, 90/90 negative controls, regeneration byte-identical (MATCH).
  - Digest `03dad19a85329831079127e03bd01c642f835d93d5aa596f19ae316632380dd2`.
  - It differs from B6's `e27409b8…` only in `package_version` (checked by diff).
- **`unittest`:** 75 tests OK (74 + `test_raw_name_checked`).
- **`selftest`:** ALL PASS, digest `d40f9633cb772b98f5a83fa6f383d0cae6edcb1137a73803ed978a876a54f490` (version string only).
- **Windows simulation on Linux:** `zipfile.os.sep` was patched to `\`, so zipfile normalizes names as on Windows.
  - Without the fix: `test_backslash_member` fails with `'PASS' != 'FAIL'`, the owner's exact failure.
  - With the fix: it passes, as do `test_raw_name_checked` and `test_traversal_member`.
- **New planted bug B6-14,** run with runner v1.0.1: baseline Stage B PASS, then CAUGHT.

## 3. The owner's runs of B6.1

- **Planted-bug runner (134 mutants: Stage A 51 + Stage B 83):** not run separately: the owner tests B6.1 together with B6.3; see the B6.3 addendum
- **Unit tests on Windows:** expected 75 tests OK, 2 skipped (symlinks), and no longer the B6 failure.

## 4. Status

- K1 is fixed, pending the owner's Windows confirmation.
- All B6 results (§1–§9 of the B6 report) carry over unchanged; no certificate changed.
- The B6 report remains the record of the owner's B6 run, COMPLETE_PASS 133/133 on package manifest `2907c013…`. This addendum records the B6.1 run, run on a new package manifest. Short form: not run separately: the owner tests B6.1 together with B6.3; see the B6.3 addendum.
