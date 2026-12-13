# GEN43 Paper 3, release step 4: the release copy and its PDF

- **Written:** 2026-12-11, 18:58 CT, by Claude (builder). For ChatGPT review, then the owner's decision.
- **Basis:** draft v0.9 (GEN43_P3_PAPER3_DRAFT_V0_9_2026-12-10_2115.md, SHA-256
  5980e0db57f00e1948bca3470c45101408a23c755285b897ba9d8e7993ada6f6), accepted in step 2; release plan v3, accepted in
  step 3 (§5 gives the three release-location sentences). Under the text acceptance only the [Draft note] items and
  the release details they name may change; anything else must come back to the owner and the reviewer.
- **Status:** nothing is built into a release package or pushed in this step.

## 1. Outputs

| File | SHA-256 |
|---|---|
| GEN43_P3_PAPER3_RELEASE_V1_0_2026-12-11_1858.md (release copy) | 1843940375a76ef14e49d794403c572b590dd1837c5baad6062b3d21aba33632 |
| GEN43_P3_PAPER3_RELEASE_V1_0_2026-12-11_1858.pdf (23 pages, A4) | a9dca06bd0bbbd12f00bd4ad37f035294619e37db669660f01b90eb8f3c723de |
| GEN43_P3_PAPER3_RELEASE_V1_0_DIFF_FROM_V0_9_2026-12-11_1858.txt (complete diff) | in the handoff |

## 2. Every change from v0.9

| # | Where (v0.9 line) | Change | Within the acceptance? |
|---|---|---|---|
| 1 | 1–84 | The builder's HTML comment (change log for reviewers, not rendered) removed. | Yes: builder notes; the comment itself says such notes are removed before release. |
| 2 | 90 | "Draft v0.9, December 2026" → "Release P3 (version 1.0), December 2026". | Yes: release detail (plan step 4: title line to the release version). |
| 3 | 217 | Draft note on the §2.4 references removed. | Yes: [Draft note]. |
| 4 | 542 (§9.3) | Draft note replaced by the plan-§5 sentence on the release location, verbatim. | Yes: reviewed in step 3. |
| 5 | 596 (References) | Draft note on the bibliography check removed. | Yes: [Draft note]. |
| 6 | 623 (Appendix A) | Draft note replaced by the plan-§5 sentence, verbatim. | Yes: reviewed in step 3. |
| 7 | 747 (Appendix E) | Draft note replaced by the plan-§5 sentence (step-3 R1 wording), verbatim. | Yes: reviewed in step 3. |
| 8 | 157 (§1.5) | "…checked by a second AI system (Perplexity) during Stage R; the final check of the bibliography is still to be done before release." → "…during Stage R; the bibliography was checked by Perplexity and re-checked by Claude against the sources before release." | **Needs your and the owner's decision.** It is body text, not a [Draft note]. It is changed because the old sentence would be false in the release copy: the check it promises was done (GEN43_P3_PAPER3_BIBLIOGRAPHY_CHECK_PERPLEXITY_2026-12-10_1746.md; v0.5 changes m–n) and its record was the content of the removed draft note 5. If not accepted, the alternative is to keep the old sentence, which would then be untrue. |

Nothing else changed: no result, number, table cell, scope statement, reference entry or Appendix digest. The diff
shows only the lines above.

## 3. Checks done by the builder

- No "[Draft note" left in the Markdown or in the PDF text; no personal path.
- Appendix A and E table rows are byte-identical to v0.9 (diff).
- The PDF text has no missing-glyph characters; pages 1, 7, 14 and 20 were looked at by eye.

## 4. How the PDF was made

pandoc 3.1.3 (`-f gfm -t html5 -s --embed-resources`, with the stylesheet
GEN43_P3_PAPER3_RELEASE_PDF_STYLE_2026-12-11_1858.css: DejaVu Serif, A4), then Chrome 158 headless
(`--print-to-pdf --no-pdf-header-footer`). GitHub-flavoured Markdown is used because GitHub will show the Markdown
the same way (lists that follow a paragraph directly). The PDF is a rendering of the Markdown; the Markdown is the
source of record.

## 5. Next

ChatGPT review; then the owner's acceptance; then the release package is built to plan v3 and reviewed before Sam
pushes.
