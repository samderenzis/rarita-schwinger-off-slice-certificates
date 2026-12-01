# Round-2 review: **NO-GO — one operational blocker remains**

V2 is substantially improved. The mathematical corrections to L3, the negative-root scope, the symmetry discussion, and the double-root rule are sound on the information provided. I would not authorize the C26 run quite yet, because the negative controls cannot pass the point-validation checklist as currently written.

I reviewed the pasted v2 text; I have not independently inspected the repository, certificates, or runner code.

## 1–9: Required changes

| # | Status | Review |
|---|---|---|
| **1. \(LB=0\), rank \(B=12\), \(PB=BT\)** | **DONE** | §6 explicitly checks all three, as well as rank \(L=4\) and the matrix dimensions. This addresses the basis and invariance concern. |
| **2. L3 hypotheses sufficient, not necessary** | **DONE** | §2 says this explicitly. It also correctly distinguishes B08's rank bound from an equality that must be checked. |
| **3. Classification limited to \(+r\)** | **DONE** | §0, X9 and the scope exclusions consistently limit the Jordan claim to \(+r\). The \(-r\) rank sequence is data only. |
| **4. Deterministic negative controls** | **PARTLY** | The selection rule is deterministic, but it conflicts with §6's point-validation checklist. See the blocker below. |
| **5. M7–M12 and synthetic Jordan tests** | **DONE** | All six additional mutants are specified, and the seven synthetic cases cover the stated L3/L3b branches. Requiring the tests before real results are read is appropriate. |
| **6. Shared-model limitation and EXACT-X wording** | **DONE** | §6 is clear that E1 and E2 are computationally independent, not independent validations of the underlying mathematical model. The required EXACT-X wording is appropriately narrow. |
| **7. Reproduction vs prediction** | **DONE** | The three evidence tiers distinguish anchor reproduction, exact confirmation of earlier numerical observations, and new predictions. This avoids presenting known points as new predictions. |
| **8. X6 transformation** | **DONE** | The similarity transformation, the same-\(+r\) condition, and the three checks are now explicit. |
| **9. EXACT-GEN and resultant completeness** | **DONE** | The definition and the rule for identically vanishing resultants or degenerate polynomial choices address the previous concern. The eventual result must still demonstrate that every relevant component and exceptional case was actually handled; the definition alone does not establish completeness. |

## The blocker: negative controls versus point validation

In §3, every negative control is deliberately chosen so that

\[
g(w,\theta_N,\tau)\ne 0.
\]

That is exactly what makes it a negative control: \(r\) is not a root of \(\widehat Q\), so \(m_Q=0\).

But §6's point-validation checklist says, at **every point**:

> \(g(w,\theta,\tau)\equiv0\pmod p\).

Those requirements contradict each other. A negative control cannot pass that checklist.

This is not a mathematical problem with the negative-control idea. It is a validation-protocol inconsistency that could cause the runner to reject valid controls or, worse, mishandle them.

**Required fix:** give crossing points and negative controls separate validation paths.

- **Crossing point:** retain the current checks, including irreducibility, root isolation, \(g\equiv0\pmod p\), and \(d_0\not\equiv0\pmod p\).
- **Negative control:** use its rational \(\theta_N\), represent it with \(p(x)=x-\theta_N\), check \(d_0(w,\theta_N,\tau)\ne0\) and \(g(w,\theta_N,\tau)\ne0\) exactly, and do **not** require \(g\equiv0\pmod p\).

There is one small addition I would make to the negative-control rule: explicitly handle the possibility that either polynomial is identically zero in \(\theta\) after fixing a cell's \(w,\tau\). If both are nonzero polynomials, the search terminates because only finitely many rational values are excluded. If either is identically zero, the rule may have no solution; report that cell's negative control as unavailable or inconclusive rather than searching indefinitely.

Once those changes are made, item 4 can be marked **DONE**.

## a. The symmetry correction and L4 coverage gaps

**DONE — handled correctly.**

Claude's correction is right:

- B15 is the \((\mu,\epsilon)\mapsto(-\mu,-\epsilon)\) symmetry. It does not establish a \(\tau\mapsto-\tau\) symmetry.
- The \(\tau=-1/5\) mirror points are now calculated directly, with no prediction based on B14 or B15.
- The second L4 gap, \(\xi_4=0,\ \xi_3<0\), is correctly identified as requiring a rotation by \(\pi\) in the \((\xi_3,\xi_4)\) plane. That rotation is excluded by the finite-\(t\) parametrization in B14.

The chart edge \(\xi_3=\xi_4=0\) remains excluded too. V2 does not claim coverage of either gap.

One nuance: the fact that \(\tau\mapsto-\tau\) corresponds to a \(\pi\)-rotation in the first plane does not invalidate the ray-family parametrization. Both signs of \(\tau\) are in the family. The important correction is that the B14 finite-\(t\) identity does not establish that particular transformation.

## b. L3b and X8

**DONE — the stated classification is mathematically consistent.**

Under the stated hypotheses, the double-root middle primary subspace has dimension two.

- If \(N_D=0\), the nilpotent part on the six-dimensional merged primary space has rank \(\operatorname{rank}K\) and square zero. The three listed Jordan types follow.
- If \(N_D\ne0\), it is a nonzero nilpotent \(2\times2\) matrix. If \(N_DK=0\), the resulting nilpotent has rank one and square zero, giving \(J_2\oplus4J_1\). If \(N_DK\ne0\), its rank is two and its square has rank one, giving \(J_3\oplus3J_1\).

The witness ranks \([12,8,6,6]\) correspond to \(J_2\oplus J_2\oplus2J_1\), so they force the \(N_D=0,\ \operatorname{rank}K=2\) branch under L3b's assumptions. That is a valid consistency check, not an independent prediction.

I also agree with the correction of the blind derivation's partition typo.

## c. Literature paragraph

**No material overclaim found in the wording as presented.** There are two useful qualifications.

- The Horn–Johnson and Higham references are appropriate for the rank-sequence/Weyr-characteristic relationship. Higham states the rank-difference formula directly. [anandinstitute.org](https://www.anandinstitute.org/pdf/Roger_A.Horn.%20_Matrix_Analysis_2nd_edition%28BookSee.org%29.pdf?utm_source=chatgpt.com#page=192)
- Arnold's bibliographic details and the cited sections are correct: §3.5 concerns codimensions of orbits, and §5.5 concerns codimensions of bundles. Those results concern general matrix families and general-position settings, not this constrained GEN43 family. V2 correctly says the genericity counts are context only. [mathnet.ru](https://www.mathnet.ru/links/0286fb03bd341b8927a38b60e1613e92/rm5187_eng.pdf)
- The Seyranian–Mailybaev and Seyranian–Kirillov–Mailybaev references genuinely discuss strong/weak eigenvalue interaction and exceptional/diabolic points. They provide context, not a proof of L3 or a direct classification theorem for this 12×12 operator. V2 does not appear to claim otherwise. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0022460X03003602?utm_source=chatgpt.com)
- The Moro–Burke–Overton paper is correctly characterized as eigenvalue-splitting/perturbation theory, not a source for the codimension claims. [SIAM](https://epubs.siam.org/doi/10.1137/S0895479895294666?utm_source=chatgpt.com)
- The Abalos citation is appropriately framed as background on constrained systems and strong hyperbolicity, not as verification of C26's Jordan calculation. [inspirehep.net](https://inspirehep.net/literature/1610290?utm_source=chatgpt.com)

The one caution is the phrase that Perplexity's source checks “confirmed” the cited theorems. That should mean bibliographic and textual checking, not independent validation of how the results apply to GEN43. V2's statement that literature is context rather than verification makes that distinction adequately.

## Final verdict

**NO-GO for now. One fix is required before computation:**

1. Separate the negative-control validation path from the crossing-point validation path in §6.
2. Add explicit handling for a negative-control search that cannot terminate because a relevant polynomial is identically zero.

Everything else in the nine-item checklist is addressed in the written v2 proposal. The symmetry correction, L4 coverage gaps, L3b, X8, and literature paragraph do not introduce another blocker.

After those two small edits, I would change the verdict to **GO — authorize C26 computation under v2**, subject to the stated mutant tests and synthetic Jordan tests passing before any GEN43 results are examined.