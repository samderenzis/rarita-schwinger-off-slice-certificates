## 1. Status of the four amendments

| Amendment | Status | Assessment |
|---|---|---|
| 1. Derive \(\widehat Y(c)\) from the field equation | **DONE** | The derivation now starts from the actual divergence identity. The conjugation tests are correctly demoted to diagnostics. |
| 2. Verify the basis map | **PARTLY DONE** | The new checks establish that \(B\) and \(K\) are independent 12-column subsets of \(\ker L\). To establish that they are *bases of the entire kernel*, also verify \(\operatorname{rank}L=4\), or otherwise establish \(\dim\ker L=12\). |
| 3. Correct the literature descriptions | **DONE** | The Siahaan exceptional point is now distinguished from a principal-symbol Jordan classification. The Benakli journal publication is identified. |
| 4. Specify independent-checker coverage | **DONE** | The checker’s coverage and the two runner-generated gaps are explicitly disclosed. The plan no longer claims that the checker rebuilds everything. |

## 2. §2.1 — deriving \(\widehat Y(c)\)

**Yes. This is the right definition for the frozen model as described.**

If the frozen formulation has no action, there is no basis for requiring \(\widehat Y\) to be a Hermitian or charge-conjugation adjoint. The defining requirement is that the specified divergence operator acting on \(R^A\) cancels the derivative terms and leaves the stated algebraic remainder. Solving for the five unknown matrices is a sensible exact way to derive that operator.

The outcome assignments are mostly right:

- **STOP** if the frozen \(Y\) fails the baseline check at \(c=-1/3\): the derivation or the reading of the frozen implementation is inconsistent.
- **STOP** if the proposed \(Y(c)\) fails the symbolic derivation: that is a parametrisation/builder error, not a Jordan-structure result.
- **NOT APPLICABLE** if no divergence operator of the registered form exists at a particular \(c\), or if the derived operator does not produce the required \(S^\rho(c)\psi_\rho\) remainder.

One qualification: finding an action does not automatically mean its formal adjoint must equal this divergence-side operator. Those are different constructions unless the relationship is established from the action and the field equation. Route 4 should compare them only after explicitly deriving why they are supposed to agree.

Also, the phrase “the step that plays the role of integration by parts” is potentially misleading. Here the procedure is an exact cancellation of first-derivative coefficients; it is not literally integration by parts. I would call it the **first-derivative cancellation condition**.

## 3. §2.4 — the \(G_j\) gap

**Yes, the disclosed gap is acceptable for a pre-registration.**

It is the same known limitation as S1, and the plan identifies precisely what is runner-generated and what checks it. The independent \(G1\)–\(G4\) generation check, exact factor identity, and exact factorisation/Sturm checks are meaningful safeguards.

The important boundary is that the three-point gcd spot check is explicitly *not* a proof, and the independent generation check should not be described as the checker independently rebuilding \(G_j\). Retain the S1 qualification and its settled evidence wording. The disclosure does not make the gap disappear, but it makes the plan honest about it.

## 4. New problems and remaining fixes

I see three changes worth making before acceptance:

1. **Complete the kernel-dimension check.** Add an exact verification that \(\operatorname{rank}L=4\), or an equivalent proof that \(\dim\ker L=12\), at every compared point. \(LB=LK=0\) and rank-12 bases alone do not prove that the full kernel has dimension 12.

2. **Qualify the action comparison.** In route 4, state that the formal adjoint must agree with \(\widehat Y\) only if the derivation establishes that the action’s adjoint operator is the same divergence-side operator. Otherwise, report the relationship as unresolved rather than automatically treating a difference as a contradiction.

3. **Clarify the “no solution” outcome.** Specify that a genuinely inconsistent exact system at a grid value is NOT APPLICABLE only after ruling out an implementation or specialisation error. A symbolic solution and the exact systems at individual grid values should be checked consistently; a failure caused by a denominator, singular specialisation, or coding mistake must not be silently classified as a mathematical non-existence result.

These are narrow amendments. I do not see a new fundamental flaw in the S3 design. The scope limits, no-prediction policy, per-\(c\) statuses, regression requirements, and distinction between computational agreement and validation of the model remain appropriately stated.

**GO WITH FIXES**
1. Add the exact \(\operatorname{rank}L=4\) (or equivalent nullity-12) check.
2. Make route 4’s comparison conditional on deriving that the two operators should agree.
3. Clarify how genuine non-existence is distinguished from symbolic-specialisation and implementation failures.