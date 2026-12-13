# GEN43 Paper 3 — Round 5 Adversarial Review

**Owner:** Sam DeRenzis  
**Draft:** v0.6 — December 10, 2026  
**Review type:** AI-only, targeted review  
**Sources:** v0.6 draft and Perplexity bibliography check dated December 10, 2026.

## Executive verdict

# ACCEPT WITH CHANGES

Most of the round-5 corrections are successfully implemented.

There are two remaining issues:

1. The Levi-condition sentence in §2.4 still makes a broader claim than Perplexity's source check supports.
2. The P1/P2 bibliography entries still present version information as established despite the unresolved version-history questions in Perplexity's report.

Neither issue changes the mathematical results.

---

## 1. Item l — Stage 1 wording

**Verdict: MADE**

I compared the actual §4.1 sentence against my round-4 recommendation.

It matches exactly:

> It was also exercised on synthetic tests with known answers: the Stage 1 whole-curve families used a planted coupling entry A[4][0] = p. In the specified eigenvector bases, before and after the explicit similarity, the coupling row is u = (p, 0, 0, 0). The basis-independent vanishing condition gives u = 0 if and only if p = 0, regardless of basis (Stage 1 pre-registration, GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md, family construction and Appendix A, R18).

This resolves the round-4 requirement.

No further change is necessary.

---

## 2. Items m–r — Bibliography corrections

### Item m — References

**Verdict: PARTLY MADE**

The five external literature entries have been substantially corrected.

| Reference | Assessment |
|---|---|
| AR20 | MADE |
| A19 | MADE |
| A22 | MADE |
| ARH24 | MADE |
| M14 | MADE |
| TV19 | MADE |
| P1 | PARTLY MADE |
| P2 | PARTLY MADE |

The external references now contain the appropriate journal information, publication years, article identifiers or page ranges, and available DOIs.

**A19 deserves particular credit:** the draft now correctly distinguishes the journal title from the arXiv title.

The remaining issues concern P1 and P2.

#### P1

The concept DOI change is sound.

The distinction is important:

- `10.5281/zenodo.24413647` is the concept DOI.
- `10.5281/zenodo.24413648` identifies a specific release, v1.0.0.
- The paper was added in release v1.0.9.

Consequently, citing the concept DOI for the continuing code and data record is appropriate.

**Verdict on the DOI change: MADE.**

However, Perplexity could not independently confirm a separate P1 version 2. Its report identifies a discrepancy between the rxiVerse comment and submission history.

The draft still states:

> version 2 (2026)

That version designation needs qualification.

#### P2

The draft still states:

> version 1.0 (2026)

Perplexity could not independently confirm that version designation or resolve the associated Zenodo DOI.

This does not establish that either is incorrect. It means they remain unverified by the bibliography check.

I recommend removing the unverified version designation until its publication record is confirmed.

---

### Item n — P1 concept DOI

**Verdict: MADE**

This correction is appropriate.

The concept DOI is preferable to citing the initial release when the intended reference is the continuing project record.

The fact that release v1.0.0 did not contain the paper does not invalidate the concept DOI.

No further change required.

---

### Item o — §2.4 reduction literature

**Verdict: MADE**

The revised paragraph now distinguishes the contributions appropriately.

- **AR20:** Necessary and sufficient conditions for a strongly hyperbolic reduction, including families of reductions.
- **A19:** A necessary condition for the existence of a reduction.
- **A22:** Constraint preservation and strongly hyperbolic constraint-evolution equations with free parameters.
- **ARH24:** Hyperbolic extensions and freely chosen propagation speeds for additional constraint modes.

This is materially better than attributing the same research question to all four papers.

In particular, the draft no longer claims that A22 and ARH24 specifically analyse dependence on the choice of reduction.

The remaining descriptions are consistent with Perplexity's assessment.

---

### Item p — Strong hyperbolicity definition

**Verdict: MADE**

The citation is accurate.

The draft states:

> the definition of strong hyperbolicity in [AR20, §II, Defs. 1–2]: real eigenvalues (hyperbolicity, Def. 1) and uniform diagonalisability (Def. 2);

This correctly distinguishes the two definitions.

The distinction matters:

- Definition 1 establishes hyperbolicity through real eigenvalues.
- Definition 2 adds uniform diagonalisability.

The same reference is used in §7.3 to establish the meaning of strong hyperbolicity.

No change required.

---

### Item q — Levi-condition sentence

**Verdict: PARTLY MADE**

This is the one remaining substantive citation-scope problem.

The draft currently says:

> For systems whose characteristics have constant multiplicity, lower-order (Levi-type) conditions decide C∞ well-posedness [TV19].

The problem is the word **decide**.

Perplexity's report establishes a more specific result:

- The generalized Levi conditions are necessary for C∞ well-posedness when coefficients are C∞.
- Sufficiency is established under analytic coefficients.
- The broader sufficiency claim for C∞ coefficients is not established by the cited result.

The draft therefore still risks implying more than its citation supports.

**Required replacement — §2.4:**

For systems with characteristics of constant multiplicity, Taglialatela and Vaillant show that the generalized Levi conditions are necessary for C^∞ well-posedness when the coefficients are C^∞ [TV19]. These questions are outside the scope of this paper.

This preserves the intended background while accurately representing the verified result.

---

### Item r — Appendix B citation

**Verdict: MADE (citation placement); underlying source claim not independently verified by the supplied bibliography report.**

The draft now attributes:

\[
\dim\ker(P-r)^j=4,6,6
\]

to:

> [P1, §5, Table 1]

It separately attributes the Jordan chain to:

> [P1, Prop. 5.2]

That is a sensible distinction between the tabulated numerical data and the proposition establishing the chain.

Perplexity's report does not independently assess the contents of Table 1, so I am not treating that particular source claim as newly verified by its bibliography check.

No change to item r is required within this round's stated scope, provided the owner's separate source re-check is accurate.

---

## 3. Did items l–r change mathematical results or scope?

**Verdict: NO CHANGE IDENTIFIED.**

I checked the relevant statements in v0.6.

| Protected item | Result |
|---|---|
| Main classification | Unchanged |
| +r coverage | 46 points |
| −r coverage | 46 points |
| C7 +r coverage | 45 points |
| C7 −r coverage | 41 points |
| C7 remaining five points | Still explicitly excluded from the −r formulation result |
| Chart domain | \(d_0\ne0,\ -1<\tau<1\) |
| \(\tau=\pm1\) | Still excluded |
| Simple-crossing restriction | Unchanged |
| Higher-multiplicity examples | Still outside the main result |
| Jordan type | \(J_2\oplus3J_1\) |
| Physical/PDE conclusions | No expansion |

The 46 × 2 coverage table remains intact.

The formulation result still distinguishes its narrower coverage from the broader classification.

The endpoint exclusion remains explicit.

The bibliography changes do not introduce new mathematical conclusions.

**No reopening of closed stages is indicated. No new computation is required.**

---

## 4. Required final corrections

I recommend only the following two editorial corrections.

### Correction 1 — §2.4

Replace:

> For systems whose characteristics have constant multiplicity, lower-order (Levi-type) conditions decide C∞ well-posedness [TV19].

With:

> For systems with characteristics of constant multiplicity, Taglialatela and Vaillant show that the generalized Levi conditions are necessary for C^∞ well-posedness when the coefficients are C^∞ [TV19]. These questions are outside the scope of this paper.

### Correction 2 — References: P1 and P2

Remove the unconfirmed version designations while retaining the identifiable publication records.

Suggested entries:

**[P1]**
> S. DeRenzis, *A Jordan-block obstruction to L² well-posedness for charged spin-3/2 fields*. rxiVerse 2611.0051. Code and data: doi:10.5281/zenodo.24413647.

**[P2]**
> S. DeRenzis, *The charged spin-3/2 Jordan-block obstruction off the Pauli slice: exact points, whole curves and an open parameter set*. rxiVerse 2612.0001. Certificates: doi:10.5281/zenodo.24703483.

This avoids presenting unconfirmed version numbers as established facts.

The P2 DOI should remain identified as unverified by Perplexity until independently confirmed.

---

# Final assessment

| Item | Verdict |
|---|---|
| l — Stage 1 wording | MADE |
| m — References | PARTLY MADE |
| n — P1 concept DOI | MADE |
| o — Reduction literature | MADE |
| p — Strong hyperbolicity definitions | MADE |
| q — Levi statement | PARTLY MADE |
| r — Appendix B citation | MADE |
| Mathematical results preserved | YES |
| C7 coverage preserved | YES |
| τ endpoint exclusion preserved | YES |

## Final verdict: ACCEPT WITH CHANGES

The paper is very close to text acceptance.

The remaining work is limited to two bibliography/editorial precision issues. There is no identified mathematical defect arising from items l–r.

After those corrections, I would consider v0.6 ready for **Sam's acceptance of the text and subsequent release work**.

**Review disclosure:** This is an AI-only adversarial review. No human verification or independent mathematical peer review is claimed.