# Stage R results review: ChatGPT, round 3 (results record v2) (verbatim reply as pasted by the owner)

- Results record v2 (2026-12-03_2359) + pre-registration v4.1, in a new non-temporary chat with a written briefing. Received about 00:02 CT. Verdict ACCEPT WITH CHANGES (3 changes, applied in v3).

---

# GEN43 Paper 3 — Stage R v2
## Critical referee review

**Verdict: ACCEPT WITH CHANGES**

I reviewed both attached documents against each other, using pre-registration v4.1 as the controlling specification and results record v2 as the submission.

My overall assessment is that v2 is substantially improved. The principal mathematical changes are correctly incorporated, the R0 derivation is much better supported, and the scope restrictions in the claim table are generally appropriate.

I do not find a mathematical error in the revised R0 similarity argument.

However, there are several remaining matters that prevent unconditional acceptance. Two concern the formal completion of Stage R; another concerns the strength and precision of the claim-table statuses.

---

# 1. Review of the six changes in §9

| Change | Assessment | Finding |
|---|---|---|
| 1. B01/B12 replace validator script for rank L | ACCEPT | Correct improvement in sourcing. |
| 2. B18 added for homogeneity | ACCEPT | Correctly addresses the linearity requirements. |
| 3. Ambient 16-dimensional map distinguished from induced 12×12 similarity | ACCEPT | Important mathematical clarification. |
| 4. Headline specifies admissible covectors | ACCEPT | Correctly limits the conclusion. |
| 5. Rows 5(a)/5(b) restricted to their proved scope | ACCEPT WITH MINOR CLARIFICATION | Substantively correct; claim-table wording could be more precise. |
| 6. D-R-3 disclosure | ACCEPT | Appropriate and transparent disclosure. |

### 1.1 R0-4a: Rank L

The new sourcing is appropriate.

B01 establishes

\[
LL^\dagger=3|\xi|^2 I_4
\]

for a general real covector.

B12 independently establishes rank four, basis-independently.

These are substantially better sources than a validator script.

The argument then correctly establishes:

1. The rotation-induced map is injective.
2. Both constraint kernels have dimension 12.
3. The induced map is therefore onto.
4. The resulting restricted matrices are related by a similarity.

The distinction between the ambient map \(\widehat S\) and the induced 12×12 matrix \(G\) is particularly important.

The resulting relationship

\[
A(R\xi)=GA(\xi)G^{-1}
\]

is the appropriate conclusion.

I accept this correction.

### 1.2 R0-1 and R0-2: Homogeneity

B18 is appropriately introduced.

The results record now distinguishes:

- Homogeneity of \(d_0P\).
- Homogeneity of \(L\).
- The ξ-independence of \(d_0\).

This supports the sign reversal needed for D1.

Importantly, the argument does not simply assume that homogeneity of \(d_0P\) automatically establishes homogeneity of \(P\). It also identifies the ξ-independence of \(d_0\).

That is the correct distinction.

### 1.3 R0-4a: Similarity

The revised argument is mathematically sound at the level presented.

In particular, the inverse-rotation alternative is useful because it independently establishes the reverse kernel inclusion.

I find no remaining error in the induced-similarity argument.

### 1.4 Headline qualification

The addition:

> at every admissible covector (d₀ ≠ 0, |τ| < 1; chart edge and d₀ = 0 excluded)

is correct.

It prevents the result from being interpreted as covering points outside the domain established by the pre-registration.

### 1.5 Rows 5(a) and 5(b)

The corrections are necessary and correctly applied.

The distinction between:

- The stated ψ₀-eliminated system.
- Reductions of the eliminated system of the form \(P_0+B(k)L(k)\).
- Other formulations and extensions.

must be preserved.

The results record now does that.

I have one additional wording recommendation concerning the claim table, discussed below.

### 1.6 D-R-3

The disclosure is appropriate.

The original calibration procedure was compromised because both copies were attached simultaneously.

The subsequent calibration was performed separately, with only the calibration copy and pre-registration available.

The record does not conceal the original problem or claim that the compromised review was a valid calibration.

I accept this disclosure.

---

# 2. R0: Mathematical assessment

This is the strongest portion of the submission.

The pre-registration requires the proof to establish D1, D2 and D3, with separate checks for reduced-system validity, invertibility, kernel mapping and parameter coverage.

The revised record addresses these requirements.

### D1 — Sign reversal

The argument establishes:

\[
P(-\xi)=-P(\xi)
\]

and

\[
L(-\xi)=-L(\xi).
\]

Consequently, the constraint kernel is unchanged.

The resulting relationship between the Jordan structures at opposite eigenvalues is correctly derived.

**Finding: ACCEPT.**

### D2 — Rotation by π

B14 supplies symbolic rotation equivariance.

The record correctly uses two quarter-turns in each of the two coordinate planes to obtain the transformation \(\xi\mapsto-\xi\).

The intermediate covectors are accounted for.

The similarity transformations compose.

**Finding: ACCEPT.**

### D3 — Combined result

The combination gives:

\[
\boxed{\operatorname{type}_{-r}(A(\xi))
=
\operatorname{type}_{+r}(A(\xi))}
\]

at the same covector, for the parameter points covered by the rotation certificate.

This is the intended result of R0.

**Finding: ACCEPT.**

### R0-4b — The d₀ condition

The results record uses the constant-frame-matrix description of \(S^0\) to establish that \(d_0\) is independent of the covector.

This is important because the pre-registration explicitly prohibited inferring general covector independence merely from B04's ray-mode certification.

The record does not make that mistake.

**Finding: ACCEPT.**

---

# 3. R0 outcomes: Are 41 PROVED and 5 NOT PROVED justified?

Yes.

The corrected accounting is internally consistent.

| Frozen-point group | Count | R0 outcome |
|---|---:|---|
| S1 couplings, including witness | 37 | PROVED |
| S2 mass-axis points, b₂ = 1/3 | 4 | PROVED |
| S2 b₂-axis points | 4 | NOT PROVED |
| b₂ = 1 | 1 | NOT PROVED |
| **Total** | **46** | **41 PROVED, 5 NOT PROVED** |

The distinction between the 37 S1 couplings and the separately listed witness is handled correctly in v2.

The witness is already included in the 37.

The rotation certificate covers the 41 points with \(b_2=1/3\).

It does not cover the other five.

The results record does not improperly extend the certificate to those points.

This is precisely the kind of distinction the pre-registration intended.

### One formal issue: D-R-1 remains open

The pre-registration originally specifies 47 frozen points.

The results record corrects that to 46.

This is a post-hoc correction to the frozen-set accounting, not a new computation or a change in membership.

The disclosure is appropriate under §8 of the pre-registration.

However, the owner must ratify the correction before Stage R can be considered formally closed.

**Finding: R0 outcomes ACCEPT. Count correction ACCEPT, subject to owner ratification.**

---

# 4. Remaining issues

I identify three required changes.

## Required change 1 — Resolve the frozen-set amendment

The results record correctly states:

> Needs the owner's ratification and a ChatGPT check (§8).

However, §6 subsequently reports:

> Every frozen point has an R0 outcome and a coverage mapping: yes.

That statement needs a qualification.

The mathematical accounting is complete under the corrected 46-point interpretation, but the pre-registration originally specified 47.

Until the owner ratifies D-R-1, the amendment is not formally settled.

**Required action:**

Retain the corrected 46-point accounting, but explicitly distinguish:

- Mathematical completion under the corrected count.
- Formal acceptance of the post-hoc amendment.

Do not describe Stage R as formally closed until the owner ratifies D-R-1.

This is a procedural requirement, not a mathematical objection.

## Required change 2 — Clarify the scope of claim-table rows 5(a) and 5(b)

The revised statuses are substantially correct.

However, this wording deserves tightening:

> at the covered frozen points of rows 1–2

It is not immediately clear whether the reader should interpret the coverage as the intersection of rows 1 and 2 or the combined coverage of both rows.

The actual situation is:

- Row 1 establishes the +r result at the 45 COMPLETE points.
- Row 2 establishes the −r result through R0 at 41 points.
- The strong-hyperbolicity obstruction follows at the relevant covectors where the restricted symbol is non-semisimple.

**Required action:**

Make the coverage explicit in rows 5(a) and 5(b).

In particular, do not inadvertently imply that the five R0-uncovered points lack the +r obstruction already established by row 1.

The −r limitation and the +r result are separate matters.

This clarification will prevent readers from confusing incomplete reflection coverage with incomplete positive-eigenvalue coverage.

## Required change 3 — Preserve the provisional status of literature-dependent claims

This is the remaining substantive review dependency.

The results record discloses that:

- Abalos–Reula 2020 was not completely retrieved.
- Abalos 2022 was not completely retrieved.
- The literature-fetch tool returned theorem-keyed summaries.
- Perplexity must independently verify the cited theorem numbers.

The record correctly identifies rows 5(a) and 9 as provisional pending that check.

However, the claim table currently displays SUPPORTED for the relevant conclusions.

The qualification should be made unmistakable wherever those statuses appear.

**Required action:**

Do not treat the literature-dependent portions of rows 5(a) and 9 as finally verified until Perplexity completes the required theorem-level check.

In particular, verify:

1. Abalos 2019 Theorem 6, used in R1.4.
2. Abalos–Reula Lemma 2 and Theorem 2.
3. Métivier Lemma 1.1 and Proposition 1.3.
4. Abalos 2022 §4.
5. Métivier Proposition 5.1, used in the strong-hyperbolicity discussion.

I am not independently certifying those theorem numbers in this review.

The record itself appropriately acknowledges this limitation.

---

# 5. Claim-table assessment

Here is my assessment of the statuses in §5.

| Row | Claim | Assessment |
|---|---|---|
| 1 | +r crossing structure at 45 COMPLETE points | SUPPORTED, subject to underlying frozen-record provenance |
| 2 | −r equals +r | SUPPORTED (DERIVED) at 41; NOT ESTABLISHED at 5 |
| 3 | b₂ = 1 remains unclassified | CORRECT |
| 4 | Restricted symbol is defective | SUPPORTED at the identified crossings |
| 5(a) | Strong hyperbolicity failure for K′ | SUPPORTED (DERIVED), subject to literature verification |
| 5(b) | Strong hyperbolicity failure for \(P_0+BL\) | SUPPORTED (DERIVED), within the stated class |
| 5(c) | Every formulation fails | MUST NOT APPEAR IN HEADLINE |
| 6 | Off-slice L² well-posedness failure | NEEDS PROOF |
| 7 | Theorem 4.4 is new | MUST NOT APPEAR IN HEADLINE |
| 8 | D2 closes the half-plane and mirror-point gaps | SUPPORTED (DERIVED), at b₂ = 1/3 |
| 9 | Lower-order terms and Levi conditions | Correctly qualified, subject to literature verification |
| 10 | Extensions | OUT OF SCOPE |
| 11 | Additional literature comparisons | OUT OF SCOPE for minimum Paper 3 |

### Particular observations

**Row 2 is correctly conservative.**

The five uncovered points are not assigned a reflection result simply because the same result appears plausible there.

**Row 5(b) is now appropriately restricted.**

The proof establishes a pointwise principal-symbol result. It does not establish an operator-level theorem about every possible evolution system.

**Row 6 is correctly left unresolved.**

The defective restricted symbol alone does not establish failure of L² well-posedness of the full system without the necessary hypotheses of Theorem 4.4.

**Row 7 is correctly conservative.**

Not finding a result in six sources, two of which were only partially retrieved, does not establish novelty.

**Row 10 is appropriately OUT OF SCOPE.**

The absence of an applicable sufficient construction is not proof that no alternative extension exists.

These distinctions are important and should survive into Paper 3.

---

# 6. Additional observations

I found no new substantive mathematical overclaim introduced by the six revisions.

There are two particularly good decisions worth preserving.

**First:** the results record distinguishes a non-semisimple restricted symbol from failure of L² well-posedness of the full system.

These are not interchangeable propositions.

**Second:** the record does not treat the five uncovered points as failed mathematical results.

NOT PROVED means the registered derivation does not establish the conclusion there. It does not mean the conclusion is false.

That distinction is handled correctly.

One further limitation: I have reviewed the supplied pre-registration and results record, not independently reopened every underlying S1, S2, C26 and Stage B certificate. My acceptance of their reported contents is therefore a review of the documented derivation and source references, not a fresh certification of the underlying archive.

---

# 7. Final verdict

## ACCEPT WITH CHANGES

The central mathematical work is acceptable.

The revised R0 derivation is coherent, the rank and similarity arguments are adequately sourced within the submitted record, and the 41/5 outcome split follows the pre-registered coverage rules under the corrected frozen-set accounting.

### Required changes before formal closure

1. **D-R-1:** Obtain owner ratification of the corrected 46-point frozen set.
2. **Claim table:** Clarify the separate +r and −r coverage when describing rows 5(a) and 5(b).
3. **Literature verification:** Complete Perplexity's theorem-level check and preserve provisional status until that check is complete.

### What I am accepting

- R0-1 through R0-7 as documented.
- D1–D3 derivation.
- R0 PROVED at 41 frozen points.
- R0 NOT PROVED at five frozen points.
- The restricted formulation claim in R2.1.
- The limitations placed on claims 5(a), 5(b), 5(c), 6 and 10.
- The D-R-3 disclosure.

### What I am not accepting

I am not accepting an assertion that Stage R is already formally closed, that the corrected frozen-set amendment has received owner approval, or that the literature verification is complete.

Those are outstanding dependencies, not reasons to discard the mathematical work.

**Final referee position: ACCEPT WITH CHANGES.**

The record is suitable to proceed to its final administrative and verification steps, but Stage 1 should not begin until the pre-registration's exit requirements and the owner's acceptance requirements have been satisfied.