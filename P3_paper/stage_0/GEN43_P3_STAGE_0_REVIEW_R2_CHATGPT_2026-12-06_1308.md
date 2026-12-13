Worked for 1m 36s

GEN43 Paper 3 — Stage 0 Pre-registration v2

Round 2 review

Verdict: ACCEPT WITH CHANGES

V2 addresses the substance of nearly all eleven round-1 requirements. The most important corrections are sound: the S9 check is now background-specific and exact; G0 replaces the invalid interpolation argument with an algebraic quotient argument; I6 has the correct normalization; and the scope of G0 and AGREE is now appropriately limited.

I also checked the new known answers against the paper. K2 is now correct: the quotient eigenvalues are \(\pm101/198\), each of multiplicity 2. The paper's Table 1 on printed page 13 gives exactly that result.

I would not authorise execution quite yet. There are two specific issues to resolve: the expected Z3 result for I3 is not guaranteed by the current wording of I3, and the sample-point fallback rule is incomplete. I also want one clarification about what the file audit actually guarantees.


---

1. Round-1 requirements R1–R11

Requirement	Status	Assessment

R1 — Independent S9 check	RESOLVED	§2 now derives the background-specific divergence identity using half-angle coordinates and independent jets, checks cancellation of first- and second-derivative terms, and compares the resulting constant coefficients with formula (3).
R2 — G0 polynomial comparison	RESOLVED	§4 replaces the finite grid with exact quotient division of E1's full characteristic polynomial. It explains the quotient factor using the invariant kernel and induced quotient map.
R3 — Scope of G0 claims	RESOLVED	§§0, 4 and 8 explicitly limit agreement to the specified invariants and say that similarity of the restricted operators at every covector is not established.
R4 — Kernel invariance	RESOLVED	§4 adds G0-d and G0-d′, checking kernel bases and invariance for E1 and E2 separately.
R5 — I6 normalization	RESOLVED	§6 gives the exact factor \(d_0^{11}\) and derives why the result agrees with the Stage 1 ctx_free definition.
R6 — B07–B09 checks	RESOLVED	§6 correctly distinguishes the basis-dependent B07/B08 checks on E2's chart from the basis-invariant checks applied to N's \(T_N\).
R7 — Z3 expected result	PARTLY	The characteristic-polynomial reasoning is corrected, but the expected I3 discrepancy depends on how N's \(C\) is defined. The current I3 wording does not make that sufficiently explicit. See R12.
R8 — Exact mutants	RESOLVED	§7 specifies Z4 and Z6 precisely, separates must-detect mutants from sensitivity probes, and adds Z8.
R9 — G0 failure branch	RESOLVED	§4 and §8 now permit N to run against E1 diagnostically after G0 fails, while prohibiting E2-dependent comparisons and AGREE.
R10 — Manifests	RESOLVED	§10 separates the start/end environment/input manifest from the post-run output manifest.
R11 — Blind boundary	PARTLY	§5 adds a separate sandbox, an audit hook and an opened-path log. This is a substantial improvement, but the scope of what the hook can actually guarantee needs to be made precise. See R14.


R1 — S9

The new wording is a meaningful improvement:

> “N verifies the divergence identity on this background, exactly, and reads \(S^\rho\) off it.”



The half-angle parametrisation makes the sphere-dependent coefficients rational, and the jet calculation is an appropriate way to verify the differential identity on this particular background without simply importing Proposition 3.2's conclusion.

The comparison

> “\(S^\rho_{\rm div}=S^\rho_{\rm form}\) exactly”



is especially important. It means N is not merely calculating \(S^\rho\) from the formula it is supposed to verify.

The limitation is properly disclosed:

> “Proposition 3.2's general proof is not re-proved; its consequence on this background is checked independently.”



That is an honest scope statement. I accept R1.

R2 — G0 quotient division

The replacement is mathematically sound in principle.

The key argument is:

> “\(\ker L\) is P-invariant … and L is onto \(\mathbb C^4\).”



The quotient action is \(C_1(\xi)\), with characteristic polynomial \((x^2-\pi'^2|\xi|^2)^2\). Along the specified ray, \(|\xi'(\tau)|=r=1+\tau^2\). Consequently, the full characteristic polynomial factors into the restricted characteristic polynomial and the known quotient factor.

This gives a genuine polynomial identity to check, rather than a finite collection of evaluations pretending to establish one.

The stated polynomiality checks and exact division requirement are also appropriate. I accept R2.

R5 — I6 normalization

The new normalization is correct:

\[
\widehat Q_N(x)=
\frac{\chi_{\rm res}^N(x)}
{d_0^{11}(x^2-r^2)^4}.
\]

Since

\[
\chi_{\rm res}^N(x)=d_0^{12}\det(x-T_N),
\]

this is equivalent to dividing \(\det(x-T_N)\) by \((x^2-r^2)^4\) and multiplying by \(d_0\).

That matches the Stage 1 definition:

\[
\widehat Q_{\rm ctx}(x)=d_0\det(x-A_{11}).
\]

The explanation using B07/B08 and the diagonal blocks is appropriate. The comparison of \(\widehat Q_N\) with \(\widehat Q_{\rm ctx}\) is now an explicit test, not an assumption.

I accept R5.

R7 — Z3

The revised characteristic-polynomial argument is correct. The sign reversal of the constraint-addition parameter leaves the restricted symbol unchanged and reverses the quotient map. Its characteristic polynomial is unchanged.

The problem is narrower: the expected I3 discrepancy is not yet guaranteed by the definition of I3.

V2 says:

> “ker L invariance: \(LP=CL\) with N's derived C”



If N is permitted to derive or fit \(C\) from the mutated \(P\), the mutated identity can still hold with \(C=-C_1\). To guarantee the claimed discrepancy, I3 must compare against the independently fixed paper expression for \(C_1\), not merely check that some \(C\) exists.

F will still catch Z3, but the pre-registration calls Z3 a must-detect mutant with a specific I3 expectation. That expectation needs to be unambiguous.


---

2. New material in v2

K2 — corrected eigenvalues

Confirmed.

The paper's Table 1, printed page 13, states:

> “\(\pm101/99\), each of algebraic multiplicity 6, and \(\pm101/198\), each of multiplicity 2. All real.”



The paper's §5.1 also explains that the latter pair is the quotient spectrum:

> “the quotient has eigenvalues \(\pm\pi'| \xi|\), each of multiplicity two”



At \(\pi'=1/2\) and \(r=101/99\), this gives:

\[
\pm\pi'r=\pm\frac{101}{198}.
\]

V2's K2 is correct. The explanation that v1's \(\pm198/101\) was a PDF text-layer transcription error is consistent with the rendered page.

K9 — Proposition 5.1(c)

Correct.

The paper's Proposition 5.1(c) gives:

\[
\chi_P(x)=(x^2-r^2)^6(x^2-\pi'^2r^2)^2.
\]

K9 correctly fixes this at \(\xi^*\), with symbolic \(\pi'\). This is a useful additional known answer because it checks the full characteristic polynomial rather than only the spectrum at one fixed value of \(\pi'\).

Must-detect and sensitivity mutant split

Good change.

The distinction is important. A must-detect mutant has a specified, mathematically necessary expected outcome. A sensitivity probe is allowed to produce an unexpected result without invalidating the run.

The revised table is much more reproducible than v1.

- Z4: The specific \(\omega^1{}_2(e_2)\) sign change is testable through K7.
- Z6: The \(d_0A+(d_0/7)I_{12}\) mutation produces a shift in the characteristic polynomial. The expected G0-b discrepancy follows.
- Z7: The post-digest byte change is a process-integrity test.
- Z8: Replacing \(S^0\) with \(2S^0\) multiplies its \(4\times4\) determinant by 16, so I1 must detect it.
- Z1 and Z2: Correctly treated as sensitivity probes rather than guaranteed failures.

One caveat: Z3's I3 expectation needs the clarification in R12.

Z5 — evolution path only

Correctly narrowed.

V2 says:

> “in N's evolution path only (S10–S13) … S9 is run unmutated”



That is the right separation. The connection and gauge terms being removed are lower-order terms in the evolution and constraint equations. They do not change the first-order principal symbols \(P\) and \(L\), provided S9 is indeed left unmutated.

The predicted agreement of the principal-symbol invariants is therefore reasonable. It is also good that the mutation does not pretend to test the lower-order model itself.

G0-d′ — E2 kernel chart

Correct in substance.

The stated chart is

\[
K=
\begin{bmatrix}
-L_1L_{234}\\
\delta I_{12}
\end{bmatrix}.
\]

The reduction

\[
LK=0
\quad\Longleftrightarrow\quad
L_1^2=\delta I_4
\]

is the relevant exact check. The lower block establishes rank 12 wherever \(\delta\ne0\). Since \(\delta=(1-\tau^2)^2\), the stated \(|\tau|<1\) domain excludes its zeros.

The additional independent multiplication check \(PK=KA\) is valuable. It avoids relying solely on the frozen verifier's pk_ok result.

Sample points

The chosen rational points are reasonable, but the fallback needs a complete failure rule.

V2 fixes:

> “\((\theta,\tau)=(1/7,1/5),(-2/9,1/3),(3/11,-2/7)\)”



They are rational, distinct and lie within \(|\tau|<1\). The conditional replacement is sensible if \(d_0=0\) at a proposed sample.

However, only two fallback points are specified for three initial samples. The document does not say what happens if more than two proposed samples have \(d_0=0\).

That needs to be fixed before execution.


---

3. New required changes

R12. Fix the reference \(C_1\) used by I3 and Z3

Sections 6 and 7.

V2 currently defines I3 as:

> “\(LP=CL\) with N's derived C”



And Z3 predicts:

> “DISCREPANCY in F and in I3”



These two statements are not necessarily compatible. If N derives \(C\) from the mutated \(P\), the mutated identity may still hold.

Required change: Define I3 as an exact comparison against the independently fixed paper expression

\[
C_1(\xi)=\pi'\sum_a\xi_a\Gamma^0\Gamma^a.
\]

N must derive or construct this expected \(C_1\) independently of the \(P\) being tested, then check

\[
LP=C_1L.
\]

The same fixed \(C_1\) must be used for Z3. The expected result should then be:

- I3: DISCREPANCY;
- F: DISCREPANCY;
- I1, I2, I4, I5 and I6: AGREE.

If N is intended to derive a more general \(C\), report that as a separate identity. Do not use it as the must-detect I3 test.

R13. Make the sample-point fallback exhaustive

Section 5, item 2.

V2 says:

> “If \(d_0=0\) at one of them, the next of … is used”



But it only gives two fallback points.

Required change: Specify the deterministic procedure if a fallback point also has \(d_0=0\), or if all five candidate points fail. The pre-registration must say whether this produces NOT TESTABLE/INCOMPLETE or triggers a further predeclared fallback.

Also state explicitly that the final selected three sample points must be distinct and satisfy \(d_0\ne0\). Do not silently reduce the sample count.

R14. Clarify the audit hook's coverage and path handling

Section 5, item 1.

V2 says:

> “A Python audit hook (sys.addaudithook, installed before any other import) records every open event with its path.”



This is a good audit mechanism, but the wording overstates what it proves. A Python audit hook records Python audit events; it is not itself an operating-system filesystem sandbox. A native extension could potentially access a file without going through a Python-level open event.

There is also a path-resolution issue: relative paths and symlinks should not be allowed to disguise access outside the permitted directories.

Required change: Either:

- Use an OS-level filesystem sandbox/allowlist; or
- Explicitly describe the audit hook as an audit of Python file-open events, canonicalize paths before checking them, and state that the boundary is not a complete defence against native-code direct filesystem access.

For the second option, the process should also fail closed on unresolved paths, symlink escapes, and paths that cannot be canonicalized. The record should distinguish “no forbidden Python open event observed” from “filesystem access was technically impossible.”

This is a provenance and independence limitation, not a reason to discard the design.


---

4. Optional suggestions

These are not required for authorisation, but would improve the final record.

1. Report K9 separately from K2. K2 is a numerical witness at \(\pi'=1/2\); K9 is a symbolic-\(\pi'\) polynomial identity. Their distinct roles should remain visible in the results record.

2. Record the actual sample points selected. The record should show the three final points for each frozen point, not only the original candidate list and a statement that fallbacks were applied.

3. Keep the G0-d′ checks separate in the report. Report \(LK=0\), rank \(K=12\), and \(PK=KA\) as distinct results. That makes it easier to diagnose a failure.

4. Keep the distinction between algebraic and geometric multiplicity explicit. The K2 and K9 characteristic polynomials do not, by themselves, establish Jordan structure. V2 generally respects this distinction; preserve it in the results record.


---

Final assessment

V2 is a substantial improvement over v1. The major round-1 mathematical issues are addressed:

- The independent S9 check is now meaningful and properly scoped.
- G0's polynomial comparison no longer rests on an invalid finite-grid argument.
- The I6 normalization matches Stage 1.
- The G0 and AGREE claims no longer overstate what is proved.
- The corrected K2 values agree with Table 1.
- The new K9 check agrees with Proposition 5.1(c).
- The mutant framework is much more rigorous.

I would accept v2 after R12–R14 are incorporated. Nothing should run until those edits are made and D-0-1 receives the owner ratification that §2 explicitly requires.

The most important correction is R12: Z3 is a useful must-detect mutant, but its I3 result must be anchored to a fixed, independently specified \(C_1\).