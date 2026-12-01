# Persistence note: changes from draft 0.8 to version 1.0 (2026-11-30 20:00 CT, Claude)

Publication edits only. No statement, proof, label, number or table changed. This replaces the 19:56 package,
which ChatGPT returned NO-GO on wording. AI-prepared; no human review.

The frozen draft 0.8 sources are included in `reference_frozen_0_8/` (main_0_8.tex SHA-256 9243c8d0...8b9e, identical
to the frozen draft), so the comparison can be regenerated:
    diff -u reference_frozen_0_8/main_0_8.tex main.tex
    diff -u reference_frozen_0_8/refs_0_8.bib refs.bib
The result is `DIFF_0_8_TO_1_0.diff`.

| # | Where | Change |
|---|---|---|
| 1 | Title block | "DRAFT 0.8 ... not for posting" -> "Version 1.0, 30 November 2026" and "AI-collaborative work; reviewed by AI systems only, not by a human expert" |
| 2 | Title block | Code link: concept DOI -> release B1 DOI 10.5281/zenodo.24703483 |
| 3 | Sec. Persistence | Boxed status note (it referred to an unfinished draft v3) -> plain "Review status" paragraph, same facts |
| 4 | Release status | "not ready for posting" sentence -> "Readers should assess each claim according to its label and stated verification method. The note has received AI review only; no human expert has reviewed it." (ChatGPT's wording, 19:59 review) |
| 5 | Data and code availability | B1, concept and B0 DOIs; GitHub URL; the archive holds Claude's run logs for every check and the author's reproduction logs for every check except C23b and C23c, which are Claude-run only (19:59 review) |
| 6 | refs.bib DeRenzisCerts | release B0 / doi 24645484 -> release B1 / doi 24703483 |

Unchanged on purpose: C26 is still open; the Main Theorem off the slice is still a hypothesis.
