# GEN43 Paper 3 — Stage 0 Amendment A-0-1 v2 Review

**Verdict: ACCEPT WITH CHANGES**

Amendment v2 addresses legitimate ambiguities in the accepted v4 pre-registration. Parts A, B, E and F are substantively reasonable. Part C uses mathematically valid determinant methods, subject to one condition being made explicit. Part D identifies the intended scope of the amendment, but the amendment should explicitly state which v4 provisions it supersedes.

I found **two required clarifications** before ratification.

## 1. Part-by-part assessment

| Part | Status | Assessment |
|---|---|---|
| **A — Stored typed-point scope** | **ACCEPT** | Applying I8 and G0-c to the 277 format-(i) points, while listing but not re-ranking the 59 format-(ii) records, is acceptable. The limitation is explicit and justified. |
| **B — Mutant evaluation points** | **ACCEPT** | Running ray-mode mutant checks at the witness point only is acceptable, provided the results are described as witness-point tests, not exhaustive tests over all frozen points. |
| **C — Characteristic-polynomial methods** | **ACCEPT WITH CLARIFICATION** | Both the bipartite reduction and exact interpolation are mathematically sound. The interpolation's polynomial-entry condition should be explicit. |
| **E — K5 for N′** | **ACCEPT** | The covariant transformation is correct for the stated non-unitary basis change. |
| **F — K8 on the Pauli slice** | **ACCEPT** | The proposed interpretation is consistent with the stated paper condition that q changes sign with λ. |
| **D — Other effects** | **ACCEPT WITH CLARIFICATION** | The listed scope and invariant changes are appropriate, but the amendment needs to state explicitly that it overrides the corresponding v4 wording. |

## 2. Detailed findings

### A — Stored typed points

The distinction between the two formats is important.

The proposed scope is:

- **277 format-(i) points:** I8 and G0-c apply.
- **59 format-(ii) records:** listed with their count and digest, but not re-ranked in Stage 0.
- The format-(ii) records are excluded from the AGREE claim.

I accept this.

The reasons are credible: the format-(ii) records lack the coordinates N is pre-registered to read, E1 has no exact route at algebraic τ, and repeating the E2 tower calculations would impose substantial additional work.

I do not require I8-ext. It would be an additional useful check, but it is not necessary if the scope limitation is explicit.

**Important:** The eventual results record must not imply that all 336 records received equivalent independent rank-sequence validation. The 59 excluded records must remain visible in the claims table.

### B — Mutants

I accept witness-only evaluation of ray-mode mutant invariants.

This is a calibration design, not an attempt to establish that every mutant behaves identically at every frozen point. General-mode checks still run for every mutant, while the ray-mode checks have a specified witness.

The results must say exactly that. In particular, the Z3 expected outcomes should be reported as verified at the witness point for ray-mode invariants, not across all 46 points.

### C — Characteristic-polynomial methods

**Bipartite reduction: correct.**

For a matrix of the form

\[
P=\begin{pmatrix}0&B\\C&0\end{pmatrix},
\]

the determinant reduction to an \(8\times8\) determinant follows from the block determinant identity:

\[
\det(xd_0 I_{16}-d_0P)
=
\det(x^2d_0^2 I_8-d_0^2CB).
\]

The reduction is exact. The runtime check of the bipartite zero pattern is an appropriate safeguard.

**Exact interpolation: mathematically valid, with a condition.**

If every matrix entry is polynomial in θ, then the determinant degree is bounded by the sum of the maximum θ-degrees of the entries in each row. Consequently, values at \(D+1\) distinct nodes determine the polynomial uniquely.

The use of exact Newton interpolation over \(\mathbb Q(i)[x,\tau]\) is sound.

However, the degree-bound argument does not apply unchanged if the matrix entries are rational functions of θ.

**Required clarification R17 below.**

### E — K5 for N′

I accept the correction.

Given

\[
L'=ULS^{-1},\qquad S=I_4\otimes U,
\]

the proposed covariant identity is

\[
L'(SS^\dagger)L'^\dagger
=
ULL^\dagger U^\dagger
=
3|\xi|^2UU^\dagger.
\]

This follows directly from the stated transformation and the original K5 identity.

The distinction matters: the unweighted expression \(L'L'^\dagger=3|\xi|^2I_4\) is not generally preserved under a non-unitary change of basis.

I accept the covariant K5 for N′, while retaining the original K5 for N and the stated unitary-related representation.

### F — K8

I accept the proposed interpretation.

The paper's stated transformation is on the Pauli slice, where

\[
q=\lambda\sqrt{2/3}\,m.
\]

Flipping λ while allowing q to follow is not equivalent to flipping λ while holding q fixed. The amendment correctly distinguishes those two operations.

The symbolic check on the Pauli slice is the appropriate K8 test. The off-slice transformation with q held free should not be treated as a required test of the paper's statement.

## 3. Required changes

### R17 — State the polynomial-entry condition for interpolation

**Part C**

Add an explicit condition that the matrix whose determinant is reconstructed by interpolation has entries polynomial in θ over the stated coefficient ring.

The amendment should specify:

- the exact coefficient ring for each route;
- that the entries have no θ-dependent denominators;
- that the row-sum degree bound is calculated from those polynomial entries;
- that failure to establish polynomiality is an EXACT-ARITHMETIC FAILURE or another explicitly defined failure, not a successful interpolation.

This is important for N′ and any E1 representation using interpolation. The degree bound is rigorous only under the polynomial-entry condition.

### R18 — Explicitly define the v4 provisions superseded by A-0-1 v2

**Part D**

The amendment says the invariants, known answers, mutants and stop rules are unchanged, apart from the readings in E and F. But several provisions in v4 now have narrower or more specific interpretations.

Add a short precedence statement identifying the affected provisions:

- **§5 item 2 and §6/I8:** the 277-point scope and 59-record exclusion in Part A supersede any broader interpretation of stored typed-point coverage.
- **§7:** the witness-only ray-mode mutant evaluation in Part B specifies the mutant evaluation scope.
- **§3:** Part C specifies the permitted determinant computation methods.
- **§5/K5:** Part E supersedes the original K5 wording for N′.
- **§5/K8:** Part F supersedes the unqualified K8 wording.

State that all other v4 provisions remain unchanged.

This avoids competing interpretations between the accepted pre-registration and the amendment.

## 4. Optional suggestions

These are not required for acceptance:

1. Include the exact 277-point list digest and the 59-record list digest in the final run record.
2. Report each determinant method actually used for N, N′ and E1, rather than only reporting that the method was permitted.
3. For the bipartite reduction, record the permutation or index partition that establishes the block form.
4. Keep the development results D-0-2 separate from the official run. Exact reproduction of K1 and K9 at a development point is useful evidence, but it is not an official Stage 0 result.

## 5. Final decision

**ACCEPT WITH CHANGES — R17 and R18 only.**

I accept the substantive choices in A, B, E and F. I also accept the mathematical basis of C. The two remaining changes are about making the execution conditions and document precedence unambiguous.

Once R17 and R18 are incorporated, I would be prepared to accept Amendment A-0-1 v2, subject to the owner's ratification required by v4 §13.

**No official Stage 0 execution should begin under this proposed amendment until that review and ratification are complete.**