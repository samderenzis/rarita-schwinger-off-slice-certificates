Worked for 1m 47s

Verdict: ACCEPT WITH CHANGES

The overall Stage 2 design is well aligned with plan v5.2. The decision to classify all four lines directly, use E2 and N as separate derivation routes, and treat the sphere exchange as a consistency check rather than a substitute for classification is sound.

The main issues are not with the broad strategy. They are with a circular stopping rule, insufficiently specified calibration families, an omitted plan requirement, and a budget that does not add up. I would not authorise execution until the required changes below are made.

Required changes

R1 — Make the Smith-form stopping rule non-circular

Section 2:

> “The powers M_j are taken up to j = 12, or until the generic rank sequence and the sequence at every point of E_k have both stabilised (ρ_j = ρ_{j+1}), whichever comes first.”



This is not yet a safe early-stopping rule.

The problem is that \(E_k\) is itself constructed from the rank drops of the powers \(M_j\). If you stop before computing all relevant powers, you may not yet have discovered every exceptional point. A point that is invisible to the ranks of the powers examined so far could appear as an exceptional point for a later power. Stabilisation at the generic point does not rule that out.

Required correction: Either:

- Compute the Smith forms for all powers \(j=1,\ldots,12\), with no early stopping; or
- Give a mathematically justified certificate that no later power can introduce a new exceptional point, and explain how that certificate is established before stopping.

The first option is simpler and safer. The matrices are only 12×12, and the objective is exhaustive classification.

R2 — Correct and fully specify the calibration families

Section 5:

> “C1 | generic J₂⊕3J₁ at eigenvalue r, with an off-diagonal entry that vanishes at τ₀ = 1/3, giving 4J₁ there (semisimple)”



As written, this expected answer is inconsistent with the described construction.

If the off-diagonal entry of a \(J_2\) block vanishes, that block becomes \(J_1\oplus J_1\). Together with the other three \(J_1\) blocks, the result is five \(J_1\) blocks, not four. The algebraic multiplicity at \(r\) remains five.

There is a further ambiguity in the stated construction:

> “Family (12×12, polynomial in τ, built as S(τ)·J(τ)·S(τ)⁻¹·det S”



Multiplication by \(\det S\) changes the eigenvalues wherever \(S\) is invertible. If \(\det S\) vanishes at the exceptional point, it also changes the eigenvalue under consideration. The record does not explain how the eigenvalue \(r\) remains the target eigenvalue at the exceptional point.

C2 also needs more detail: generic \(J_2\oplus3J_1\) has algebraic multiplicity five at \(r\), while \(J_3\oplus3J_1\) has multiplicity six. The construction must explain how that extra algebraic multiplicity appears.

Required correction:

- Give explicit reproducible 12×12 matrices, or an exact construction that unambiguously defines them.
- State the complete block structure, including the other seven dimensions.
- Verify the characteristic polynomial and the multiplicity of \(r\) at generic and exceptional points.
- Correct C1's expected answer or change its construction so that the intended \(4J_1\) result is genuinely obtained.
- Explain the eigenvalue behaviour in C2, including how the multiplicity changes.

These are must-detect calibrations of the central classification machinery. Their expected answers must be correct by construction, not merely plausible.

R3 — Explicitly address the plan's repeated-factor requirement

Plan v5.2, Stage 2:

> “Check g is square-free; derive the sphere exchange and how it acts on the four parallel lines theta = const; certify each line directly; treat any repeated factor with L3b…”



Pre-registration, Section 3, L-1:

> “Check g is square-free apart from the (τ² + 1) factor, which has no real points.”



The expected factorisation contains \((\tau^2+1)^4\), so there is a repeated factor. You correctly recognise that it has no real roots, but you do not explicitly address the plan's L3b requirement.

Required correction: Add an explicit L3b disposition. It may be brief: show exactly why the repeated factor has no real locus and therefore creates no additional admissible real component requiring classification. State whether L3b is thereby satisfied or why its remaining procedure is inapplicable.

Do not silently omit the named plan requirement.

R4 — Resolve the six-hour budget contradiction

Section 7:

> “Budget: 6 hours on the reference machine. Each line has 90 minutes per route; more than that is TIMEOUT for that line.”



There are four lines and two routes. At 90 minutes per route per line, the aggregate allowance is:

\[
4 \times 2 \times 90\text{ minutes}=720\text{ minutes}=12\text{ hours}.
\]

That is not consistent with a six-hour total if the work is sequential.

Required correction: Specify whether the six-hour budget is:

- wall-clock time with parallel route execution;
- total CPU time;
- or an overall cap with a separately defined per-line allocation.

If parallelism is intended, specify the worker allocation and what happens when one route finishes early. Otherwise, revise the total budget or the per-line allowance.

R5 — Make Z-A a guaranteed detectable mutant

Section 5:

> “Z-A: E2's d₀A with one entry perturbed by d₀·τ/7. Expected: the E2/N agreement check reports a DISCREPANCY.”



The mutation is not fully specified. You do not identify the entry or show that the perturbation necessarily changes one of the quantities compared in §6.

A matrix perturbation does not automatically guarantee a changed characteristic polynomial, generic rank sequence, or exceptional set. Depending on the entry and matrix structure, the expected discrepancy might not be detected by the registered comparisons.

Required correction:

- Specify the exact row and column.
- State the exact mutated matrix.
- Demonstrate that at least one of the registered comparison quantities changes at a specified exact witness.
- Confirm that the detection does not depend on an unregistered full-matrix comparison.

Z-B is more convincing: adding \(d_0I\) shifts the eigenvalues of the normalized operator and should make \(r\) cease to be a root. Still, state explicitly which normalized matrix is being shifted and show the resulting characteristic-polynomial relation.

R6 — Make the sphere-exchange consequence explicit at the restricted-operator level

Section 3, L-4:

> “(I₄ ⊗ V)·Π·P(ξ)·Π⁻¹·(I₄ ⊗ V)⁻¹ = P(πξ), with Π the block permutation of the vector-spinor index; the same for L.”



The proposed frame permutation and chart map are plausible. The formula for the chart is also correct:

\[
\tau'=\frac{1-\tau}{1+\tau},
\qquad
\xi'(\tau')=\frac{2}{(1+\tau)^2}\pi\xi'(\tau).
\]

But the registered checks should make the consequence for the restricted operator explicit. The symbol and the crossing eigenvalue scale with the covector under this map. A conjugacy at \(\pi\xi\) therefore needs to be related to the operator at \(\xi'(\tau')\), including the nonzero scale factor.

Required correction: State and verify the induced relation on:

- the constraint kernel \(\ker L\);
- the restricted operator;
- the target eigenvalue \(r\);
- \(d_0\), or the normalisation used to define the restricted operator.

Then show explicitly why multiplication by the nonzero chart scale does not change the Jordan type. Also state explicitly that the map leaves \(\theta\) unchanged.

This does not require changing the candidate permutation. It makes the claimed symmetry consequence rigorous.


---

Review of the individual components

1. Plan fit

The preregistration covers most of the Stage 2 requirements in plan v5.2.

Plan requirement	Assessment

Check \(g\) is square-free	Covered, with the \((\tau^2+1)^4\) qualification
Derive sphere exchange	Covered as L-4, subject to R6
Certify all four lines directly	Covered by L-2
Treat repeated factors	Needs explicit L3b disposition — R3
Handle endpoints	Covered as separate boundary data
Handle \(d_0=0\)	Covered by exact gcd checks in L-1
Exact classification or unresolved components	Covered by §6 outcomes


The scope is appropriately restricted to the +r branch at the frozen \(b_2=1\) point. The preregistration does not try to turn the equal-sphere result into a general statement about other couplings or the PDE.

2. Rigour of §2: line classification

The basic mathematical method is appropriate.

- Smith normal form: \(K_k[\tau]\) is a polynomial ring over a field, hence a PID. Smith normal form is suitable for identifying the generic rank and the locations where rank drops.
- Exceptional set: Taking norms down to \(\mathbb Q[\tau]\) is a valid way to obtain rational polynomials whose real roots contain the exceptional points. Norms can introduce roots associated with other embeddings, so the exact-field confirmation is essential. You have included that confirmation.
- Direct elimination: Exact elimination at each exceptional point is a good independent mathematical check of the Smith-form rank prediction.
- Jordan type: The algebraic multiplicity together with the ranks of successive powers determines the Jordan block sizes for the eigenvalue \(r\).

The main defect is the stopping rule, addressed in R1. I would also ensure the implementation reports the exact field embedding and isolating interval used when evaluating each exceptional point. The phrase “exact field” should not conceal which real embedding of \(K_k\) is being used.

3. L-1 crossing-set guard

Section 3:

> “If the factorisation differs from the expected shape, the real crossing set is a different curve. Stage 2 then stops, records STRUCTURE DIFFERENT, and needs a new pre-registration. It does not adapt silently.”



This is the right guard. The expected factorisation is sufficiently specific to prevent an unnoticed change in geometry from being absorbed into the computation.

A mismatch with A1 or A2 should halt the registered analysis rather than lead to an improvised factorisation or an altered line classification. That is the right policy.

One small point: make sure the implementation compares canonicalised exact polynomials, allowing only the stated nonzero rational normalisation. It should not compare arbitrary representations or floating-point approximations.

4. L-4 sphere exchange

The candidate

\[
\pi=(1\ 3)(2\ 4)
\]

is an even permutation, so the orientation objection does not invalidate it. The Möbius chart map is also algebraically correct.

For \(\tau\in(0,1)\), the map sends the interval onto itself and is an involution. Its fixed point is

\[
\tau_*=\sqrt{2}-1.
\]

For \(\tau\in(-1,0)\), it gives \(\tau'>1\), outside the chosen \(\xi_3>0\) chart. Thus the statement that the exchange pairs only the positive half of this chart with itself is correct.

The limitation is important: the exchange is not a substitute for classifying the negative half. Your preregistration correctly requires direct certification of all four lines. R6 addresses the remaining issue of connecting the frame-level checks to the restricted Jordan classification.

5. Known answers A1–A3

- A1: The stated factorisation agrees with the post-run S2 diagnostic. It is reasonable to freeze this as a known answer, provided L-1 independently re-derives it.
- A2: The stated \(d_0\) expression is consistent with the diagnostic. The exact gcd tests are the right way to establish that no point on the four lines is excluded by \(d_0=0\).
- A3: The 32 stored pointwise types are correctly presented as a consistency check, not as an exhaustive classification of the four lines. Agreement at those points cannot establish the type at every other point.

The distinction between registered computation and post-run diagnostic is handled appropriately.

6. Calibration and mutants

C1 and C2 need the corrections in R2. C3–C6 cover useful cases:

- an exceptional point outside the admissible interval;
- a non-rational algebraic exceptional point;
- no exceptional points;
- an endpoint exceptional point.

The set would be stronger with a test of norm-root filtering: a norm can have real roots that do not correspond to exceptional points in the selected real embedding. The exact-field confirmation should be explicitly exercised by a calibration case.

Z-B is a useful guard against an eigenvalue shift. Z-A needs the exact specification and detection proof in R5.

7. Outcomes, stop rules, and limitations

The three outcomes—CLASSIFIED, PARTLY CLASSIFIED, and STRUCTURE DIFFERENT—are sensible and preserve the distinction between a changed crossing geometry and an incomplete computation.

The stop rules appropriately include failed calibrations, failed mutants, disagreement between the exchange symmetry and direct classification, and input/environment changes.

The statement:

> “It does not cover: −r at \(b_2=1\) (Stage 3/4); other \(b_2\) or couplings; anything about the PDE (well-posedness); human verification.”



is appropriately cautious. I would retain it.

One additional reporting point: when a line is PARTLY CLASSIFIED, the record should identify exactly which part of its \(\tau\)-domain remains unresolved. A TIMEOUT on one exceptional point must not be reported as though the entire line had no useful classification.


---

Answers to Q1–Q4

Q1. Is Smith normal form plus direct elimination adequate?

Yes, with R1 addressed.

Smith normal form over \(K_k[\tau]\) is a mathematically appropriate way to identify generic ranks and exceptional rank-drop locations. Exact direct elimination in the corresponding algebraic number field at each exceptional point is an adequate second mathematical method.

I do not require a different second method. I do require:

- complete discovery of the exceptional set;
- exact real-root isolation and embedding selection;
- direct rank verification at every exceptional point;
- a non-circular stopping rule.

The two methods need not use entirely independent software libraries to be mathematically distinct, but shared implementation dependencies should remain disclosed.

Q2. Should \(\tau=\pm1\) be classified as boundary data?

Yes.

They are outside the open admissible domain \(|\tau|<1\), so they must not be included in the admissible classification. Reporting their exact boundary behaviour separately is useful and consistent with the plan's endpoint requirement.

The record should clearly distinguish:

- admissible interior points;
- boundary data;
- points excluded by \(d_0=0\), if any.

In this case, L-1 is expected to establish that no \(d_0=0\) points occur on the four lines.

Q3. Is the sphere-exchange candidate the right object?

Yes, provisionally.

The even frame permutation is the natural equal-sphere exchange candidate, and the chart map is correct. The interval mapping and fixed point are also correct.

However, the pre-registration must complete the derivation through the constraint kernel and restricted operator, including the scale factor. The frame-level transformation checks alone are not quite the same as proving the claimed symmetry of the restricted Jordan classification.

The exchange must remain a consistency check, never a replacement for L-2.

Q4. Are C1–C6 sufficient?

Not in their present form.

The family categories are sensible and cover several important failure modes. But C1's stated answer is inconsistent with the described off-diagonal change, C2 lacks enough detail to verify the multiplicity jump, and the construction using \(\det S\) needs clarification.

After R2, I would also add one calibration case specifically testing:

- a real root of a norm polynomial that is extraneous for the selected real embedding; and
- the classifier's rejection of that root after exact-field confirmation.

That tests a central part of the proposed exceptional-set method, not just the Jordan classification itself.


---

Optional suggestions

These are useful improvements, but not additional blockers beyond R1–R6.

1. Report the generic Jordan type and exceptional-point types in a compact per-line table. Include \(m_Q\), the rank sequence, and the exact algebraic description of each exceptional \(\tau\).
2. Record the exact isolating intervals for all four \(\theta_k\) in the results record, not just approximate decimal labels.
3. Report the exchange fixed point explicitly in the symmetry check, and verify that it maps to itself exactly.
4. Keep L-5 clearly labelled as findings-only. A discovered \(\theta\mapsto-\theta\) explanation should not be promoted to a required result or used to infer uncomputed classifications.
5. Keep the results record explicit about the AI-only status. A successful run and two agreeing routes do not constitute independent human mathematical verification.

Final disposition

The pre-registration has the right overall architecture, and the L-1 guard, exact line-by-line approach, and restricted scope are good decisions.

But the calibration defect and stopping-rule ambiguity affect the reliability of the central classifier. The missing L3b disposition and inconsistent budget also need to be resolved before execution.

ACCEPT WITH CHANGES. No run is authorised by this review.