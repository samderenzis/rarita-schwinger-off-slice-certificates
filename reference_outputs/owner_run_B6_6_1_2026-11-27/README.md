# Owner run of B6.6.1 (2026-11-27)

Run by the owner, Sam DeRenzis, on his own Windows PC (AMD Ryzen 9 9900X, Python 3.14), from an unmodified copy of the B6.6.1 package (its own `SHA256SUMS` all matched). Personal paths in the console logs are redacted to `<owner>`; nothing else was changed.

| File | What it is | Result |
|---|---|---|
| `console_unittest_svscaling_crossingcurve.txt` | console of `unittest`, `g5_svscaling.py`, `g5_crossing_curve.py` | 226 tests OK (3 skipped on Windows); 10/10 AGREE; 38/40 J2 + 3J1, the other 2 the on-slice [2,2,1,1] |
| `sv_out.json`, `cc_out.json` | JSON outputs of `g5_svscaling.py` and `g5_crossing_curve.py` | as above |
| `b64mut_out.json` | JSON output of `b64_mutation_check.py` (its console was not saved) | 9/12 killed; survivors as expected: true |
| `console_planted_bug_runner_147of147.txt` | console of `planted_bug_runner.py` (15 workers, 33 min) | `COMPLETE_PASS 147/147 caught` |
| `planted_bug_out/` | planted-bug results; `planted_bug_results.json` SHA-256 `64d539ad1ebfcc6137b969abd5197117687b01e54bc9b1a167462f16a8b61e4f` | 147/147 |
| `mutation_scan_out/` | mutation-scan results; `mutation_scan.json` SHA-256 `cddf073463c64b0faf68f6dcbbbbcab7e2fb5b95d3790796f61b6864667af9ed` | 522/557, exactly the 35 expected survivors |

This shows the package runs and reproduces on a second machine. It is not a check of the mathematics.
