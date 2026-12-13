# GEN43 Paper 3 — Release Step 4, R1 Review

**Review basis:** I inspected the accepted v0.9 Markdown, release v1.0 Markdown, complete diff, step-4 record, accepted step-3 plan, and the 23-page PDF. I extracted the PDF text and inspected its final pages. This is an AI-only review.

## 1. Exactly eight changes — **CORRECT**

The diff contains the eight changes identified in the step-4 record:

1. Removal of the builder's HTML comment.
2. Draft title changed to the release title.
3. Removal of the §2.4 bibliography [Draft note].
4. Replacement of the §9.3 [Draft note].
5. Removal of the References bibliography [Draft note].
6. Replacement of the Appendix A [Draft note].
7. Replacement of the Appendix E [Draft note].
8. Revision of §1.5.

I found no additional substantive change to results, numerical values, tables, scope statements, or references.

## 2. Changes 1–7 — **CORRECT**

Changes 1–3 and 5 are appropriate removal of builder notes or draft status.

Changes 4, 6, and 7 are within the release details authorized by the accepted text and step-3 plan.

I compared the three release-location sentences with plan v3 §5. They are verbatim:

- §9.3: release P3, package 0.13.0-P3, `P3_paper/`, concept DOI, and the P3-S1/P3-S2 references.
- Appendix A: location of the witness-check script and report.
- Appendix E: the exact payload-digest coverage, excluding the two manifests.

No unauthorized change is present among changes 1–7.

## 3. Change 8 (§1.5) — **UNCLEAR**

The new sentence is plausible and consistent with the step-4 record, which identifies the Perplexity bibliography check and says Claude re-checked the bibliography against sources.

However, the underlying bibliography-check record and Claude's source-by-source recheck evidence are not included in this review package. I therefore cannot independently verify the full factual claim from the supplied materials.

There is also a separate authorization issue: this is body text outside the [Draft note] items. It requires the owner's explicit approval as an exception to the accepted-text boundary. The builder's explanation that the old sentence would become false is not, by itself, authorization to change it.

**Conservative wording I would accept if the additional claim is not substantiated or separately approved:**

> Every stage was pre-registered and reviewed adversarially by an AI system (ChatGPT), including calibration rounds with planted errors. Every computational stage ran on frozen code, and the owner re-ran it on his own machine. The theorem-level statements taken from the literature were checked by a second AI system (Perplexity) during Stage R. No human expert has reviewed any of it. §9 gives the audit trail, including two places where the records needed correction.

That removes the now-outdated statement that the bibliography check is still pending without adding an unverified replacement claim.

## 4. Remaining draft or builder-only wording — **CORRECT**

I found:
- No `[Draft note]` markers.
- No release title identifying the paper as a draft.
- No "not for release" or pending-release status wording.
- No builder-only HTML comment.

The two uses of draft terminology are legitimate historical references: the accepted text is identified as draft v0.7, and the witness-check paragraph identifies the accepted text against which its transcription was checked.

References to the builder's earlier runs are also legitimate audit-trail descriptions, not leftover builder instructions.

## 5. PDF fidelity and method — **DEFECT**

The PDF has 23 pages. Text extraction confirms that all 23 pages contain text, with no replacement/missing-glyph characters detected.

The following required symbols and claims are present in the extracted PDF text:

- `J₂⊕3J₁`
- `±r`
- `τ`
- `b₂`
- `264 of 265`
- The explicit statement that the complete file set was **not** byte-identical.

The sections, tables, and lists are present. I found no missing substantive text in the PDF extraction.

**There is, however, a visible pagination defect on the final page.** The Appendix E table breaks across pages 22 and 23 so that the final page contains only a small continuation fragment: the word "check" in the first column, followed by the release-payload sentence. This leaves an almost entirely blank final page and an awkwardly split table row.

That should be corrected before release. The final row should be kept together or the table layout adjusted so the final page has a sensible layout.

**The PDF production method is sound.** Pandoc's GitHub-flavoured Markdown to HTML conversion followed by Chrome's headless PDF printing is a reasonable way to produce a PDF from the Markdown source. The method preserves the Markdown as the source of record. The observed pagination issue is a layout problem, not a fundamental problem with the production method.

## 6. Other defect — **CORRECT**

I found no additional textual or mathematical defect in the supplied release copy.

The important scope restrictions remain intact:

- C7 coverage is not expanded beyond +r at 45 points and −r at 41 points.
- τ = ±1 remains outside the admissible ray-chart domain; no classification there is claimed.
- Higher-multiplicity points remain observations only.
- Stage 3/4 reproduction remains stated as 264 of 265 files, not byte-identical.
- A1 v4 remains disclosed as missing; no reconstruction is attempted.

---

# Verdict: **ACCEPT WITH CHANGES**

Changes 1–7 are within the release authorization. The paper's mathematical and evidentiary scope has not been improperly expanded. Two matters remain before the release copy and PDF should be accepted.

## Required changes

1. **§1.5:** Obtain the owner's explicit approval for this out-of-scope body-text change and substantiate the new bibliography-check claim. If that approval or evidence is not available, use the conservative wording above.
2. **PDF:** Correct the Appendix E pagination so the final table row is not split onto an almost-empty final page. Regenerate the PDF and inspect the revised ending.

No other changes are required by this review.

This is a review verdict only. It does **not** authorize building the release package, modifying the repository, committing, or pushing the release.