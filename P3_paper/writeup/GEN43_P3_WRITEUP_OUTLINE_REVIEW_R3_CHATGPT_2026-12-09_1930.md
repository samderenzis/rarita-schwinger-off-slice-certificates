# GEN43 Paper 3 — Outline v3 Final Sign-off Review

**Date:** December 9, 2026  
**Review:** Round 3 — Final correction check  
**Baseline:** Research Plan v5.2  
**Reviewer:** ChatGPT (GPT-6)  
**Review type:** AI-only, documentary review; no new computation.

# VERDICT: ACCEPT WITH CHANGES

V3 is very close to final approval. All four requested corrections have been addressed in the outline.

The run-1 accounting correction is reasonable and properly documented.

C7 is substantially improved. Its two-part structure, branch coverage, covector quantifiers and limitations are much clearer. I found no contradiction with the Stage R closure.

There is, however, one documentary limitation: the v3 review ZIP does not contain the actual Stage R results record v5, which contains rows 5(a) and 5(b). It contains the Stage R closure, which summarizes those rows. I can check consistency against that accepted closure, but cannot honestly claim a line-by-line comparison with the underlying rows.

Here is the detailed assessment.

---

# 1. Four required corrections

| # | Correction | Verdict | Reason |
|---|---|---|---|
| 1 | Run-1 accounting | **MADE** | Correctly distinguishes 24/45 gated passes from the 25/46 total branch accounting. |
| 2 | C7 admissible B(k) class and hypotheses | **MADE*** | Defines the eliminated system, symbols, reduction class and limitations. |
| 3 | C7 point and covector quantifiers | **MADE** | Correctly distinguishes 45 +r points, 41 −r R0-covered points and the five excluded −r cases. |
| 4 | Define u at first use | **MADE** | Gives the definition, source and relationship to the two simple-crossing Jordan types. |

**Result: 4 MADE, 0 PARTLY MADE, 0 NOT MADE.**

\* Documentary qualification concerning the exact Stage R results record is explained below.

---

# 2. Run-1 accounting

## Verdict: ACCEPT

I agree with the proposed correction.

The outline now distinguishes three different quantities:

| Quantity | Correct figure |
|---|---:|
| Gated points | 45 |
| Gate passes | 24 |
| Gate failures | 21 |
| Total branch entries, including the Stage 2 b₂ = 1 point | 46 |
| Total u-NONZERO entries | 25 |
| Total INCONCLUSIVE entries | 21 |

The arithmetic is consistent:

\[
24+21=45
\]

And:

\[
25+21=46
\]

The additional point is the \(b_2=1\) result from Stage 2, which was not part of the reuse gate.

### The erratum treatment

I approve this approach:

1. Preserve the three closed records.
2. Do not silently edit historical records.
3. State 24/45 as the correct gate result in the manuscript.
4. Explicitly identify the historical 25/45 entry as a transcription error.
5. Explain the distinction between the gate population and the full branch population.

This is good research-record practice.

One small drafting recommendation: call it a **historical accounting/transcription error**, not a mathematical error.

There is no indication in the supplied documentation that the underlying mathematical classification was affected.

---

# 3. C7 — Detailed adversarial review

This is the most important part of this review.

## 3.1 Setting

**Verdict: PASS**

The outline defines:

- \(K'\): the system after eliminating \(\psi_0\).
- \(P(k)\): the 16 × 16 principal symbol.
- \(L(k)\): the 4 × 16 constraint symbol.
- \(A(k)\): the restriction of \(P(k)\) to \(\ker L(k)\).

It also explicitly identifies the invariance of the restricted subspace.

That is important because the formulation argument depends on it.

## 3.2 Admissible reduction class

**Verdict: PASS, subject to source-level qualification**

The proposed class is:

\[
P'(k)=P(k)+B(k)L(k).
\]

The outline appropriately identifies:

- The eliminated system.
- The dimensions of \(B(k)\).
- Permitted dependence on \(k\).
- The principal-symbol interpretation of order-zero pseudodifferential \(B\).
- The same-order requirement.
- The excluded formulations and extensions.

This is substantially better than the original v2 wording.

The accepted Stage R closure explicitly supports the central conclusion for reductions of the form:

\[
P_0+B(k)L(k),
\]

including the \(\pi'\) family.

It also explicitly excludes other formulations and extensions.

**One remaining documentary caution:**

The actual Stage R results record v5, particularly R2.1 and R2.2, is not included in the v3 ZIP.

Consequently, I cannot independently confirm that every detail of the proposed regularity, order and dependence restrictions reproduces those rows exactly.

I recommend preserving the restrictions exactly as recorded, rather than adding any broader interpretation of what constitutes an arbitrary \(B(k)\).

This is a documentation check, not a request to redo Stage R.

## 3.3 Point quantifiers

**Verdict: PASS**

This is correctly handled.

The outline distinguishes:

**+r**
- 45 COMPLETE frozen points.

**−r**
- 41 points covered by original R0.

**The remaining five −r points**
- Four S2 \(b_2\)-axis points.
- The \(b_2=1\) point.

These later received additional treatment through R0-C and direct Step D, but C7 is not extended to them.

This distinction is essential.

The Stage R closure confirms exactly this limitation.

I particularly approve the explicit statement:

> The paper does not extend C7 to them.

Keep that sentence.

It prevents readers from incorrectly combining the later Jordan classification with the earlier formulation theorem.

## 3.4 Covector quantifiers

**Verdict: PASS**

The outline correctly limits the result to covectors where the restricted symbol is non-semisimple.

It does not claim failure at every possible covector.

It also correctly identifies the result as pointwise at the frozen base point.

That is the appropriate scope.

## 3.5 C7(a) and C7(b)

The distinction is correct:

**C7(a):** The specified \(\pi'\) family fails strong hyperbolicity.

**C7(b):** The broader admissible class of reductions fails strong hyperbolicity.

The proposed argument is:

\[
P'=P+BL.
\]

On \(\ker L(k)\),

\[
P'|_{\ker L(k)}=P|_{\ker L(k)}=A(k).
\]

If \(P'\) were diagonalizable, its restriction to an invariant subspace would also be diagonalizable.

But \(A(k)\) is non-semisimple.

Therefore \(P'\) cannot be diagonalizable.

The logical argument is sound under the stated invariance and admissibility hypotheses.

I also approve the separation between:

1. Restricted-symbol non-semisimplicity.
2. Full-pencil Jordan structure.
3. Strong-hyperbolicity failure for the specified reduction class.
4. Full-PDE well-posedness.

These are four distinct mathematical claims.

The outline does not improperly equate them.

---

# 4. Claims broader than their evidence

I checked the revised wording for potential overclaims.

| Claim | Assessment |
|---|---|
| Every admissible simple crossing has \(J_2\oplus3J_1\) | Correctly scoped |
| No semisimple simple crossing | Correctly scoped |
| R0-C holds symbolically for all parameters | Correctly distinguished from finite classification |
| Three derivations agree | Correctly limited to preregistered invariants |
| Pipeline recovered planted answers | Correctly described as validation |
| No exceptional points in the equal-sphere domain | Correctly restricted to the admissible domain |
| Higher-multiplicity Jordan types | Correctly labelled by evidence status |
| C7 formulation failure | Correctly limited to specified reductions and covered points |
| \(\tau=\pm1\) | Correctly excluded |
| Full PDE ill-posedness | Explicitly prohibited |
| Physical instability | Explicitly prohibited |
| Theorem 4.4 novelty | Correctly prohibited |

**I found no new major overclaim in v3.**

One point worth retaining: the headline must continue to describe the 46 points as a frozen parameter set, not as a continuous classification of the model.

---

# 5. Final correction recommendations

I have only two remaining recommendations.

Neither requires new computation.

### Recommendation 1 — Attach or retain the exact Stage R source

For the final manuscript drafting package, Claude should retain:

`GEN43_P3_STAGE_R_RESULTS_RECORD_2026-12-05_0631.md`

Specifically, R2.1, R2.2, R2.4 and rows 5(a)/5(b).

The current wording is consistent with the Stage R closure, but those exact rows should be the controlling source when Section 7a is written.

### Recommendation 2 — Preserve the C7 limitations verbatim

Do not simplify the formulation result during prose editing.

In particular, do not replace:

> every reduction in the admissible class

with:

> every formulation.

And do not replace:

> not strongly hyperbolic at the frozen base point

with:

> the full system is ill-posed.

These would be material changes to the mathematical claim.

---

# 6. Final decision

| Item | Result |
|---|---|
| Four corrections | 4/4 MADE |
| Run-1 accounting | ACCEPT |
| C7 point quantifiers | PASS |
| C7 covector quantifiers | PASS |
| C7 mathematical argument | PASS |
| C7 scope limitations | PASS |
| Unsupported broader claims | None identified |
| New computation required | No |
| Research stages reopened | No |

## Final verdict: ACCEPT WITH CHANGES

The remaining qualification is documentary: the exact Stage R results record should accompany the drafting materials so that C7 can be reproduced faithfully from rows 5(a) and 5(b).

The outline itself does not require another substantive revision based on the material I could inspect.

### Authorization boundary

- **Outline v3:** Accepted in substance.
- **New computation:** Not authorized or required.
- **Research-stage reopening:** Not requested.
- **Owner approval:** Still required.
- **Manuscript drafting:** May begin once Sam approves, using the exact Stage R results record as the controlling source for Section 7a.

---

**My recommendation: Stop revising the outline.**

V3 has reached the point where further outline iterations are unlikely to improve the science.

Move to the manuscript, preserve the closed research record, and review the actual mathematical statements in the draft with the same adversarial standard.

The next important review should be of the manuscript's equations, theorem statements, hypotheses and evidence citations—not another restructuring of the outline.