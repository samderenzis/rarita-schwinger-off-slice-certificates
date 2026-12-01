# gen43_sweep 1.0.0: how to run it (owner re-run)

This is stage S1 of the gen43_sweep.py pre-registration v3: the crossing sweep over 37 couplings. ChatGPT gave it GO,
and Sam accepted it on 2026-12-01 at 10:25 CT. The code was written by Claude. It has been reviewed by AI only.

## What it needs

- The same Python as for the C26 runner, with python-flint, sympy and mpmath.
- The read-only certificates repository at `<work>\certs\rarita-schwinger-off-slice-certificates` (commit 0dce145).
  The run checks it against pinned hashes first.

## The command (PowerShell)

```powershell
$W = "<work>"
Expand-Archive "<BHMAP>\12_Paper3\GEN43_P3_SWEEP_RUNNER_2026-12-01_1310.zip" "$W\sweep1"
python "$W\sweep1\gen43_sweep.py" --repo "$W\certs\rarita-schwinger-off-slice-certificates" --out "$W\out_sweep_owner" --stage all --workers 20
```

Each coupling runs as its own process using about 0.1–0.3 GB, so 20 workers fit comfortably. Expect roughly 15–25
minutes on the 9900X.

## What to check at the end

1. `CALIB PASS`. Before it, the C26 calibration (21/21, 13/13 applicable bugs caught, only M3 equivalent), the
   witness digests `2f40409e…c201` and `1cc57594…b1b0`, and all five sweep bugs S-M1..S-M5 caught.
2. `Y2 PASS`: the four C26 couplings, with 28 / 28 / 24 / 16 points.
3. `completeness: 37/37 reported`.
4. The `GRID DIGEST sha256 = …` line, which must equal the digest in the results record.

The run is resumable: re-running the same command reuses finished couplings after checking their hashes. Any STOP
line means stop and send the log.
