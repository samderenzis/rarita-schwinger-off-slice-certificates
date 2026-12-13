# Stage R pre-registration v1: ChatGPT review, round 1 (verbatim reply as pasted by the owner)

- Reviewed: GEN43_P3_PLAN_V5_2_2026-12-03_0757.md and GEN43_P3_STAGE_R_PREREGISTRATION_2026-12-03_0757.md (v1).
- Received by the owner and passed to Claude on 2026-12-03, about 23:07 CT. Verdict: ACCEPT WITH CHANGES (9 required, 3 optional). All applied in v2.

---

## Verdict: ACCEPT WITH CHANGES

The core R0 route is mathematically sound **if the cited identities hold for the reduced symbol on the stated domain and the rotation maps are invertible**. The review materials and ZIP are readable now. I found changes needed to align the preregistration with the plan and to prevent the claim table from assuming results it is meant to assess.

### Required changes

1. **Reconcile the R0 sub-domain rule with the plan.** The plan permits proving reflection on a sub-domain and classifying the rest directly. Preregistration §3.3 only permits that outcome when the identity covers some frozen parameter points but not others; it sends failures of R0-1 to R0-4 to direct classification everywhere. Add a rule for a genuinely restricted covector domain, or explicitly amend the plan’s outcome rule before Stage R.

2. **Clarify the hypotheses behind D1–D3.** The algebra is right:
   - Linearity gives \(P(-\xi)=-P(\xi)\), \(L(-\xi)=-L(\xi)\), and hence the same kernel. Thus \(A(-\xi)=-A(\xi)\), so the Jordan type of \(-r\) at \(-\xi\) equals that of \(+r\) at \(\xi\).
   - The symbolic rotation identity can be evaluated at \(t=1\), and two quarter-turn similarities compose to a half-turn. With \(r\) preserved, this gives the same \(-r\) type at \(-\xi\) and \(\xi\).
   - Combining them gives the same \(-r\) and \(+r\) types at **the same chart covector**. No chart-half change is needed for that conclusion.

   But the proof must show that the rotation identities induce invertible similarities for the *reduced* matrix \(A\), including the \(d_0\) normalization/elimination, and that both rotated covectors remain in the domain where \(d_0\ne0\). “\(d_0\) is independent of \(\tau\)” alone should not be used to infer its behavior outside the chart without establishing the relevant identity there.

3. **Correct the R0 coverage language and explicitly resolve R0-5.** The preregistration rightly recognizes that \(b_2\) coverage is parameter coverage, not a missing covector half. If B14 is symbolic in \(m,\tilde\lambda,\epsilon,\pi',\xi,t\) but fixes \(b_1,b_2\), then the expected coverage is 42 points at \(b_2=1/3\); the four other S2 points and \(b_2=1\) are uncovered. Confirm this from B14 itself, record its fixed values, and keep the outcome per frozen point. The plan’s “whole domain/sub-domain” wording should be made consistent with this parameter-based mapping.

4. **Make claim-table rows neutral propositions, not implied findings.** In §6, rows 1–2, 4, and 8 are written as if the asserted classifications or D2 gap closure are already true. Phrase them as claims to evaluate, with the truth/status left open. In particular, row 8 should say “whether D2 closes…” and row 2 should not build “by R0” into its assertion.

5. **Repair and complete literature identifiers before Stage R.** The 2022 source’s arXiv identifier is **2111.06295**; include it. Verify the 2020 paper’s published title, since the arXiv listing and published title are not identical. The 2024 extension paper is correctly identified as [arXiv:2410.18286](https://arxiv.org/abs/2410.18286). The 2020 source describes a constant-coefficient first-order setting and reductions, so the preregistration is right to demand a careful comparison rather than claim direct equivalence. [Abalos–Reula, arXiv:1811.05558](https://arxiv.org/abs/1811.05558), [Abalos, arXiv:2111.06295](https://arxiv.org/abs/2111.06295)

6. **Do not present the current browsing pass as the required full-text literature review.** The preregistration itself requires theorem-level locations and says abstract-only sources cannot support a SUPPORTED claim. Record exact theorem/section citations for R1.1–R1.6 and R2.1–R2.4 in the results record; if full text remains unavailable, leave the claim unresolved or mark it abstract-only.

7. **Separate a defective restricted symbol from broader well-posedness claims.** R1.5 should require a qualified account of what lower-order terms can and cannot change, with a precise source for any Levi-condition statement. A Jordan block in the restricted principal symbol can support a conclusion about strong hyperbolicity under the theorem’s hypotheses; it does not, by itself, settle every \(L^2\)-well-posedness statement for the full system. Keep the “off the slice” claim explicitly conditional on Theorem 4.4’s hypotheses being verified.

8. **Add missing premises to R2.** State that \(P+BL\) has the same relevant principal-symbol order and acts on the same constrained variables, and define the kernel and invariance conditions at the same covector. Then the equality on \(\ker L\) follows directly. For \(k\)-dependent or pseudo-differential \(B\), distinguish a pointwise principal-symbol statement from an operator-level statement.

9. **Tighten the stage exit and change-control rules.** The exit condition should require every frozen point to have a recorded R0 outcome and an explicit coverage mapping, even when that outcome is “not proved.” Clarify that “not determined” is an allowed answer only with a specific reason and consequence for claims. §8 should also say how any change affecting a Stage R question or hypothesis—not just the outcome rules or table rows—is logged and handled before the affected result is written.

### Optional suggestions

- In R0-6, explicitly state which chart-edge and \(d_0=0\) cases are outside the claimed domain and how the rotation argument respects those exclusions.
- Consider labeling row 3’s \(b_2=1\) status as “not classified by Stage R; Stage 2 pending” rather than “INCONCLUSIVE until Stage 2,” to distinguish missing work from an inconclusive certificate.
- Keep the plan’s comparisons as conditional full-version work. The table’s expected “OUT OF SCOPE for the minimum” is consistent only if it does not imply the conditional Stage 5 comparisons are permanently excluded.

These changes do not invalidate D1–D3. They make the preregistration’s outcome rules, coverage record, and claim table match the plan’s own commitments.