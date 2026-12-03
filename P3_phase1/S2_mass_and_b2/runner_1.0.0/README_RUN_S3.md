# gen43-s3 1.0.0: how to run it (owner re-run)

This is stage S3 of GEN43 Paper 3 (the coupling coefficient c), under pre-registration v9
(GEN43_P3_S3_PREREGISTRATION_2026-12-01_1732.md). ChatGPT gave it GO, and Sam accepted it on 2026-12-01 at 17:34 CT.
The code was written by Claude. It has been reviewed by AI only.

The folder is a copy of gen43-sweep 1.0.0 (S1) plus the S3 files:
- `gen43_s3.py` (the driver);
- `c26/model_c.py` (the c-parametrised engines);
- `c26/s3zero.py` (S3-0, the Ŷ derivation, the checker and the structure);
- `DEVIATIONS_S3.md`.

Three S1 files differ from S1; DEVIATIONS_S3.md (D-S3-2, D-S3-3) lists the exact changes:
- `c26/common.py`: a certificate guard;
- `gen43_sweep.py`: a `--c` option.

## What it needs

- The same Python as for S1, with python-flint, sympy and mpmath.
- The read-only certificates repository at `<work>\certs\rarita-schwinger-off-slice-certificates`. It must contain
  `B6_audit_q_free\bhmap_defs.py`. The run checks the pinned certificate hashes first.

## The command (PowerShell)

```powershell
$W = "<work>"
Expand-Archive "<BHMAP>\12_Paper3\GEN43_P3_S3_RUNNER_2026-12-02_1659.zip" "$W\s3"
python "$W\s3\gen43_s3\gen43_s3.py" --repo "$W\certs\rarita-schwinger-off-slice-certificates" --out "$W\out_s3_owner" --stage all --workers 20
```

Expect about 10–15 minutes. Most of that is the S1 calibration re-run; the S3 part takes about 5 minutes.

## What to check at the end

1. `S1 calibration: PASS`.
2. `X1 PASS, X2 PASS`, and all eight planted bugs `caught`.
3. The Ŷ line:
   `Yhat over K(c): EMPTY over K(c); residual roots in c: ['-1/3']; at -1/3: solvable=True, dim=0`.
4. The grid: `-1/3: APPLICABLE` and the other eight `NOT APPLICABLE`, each with structure `SAME`.
5. The line `S3 GRID DIGEST sha256 = …`, which must equal the digest in the results record.

Any `*** STOP` line means stop and send the log (`S3_LOG.txt`).
