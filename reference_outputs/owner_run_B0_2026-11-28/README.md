# Owner run of Stage B0 (S10), 2026-11-28/29

Windows, Python 3.14, Ryzen 9 9900X. Record: `../../b0_docs/GEN43_STAGE_B0_RESULTS_RECORD_2026-11-29_0030.md`.

- `certificates_b0/`, `controls_b0/`, `b0_report.json`, `m0_record.json`, `verified_inputs.json`, `run_manifest.json`,
  the planted-bug, mutation-scan and det S⁰ map results: as produced by the run, unchanged. Their hashes match the results
  record.
- `manifest_m1.json` … `manifest_m5.json`: the run manifests `m1.json` … `m5.json`, renamed. In `m1`, `m2`, `m4` and `m5`
  the owner's Windows user name in file paths is replaced by `<owner>`, so their SHA-256 differ from the hashes listed in
  the results record (§5), which are of the unredacted files. `m3a` and `m3b` contained no personal path and are unchanged.
- Not included: the 378 per-claim verdict files in `outB0/deterministic/verifier/`. Re-running B0 recreates them; the
  deterministic SHA256SUMS of the full output is `663576d5565d3b99392dad4be86b978b19ea72badbcd1367352584191dc33507`.
- Pre-registration v2 Addendum 2 is filed under its proposal name (`…_ADDENDUM_2_PROPOSED_…`); the owner approved it on
  2026-11-28 at 21:35 (SHA-256 `8c125f8d…52d0`), as recorded in the results record §1.
