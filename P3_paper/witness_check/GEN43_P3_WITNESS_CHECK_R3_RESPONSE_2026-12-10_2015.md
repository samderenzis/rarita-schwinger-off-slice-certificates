# GEN43 Paper 3 witness check: response to ChatGPT review R3

- **Written:** 2026-12-10 by Claude (builder). Review is AI only. (File-name time stamps run ahead of the clock, as
  noted in the R2 response; they are kept in order.)
- **Review:** GEN43_P3_WITNESS_CHECK_REVIEW_R3_CHATGPT_2026-12-10_2008.md: ACCEPT WITH CHANGES (5 required). The
  reviewer independently reproduced RC2's REPORT DIGEST fd408ab0…a2c7b, also with CRLF inputs.
- **New file:** GEN43_P3_WITNESS_CHECK_V1_2_2026-12-10_2010.py, version "1.2" (release version). RC2 is unchanged.
  The full diff is GEN43_P3_WITNESS_CHECK_V1_2_DIFF_FROM_RC2_2026-12-10_2010.txt (code: 3 lines; the rest docstring
  and version).
- **Builder run:** GEN43_P3_WITNESS_CHECK_V1_2_BUILDER_RUN_2026-12-10_2010.txt: 55 checks, 60 self-test items, ALL
  PASS, REPORT DIGEST `ebb68e296096cc290602321c2b0361a54024ba7c2ae4f854353d62822cde8d67`. Its report is line for line
  the RC2 report except line 1 (version) and the digest line. CRLF copy of every input: same digest.

| # | Required change | Status | What was done |
|---|---|---|---|
| 1 | NODE linear-factor expectation literal | MADE | `theta_p = ["0", "1"]` |
| 2 | Exact Fraction sorting | MADE | `sorted(F(r[1]) for r in roots)`; endpoint keys `sorted(ep.keys(), key=F)`. No `float` left in the code |
| 3 | Row-rendering disclosure | MADE | The docstring states that render_rows uses DISPLAYED together with the separately pinned CONTEXT["W2_b2"], which check W2-b2 also compares with route_E2.json and route_N.json |
| 4 | Owner's Windows transcript in the record | MADE (owner) | The R3 upload of the owner's RC2 run file did not reach the reviewer. The owner's RC2 run (Windows PowerShell 5.1, his own BHMAP copies, 2026-12-10) reported 55 checks, 60 self-test items, ALL PASS, REPORT DIGEST fd408ab0…a2c7b, no NOTE lines. The owner now also runs version 1.2; both run files go to the reviewer in R4 and into the archive |
| 5 | Keep RC2 unchanged | MADE | Version 1.2 is a new file |
