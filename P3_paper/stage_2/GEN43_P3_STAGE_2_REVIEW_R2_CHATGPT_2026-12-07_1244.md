# Verdict: **ACCEPT WITH CHANGES**

V2 resolves most of the first-round findings. The corrected C1 and C2 expected answers are mathematically sound, C7 is a useful and correctly constructed norm-filtering test, and both mutant detection arguments are substantially improved.

I found **two remaining required changes**, R7 and R8. R2 is partly resolved because the calibration construction still does not specify the remaining dimensions consistently.

## 1. R1–R6 status

| Item | Status | Assessment |
|---|---|---|
| **R1 — Smith-form stopping rule** | **RESOLVED** | §2 now computes every power \(M_j\), \(j=1,\ldots,12\), without early stopping. The nilpotent-index argument justifies why later powers cannot add rank changes. |
| **R2 — Calibration constructions** | **PARTLY** | C1 and C2 now have correct expected Jordan types and multiplicities. However, the statement about the remaining dimensions is inconsistent with C2 and C3. See R7. |
| **R3 — L3b repeated-factor requirement** | **RESOLVED** | §3 explicitly addresses \((\tau^2+1)^4\), gives its empty real locus and specifies a Sturm count of zero. The vacuous disposition is clear. |
| **R4 — Budget contradiction** | **RESOLVED** | §7 now specifies an eight-hour wall-clock budget, eight jobs, a 90-minute job limit, two workers for the builder, and two hours for the other registered steps. The arithmetic is consistent. |
| **R5 — Z-A/Z-B detection** | **RESOLVED** | Both mutations are specified as shifts, and the expected generic-rank discrepancy follows from the stated spectrum. See the separate mutant assessment below. |
| **R6 — Sphere-exchange derivation** | **RESOLVED** | §3 now derives the induced kernel and restricted-operator relation, includes the positive scale factor, preserves \(d_0\), and explicitly states that \(\theta\) is unchanged. |

## 2. C7 — norm filtering

**Assessment: RESOLVED; correctly constructed.**

Section 5 defines C7 using the negative real embedding of \(\sqrt3\):

\[
\sqrt3\in[-2,-1],\qquad
\tau_0=\frac{-\sqrt3-1}{2}\approx-1.366.
\]

That exceptional point is outside the admissible interval.

The norm is

\[
\left(\tau-\frac{\sqrt3-1}{2}\right)
\left(\tau+\frac{\sqrt3+1}{2}\right).
\]

It has a real root near \(0.366\) inside \((-1,1)\), but that root belongs to the *other* embedding. It does not satisfy the factor in the selected negative embedding.

The registered procedure in §2 does not accept a norm root automatically. It requires confirmation that the candidate is a root in the selected embedding of \(K_k\). Therefore, it should reject the extraneous root.

This is a good must-detect calibration of a genuine weakness that norm-based exceptional-set discovery could otherwise introduce.

## 3. Corrected C1 and C2

### C1 — RESOLVED

Section 5 now gives:

> “at \(\tau_0=1/3\) the \(J_2\) splits: **\(5J_1\)** (semisimple), multiplicity 5”

This is correct. When the off-diagonal entry \(\tau-1/3\) vanishes, the \(J_2\) block becomes two \(J_1\) blocks. Together with the other three \(J_1\) blocks, the result is \(5J_1\), with algebraic multiplicity still five.

### C2 — RESOLVED as to its expected answer

The construction is:

> “\(\begin{bmatrix}r&1&0\\0&r&1\\0&0&r+(\tau+2/5)\end{bmatrix}\oplus r\oplus r\oplus r\)”

Generically, the third eigenvalue differs from \(r\), leaving a \(J_2\) block at \(r\), plus three \(J_1\) blocks. The multiplicity is five.

At \(\tau=-2/5\), the three diagonal entries become \(r\), and both superdiagonal entries are one. The block is then \(J_3\). The expected result

\[
J_3\oplus3J_1
\]

with multiplicity jumping from five to six is correct.

**However, the complete 12×12 construction needs the correction in R7.**

## 4. Z-A and Z-B detection arguments

### Z-A — sound

Section 5 specifies the mutation:

> “E2's matrix is replaced by \(d_0A+(d_0\cdot\tau/7)I_{12}\). Then \(A_{\rm mut}=A+(\tau/7)I\).”

The characteristic-polynomial relation

\[
\chi_{\rm mut}(x)=\chi(x-\tau/7)
\]

is correct.

The multiplicity of \(r\) in the mutated matrix is the multiplicity of \(r-\tau/7\) in the original matrix. Generically, that value is neither \(r\) nor \(-r\). If it coincides with one of the remaining roots \(\pm s\), the even quartic bounds the multiplicity of that root by two.

Thus the mutated generic rank is at least ten, versus eight for the original \(J_2\oplus3J_1\) case. The registered generic-rank comparison detects the mutation without relying on a full-matrix comparison.

### Z-B — sound

The specified mutation is:

> “N's normalised matrix \(T_N\) is replaced by \(T_N+I\), so \(\chi_{\rm mut}(x)=\chi(x-1)\).”

The target \(r\) in the mutated matrix corresponds to \(\tau^2\) in the original matrix. Since \(\tau^2\ne r\) and \(\tau^2\ne-r\) for real \(\tau\), only the remaining roots \(\pm s\) can contribute. Their multiplicity is bounded by two.

The same generic-rank distinction follows: at least ten rather than eight.

The arguments are sound given the stated Stage 0 spectral facts and the re-check in L-2. One minor notation improvement would be to define \(T_N\) once as the normalized matrix rather than writing the tautological-looking expression \(T_N(=d_0T_N/d_0)\).

## 5. New required changes

### R7 — Specify the remaining calibration dimensions correctly

**Section 5:**

> “All seven or more remaining dimensions are diagonal with eigenvalues \(r+1,r+2,\ldots\), each simple and never equal to \(r\).”

This is not correct for every listed family.

For C1, C4, C5, C6 and C7, the blocks at \(r\) occupy five dimensions, leaving seven dimensions.

For C2 and C3, the displayed 3×3 block plus three singleton \(r\) blocks occupy six dimensions. That leaves **six**, not seven, dimensions outside those blocks.

As a result, the construction does not yet unambiguously define all 12 dimensions in every family.

**Required correction:**

- Replace “all seven or more remaining dimensions” with a per-family specification.
- State explicitly that C1/C4/C5/C6/C7 have seven remaining diagonal dimensions, and C2/C3 have six.
- Give the exact remaining diagonal entries for each family, so every \(B(\tau)\) is unambiguously 12×12.

This is a small correction, but important for reproducibility of the calibration matrices.

### R8 — Specify that only nonzero Smith invariant factors contribute to \(E_k\)

**Section 2:**

> “\(E_k\) is the union of the real zeros, in \([-1,1]\), of all invariant factors of all twelve powers, together with the \(m_Q\) zeros.”

The matrices \(M_j\) can be generically rank-deficient. Their Smith normal forms therefore have zero entries beyond the nonzero invariant factors.

A zero polynomial vanishes at every \(\tau\). If those zero entries are included in “all invariant factors,” the stated union is not a finite exceptional set.

The intended meaning is evidently the nonzero invariant factors, but it should be explicit.

**Required correction:** Say that \(E_k\) is formed from the real zeros of the **nonzero invariant factors** of each Smith form, together with the \(m_Q\) zeros. State that identically zero diagonal entries are excluded because they encode generic rank deficiency, not exceptional rank drops.

This removes an ambiguity in the central definition of the classifier.

---

## 6. Final assessment

The substantive corrections from round 1 are largely successful:

- All twelve powers are now computed.
- The L3b disposition is explicit.
- The budget is internally consistent.
- The sphere exchange is carried through to the restricted operator.
- C1 and C2 now have correct expected answers.
- C7 tests the important distinction between a norm root and a root in the selected embedding.
- Z-A and Z-B have credible registered detection arguments.

The two remaining issues are precise and readily fixable. Neither requires a new mathematical strategy or a new calibration family.

**Final verdict: ACCEPT WITH CHANGES.**

No execution is authorised yet. Once R7 and R8 are incorporated, I expect the pre-registration to be ready for final review.