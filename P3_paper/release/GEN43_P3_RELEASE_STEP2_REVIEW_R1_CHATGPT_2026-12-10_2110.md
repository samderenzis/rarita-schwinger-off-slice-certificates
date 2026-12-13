# GEN43 Paper 3 — Release Step 2, R1 Review

**Review basis:** the supplied ZIP, its v0.7/v0.8 drafts and diff, the digest tool, all five JSON source files, and all 21 files in `records/`. I independently ran the supplied digest tool against all 26 files. Review is AI-only.

## 1. Scope — **CORRECT**

The diff changes only:
- Appendix A;
- Appendix E;
- the header comment, including the version/status and release change list;
- the title line, from v0.7 to v0.8.

I found no changes to §1–§10, Appendices B–D, or the references. The changes are release details connected to the existing [Draft note] items. I found no change that exceeds the stated limit.

## 2. Appendix A — **DEFECT**

**Digest recomputation: CORRECT.** All five `gen43-canon/1` digests match v0.8:

| Source file | Recomputed digest |
|---|---|
| `l5.json` | `1325943e8931468d133449d85fb25e22b7c4a15f29eecaa4c969d4a6a694097a` |
| `result.json` | `30dcedbb6fd8a2052bdf2f063509016aaf6366d1f289d463d99c29e4643431ef` |
| `line_E2_1.json` | `4983853c6227833ba1476f8121a434c7f9ece0195c755d07432d5ed2412738d6` |
| `line_N_1.json` | `7350cdbcf4757b4f7245387b5a78499f2978466a81698ea08f2c5bfa969c09d6` |
| `g4d_S1_wit.json` | `2f229aa0998639828aba25430eda2f970cf991e191f499de8e13618cb518f783` |

**Row data cells: CORRECT.** The witness labels and data cells—the first two columns—are byte-for-byte unchanged from v0.7. The source-file and digest columns are the columns changed.

**Witness-check paragraph: DEFECT — one overstatement needs narrowing.**

The paragraph accurately describes the previously reviewed script's scope, its 55 checks and 60 self-test items, the pinned digests, and the owner’s Windows reproduction. It also correctly says the script checks the accepted v0.7 text.

However, the phrase **“each row above is rendered from the script’s values and must appear verbatim”** overstates what the script renders. As established in the witness-check reviews, `render_rows()` renders the three witness label/data rows: W1, W2, and NODE. It does not render every physical table row, including the W1 summary row and the second W2 route-N row, nor does it render the source-file and digest columns. The script separately checks relevant source information, including the summary and both routes, but that is not the same as rendering every row verbatim.

Narrow the statement to say that the **three witness label/data rows** are rendered and checked verbatim against v0.7. The other source checks can be described separately.

## 3. Appendix E — **CORRECT**

I recomputed every digest for all 21 files in `records/`. Every result matches the corresponding v0.8 value. Together with the five JSON files, that accounts for all 26 digests.

I also checked the Markdown files' actual bytes: **all Markdown records in the supplied archive have LF endings** and no leading BOM. Therefore, for those Markdown files, `gen43-canon-text/1` produces the same digest as their plain SHA-256.

The run-2 owner-rerun digest file is the stated exception: it has Windows line endings, and the canonical digest differs from its raw-byte SHA-256. The v0.8 description of that exception is consistent with the supplied file.

## 4. Digest tool — **CORRECT**

The implementation matches the two definitions in v0.8:

- **`gen43-canon/1`:** UTF-8 JSON parsing, optional leading BOM removal, sorted keys, compact separators, ASCII serialization, then SHA-256.
- **`gen43-canon-text/1`:** strict UTF-8 decoding, optional leading BOM removal, CRLF and lone-CR normalization to LF, then SHA-256 of the resulting UTF-8 bytes. It does not trim whitespace or alter other content.

`gen43-canon-text/1` is a sound, clearly defined canonicalization rule for these records. It preserves textual content apart from the explicitly stated BOM and line-ending normalization.

The built-in self-test is compact but adequate as a smoke test for this small tool. It checks text line-ending and BOM normalization, sensitivity to a content change, JSON whitespace/key-order normalization, and sensitivity to a changed JSON value. The code also implements lone-CR normalization, although the self-test does not separately exercise that case.

I found no digest implementation defect.

## 5. A1 v4 — **UNCLEAR**

The **Appendix E treatment is correct**: disclose that A1 v4 is missing, cite the missing-record note and filed A1 v3, provide no invented digest, and do not reconstruct the missing document.

The note is candid about what cannot be shown. Its supporting evidence—the A1 v3 text, run-2 results record, runner reference, run outputs reference, and closure record—supports the account that A1 v4 was ratified, that the four amended checks were implemented, and that the run-2 outcome was accepted.

The stated lack of effect on the reported computational results is supported by the filed run-2 record and closure. The closure correctly reports **264 of 265 files reproduced**, with the one `table.json` difference explained; it does not claim byte-identical reproduction.

The uncertainty is evidentiary: I cannot independently verify the note’s asserted search of the complete BHMAP archive and the owner’s searchable past chats from this ZIP. The note also says the A1 v3 review prompt is filed, but that prompt is not included in the supplied package. That does not establish that the note is false; it means I cannot independently confirm the full search or that particular filing claim here.

The note should remain a disclosure, not a substitute for A1 v4. No reconstruction should be attempted.

## 6. Four proposed changes — **CORRECT**

None should be made as part of this release step.

- **§8, l5.json:** the existing value is labelled as a raw SHA-256 hash. It is not mislabeled.
- **§9.2, gate.json:** same; the existing raw SHA-256 label is accurate.
- **§9.2, run-1 record:** relabeling without changing the value is unnecessary for this step.
- **Appendix C, run-2 record:** likewise, relabeling is unnecessary for this step.

The proposed changes are outside the Appendix A/E scope. Leaving them untouched respects the accepted-text boundary. Any later change would need the owner's separate decision and review.

## 7. Other defect — **DEFECT**

Appendix E's introductory sentence currently says:

> “All records are in the project archive (BHMAP, folder 12_Paper3 unless noted).”

That is inconsistent with the A1 v4 row immediately below it, which explicitly says the A1 v4 file is **not** in the archive.

This is an in-scope Appendix E correction. The introduction should distinguish filed records from the disclosed missing record—for example, say that the listed filed records are in the project archive, **except for A1 v4, whose absence is documented in the cited note**.

---

# Verdict: **ACCEPT WITH CHANGES**

The digest computations, digest definitions, Appendix E values, and overall scope are sound. I found no reason to reopen the accepted mathematical text or the witness-check script. Two wording corrections are required before v0.8 can be accepted as release step 2.

## Required changes

1. **Appendix A:** Narrow the transcription claim to the three witness label/data rows actually rendered by `render_rows()`—W1, W2, and NODE. Do not imply that every physical table row or the source/digest columns are rendered verbatim. Keep the separate source-check description accurate.
2. **Appendix E:** Correct the introductory sentence so it does not claim that every record is in the archive while the A1 v4 row says otherwise.

No other changes are required for release step 2. Preserve the C7 scope, the exclusion of τ = ±1 from the admissible ray-chart domain, the treatment of higher-multiplicity points as observations only, and the exact **264-of-265** owner reproduction description.

This verdict is a review of v0.8, not authorization to make changes or proceed to another release step.