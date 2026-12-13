# Stage R results review: ChatGPT, round 4 (results record v4) (reply as pasted by the owner)

- Results record v4 (2026-12-04_0008), same non-temporary chat as round 3. Received 2026-12-05 about 06:31 CT. Verdict ACCEPT WITH CHANGES (one row-9 wording refinement, applied in v5). Note: the pasted table in section 1 lost its cell contents and some symbols in copying; the text below is as pasted.

---

Worked for 37s

### Round 4 — Final review

Preliminary verdict: ACCEPT WITH CHANGES

I reviewed version 4, including the revised claim table, §6, the R1/R2 arguments, and the complete change history in §9.

The six v4 corrections are reflected in the document. The coverage distinctions introduced in v3 have also been preserved.

There is no apparent regression in the R0 derivation, the 41/5 coverage split, or the scope limitation in R2.1–R2.2.

I would, however, distinguish two questions:

* Were the corrections applied consistently to the record?

* Do the verified literature actually justify removing PROVISIONAL from rows 5(a) and 9?

The first is substantially satisfied. The second needs a closer look at what each cited result establishes and what the paper is claiming from it.

### 1\. The six v4 corrections

| Correction                                            | Finding |
| ----------------------------------------------------- | ------- |
| Métivier Theorem 1.5:                                 |         |
| Proposition 3.7 vs. 3.8                               |         |
| Abalos 2019 Theorem 5 excluded for rectangular pencil |         |
| Abalos–Reula Lemma 2 used in R1.6                     |         |
| Abalos 2019 Theorem 6 qualified by independent of     |         |
| Abalos 2022 Theorem 8, Condition 5 conditional        |         |

I independently checked the particularly important mathematical distinctions.

Abalos–Reula Lemma 2 is the right replacement. Its three equivalent conditions explicitly concern the rectangular constrained-system pencil:

* A degree-zero reduction giving a diagonalizable reduced matrix.

* All Jordan blocks in the Kronecker decomposition having dimension one.

* Perturbed singular values having orders or .

The proof also explicitly identifies the order- behavior of an -dimensional Jordan block. This supports the argument in R1.6 that a block of dimension at least two violates the linear-growth condition needed by the extension construction. arXiv

Theorem 5's restriction is handled correctly. The record no longer uses its square-operator result to establish a statement about the rectangular pencil. The qualification on Theorem 6 is also important: its reduction matrix must be independent of . The v4 wording preserves that limitation.

Métivier's corrections are correct. The full text states in Theorem 1.5, and distinguishes the bounded-symmetrizer counterexample from the Hölder-symmetrizer counterexample. arXiv +1

I also confirm that the Abalos 2022 Condition 5 qualification is appropriately reflected in §3.1.

### 2\. Row 5(a): removal of PROVISIONAL

Justified

This is the stronger of the two cases.

The relevant distinction is between the mathematical argument and its literature-dependent definition.

The mathematical argument in R2.1 is:

* On , adding does not change the symbol.

* The kernel is invariant under the original symbol.

* Therefore, it remains invariant under the modified symbol.

* The restriction remains the same defective matrix .

* A diagonalizable matrix cannot have a non-diagonalizable restriction to an invariant subspace.

The conclusion follows without needing Métivier Proposition 5.1.

Abalos–Reula Definition 2 supplies the necessary definition: strong hyperbolicity requires uniform diagonalizability, among its equivalent formulations. A single non-diagonalizable symbol is enough to violate that requirement. I checked the actual definition in the source. arXiv

The coverage is also correctly expressed:

* +r: all 45 COMPLETE points.

* −r additionally: the 41 points covered by R0.

* The five R0-uncovered points retain the +r obstruction; their −r classification remains open.

The claim does not accidentally extend to all formulations or all reductions.

One qualification: the certificate identities B03/B07 and the underlying paper's Proposition 5.1(b) are reported in the record, rather than independently recomputed in this review. The logical use of those identities is sound, assuming their stated certification.

Conclusion: Removing PROVISIONAL from row 5(a) is justified.

### 3\. Row 9: removal of PROVISIONAL

Justified, with a wording refinement

The verified sources support the principal-level argument.

The important chain is:

* Métivier Lemma 1.1: an estimate with the lower-order part present implies a necessary symbolic estimate for the principal symbol.

* Métivier Proposition 1.3: the estimate implies existence of a bounded principal-symbol symmetrizer.

* Métivier Definition 4.1(ii): strong hyperbolicity is characterized through hyperbolicity under arbitrary matrix perturbations.

* Abalos–Reula §II: strongly hyperbolic systems are stable under lower-order additions.

* Paper 1 Theorem 4.4: supplies the constrained-system necessity argument, subject to its own hypotheses, including the stated Reg_s allowance for bounded lower-order terms.

The first two Métivier results are particularly important because they establish necessity in the presence of lower-order terms, rather than simply assuming those terms vanish. arXiv +2

There is, however, a distinction worth preserving:

Métivier's system is square and unconstrained. Its results should not be presented as independently proving the constrained-system conclusion. That application depends on Paper 1 Theorem 4.4 and verification of its hypotheses.

The current row 9 does identify Theorem 4.4 and Reg_s, so the necessary qualification is present. I would make the division of responsibility more explicit.

Suggested replacement for the explanatory portion of row 9:

> L²/principal level: SUPPORTED under the cited theorems' hypotheses. Métivier Lemma 1.1 and Proposition 1.3 establish the principal-symbol necessity for the square-system setting, while Paper 1 Theorem 4.4 supplies the constrained-system necessity result. Lower-order terms are included within the stated hypotheses; this does not establish C∞ or Gevrey well-posedness. Levi conditions, C∞ and Gevrey: OUT OF SCOPE.

This is a clarification, not a request to restore PROVISIONAL.

Conclusion: Removing PROVISIONAL from row 9 is justified for the restricted L²/principal-symbol claim. It would not justify a broader claim about smooth well-posedness or the absence of Levi-type conditions.

### 4\. Other important consistency checks

I found no reason to reopen the following:

* D-R-1: The corrected count is internally consistent: 46 frozen points, 45 COMPLETE, 41 R0-covered. The witness is counted within the 37 S1 couplings.

* §6: Correctly distinguishes mathematical completion from formal acceptance of the post-hoc count correction.

* R1.3/R1.4: The rectangular-pencil argument is appropriately separated from the square-operator result.

* R1.6: The extension conclusion remains appropriately limited. Failure of the cited sufficient construction does not prove that every possible extension fails.

* Rows 5(b) and 5(c): The distinction between the specified reduction class and every possible formulation is maintained.

* Rows 6, 7 and 10: Their NEEDS PROOF, MUST NOT APPEAR IN HEADLINE and OUT OF SCOPE limitations remain appropriate.

* §9: The review history accurately records the six corrections and does not pretend that unverified material was verified.

The record also correctly preserves the disclosure that this was AI review, not human expert verification.

### 5\. Final verdict

ACCEPT WITH CHANGES

Only one requested refinement remains.

Clarify row 9 so that:

* Métivier's results are identified as the square-system principal-symbol support.

* Paper 1 Theorem 4.4 is explicitly identified as the constrained-system bridge.

* Definition 4.1(ii) is treated as a definition/characterization, not an independent lower-order perturbation theorem.

No restoration of PROVISIONAL is necessary for either row 5(a) or row 9.

My recommendation: Apply that small wording refinement and issue v5. I would not reopen the mathematical results, repeat the literature review, or change the coverage counts based on this review.

One administrative distinction remains: Stage R is not formally closed until the owner records ratification of D-R-1, acceptance of D-R-2 and D-R-3, and acceptance of the final record.

The substantive review has passed.
