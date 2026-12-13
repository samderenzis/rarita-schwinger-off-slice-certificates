# GEN43 Paper 3 — Stage 3/4 Pre-registration v6
## Fresh adversarial review

**Overall verdict: ACCEPT WITH CHANGES.**

Version 6 is substantially stronger than v5. The changes address the major weaknesses identified in the previous review rounds, particularly evidence regeneration, exact candidate reconciliation, rational-root verification, and reproducibility.

I would not reject this pre-registration. However, I would not give an unconditional ACCEPT yet.

I see **three remaining issues worth resolving before authorisation**, one of which concerns the exactness of the evidence reconciliation.

This review is based on the supplied plan, Stage R closure record, and v6 pre-registration. I have not independently executed the frozen code or inspected the underlying certificate files.

---

## 1. Assessment of the five review questions

| Question | Verdict | Assessment |
|---|---|---|
| Q1: Is R0-C sufficient? | AGREE | Yes, subject to the stated identities and exact checks. |
| Q2: Is the fallback acceptable? | AGREE | Yes. The scope reduction is explicit and cannot silently become a complete result. |
| Q3: Should Step D still run? | AGREE | Yes. It provides an independent check at b₂ = 1. |
| Q4: Are the calibrations sufficient? | AGREE WITH RESERVATION | The coverage is sensible. The actual implementation must demonstrate that every registered mutant is detected. |
| Q5: Is u-NONZERO correctly inferred? | AGREE, CONDITIONALLY | Yes, provided the complete G3/G4 evidence gate passes. |

### Q1 — R0-C

The reflection argument is logically coherent.

The important distinction is that the argument establishes a similarity between the reduced operators, not merely a similarity between the unreduced principal symbols.

The five-step derivation addresses that distinction.

In particular:

- Homogeneity establishes the relationship between the two covectors.
- The constraint intertwining establishes preservation of the kernel.
- The induced operators are similar.
- The two operators are also negatives of one another.
- Consequently, the Jordan types at +r and −r agree.

The N/E1 arrangement is also appropriate:

- N supplies the symbolic proof.
- E1 independently corroborates the identities in its own representation at the six registered parameter values.

I accept this approach.

One wording improvement: in §2, step 3, preservation of W should be attributed explicitly to B03 (LP = C₁L). Identity (b) supplies the reflection intertwining. Keeping those two logical roles distinct will make the proof easier to audit.

### Q2 — Fallback

I agree with §4.

The important feature is that the document does not pretend that an incomplete classification satisfies the original plan.

If R0-C fails:

- Four −r entries remain INCONCLUSIVE.
- The stage becomes PARTLY COMPLETE.
- The original minimum finish line remains unmet.
- A separate pre-registration or explicit owner-approved scope reduction is required.

This is the correct research-governance decision.

I would not require the substantial direct −r pipeline to be built regardless of whether the reflection succeeds.

### Q3 — Step D

I strongly support keeping Step D.

Even if R0-C succeeds, directly classifying −r at b₂ = 1 provides a valuable independent consistency check.

The STOP condition for disagreement is appropriate.

Importantly, the document also correctly distinguishes a classification obtained through R0-C from an independently verified direct classification.

That distinction must remain in the final results record.

### Q4 — Calibrations

The calibration structure is good.

It covers three different concerns:

1. Reflection identities and their failure modes.
2. The shared −r line-classification machinery.
3. Route-specific inputs for E2 and N.

RC-M2 is particularly useful because it includes a concrete, exact, parameter-free failure witness.

I have one reservation: the listed expected answers do not, by themselves, demonstrate that the implementation actually exercises every relevant code path.

The results record should show the individual calibration outcomes, including the exact mutant residuals or rank-sequence differences.

### Q5 — u-NONZERO

The inference is mathematically appropriate under the stated H1–H4 hypotheses.

At a simple crossing:

- u = 0 corresponds to 5J₁.
- u ≠ 0 corresponds to J₂⊕3J₁.

Consequently, an exhaustive search that excludes every possible u = 0 crossing establishes u-NONZERO.

However, the important word is **exhaustive**.

G3 and G4 are therefore essential. A COMPLETE source record alone is not enough.

I accept the interpretation only when the complete evidence gate passes.

---

# 2. Remaining required changes

I identify three items.

## R20 — Define the exact reconciliation rule for l5_candidates_E1

**Location:** §1, G4-c.

The document says:

> Every entry of result.json l5_candidates_E1 must match an l5.json candidate (by the match rule below).

However, the matching rule is not explicitly defined for this particular comparison.

G4-e subsequently defines matching between candidates and `mQ_ge2` entries.

Those are different reconciliation operations.

The pre-registration should specify exactly how an `l5_candidates_E1` entry matches an authoritative `l5.json` candidate.

I recommend requiring:

- A specified canonical factor representation.
- Exact equality of the relevant factor.
- Any necessary associated metadata to agree.
- Exactly one corresponding candidate.
- No unmatched entries in either direction.

If the existing schemas use another reliable exact identifier, that is acceptable instead.

**Why this matters:** Without a defined matching rule, two representations could be treated as corresponding without a reproducible basis.

This is a relatively small change, but it closes an important evidence-chain gap.

## R21 — Preserve multiplicity information in the rational-settlement reconciliation

**Location:** §1, G4-d.

The pre-registration defines:

- T₁ as the set of rational τ values from the rational-tau candidates.
- T₂ as the set of τ values in rational_candidates.

It requires T₁ = T₂.

That is necessary, but set equality alone does not establish that the underlying records correspond one-to-one.

For example, sets discard duplicate entries.

I recommend adding an explicit requirement:

> In addition to T₁ = T₂, the checker must establish a bijection between the rational-tau candidate records and the corresponding rational_candidates groups. Duplicate, missing, or ambiguously associated records are INCONCLUSIVE.

This should preserve the distinction between:
- A rational value of τ.
- The potentially multiple real crossing roots associated with that value.

The existing root-isolation and crossing-root bijection requirements are otherwise good.

## R22 — Make the R0-C proof dependencies explicit in the results record

**Location:** §2 and the eventual results record.

The derivation is sound in structure, but the final record should make the dependency chain individually auditable.

I recommend requiring explicit results for:

1. Symbolic identity (a).
2. Symbolic identity (b).
3. Homogeneity identities (c).
4. Invertibility (d).
5. Kernel preservation.
6. Induced-operator similarity.
7. Equality of the resulting Jordan types.

The record should identify the exact symbolic residuals or certificates supporting each result.

This prevents a successful overall R0-C status from concealing which individual identities were actually established.

This is a documentation and auditability improvement, not a request for another mathematical method.

---

# 3. Additional observations

These are not rejection grounds.

### A. The 17-hour budget

The arithmetic is correct.

| Component | Time |
|---|---:|
| R0-C and controls | 30 min |
| E1 checks | 90 min |
| Calibration | 30 min |
| Step D | 360 min |
| G4-f regeneration | 460 min |
| Remaining Step S | 20 min |
| **Total** | **990 min** |

990 minutes = 16 hours 30 minutes.

The budget fits within the 17-hour limit, leaving 30 minutes of contingency.

The 460-minute estimate for 45 jobs with two workers is consistent with 23 execution batches.

### B. The source regeneration requirement

This is one of the strongest improvements in v6.

Re-running the original frozen runner and requiring agreement of:

- `l5_digest`
- `evidence_digest`
- `gen_audit_digest`
- The substantive result fields

substantially improves reproducibility.

The explicit treatment of NUM fields is also appropriate, provided those fields genuinely do not participate in any classification decision.

### C. The distinction between proof and corroboration

Keep the distinction exactly as written.

N is the general symbolic proof.

E1 is corroboration at the six registered parameter values.

Do not subsequently describe the two routes as two independent general-parameter proofs.

### D. The incomplete fallback

The PARTLY COMPLETE outcome is important.

I would preserve the language that a successful Stage 3/4 execution does not necessarily mean Paper 3 has reached its original finish line.

---

# 4. Final review decision

| Area | Assessment |
|---|---|
| Mathematical reflection argument | ACCEPT |
| R0-C scope and proof strategy | ACCEPT |
| Direct −r fallback | ACCEPT |
| Step D independent verification | ACCEPT |
| Calibration design | ACCEPT WITH RESERVATION |
| Reuse and source pinning | ACCEPT |
| Exhaustiveness requirements | ACCEPT, subject to R20 |
| Rational settlements | ACCEPT, subject to R21 |
| Certificate regeneration | ACCEPT |
| Budget and determinism | ACCEPT |
| Reporting and traceability | ACCEPT, subject to R22 |

## VERDICT: ACCEPT WITH CHANGES

**Required before final acceptance: R20, R21 and R22.**

I do not recommend expanding the research scope.

I do not recommend adding parameter points.

I do not recommend building the direct −r pipeline regardless of R0-C's outcome.

I do not recommend changing the frozen Stage 0, Stage 1 or Stage 2 machinery.

The existing architecture is appropriate.

---

## 5. What happens after v6 is corrected?

The next sequence should be:

1. Claude incorporates R20–R22 into v7.
2. The previous versions remain unchanged.
3. ChatGPT performs a focused review of the three corrections and checks that they have not introduced regressions.
4. If satisfactory, the pre-registration receives an unconditional ACCEPT.
5. The owner reviews the final pre-registration and explicitly authorises execution.
6. Only then does Stage 3/4 begin.

**One important distinction:** My acceptance of a pre-registration is not an acceptance of experimental results. The results will need their own adversarial review, calibration checks, and owner acceptance.

The research plan is now quite mature. The remaining work is primarily about making the evidence chain completely unambiguous before execution.