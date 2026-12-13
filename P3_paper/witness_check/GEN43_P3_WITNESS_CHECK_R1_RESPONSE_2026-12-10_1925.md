# GEN43 Paper 3 witness check: response to ChatGPT review R1

- **Written:** 2026-12-10 19:25 CT by Claude (builder). Review is AI only.
- **Review:** GEN43_P3_WITNESS_CHECK_REVIEW_R1_CHATGPT_2026-12-10_1909.md (verdict REJECT for the calibration copy;
  no change to the accepted Paper 3 text recommended).
- **New file:** GEN43_P3_WITNESS_CHECK_RC1_2026-12-10_1920.py, version "1.1-rc1". The calibration copy and version
  1.0 are kept unchanged.
- **Builder run:** GEN43_P3_WITNESS_CHECK_RC1_BUILDER_RUN_2026-12-10_1920.txt: 55 checks, 53 self-test items,
  ALL PASS, REPORT DIGEST `ec25000757b99072b50a4dd0d9aef89035a13340e88fd1c17a8ae1f6e916e41c`. A copy of every input
  converted to CRLF gave the same digest (three NOTE lines after the digest, outside it).

## Calibration result

The calibration copy carried 3 planted defects (key: GEN43_REVIEW_ANSWER_KEY_PRIVATE_P3_WITNESS_CHECK_R1_2026-12-10_1840.md).
The reviewer found **3 of 3**: P1 missing `sort_keys=True` in `canon_bytes` (review §3), P2 `pa * pb <= 0` in the
root test (§2.1), P3 W2-agree comparing only field and E (§2.4). All three were latent (the calibration copy printed
the same report as version 1.0). The key can now be disclosed in the R2 prompt.

## Required changes

| # | Required change | Status | What was done |
|---|---|---|---|
| 1 | Strict root test | MADE | `p(a) * p(b) < 0`, degree 2, a < b (version 1.0 already had `< 0`; P2 was planted). Self-test adds x(x − 1) on [0, 1] and a reversed interval: both rejected |
| 2 | W2-E inventory | MADE | E must be exactly {−1, 1}, exact roots, each `admissible` false, `embedding_confirmed` true, `smith_eq_direct` true and direct ranks = Smith ranks; no extraneous norm roots. New W2-*-endpoints check: records for −1 and 1 present. The recorded Jordan types at τ = ±1 are deliberately **not** checked (no classification at τ = ±1 is claimed) |
| 3 | W2-agree | MADE | Compares field, generic_rank_sequence, generic_type, m_gen, E, endpoints, d0_on_line, and names any that differ |
| 4 | G4-d exact-root key set | MADE | The key set must be exactly {d0_of_x_nonzero, g_of_x_is_0, p_linear, p_of_x_is_0}, all true. Also type_recorded, and p = θ |
| 5 | gen43-canon/1 sort_keys | MADE | Present (version 1.0 already had it; P1 was planted) |
| 6 | Canonical self-tests | MADE | For each of the 5 files: CRLF, re-indentation, reversed key order at every level, BOM (all same digest), and a content change (different digest) |
| 7 | Pinned canonical digests | MADE | PINNED_CANON holds the 5 digests; CANON-* checks compare them. Raw SHA-256 checks accept the bytes as read or with CRLF read as LF |
| 8 | Mutants M13–M23 | MADE | Now M1–M25, each asserted against the check it must fail: W2-agree (ranks, endpoint, d0), E emptied, E root marked admissible, G4-d key substitution, G4-d type, source node ranks, summary duplicated, summary type changed, canonical content change, Appendix A row altered, Appendix A SHA cell altered. Also a baseline item: the unmutated inputs pass every check |
| 9 | W1-summary uniqueness | MADE DIFFERENTLY | "Exactly one" would be wrong: the τ = 0 slice has **4** recorded crossings (θ in [−2, −1], [−1/2, 0], [1/4, 1/2], [1, 3/2]), all J₂⊕3J₁, m_Q = 1, and result.json's summary rows carry no interval. The check now requires the result.json τ = 0 rows to equal the l5.json τ = 0 rows row for row (4 rows). The duplication mutant (M21) fails it |
| 10 | Deterministic report | MADE | No Python reprs (values shown as sorted JSON). The report is one UTF-8/LF byte string; the same bytes are hashed, written to the binary stdout (no Windows newline translation) and written by --out. Checked: stdout bytes = file bytes |
| 11 | Windows run | PENDING | The owner's run on Windows PowerShell 5.1 is the next step after review R2 |
| 12 | New release candidate, calibration copy kept | MADE | New file name and version 1.1-rc1 |

## Also done (review §7.6, §8B, §5)

- **Transcription check (§8B):** new `--paper` input. The script checks the v0.7 file's SHA-256 (8055446a…d5b4, CRLF
  read as LF) and that Appendix A contains the exact row texts and the four SHA-256 cells that DISPLAYED transcribes.
- **Node provenance (§7.6):** the report names the result.json mQ_ge2 index, the linear factor, the point, the
  matching l5.json row (new NODE-*-l5 check) and the G4-d entry index with its exact-root checks.
- **Disclosure (§5):** the docstring now states the arithmetic exactly: endpoint values of each displayed quadratic
  and the sign of their product; the root −c0/c1 of each recorded linear factor.
- **Python version (§6.4):** 3.8 or later, checked at start.

Scope is unchanged: reading existing files and comparing; no search, no new point, no new classification.
