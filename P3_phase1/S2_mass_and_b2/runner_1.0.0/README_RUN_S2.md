# gen43-s2 1.0.0: how to run it (owner re-run)

This is stage S2 of GEN43 Paper 3 (other values of m and b), under pre-registration v7
(GEN43_P3_S2_PREREGISTRATION_2026-12-02_2013.md). ChatGPT gave the plan GO, and Sam accepted it on 2026-12-02 at
20:15 CT. The code was written by Claude. It has been reviewed by AI only.

- The folder is the S3 runner (gen43-s3 1.0.0, which contains gen43-sweep 1.0.0 and the C26 runner) plus the S2 files.
  `DEVIATIONS_S2.md` lists every new file and every change to a copied file.
- The runner's code hash (printed on the first log line) must be
  `a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45`.
- `tests/` holds the fix and controller tests. They are not part of the hash.

## The command (PowerShell)

```powershell
$W = "<work>"
Expand-Archive "<BHMAP>\12_Paper3\GEN43_P3_S2_RUNNER_2026-12-02_2123.zip" "$W\s2"
python "$W\s2\gen43_s2\gen43_s2.py" --repo "$W\certs\rarita-schwinger-off-slice-certificates" --out "$W\out_s2_owner" --stage all --workers 20
```

Any `*** STOP` line means: stop, and send the log `S2_LOG.txt`.
