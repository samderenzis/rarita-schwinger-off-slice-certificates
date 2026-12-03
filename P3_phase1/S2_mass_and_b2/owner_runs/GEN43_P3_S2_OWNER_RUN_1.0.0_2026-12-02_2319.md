# GEN43 Paper 3, stage S2: owner re-run record (gen43-s2 1.0.0, 9900X)

- **Recorded:** 2026-12-02 23:19 CT, by Claude (builder), from the console and S2_LOG.txt that Sam supplied.
- **Owner run:** 2026-12-02 22:45:13–23:16:31 CT on the owner's 9900X (`--workers 20`), about 31 minutes.
- **Runner:** GEN43_P3_S2_RUNNER_2026-12-02_2123.zip. The owner computed its SHA-256 before expanding it:
  `EEB6458B395DE5A5AD46C59A43214EAE722A024757EFF736E3F151FC06D369C6`, which equals the recorded snapshot.
- **Command (paths redacted):**
  `python <work>\s2\gen43_s2\gen43_s2.py --repo <work>\certs\rarita-schwinger-off-slice-certificates --out <work>\out_s2_owner --stage all --workers 20`
- **Review:** AI only. A matching re-run shows reproducibility, not mathematical correctness.

## Comparison with the builder run (results record v1.4)

| Item | Owner run | Builder run | Match |
|---|---|---|---|
| Code hash (first log line) | `a69bb126…2f45` | `a69bb126…2f45` | yes |
| Calibration (S1 calibration, S3-0 X1, P-M1..P-M8) | PASS | PASS | yes |
| S2-0: K self-test, R1, R2, R3, the paper's point | all PASS | all PASS | yes |
| Planted bugs Q-M1..Q-M8 | all caught | all caught | yes |
| Pilot (development values) | both COMPLETE | both COMPLETE | yes |
| Grid statuses | 8 COMPLETE, b₂ = 1 INCONCLUSIVE | the same | yes |
| m_Q ≥ 2 types per point | as in the record (none off-slice at b₂ = 1/2, 2/3) | the same | yes |
| I2 nodes per point | 1225 | 1225 | yes |
| **S2 GRID DIGEST** | `f905bb497135b4eaf0652a1f21d2a66dc7d447091125f6f10672bc66468e35e8` | the same | **yes** |

- After removing timings and the start and finish lines, the two logs are **line-for-line identical** (35 of 35 lines).
- **Budget (v7: 2 hours per point on the owner's machine):** the slowest grid point took 131.4 s and the slowest
  stage 241 s, all far inside the budget.
- This closes the item that results record v1.4 left open: owner-side reproducibility and the 9900X budget are now
  confirmed.

## The owner's S2_LOG.txt (verbatim; SHA-256 `c67ddb6774be2aecfd43451a257e50b95442ef13b858a83e2b8897fc7e770407`)

```text
gen43-s2 1.0.0 (2026-12-02)   code hash a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45
started 2026-12-02 22:45:13   repo rarita-schwinger-off-slice-certificates
== stage calib: the S1 calibration and the S3 planted bugs, re-run unchanged (gen43_s3.py calib + zero)
  gen43_s3 --stage calib: return code 0  (241 s)
  gen43_s3 --stage zero: return code 0  (119 s)
  S1 calibration + S3-0 (X1) + P-M1..P-M8 (X2): PASS
== stage zero: S2-0 (K self-test, R1, R2, R3, the paper's point, Q-M1..Q-M8)
  kself       PASS  (0.5 s)
  r1          PASS  (2.2 s)
  r2          PASS  (74.2 s)
  r3          PASS  (171.3 s)
  paperpoint  PASS  (19.7 s)
  Q-M1: caught  (1.7 s)
  Q-M2: caught  (3.4 s)
  Q-M3: caught  (2.4 s)
  Q-M4: caught  (3.4 s)
  Q-M5: caught  (2.1 s)
  Q-M6: caught  (30.5 s)
  Q-M7: caught  (3.1 s)
  Q-M8: caught  (6.6 s)
  Y1 PASS, Y2 (Q-M1..Q-M8) PASS
== stage pilot: the development values (development data only, not results)
  (b2, m2/m0^2) = (2/5, 1): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1'], ['J3+3J1']]  (128.6 s)
  (b2, m2/m0^2) = (1/3, 3/2): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1'], ['J3+3J1']]  (119.2 s)
== stage grid: the 9 pre-registered new points
  (b2, m2/m0^2) = (1/5, 1): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1'], ['J3+3J1']]  (131.4 s)
  (b2, m2/m0^2) = (1/4, 1): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['J3+3J1'], ['2J2+2J1']]  (128.8 s)
  (b2, m2/m0^2) = (1/2, 1): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1']]  (112.4 s)
  (b2, m2/m0^2) = (2/3, 1): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1']]  (104.8 s)
  (b2, m2/m0^2) = (1, 1): INCONCLUSIVE  R4 PASS  structure SAME  I2 1225  L5 INCONCLUSIVE (resultant vanished identically (row 0))  simple non-J2+3J1: ?  mQ>=2 types []  (23.1 s)
  (b2, m2/m0^2) = (1/3, 1/4): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1'], ['J3+3J1']]  (119.2 s)
  (b2, m2/m0^2) = (1/3, 1/2): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1'], ['J3+3J1']]  (116.9 s)
  (b2, m2/m0^2) = (1/3, 2): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['J3+3J1'], ['2J2+2J1']]  (105.2 s)
  (b2, m2/m0^2) = (1/3, 4): COMPLETE  R4 PASS  structure SAME  I2 1225  L5 COMPLETE  simple non-J2+3J1: 0  mQ>=2 types [['2J2+2J1'], ['J3+3J1']]  (107.4 s)
  summary: b2=1_5_m2=823_142944: COMPLETE, b2=1_4_m2=823_142944: COMPLETE, b2=1_2_m2=823_142944: COMPLETE, b2=2_3_m2=823_142944: COMPLETE, b2=1_m2=823_142944: INCONCLUSIVE, b2=1_3_m2=823_571776: COMPLETE, b2=1_3_m2=823_285888: COMPLETE, b2=1_3_m2=823_71472: COMPLETE, b2=1_3_m2=823_35736: COMPLETE
  S2 GRID DIGEST sha256 = f905bb497135b4eaf0652a1f21d2a66dc7d447091125f6f10672bc66468e35e8
finished 2026-12-02 23:16:31
```

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
