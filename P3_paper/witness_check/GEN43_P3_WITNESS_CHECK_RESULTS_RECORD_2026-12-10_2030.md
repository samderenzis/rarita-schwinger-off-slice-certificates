# GEN43 Paper 3: witness-check results record (release work, step 1)

- **Written:** 2026-12-10 by Claude (builder), for the owner, Sam DeRenzis. Review was by AI only (ChatGPT, rounds
  R1 to R4); no human verification is claimed.
- **Status:** step 1 complete, for the owner's acceptance. ChatGPT R4: ACCEPT, version 1.2 approved as the release
  version. Approval of the script does not authorise later release steps.
- **Time stamps:** file-name stamps of the builder's files in this step (18:30 to 20:30) ran ahead of the clock; the
  work was done 18:00 to 18:40 CT on 2026-12-10. The owner's run files carry real clock times (18:27, 18:33).

## 1. What was checked

Every row of Paper 3 draft v0.7, Appendix A ("Exact witnesses and their sources"), against its existing source
files, under write-up outline v3, §4c ("a short, disclosed, deterministic script that checks a displayed witness
against its existing certificate"). No search, no new point, no new classification. The only exact arithmetic: the
values of each displayed quadratic at the ends of its interval (strict sign test), and the root −c0/c1 of each
recorded linear factor.

| Row | Checked against | Result |
|---|---|---|
| Witness 1 (+r, w = 823/47648): τ = 0; θ ∈ [−2, −1] root of θ² + (3/2)θ + 600/1489; m_Q = 1; ranks 12, 8, 7, 7; J₂⊕3J₁ | certificates repo l5.json and result.json (S1 sweep, job wit); second source: Stage 3/4 run-2 G4-d record (b₂ = 1/3 stated there) | PASS |
| Witness 2 (+r, b₂ = 1, line 1): θ root of 2978θ² + 4467θ − 1778 in [−59865/32768, −14965/8192]; generic ranks 12, 8, 7, 7, …; E ∩ (−1, 1) = ∅ | Stage 2 run-1 line_E2_1.json and line_N_1.json (routes agree on all 7 compared fields), lines.json, route_E2.json and route_N.json (b₂ = 1) | PASS. E = {−1, 1} exactly; no classification at τ = ±1 is checked or claimed |
| m_Q = 2 node: τ = ±1/10, θ = 0; ranks 12, 8, 6, 6; 2J₂⊕2J₁ | result.json mQ_ge2, l5.json; second source: G4-d record (route N, exact root checks) | PASS (an observation outside the main result, as the paper states) |
| The four displayed SHA-256 values | the files; certificates repo P3_phase1/SHA256SUMS; Stage 2 manifest_output.json | PASS |
| The transcription itself | the v0.7 file (SHA-256 8055446a…d5b4); each row rendered from the script's values must appear verbatim in Appendix A | PASS |

## 2. The release script and its result

| Item | Value |
|---|---|
| Script | GEN43_P3_WITNESS_CHECK_V1_2_2026-12-10_2010.py, version "gen43-p3-witness-check 1.2 (2026-12-10)"; Python 3.8+, standard library only |
| Result | 55 checks, 60 self-test items (gen43-canon/1 invariance and sensitivity, strict root test, 32 planted-error mutants, baseline), ALL PASS |
| **Reference REPORT DIGEST** | **`ebb68e296096cc290602321c2b0361a54024ba7c2ae4f854353d62822cde8d67`** |
| Builder run (Linux) | GEN43_P3_WITNESS_CHECK_V1_2_BUILDER_RUN_2026-12-10_2010.txt |
| Owner run (Windows, PowerShell 5.1, sources unpacked from his own BHMAP copies) | GEN43_P3_WITNESS_CHECK_V1_2_OWNER_RUN_2026-12-10_1833.txt, SHA-256 `dfd8a0168d2fd7c27744710113ef4d4bdec0114ea426cf93589e6c75730ac63a`: **byte-identical** to the builder's run |
| Owner run of RC2 | GEN43_P3_WITNESS_CHECK_RC2_OWNER_RUN_2026-12-10_1827.txt, SHA-256 `88b7212cba671eed6734e5d2961878943f8e977637102e61bac04a6b41270dc8`: byte-identical to the builder's RC2 run (digest fd408ab0…a2c7b) |
| Independent reproduction | ChatGPT ran RC1, RC2 and 1.2 itself and reported the same digests (also with CRLF inputs) |
| Exit status | 0 in the builder's and ChatGPT's runs; the --out files do not record the exit status (R4 note); the owner's file shows ALL PASS |

## 3. Canonical-content digests (gen43-canon/1), for release step 2

Definition (in the script's docstring): parse as UTF-8 JSON (BOM ignored), json.dumps(sort_keys=True,
separators=(",", ":"), ensure_ascii=True), SHA-256. Independent of line endings, indentation and key order.

| File | gen43-canon/1 digest |
|---|---|
| certificates repo P3_phase1/S1_sweep/reference_outputs/jobs/wit/l5.json | `1325943e8931468d133449d85fb25e22b7c4a15f29eecaa4c969d4a6a694097a` |
| …/jobs/wit/result.json | `30dcedbb6fd8a2052bdf2f063509016aaf6366d1f289d463d99c29e4643431ef` |
| Stage 2 line_E2_1.json | `4983853c6227833ba1476f8121a434c7f9ece0195c755d07432d5ed2412738d6` |
| Stage 2 line_N_1.json | `7350cdbcf4757b4f7245387b5a78499f2978466a81698ea08f2c5bfa969c09d6` |
| Stage 3/4 run 2 g4d/g4d_S1_wit.json | `2f229aa0998639828aba25430eda2f970cf991e191f499de8e13618cb518f783` |

## 4. Review trail (all filed in 12_Paper3; the R1 answer key in 06_StageB/PRIVATE)

| Round | Artifact | Verdict | Main points |
|---|---|---|---|
| R1 | calibration copy of 1.0 (3 planted defects) | REJECT | 3 of 3 planted defects found; 12 required changes |
| R2 | RC1 (1.1-rc1) | ACCEPT WITH CHANGES | transcription link to Appendix A; 3 more mutants; W2-agree keys; Windows run |
| R3 | RC2 (1.2-rc2) | ACCEPT WITH CHANGES | literal θ = 0 factor; exact Fraction sorting; disclosure of CONTEXT b₂; owner transcript |
| R4 | 1.2 | **ACCEPT** | all changes made; both owner Windows runs match |

Version 1.0, the calibration copy, RC1 and RC2 are kept unchanged.

## 5. Not changed, and next

- The accepted Paper 3 text is unchanged. The Appendix A [Draft note] (witness-check script; canonical digests) is
  cleared in release step 2/4, which may change only that note and the release details it names.
- Next (release step 2): canonical-content digests in place of raw-byte hashes in Appendices A and E.
