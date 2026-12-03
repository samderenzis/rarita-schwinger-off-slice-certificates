# GEN43 Paper 3, stage S3: owner re-run record (2026-12-02 18:40 CT)

- **Who ran it:** Sam DeRenzis (owner), on his own machine (Ryzen 9900X), 2026-12-02 18:30:37 – 18:38:40 CT.
- **What was run:** GEN43_P3_S3_RUNNER_2026-12-02_1659.zip (gen43-s3 1.0.0), with `--stage all --workers 20`.
- **Repository:** the read-only certificates repository at `<owner>`'s C26 work folder.

## Result: identical to the sandbox run

| Item | Sandbox (2026-12-02 16:45–16:59) | Owner (18:30–18:38) |
|---|---|---|
| Code hash | aa4171610f82…1c11 | aa4171610f82…1c11 |
| S1 calibration | PASS | PASS |
| regression, yhat, intertwiner, x1job | PASS | PASS |
| Ŷ line | EMPTY over K(c); roots ['-1/3']; −1/3 solvable, dim 0 | same |
| P-M1..P-M8 | all caught | all caught |
| X1, X2 | PASS, PASS | PASS, PASS |
| Pilot (−2/7, 1/5) | NOT APPLICABLE, NOT APPLICABLE | same |
| Grid statuses | −1/3 APPLICABLE; other 8 NOT APPLICABLE; structure SAME | same |
| Certificate values y·b(c) | 4, 4, 4, —, −4, −4, −4, −4, −8 (× i√3) | same |
| **S3 GRID DIGEST** | **f0be30856ce8670f7dcee186f0c33278ff43a3cd000cfb494a3a4f59647396dc** | **identical** |

No STOP line appeared.

## What this does and does not show

- It shows that the registered computation **reproduces exactly on independent hardware**: the same code hash and
  the same grid digest.
- It is **not** human expert review. The owner ran the code; he did not check the mathematics. The results remain
  AI-reviewed only (ChatGPT: ACCEPT on results record v1.3). Passing tests are not mathematical correctness.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis.*
