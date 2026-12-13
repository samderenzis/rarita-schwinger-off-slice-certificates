# Round 2 review — Stage 3/4 pre-registration v2

## Verdict: ACCEPT WITH CHANGES

Version 2 resolves the substantive problems from Round 1. The reflection argument is now laid out sufficiently to review, the fallback no longer pretends to meet the plan’s minimum finish line, and the reuse and calibration rules are materially stronger.

I have one remaining required clarification, R9. I do not see a reason to reject the pre-registration, but I would make this clarification before acceptance.

## 1. R1–R8 disposition

| Item | Status | Reason |
|---|---|---|
| **R1 — Fallback and plan scope** | **RESOLVED** | §4 now explicitly says that PARTLY COMPLETE does not meet the minimum two-branch finish line. It requires owner-approved scope reduction or a separately pre-registered direct classification before claiming complete coverage. |
| **R2 — R0-C derivation and second route** | **RESOLVED** | §2 now gives the kernel-invariance and induced-similarity argument step by step. It distinguishes N's general symbolic proof from E1's frozen-point corroboration and has E1 check all four identities in its own representation. |
| **R3 — Covector coverage** | **RESOLVED** | §0 identifies the ray chart and its \(\xi_3>0\) coverage, and explains how D1 supplies the opposite half-plane. G2 also checks the recorded chart and domain before reuse. |
| **R4 — Source pinning** | **RESOLVED** | G1 now specifies the source files to pin and the hash references to compare. Stage 2 sources are separately tied to their run digests and closure note. |
| **R5 — Z-A⁻ algebra** | **RESOLVED** | The correction is right. With \(r=1+\tau^2\), the equation gives \(14\tau^2+\tau+14=0\), whose discriminant is \(-783\). There is no real root. |
| **R6 — Budget and timeouts** | **RESOLVED** | The v2 budget totals 520 minutes, or 8 hours 40 minutes, within the 9-hour allowance. The deterministic timeout consequences are stated. |
| **R7 — Exhaustiveness of reused u-NONZERO results** | **PARTLY** | G3 is a substantial improvement: it requires candidate-generation success, settled candidates, and the appropriate exact-method status. However, the wording about fields being present versus “where recorded” needs clarification. See R9. |
| **R8 — Calibration detail and route coverage** | **RESOLVED** | The exact RC-M2 witness, C7 embedding clarification, mirrored calibration answers, and route-specific mutant coverage make this much more testable. The statement that no +r certificate is reused in Step D is also important. |

## 2. New required change

### R9 — Clarify the treatment of absent G3 fields

**Location:** §1, G3.

The text says:

> “the independent L5 checker passed (`l5check_pass` true where recorded)”

but then says:

> “Any field that is absent or false makes the entry INCONCLUSIVE.”

Those statements leave an ambiguity. Does “where recorded” mean that the field is optional for some source records, or does it mean that an absent field makes the reuse gate fail?

This matters because G3 is the safeguard against incorrectly converting a finite list of found candidates into an exhaustive whole-curve conclusion.

**Required change:** State explicitly, separately for S1 and S2, which fields must exist and what constitutes a passing value. If `l5check_pass` is not part of a particular source format, specify the equivalent certificate or independent check that establishes the same requirement. Do not silently treat a missing check as a pass.

The rule should remain: if the source does not establish exhaustive candidate generation and classification, the reused entry is INCONCLUSIVE.

## 3. Technical answers to the open questions

**Q1 — Is R0-C adequate for the five uncovered points?**

Yes, in principle. A valid general-parameter symbolic proof in N, together with E1 corroboration at the five uncovered points and the \(b_2=1/3\) positive control, is an adequate basis for applying D3 at those frozen points.

The essential mathematical chain in §2 is sound as written, conditional on the registered identities actually being established:

1. Homogeneity gives \(L(-\xi)=-L(\xi)\), so the two kernels agree.
2. The L identity and invertibility of \(\widehat S\) give invariance of that common kernel.
3. The symbol identity induces a similarity on the restricted operator.
4. Linearity gives the negative operator on the same kernel.
5. Similarity to its negative gives equality of the Jordan types at \(+r\) and \(-r\).

The distinction between N's general proof and E1's pointwise corroboration is appropriate. E1 is not being presented as a second general-parameter proof.

**Q2 — Is the fallback acceptable?**

Yes. It is an honest stopping rule, not a substitute for the plan's minimum result. If R0-C fails, the four uncovered \(b_2\)-axis entries remain INCONCLUSIVE unless a separately authorised direct classification is performed.

**Q3 — Should Step D run even if R0-C passes?**

Yes. It is a useful independent cross-check at \(b_2=1\), where the machinery already exists. A mismatch should stop the run and trigger investigation rather than be explained away.

**Q4 — Are the calibrations and mutants sufficient?**

They are a reasonable minimum set for the stated scope. The two R0-C mutants test different failure modes; the exact RC-M2 witness is an improvement over a generic must-fail assertion. The mirrored C1⁻–C7⁻ families test the sign-adjusted classifier, while Z-A⁻ and Z-B⁻ exercise the two route-specific inputs.

The calibrations do not prove the production run correct by themselves. The registered certificates, route agreement, and later independent reproduction remain necessary.

**Q5 — Is u-NONZERO the right reading of the +r records?**

Yes, provided the source record establishes an exhaustive search over the entire admissible simple-crossing set and every settled candidate has the required type. A COMPLETE label and no found \(u=0\) candidate, by themselves, would not be enough. G3 is the right safeguard, subject to R9.

## 4. Optional suggestions

- In §2, preserve the distinction between a mathematical identity and a computation that reports checking it. The results record should state the exact residuals or certificates used to establish each identity.
- In §5, make sure the final table distinguishes a result obtained directly from one obtained by reflection. The proposed method labels do this well.
- Keep the explicit boundary exclusion on every row. It prevents the chart-edge computations from being confused with claims on the open admissible domain.

## 5. Review limitation

This is a review of the pre-registration text, not an execution audit. I have not run the N or E1 checks, inspected the frozen source code, recomputed any hashes, or independently verified the RC-M2 witness. Nothing in this verdict authorises execution; the owner's go-ahead remains necessary.

**Bottom line:** v2 resolves R1–R6 and R8. R7 is substantially addressed but needs the G3 field-presence rule clarified under R9. Once that clarification is made, I would be prepared to accept the pre-registration.