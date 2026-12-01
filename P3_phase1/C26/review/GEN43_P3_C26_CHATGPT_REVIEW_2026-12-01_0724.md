# GEN43 Paper 3 / C26 — Independent pre-registration review

**Review date:** 2026-12-01  
**Review type:** Mathematical and methodological review, before computation  
**Verdict:** **GO WITH LISTED FIXES — do not begin the C26 computation until the blockers below are resolved.**

I have compared the pre-registration against the blind derivation, including the block structure, the projected coupling condition, the Jordan classifications, and the distinction between proved results and genericity expectations.

My overall assessment is positive. Claude has formulated the right mathematical question and, importantly, the blind derivation independently arrives at the central coupling rule.

There are nevertheless several issues worth correcting before the computational work begins. Some are wording problems; others affect what the eventual results can legitimately establish.

---

# A. Lemma C26-L3: Coupling rule

### A1. Is the proof correct?

**OK.**

I independently verify the argument.

Write
\[
A-rI=
\begin{pmatrix}
B-rI&0&0\\
C&D-rI&E\\
0&0&F-rI
\end{pmatrix}.
\]

Under hypothesis (a):
\[
\dim\ker(B-rI)=2,
\qquad
\dim\ker(F-rI)=2.
\]

Under hypothesis (b):
\[
\dim\ker(D-rI)=1.
\]

Let
\[
U=\ker(B-rI),\qquad W=\ker(F-rI).
\]

The eigenvector equation becomes
\[
(B-rI)x_0=0,
\]
\[
(D-rI)x_1=-Cx_0-Ex_2,
\]
\[
(F-rI)x_2=0.
\]

The first and third equations give
\[
x_0\in U,\qquad x_2\in W.
\]

Because \(r\) is a simple eigenvalue of \(D\), its left nullspace has dimension one.

Let \(\ell\) be a nonzero left null vector:
\[
\ell^T(D-rI)=0.
\]

The middle equation is solvable precisely when
\[
\ell^T(Cx_0+Ex_2)=0.
\]

In the chosen bases, this is
\[
c
\begin{pmatrix}
u\\w
\end{pmatrix}=0,
\]
where
\[
c=\ell^T[CK_0\mid EK_2].
\]

Since the middle equation has a one-dimensional homogeneous solution space, we obtain
\[
\boxed{\dim\ker(A-rI)=1+4-\operatorname{rank}c.}
\]

Because \(c\) has one row,
\[
\operatorname{rank}c\in\{0,1\}.
\]

Therefore:

If \(c=0\):
\[
\dim\ker(A-rI)=5.
\]

If \(c\ne0\):
\[
\dim\ker(A-rI)=4.
\]

The algebraic multiplicity is five.

Consequently:

| Condition | Geometric multiplicity | Jordan type |
|---|---:|---|
| \(c=0\) | 5 | \(5J_1\) |
| \(c\ne0\) | 4 | \(J_2\oplus3J_1\) |

This proves L3.

One useful observation: the proof establishes the Jordan type directly through algebraic and geometric multiplicity. It does not need to calculate the complete Jordan chain explicitly.

### A2. Are hypotheses (a) and (b) necessary and sufficient?

**FIX — distinguish sufficient hypotheses from logically necessary hypotheses.**

They are sufficient for the stated L3 result.

However, calling them necessary and sufficient would be too strong.

The argument needs:

- Two-dimensional outer eigenspaces.
- A one-dimensional middle eigenspace.
- Algebraic multiplicity five at the merged eigenvalue.

The stated hypotheses guarantee those properties.

But the same Jordan conclusion could occur under other structural circumstances.

I recommend describing (a) and (b) as the **hypotheses of L3**, rather than claiming they are necessary conditions for every matrix to satisfy the coupling rule.

There is also an important point in the pre-registration:

B08 gives rank at most two, not necessarily exactly two.

B09 supplies the characteristic-polynomial factorization needed to establish the algebraic multiplicity of the outer blocks.

Together, these can establish the required outer-block semisimplicity. The machine checks should explicitly verify the hypotheses rather than silently assume them.

### A3. Is \(c=0\) independent of choices?

**OK.**

Suppose we change the outer kernel bases:
\[
K_0'=K_0R_0,\qquad K_2'=K_2R_2,
\]
where \(R_0,R_2\) are invertible.

Suppose we also rescale the left null vector:
\[
\ell'=a\ell,\qquad a\ne0.
\]

Then
\[
c'=a\,c
\begin{pmatrix}
R_0&0\\
0&R_2
\end{pmatrix}.
\]

The matrix multiplying \(c\) on the right is invertible.

Therefore
\[
\boxed{c'=0\iff c=0.}
\]

This is a complete invariance argument.

One small technical clarification: because the matrices are complex, the notation \(\ell^T\) must mean the algebraic transpose, not the conjugate transpose. Define \(\ell\) explicitly as a left null vector (a row vector) to avoid ambiguity.

### A4. Comparison with the blind derivation

**OK — independent agreement on the central result.**

The blind answer independently derived:

\[
P_D C|_U=0,\qquad P_D E|_W=0
\]

as the necessary and sufficient semisimplicity condition.

For a simple middle eigenvalue,
\[
P_D=v\ell^T
\]
after normalization.

Thus:
\[
P_D C|_U=0
\iff \ell^T C|_U=0,
\]
and similarly for \(E\).

These are exactly the conditions
\[
c=0.
\]

The two derivations agree on:

1. Algebraic multiplicity five.
2. The coupling condition.
3. Choice independence.
4. The semisimple Jordan type \(5J_1\).
5. The defective Jordan type \(J_2\oplus3J_1\).

**There is no substantive disagreement.**

The blind derivation uses spectral projections and primary decomposition. Claude uses the solvability condition for the middle block equation.

I actually prefer Claude's proof for L3 because it is shorter and directly connected to the actual block matrices used in C26.

The blind answer is useful as an independent confirmation, particularly because it explains why the projected coupling is the relevant invariant.

One additional observation: the blind derivation's part (c) also agrees with the pre-registration's decision not to predict the multiple-root Jordan types.

**A verdict:** OK, with the wording clarification in A2.

---

# B. Attack checklist

This is where I recommend the most substantial improvements.

| # | Attack | Verdict | Review |
|---|---|---|---|
| 1 | Failure of exact invariance or deficient basis | FIX | Exact basis construction and \(PB=BT\) are good, but explicitly verify basis rank and \(LB=0\). |
| 2 | Transpose or row/column mix-ups | OK, with qualification | Exact \(PB=BT\) is essential. Also verify dimensions and matrix orientation. |
| 3 | Wrong factor or wrong crossing point | FIX | Exact substitution checks should be mandatory. |
| 4 | Complex arithmetic | FIX | Exact complex arithmetic is specified, but the distinction between algebraic transpose and conjugate transpose needs explicit protection. |
| 5 | \(d_0=0\) and chart edge | OK | Exclusion and scope limitations are stated. |
| 6 | Parity and negative root | FIX | Negative-root Jordan structure is not independently established by the stated parity control. |
| 7 | Assuming \(m_Q\) | OK | Explicitly computing root multiplicity is correct. |
| 8 | Selection after the fact | FIX | Grid and crossing rule are good; negative controls need a more deterministic specification. |
| 9 | Mutants M1–M6 | FIX | Good initial suite, but it misses several important failure modes. |
| 10 | Shared E1/E2 error | FIX | Independent arithmetic does not guarantee independent mathematical model construction. |

Let's go through the important ones.

## B1. Kernel invariance and basis rank

**FIX.**

The pre-registration correctly requires:
\[
PB=BT.
\]

But I want three separate exact checks:

\[
\boxed{LB=0}
\]

\[
\boxed{\operatorname{rank}(B)=12}
\]

\[
\boxed{PB=BT}
\]

These establish three different things:

- The columns of \(B\) actually belong to \(\ker L\).
- They span the full 12-dimensional kernel.
- The restricted operator is represented correctly.

The third condition alone is insufficient if the basis is defective or does not span the intended kernel.

I would also check:
\[
\operatorname{rank}(L)=4.
\]

That establishes the expected kernel dimension through rank-nullity.

## B2. Transpose and row/column mix-ups

**OK, with qualification.**

Claude correctly identifies the problem.

Ranks alone cannot distinguish a matrix from its transpose.

The exact intertwining identity is much stronger:
\[
PB=BT.
\]

However, I would additionally require an explicit dimension declaration:

\[
P:16\times16,\quad B:16\times12,\quad T:12\times12.
\]

This makes an orientation error easier to catch.

## B3. Wrong factor or wrong crossing point

**FIX.**

The rule that every real root of the crossing polynomial is taken is good.

But every selected algebraic point should pass an explicit exact validation:

\[
g(w,\theta,\tau)=0.
\]

Also verify:

- The polynomial used is the intended crossing polynomial.
- The algebraic root satisfies its stated minimal polynomial.
- The isolating interval contains exactly the intended real root.
- The values of \(w,\theta,\tau\) are the ones actually supplied to the matrix construction.
- \(d_0\ne0\).

This last point is particularly important.

A correct root of a polynomial is not sufficient if the matrix is subsequently evaluated at a different algebraic point.

## B4. Complex arithmetic

**FIX.**

The use of
\[
\mathbb Q(i)[\theta]/(p)
\]
is appropriate.

However, I want a distinction between:

1. Exact arithmetic in the complex algebraic field.
2. Real-root isolation.
3. Testing whether a complex expression vanishes.

These are different operations.

In particular, the real-root isolation procedure must not silently discard the imaginary component of a coefficient.

For every exact zero test involving \(c_j\), establish:
\[
\operatorname{Re}(c_j)=0,\qquad
\operatorname{Im}(c_j)=0.
\]

This is especially important if the implementation converts intermediate expressions to real algebraic numbers.

## B5. Singular chart and chart edge

**OK.**

The pre-registration correctly excludes:
\[
d_0=0.
\]

It also explicitly identifies:
\[
|\tau|=1
\]
as an uncovered chart edge.

This is good mathematical practice.

I particularly approve of reporting excluded points rather than treating them as ordinary failed computations.

One clarification: the results must not imply that the conclusion holds at \(d_0=0\) by continuity. That would require a separate argument.

## B6. Parity and the negative light-cone root

**FIX — important.**

The parity control at negative \(\tau\) is useful.

However, it does not automatically establish the Jordan structure at the negative eigenvalue:
\[
-r.
\]

There are two different questions:

1. Does the characteristic polynomial have a root at \(-r\)?
2. Does the matrix have the same Jordan structure at \(-r\) as at \(r\)?

The even characteristic polynomial establishes the first.

It does not, by itself, establish the second.

A matrix can have identical algebraic multiplicities at \(r\) and \(-r\) but different geometric multiplicities.

The pre-registration should explicitly state:

> C26 classifies the Jordan structure at the positive light-cone root \(r\). It does not claim an independently established Jordan classification at \(-r\).

If the intended paper conclusion concerns both signs, add an exact symmetry argument or a separate negative-root calculation.

This is not a reason to abandon C26. It is a reason to keep the conclusion narrow.

## B7. Multiplicity

**OK.**

This is correctly handled.

The multiplicity of \(r\) in the middle block must be computed, not assumed.

The blind derivation confirms:
\[
\operatorname{am}_A(r)=4+m_Q.
\]

The use of successive derivatives of the characteristic polynomial is appropriate:

\[
Q(r)=0,\quad Q'(r)=0,\ldots
\]

Continue until the first nonzero derivative.

This must be done exactly.

## B8. Selection after the fact

**FIX — minor.**

The grid is fixed in advance.

The rule to take every real root is also good.

However, the negative controls need a fully deterministic algorithm.

Currently:
> one rational epsilon near the first crossing, at epsilon_root ± 1/1000 rounded to a rational

Questions remain:

- What happens if there are several nearby roots?
- Which direction is selected?
- What happens if the chosen rational accidentally lies on another crossing?
- How is rounding performed?

I suggest specifying the exact selection algorithm before computation.

For example, choose the smallest rational of a fixed denominator satisfying:
\[
g(w,\mu\epsilon,\tau)\ne0
\]
and lying within the prescribed interval.

The exact algorithm matters more than the particular rational.

Also, the E1 subset should be determined entirely by the fixed grid ordering, not by computational convenience after seeing the results.

## B9. Are M1–M6 enough?

**FIX.**

The existing mutants are useful, but not sufficient.

I would add the following.

| New mutant | Injected error | Expected detection |
|---|---|---|
| M7 | Use a rank-11 basis instead of a full 12-dimensional kernel basis | Basis-rank check |
| M8 | Perturb one entry of \(B\) while retaining the claimed \(T\) | \(PB=BT\) |
| M9 | Replace algebraic transpose with conjugate transpose | Exact coupling comparison |
| M10 | Evaluate \(A\) at the wrong isolated real root | Algebraic-point validation |
| M11 | Use approximate rather than exact zero testing for \(c\) | Exact field arithmetic |
| M12 | Use \(r\) where the negative root \(-r\) is intended | Root/sign validation |

I would also include a synthetic Jordan test with:

- \(c=0\);
- \(c\ne0\);
- a double middle-block root;
- a defective middle block.

The blind derivation establishes why these cases matter.

**Important:** M7 and M11 are particularly valuable. A calculation can produce plausible-looking ranks while using an incomplete basis or an incorrect zero threshold.

## B10. Can E1 and E2 share a hidden error?

**FIX — this needs explicit acknowledgement.**

Yes.

E1 and E2 use different computational paths, but they may inherit the same underlying error in:

- The definition of \(P\).
- The definition of \(L\).
- The coordinate ordering.
- The signs of the original model.
- The construction of the kernel chart.

Independent arithmetic does not equal independent model verification.

The pre-registration should distinguish:

**Computational independence:** different algorithms and arithmetic implementations.

**Model independence:** independent construction or verification of the underlying mathematical operator.

E1 and E2 provide useful computational independence.

They do not necessarily provide model independence.

The exact \(PB=BT\) check establishes internal consistency, but it cannot prove that the original definition of \(P\) was transcribed correctly.

The scope of any EXACT-X claim should therefore be:

> Two independent exact computational implementations agree on the same stated mathematical model.

Not:

> Two independent verifications of the physical or mathematical model agree.

That distinction matters.

---

# C. Expectations X1–X7

Overall: **OK, with two corrections.**

I like that Claude has written down expectations before computation and explicitly stated what happens when they fail.

That is exactly what a pre-registration should do.

| ID | Verdict | Review |
|---|---|---|
| X1 | OK | Anchor reproduction is a proper stop condition. |
| X2 | OK | Negative controls are mathematically consistent. |
| X3 | FIX | Some expected behavior has already been observed at existing points. |
| X4 | OK | Direct consistency check of L3. |
| X5 | OK | Correctly avoids predicting multiple-root Jordan types. |
| X6 | FIX | The symmetry being tested needs a more precise statement. |
| X7 | OK, with qualification | Properly stated as a prediction, not a theorem. |

### X1

Good.

The anchor data are fixed and the required ranks are explicit.

### X2

Good.

If \(m_Q=0\), the algebraic multiplicity at \(r\) is four.

B08 gives:
\[
\operatorname{rank}(A-rI)\le8.
\]

The outer blocks already account for four algebraic occurrences.

With no middle occurrence, the total algebraic multiplicity is four.

The predicted rank sequence is consistent with semisimplicity:
\[
[12,8,8].
\]

### X3

**FIX — distinguish replication from prediction.**

The four B36 points already have the predicted defective type:
\[
J_2\oplus3J_1.
\]

Therefore, X3 is not an entirely new prediction.

The new grid points are predictions.

The B36 anchors are reproductions.

I would explicitly label these separately in the results record.

The distinction is important because a successful reproduction and a successful prediction carry different evidential weight.

### X4

Good.

This is a particularly valuable test:

\[
c\ne0
\iff
\rho_1=8.
\]

It independently checks the coupling lemma against the full matrix rank.

### X5

Good.

The possible types for algebraic multiplicity six and geometric multiplicity at least four are correctly listed:

\[
J_3\oplus3J_1,
\]
\[
J_2\oplus J_2\oplus2J_1,
\]
\[
J_2\oplus4J_1,
\]
\[
6J_1.
\]

No unjustified prediction is being made.

### X6

**FIX.**

The rotation controls are useful, but the prediction should say precisely which matrix transformation relates the rotated point to the original point.

If the relationship is a similarity transformation:
\[
A'=SAS^{-1},
\]
then Jordan type is necessarily preserved.

If the relationship involves a sign:
\[
A'=-SAS^{-1},
\]
then the eigenvalue being compared must also change sign.

State the transformation explicitly.

Otherwise, X6 risks conflating rotational invariance with parity.

### X7

Good.

The expectation is appropriately falsifiable.

The distinction between:

- finite sampled points;
- the entire witness curve;

is important.

The exact elimination procedure could provide a stronger result than numerical sampling, provided every candidate and every exceptional polynomial branch is accounted for.

One additional qualification: if a resultant vanishes identically, or a polynomial kernel-vector choice vanishes along a relevant component, the method must switch to another representation. It cannot simply report that there are no candidates.

---

# D. Labels

**FIX — minor clarification required.**

The labels are generally used responsibly.

| Label | Assessment |
|---|---|
| EXACT | Appropriate for one exact implementation, with validation checks. |
| EXACT-X | Appropriate for agreement between two exact implementations, subject to shared-model qualification. |
| EXACT-GEN | Appropriate only if the entire claimed parameter locus is exhaustively classified. |
| DERIVED | Appropriate for mathematical consequences with written proofs. |
| NUM | Appropriate for numerical corroboration. |
| HYP | Appropriate for interpretations and unproved expectations. |
| CERTIFIED | Correctly withheld. |

Two observations.

**First:** L3 is currently described as DERIVED but also as not independently reviewed.

That is acceptable if the label describes the mathematical status of the derivation rather than the review status.

I would add a separate status:
- DERIVED — builder proof;
- INDEPENDENTLY REVIEWED — after the blind comparison and adversarial review.

**Second:** EXACT-GEN needs a precise definition.

I suggest:

> EXACT-GEN means an exact classification over the entire explicitly stated parameter locus, with exhaustive treatment of all algebraic branches and exceptional cases.

A collection of exact sample points is not EXACT-GEN.

A resultant calculation is not automatically EXACT-GEN either. Completeness must be demonstrated.

I also agree with Claude's decision not to use CERTIFIED.

That distinction should remain.

---

# E. Scope

**OK.**

This is one of the strongest aspects of the pre-registration.

It explicitly avoids claiming:

- Strong hyperbolicity.
- The Main Theorem off the slice.
- Signal speeds.
- Causality.
- Results for other parameter values.
- Results at the excluded chart edge.
- Results at singular chart points.

I particularly approve of the statement:

> Characteristic speeds are not signal speeds, so no causality claim is made.

Keep it.

I would make one further addition:

> A Jordan classification at the selected positive light-cone root is not, without an additional symmetry argument, a classification at the negative light-cone root.

This addresses B6.

The paper should also distinguish the following:

1. The Jordan structure of the restricted operator on \(\ker L\).
2. The Jordan structure of the full 16-dimensional operator.
3. Strong hyperbolicity of the underlying system.

They are not interchangeable statements.

C26 is about the first.

---

# F. Final verdict

## GO WITH LISTED FIXES

I do not see a mathematical reason to reject the C26 proposal.

The central coupling lemma is correct.

The blind derivation independently confirms it.

The pre-registration is substantially better than a plan that simply samples matrices, calculates ranks, and attempts to infer a general pattern afterward.

However, I would not authorize computation until the following items are addressed.

### Required before GO

| Priority | Required change |
|---|---|
| 1 | Add explicit \(LB=0\), \(\operatorname{rank}B=12\), and \(PB=BT\) checks. |
| 2 | Clarify that L3 hypotheses are sufficient hypotheses, not universally necessary conditions. |
| 3 | Explicitly limit the Jordan classification to \(+r\), unless a negative-root symmetry is separately proved. |
| 4 | Make the negative-control selection algorithm deterministic. |
| 5 | Add M7–M12 or equivalent tests, especially incomplete-basis and approximate-zero mutants. |
| 6 | Document the shared-model limitation of E1/E2. |
| 7 | Separate existing anchor reproductions from genuinely new predictions in X3. |
| 8 | Specify the exact transformation tested by X6. |
| 9 | Define EXACT-GEN and require exhaustive treatment of exceptional resultant cases. |

### What I would preserve unchanged

I would not change:

- The mathematical formulation of L3.
- The coupling row \(c\).
- The fixed grid.
- The requirement to take every real crossing root.
- The use of full rank sequences.
- The separate treatment of multiple roots.
- The exact arithmetic requirement.
- The stop conditions.
- The restriction against making claims about strong hyperbolicity or causality.

These are sound decisions.

---

## My overall assessment

There is an important mathematical result emerging here.

The question is not merely whether the characteristic polynomial has a repeated eigenvalue.

It is whether the constraint-cone eigenmode actually couples to the outer light-cone eigenspaces.

The answer, under the stated hypotheses, is:

\[
\boxed{
\text{Semisimple merger}
\iff
c=0.
}
\]

And:

\[
\boxed{
\text{Defective merger}
\iff
c\ne0.
}
\]

That is a much more informative result than simply reporting that a repeated root exists.

It gives C26 a testable mathematical mechanism.

**My recommendation to Sam:** return the nine required clarifications to Claude, request a revised pre-registration, and then authorize Phase 1 if the revisions are incorporated.

One final qualification: this is an AI mathematical review, not human expert validation. The agreement between the blind derivation and Claude's proof is encouraging, but it is not a substitute for independent specialist review.

**Final decision: GO WITH LISTED FIXES. No C26 computation authorized by this review until those fixes are incorporated and accepted.**