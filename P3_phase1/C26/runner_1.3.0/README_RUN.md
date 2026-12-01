# C26 runner 1.3.0: how to run it (owner re-run on the 9900X)

Builder: Claude (Anthropic). Pre-registration v3 (`GEN43_P3_C26_PREREGISTRATION_2026-12-01_0734.md`), ChatGPT
round-3 GO, owner acceptance "accept v3, build the runner" (2026-12-01 07:36 CT). AI-reviewed only.

## What it needs

- Python 3.10 or newer, with `sympy` and `mpmath`.
- `python-flint` is optional. It is faster, but if it does not install (there may be no wheel for your Python
  version), the runner uses a SymPy fallback automatically. Both give the same result digest.
- The certificates repository at commit 0dce145. The BHMAP snapshot zip is that commit, file for file.

## PowerShell, step by step

```
pip install sympy mpmath
pip install python-flint
$W = "<work>"
New-Item -ItemType Directory -Force $W | Out-Null
Expand-Archive "<BHMAP>\08_Certificates_Repo\rarita-schwinger-off-slice-certificates_github_2026-11-30_2222.zip" "$W\certs" -Force
Expand-Archive "<BHMAP>\12_Paper3\GEN43_P3_C26_RUNNER_2026-12-01_0949.zip" "$W\runner" -Force
python "$W\runner\run_c26.py" --repo "$W\certs\rarita-schwinger-off-slice-certificates" --out "$W\out_owner" --stage all --workers 20
```

(If `pip install python-flint` fails, ignore the error and go on.)

## What you should see (same as Claude's pilot run)

- `pinned inputs: OK`
- `synthetic: 21/21`
- `planted bugs: 13/14 (M1-M13 + M3b) caught ...; equivalent: ['M3']; ... MISSED: []` then `CALIB PASS`. M3 is an
  equivalent mutant; see DEVIATIONS.md, D1.
- `ANCHORS PASS`, `CONTROLS PASS`
- `cells: 36; crossing points: 127; E1 fixed set: 11`
- the summary with `"points": 127`, every error/disagreement list empty, and `J2+3J1` for all 126 points with m_Q = 1
- **`RESULT DIGEST sha256 = c9631626bfe45fbd222e43636ba2b9917020f894ec79b4bd83444f2802c23b0a`**
- `GRID DONE`
- L5: `L5 exact part: COMPLETE`, then 8 lines `NUM (E1 model) ... slopes [3.0, 1.0, 1.0, 1.0, 0.0]`, then
  **`L5 DIGEST sha256 = 2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201`**, then
  **`L5 EVIDENCE sha256 = 1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0`**, the checker's OK lines,
  `L5 CHECK PASS`, then 4 rows of the independent generation check (all OK), `L5 GENERATION CHECK PASS`, and `L5 COMPLETE`

If all three digests match and the checker passes, your run reproduced every exact result (grid, L5 and the L5 certificates). Send back `out_owner\RUN_LOG.txt` and
`out_owner\RESULT_DIGEST.json`, or zip the whole `out_owner` folder. If anything prints `STOP`, send the log.

It takes a few minutes on 20 workers (L5 runs on one core and takes about two to three minutes). The runner only reads the certificates folder and writes only inside `--out`.
A matching digest is reproducibility of the same code on a second machine, not an independent check of the mathematics.
