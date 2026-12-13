# GEN43 Paper 3 witness check: response to ChatGPT review R2

- **Written:** 2026-12-10 by Claude (builder). Review is AI only.
- **Review:** GEN43_P3_WITNESS_CHECK_REVIEW_R2_CHATGPT_2026-12-10_1950.md: ACCEPT WITH CHANGES (7 required). The
  reviewer independently reproduced RC1's REPORT DIGEST ec250007…e41c, also with CRLF inputs.
- **New file:** GEN43_P3_WITNESS_CHECK_RC2_2026-12-10_1945.py, version "1.2-rc2". RC1 is kept unchanged.
- **Builder run:** GEN43_P3_WITNESS_CHECK_RC2_BUILDER_RUN_2026-12-10_1945.txt: 55 checks, 60 self-test items,
  ALL PASS, REPORT DIGEST `fd408ab0009cbe65117da2752e6bedd9e491751219b251b3df90a6e246ba2c7b`. A copy of every input
  converted to CRLF gave the same digest; stdout bytes equal the --out file bytes.
- **Time stamps:** the stamps in this step's file names (18:30 to 19:55) ran ahead of the clock (the work was done
  between 18:00 and 18:30 CT). They are kept in order so that the archive sorts correctly.

| # | Required change | Status | What was done |
|---|---|---|---|
| 1 | Connect Appendix A rows to DISPLAYED | MADE | The literal row strings are gone. `render_rows` builds each row's label and data cells from DISPLAYED (and CONTEXT b₂ = 1 for witness 2) in the paper's notation (Unicode minus, θ², (3/2)θ, J₂⊕3J₁, ±1/10), and PAPER-W1/W2/NODE require that exact text in Appendix A. Mutants M29–M31 change DISPLAYED only (paper unchanged) and fail PAPER-W2, PAPER-NODE, PAPER-W1; M24 changes the paper only and fails PAPER-W1 |
| 2 | M26 embedding_confirmed corruption | MADE | → W2-N-E fails |
| 3 | M27 Smith/direct disagreement | MADE | → W2-E2-E fails |
| 4 | M28 endpoint record deleted | MADE | → W2-N-endpoints fails |
| 5 | W2-agree: field present in both routes | MADE | `k not in E2 or k not in N or E2[k] != N[k]`; M32 removes generic_type from N → W2-agree fails |
| 6 | Windows validation | PENDING (owner) | The owner runs RC2 on Windows PowerShell 5.1 from his own BHMAP copies of the sources; expected REPORT DIGEST fd408ab0…a2c7b |
| 7 | Keep RC1 unchanged | MADE | RC2 is a new file and version |

Also: the PAPER-* "found" text no longer repeats the word "found". Scope unchanged.
