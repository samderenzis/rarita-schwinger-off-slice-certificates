# GEN43 Paper 3, Stage 3/4: missing-record note for Amendment A1 v4

- **Written:** 2026-12-10 by Claude (builder), during release step 2, with the owner's agreement (2026-12-10 18:48 CT:
  "ok that's fine then"). Review is AI only.
- **What this note is:** a disclosure. It is **not** a copy, reconstruction or replacement of A1 v4, and it does not
  change any closed record.

## 1. What is missing

| Record | Status |
|---|---|
| GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1915.md (Amendment A1, version 4) | **Not in the archive.** Ratified by the owner 2026-12-08 18:44 CT. |
| ChatGPT's round-3 review of A1 v3 (asked for "two documentary corrections") | **Not in the archive.** Its prompt is filed (GEN43_P3_STAGE_34_A1_REVIEW_R3_PROMPT_2026-12-08_1900.md). |

Searched on 2026-12-10 (the BHMAP backup BHMAP_2026-12-10_1755.zip): every file name, the text of every record, every member of
every zip, and the owner's searchable past chats. The owner does not know where the file is. No SHA-256 of A1 v4 is
recorded anywhere in the archive; its name is recorded in the run-2 runner's README, the run-2 console log and the
run-2 environment manifest.

## 2. What is filed and shows what A1 v4 was

| Evidence | File | SHA-256 |
|---|---|---|
| A1 v3, the reviewed text; v4 differs from it only by the two documentary corrections (closure note: "ChatGPT accepted v3 with two documentary fixes, made in v4"; run-2 record v2, line 12) | GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1900.md | `3a036cf125b5006552032da5707939a91bfc4a5af1dfd92b2b61a434fb60e2e8` |
| The owner's ratification, verbatim, and the four changed gate checks A1-1 to A1-4 | GEN43_P3_STAGE_34_RUN2_RESULTS_RECORD_2026-12-09_1445.md (v2), lines 11–13 and 25–29; accepted (ChatGPT round 2 ACCEPT) | `8ff994e255bd94a6bf8676414eeba6afb91f9f5aa44f5fcb959900bd3a64afd3` |
| The code that implements A1 (runner 1.1.0; it names A1 v4) | GEN43_P3_STAGE_34_RUNNER_V110_2026-12-08_2100.zip | `12a53b49cc510ca76434a41ca3fc33002978cc8fd2bd8a8ee10a69e0411318b0` |
| Run 2's outputs (they name A1 v4; reproduced by the owner, 264 of 265 files matched, table.json differing only by line endings) | GEN43_P3_STAGE_34_RUN2_OUTPUTS_2026-12-08_2100.zip | `add073ed7b2d53489a22916b34e78671e86379520dcd4a5fcc54e385117cfd6f` |
| The A1 tests (22/22 MATCH) | GEN43_P3_STAGE_34_RUN2_A1_TESTS_2026-12-08_2100.zip | (in BHMAP) |

## 3. Effect

- **On results: none.** Run 2's code, outputs and accepted record are filed, and the owner reproduced the outputs. The
  missing file is a governance document whose content (A1-1 to A1-4) is described in the accepted run-2 record and
  implemented in the filed code.
- **On the record trail:** the exact ratified text of A1 v4, and the review reply that asked for its two corrections,
  cannot be shown. The two corrections were documentary only (run-2 record v2, line 12).
- **In Paper 3:** Appendix E cites A1 v4 by name, states that the file is not in the archive, and cites A1 v3 and this
  note instead of a digest.
- **If the file is found later:** it is filed as found, unedited, and Appendix E gets its digest. Nothing is rebuilt.
