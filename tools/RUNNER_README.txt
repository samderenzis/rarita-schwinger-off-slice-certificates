GEN43 planted-bug runner (tools/planted_bug_runner.py) v1.0.2 (mutant list as of B6.6).
It tests the VERIFIER (that its checks can fail), not the physics.

From the folder that contains gen43_trackb\ and tools\ :

  python tools\planted_bug_runner.py --zip PATH\TO\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10

- Runs all 147 mutants (Stage A 51 + Stage B 96) with 10 at a time. First it checks that the UNMODIFIED package passes
  (baseline: pipeline AND unit tests, new in v1.0.2); if not, it stops with VERDICT: ERROR.
- Progress line per mutant; heartbeat every 60 s.
- Results: planted_bug_out\planted_bug_results.json and .csv, plus "sha256(JSON) = ..." printed at the end.
- Expected end: "VERDICT: COMPLETE_PASS   147/147 caught". Per-group line: A 51/51, B1 28/28, B2 5/5, B3 14/14, B4 10/10, B5 12/12, B6 27/27.
- For mutants caught by unit tests, the JSON/CSV list the failing test names (failing_tests), so a catch can be checked.
- Ctrl-C writes a partial report; rerun the same command with --resume to continue.
- Subsets: --suite B, or --group B6,B1  (B1 = the former "untagged" group), or --only "text".
