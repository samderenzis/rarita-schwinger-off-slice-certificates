# GEN43 Track B — Stage B0: RESULTS RECORD (S10)

Date: 2026-11-29 00:30
Status: **Formal results of the owner's S10 run.** Built by Claude; run by the owner on his own PC. Review is
AI-only. Nothing here is human-verified. Passing checks are not a proof of mathematical correctness.

## 1. Authority and inputs

- **Implementation:** S1–S9 authorized on 2026-11-28 at 20:52, under final specification `798c54e7…f358`.
- **Addendum 2:** pre-registration v2 Addendum 2 (`8c125f8d0a19429f93b9b150d3a3abb3b35e37ef90883461ab4887bcceb652d0`)
  was approved by the owner on 2026-11-28 at 21:35. This approval also authorized S10, per the owner's decision at
  21:22. Addendum 2:
  - replaces O5 with O5R;
  - records D-1 (standard-library generator; `g5.py` shared with the checker);
  - records D-2 (`tools_b0/mutation_scan_b0.py` replaces command 5).
- **Code run:** release `GEN43_TRACKB_STAGE_B0_2026-11-28_2150.zip`
  (`3067b8a6c7e18cc9c92f9d0851d15192f487baaa2f8b6f20738d935d149a5b60`; the owner checked this hash). In the uploaded
  run folder, every release file still matches `SHA256SUMS_B0.txt`, so the code run is the code reviewed.
- **Frozen bundle:** `rarita-schwinger-off-slice_github_2026-11-25_2230.zip`, digest
  `5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4` (the owner checked it; M0 PASS).
- **Platform:** Windows, Python 3.14, Ryzen 9 9900X, 2026-11-28 to 29. Commands were run as listed in release record
  §6, each wrapped by `b0_manifest.py`.
- **Uploaded run folder** (zip as received): `3cd4bc26b26142eb4b41bdef5fb5b6c045e761962228ea1dcee1e582821a319e`.

## 2. Results against the pre-stated expectations

| # | Command | Result | Expected | Outcome |
|---|---|---|---|---|
| 1 | Regression (`gen43_trackb stageb`) | ALL PASS: 328 CERTIFIED, negative controls 98/98; deterministic SHA256SUMS `e3ce751a…bb2c` | 328 unchanged; digest = B6.6.1 reference | **as expected** (identical digest) |
| 2 | B0 run | `B0 CHECKS ALL PASS`: 28/28 positives CERTIFIED; regression of the 328 verdicts and hashes True; pre-registered controls as expected, none missing; supplementary controls as expected; T-O1LINK PASS; batch {CERTIFIED 356, REFUTED 13, INCONCLUSIVE 8, ERROR 1}; deterministic SHA256SUMS `663576d5…3507` | ALL PASS (Addendum 2) | **as expected** |
| 3a | Stage B unit tests | 226 tests, OK (3 skipped) | OK | **as expected** |
| 3b | B0 unit tests (bundle path set) | 27 tests, OK, 0 skipped | OK | **as expected** |
| 4a | Frozen planted-bug runner | `COMPLETE_PASS 147/147` (A 51, B1 28, B2 5, B3 14, B4 10, B5 12, B6 27); 38 min 48 s | 147/147 | **as expected** |
| 4b | B0 planted bugs (B7) | `COMPLETE_PASS`: pre-registered B7-01..B7-08 caught 8/8 (B7-01 at tag level, as planned); supplementary B7-10..15, 17 and 20 caught; B7-09, B7-16 and B7-21 survived as the predicted equivalent mutants; nothing caught at an unexpected level; B7-18 and B7-19 not applicable | COMPLETE_PASS | **as expected** |
| 5 | B0 mutation scan (D-2) | killed 316/440 (72 %); 124 survivors (§4) | report; survivors inspected | reported |
| 6 | det S⁰ map | real roots in ε ≈ ±8.8229, ±10.1181; signs and distances in §3 | report only | reported |

**Reproducibility observation:** the B0 deterministic digest `663576d5…` is byte-identical to Claude's earlier
development run on Linux. That development run is NON-EVIDENCE (OQ-7); the observation shows only that the output
does not depend on the platform.

## 3. What is certified (POINTWISE, at the four registered points)

The four points are τ ∈ {11/100, 9/100, 1/20, 1/10}. At each, θ\* is the root of the registered p on the B36 isolating
interval; G-5 model; Option A convention (Bnum = d₀P = M⁻¹Bnum_code).

| Claim | Statement certified by the B0 checker and the frozen verifier |
|---|---|
| B44 (H3) | d₀ = det S⁰ ≠ 0 at θ\* |
| B42 (H12) | explicit chain at π′ = 1/2: L v = L w = 0; Bnum v = r d₀ v; Bnum w = r d₀ w + d₀ v (mod p); M-form consistent; v ≠ 0 at θ\*; r = 1 + τ² |
| B43 | dims ker Bʲ = (4, 5, 5); multiplicity 5; L·Bnum = d₀·C1·L; rank L = 4; P(ker L) ⊂ ker L (π′ = 1/2) |
| B45 | the same chain holds at π′ ∈ {0, 1/3, 1/2, 1} |

The 22 controls (O1–O4, O5R, O6–O9 and 13 supplementary) all gave the pre-registered verdict and first-failure tag.
O5 was attempted and reported as not constructible (Addendum 2).

det S⁰ map (report only, not a criterion):

| τ | ε\* ≈ | sign det S⁰ | nearest root ε ≈ | distance ≈ |
|---|---|---|---|---|
| 11/100 | 0.3447 | + | 8.8229 | 8.478 |
| 9/100 | 0.3533 | + | 8.8229 | 8.470 |
| 1/20 | 1.7454 | + | 8.8229 | 7.078 |
| 1/10 | 9.9579 | − | 10.1181 | 0.160 |

## 4. Mutation-scan survivors (inspection)

A survivor is a code change that the detector did not notice. It does not indicate that any verdict is wrong. Claude
classified the 124 survivors by their source line:

| Count | Class | Reason |
|---|---|---|
| 43 | Malformed-input guards (schema, lengths, index sets, ranges) | They trigger only on broken certificates; no unit test feeds such input. **Test gap.** |
| 6 | Optional Minv field | No certificate supplies Minv, so the comparison code is never reached. **Test gap.** |
| 32 | Interval arithmetic and refinement | Redundant on the registered data: every p is irreducible, so a value ≢ 0 mod p is nonzero at θ\*. The intervals are 10⁻¹² wide, so refinement is never used. |
| 14 | Irreducibility-test branches | Reachable only with reducible quartics; the registered p are irreducible. **Test gap** (partly covered by T-IRRED). |
| 18 | Serialization and JSON-parsing guards | Generator-side or malformed-input only. |
| 4 | Internal stage-trace assertion | An assertion about internal consistency. |
| 7 | Equivalent (shortcuts, unused helper, M-sign test on valid data) | No behavioural effect on this data. |

The test gaps could be closed by a small optional follow-up: unit tests with malformed certificates, a certificate
that supplies Minv, and reducible quartics. B0 does not depend on that follow-up.

## 5. Output hashes (owner's run)

| File | SHA-256 |
|---|---|
| `outB/deterministic/SHA256SUMS` | `e3ce751a9fdb75f3b2e832c668c00c4d82f5e1e1bc167001bd3e8bd05aa8bb2c` |
| `outB0/deterministic/SHA256SUMS` (internal check OK) | `663576d5565d3b99392dad4be86b978b19ea72badbcd1367352584191dc33507` |
| `outB0/deterministic/b0_report.json` | `567aa0d9eaf1021daf39251937b8629fdc1483ba4522dfc4ea363f62c6a8f3a7` |
| `b0_planted_out/frozen_147/planted_bug_results.json` | `1386989ea67fc704adb99f0d971adcae6d70be251b4c488c039602755aacec41` |
| `b0_planted_out/b7/b7_planted_bug_results.json` | `e7ee90369bd0724a3ff800d062bbcc912ca0ee8198757b79f41d61f7eb7cb251` |
| `mutation_scan_b0/mutation_scan_b0.json` | `e48a36fddefcd0dbc27fdbcff9f90e8dfb66a4d8c48abd938b455a4164ebc72b` |
| `b0_detS0_map.json` | `e2cad1a1d1e49621ff714b3ec2a64a325b94ac03ca4700f7bc5fb11eb3e68901` |
| `m1.json` / `m2.json` | `398b8d07…df94` / `a57a3e2f…7648` |
| `m3a.json` / `m3b.json` | `e37da4ba…25d4` / `9887fa0c…f4c8` |
| `m4.json` / `m5.json` | `00457ff1…cd01` / `60c2f037…53c1` |

Wall times from the manifests: regression 114 s, B0 run 113 s, unit tests 113 s + 114 s, planted bugs 2399 s,
mutation scan 508 s. `m1`, `m2`, `m4` and `m5` contain the owner's local paths; redact them (`<owner>`) before any
public upload.

## 6. Limits

- **Pointwise only:** four points. Nothing is claimed between the points, or on a neighbourhood (NEIGHBORHOOD scope
  would need its own pre-registration).
- **Shared code (D-1):** the generator and the checker share `g5.py`. The C4 independent checker exists only as a
  specification.
- **O5's property** (an undecidable nonzero claim is not certified) is covered only by synthetic tests. O5R tests a
  neighbouring property.
- **Mutation-scan test gaps** as listed in §4.
- **Review:** AI-only. This record claims no human verification.

## 7. Status

S10 is complete: B0 meets every pre-registered acceptance criterion, as amended by Addenda 1 and 2.

Not done, and not authorized: commits, pushes, uploads, releases, publication. Suggested next steps, each for the
owner to decide:
1. Archive this record, the release zip and the run outputs in `06_StageB` (sorter update needed).
2. Prepare a redacted publication set for `rarita-schwinger-off-slice-certificates`.
3. Optional B0.1 test-gap follow-up (§4).
4. C4 independent checker (ChatGPT, from the specification).
5. Exploratory neighbourhood study.
