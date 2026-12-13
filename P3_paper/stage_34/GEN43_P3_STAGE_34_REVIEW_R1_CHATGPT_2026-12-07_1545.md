GEN43 Paper 3 — Stage 3/4 Pre-registration v1

Adversarial review

Verdict: ACCEPT WITH CHANGES

The central mathematical strategy is sound: a general symbolic reflection identity can extend the existing \(R0\) result to the five uncovered points, while a direct \(-r\) calculation at \(b_2=1\) provides an independent cross-check. Reusing certified \(+r\) results is also reasonable, provided the original records establish complete coverage of the admissible domain.

However, I found several issues that should be corrected before authorisation. The most important are:

1. The fallback does not fulfil the direct-classification requirement in plan v5.2.
2. The Z-A⁻ mutant contains a false mathematical assertion.
3. The reuse rules do not explicitly establish the required covector-domain coverage.
4. The four-hour budget conflicts with the stated worst-case job limits.

These are pre-registration issues, not evidence that the proposed reflection is false or that the classification results will be wrong.


---

1. Required changes

R1 — Resolve the conflict between Step F and plan v5.2

Location: §4, Step F; plan v5.2, R0 and Stage 3/4.

This is the most important scope issue.

Plan v5.2 distinguishes three situations:

- R0 proved on the whole admissible domain: reuse the \(+r\) results.
- R0 proved only on a subdomain: use reflection there and classify \(-r\) directly on the rest.
- R0 not proved: classify \(-r\) directly.

Stage R closure makes the current situation particularly clear:

- 41 points are covered by R0.
- Four S2 \(b_2\)-axis points and \(b_2=1\) are not covered by R0.
- The five uncovered entries need direct classification or the separately authorised R0-C extension.

The proposed Stage 3/4 registration directly classifies \(b_2=1\), but if R0-C fails, it records the other four as INCONCLUSIVE and closes PARTLY COMPLETE.

That is a defensible way to stop without silently building a new pipeline. It is not, however, the full classification required by the plan's minimum Stage 3/4 scope.

The plan's finish-line provision allows an incomplete result to lead to a narrower paper claim. It does not make the four missing classifications complete.

Required change: Choose and state one of these paths:

- Include the direct whole-curve \(-r\) pipeline for the four points in the authorised Stage 3/4 work, with its own fully specified methods and certificates; or
- Explicitly state that if R0-C fails, Stage 3/4 will remain PARTLY COMPLETE, the four entries will remain INCONCLUSIVE, and the owner must approve the resulting scope reduction before the paper makes any claim of complete two-branch coverage.

Do not describe the second path as satisfying the original minimum finish line.

I would accept the second path as a controlled stopping rule, provided the scope reduction is explicit and owner-approved.

R2 — Complete the R0-C proof chain and clarify what E1 independently verifies

Location: §2, checks (a)–(d), second route, and derivation.

The proposed maps appear mathematically appropriate under the stated Clifford representation.

The spinor transformation

\[
S_\pi=\Gamma^1\Gamma^2\Gamma^3\Gamma^4
\]

has the expected conjugation signs:

- the four spatial gamma matrices change sign;
- the time-indexed gamma matrix remains unchanged.

That agrees with

\[
R=\operatorname{diag}(1,-1,-1,-1,-1).
\]

The vector-spinor factor

\[
\widehat S=(-I_4)\otimes S_\pi
\]

is consistent with the spatial vector-index transformation.

The proposed identities are also sufficient for the intended similarity argument, provided they hold exactly.

In particular, the argument should be written explicitly:

1. Homogeneity of \(L\) gives

\[
   L(-\xi)=-L(\xi),
\]

and therefore

\[
   \ker L(-\xi)=\ker L(\xi).
\]

2. From

\[
   L(-\xi)\widehat S=S_\pi L(\xi)
\]

and invertibility of \(S_\pi\), \(\widehat S\) preserves the common kernel.

3. From

\[
   \widehat S\,d_0P(\xi)=d_0P(-\xi)\widehat S,
\]

the induced operators on that kernel are similar.

4. Since \(d_0\) is unchanged and the reduced symbol is homogeneous of degree one, the induced operators at \(\xi\) and \(-\xi\) differ by a sign.

5. Similarity together with this sign relation gives equality of the Jordan block sizes at \(+r\) and \(-r\).

That is the essential D2/D3 argument.

Two clarifications are needed

First: State explicitly that \(\tau\) is unchanged under the spatial transformation \(\xi\mapsto-\xi\). The proof already establishes that \(d_0\) is unchanged, but the admissible domain also includes \(|\tau|<1\). The domain-invariance argument should cover both conditions.

Second: E1 checks only (b) and (c), whereas N checks (a)–(d).

That can be adequate if (a) and (d) are parameter-independent representation identities and N establishes them exactly. But E1 should not be described as an independent verification of the entire four-part proof.

Required change: State precisely that E1 independently checks the parameter-dependent symbol and constraint identities, while the representation-level identities (a) and invertibility (d) are established by N. Alternatively, have E1 check (a) and (d) too.

This distinction matters because the second route is corroboration, not necessarily an independent proof of every component.

R3 — Restore the explicit covector-coverage gate for reused \(+r\) results

Location: §1 and §5; plan v5.2, frozen parameter set.

Plan v5.2 explicitly requires confirming which half of covector space the chart covers before reusing the \(+r\) results.

The current reuse rules identify:

- source records;
- COMPLETE status;
- EXACT-GEN labels;
- Stage 0 manifest hash checks.

They do not explicitly require a coverage check showing that the source result applies to the entire admissible set needed by the Stage 3/4 claim.

This matters because the reflection relates the two branches at corresponding covectors. A result covering only one chart half cannot automatically be treated as a classification over the whole admissible domain without an explicit coverage mapping.

Required change: Add a reuse gate requiring, for every source record:

- the exact admissible domain covered;
- the chart and covector-half coverage;
- the mapping needed to establish full-domain coverage;
- confirmation that \(d_0\ne0\) and \(|\tau|<1\) are handled consistently;
- the exact source and certificate files supporting the result.

This should be checked before copying the source outcome into the 46 × 2 table.

The Stage R result at the 41 points is valuable, but it does not remove the need to establish the coverage of the underlying \(+r\) records.

R4 — Pin every certificate supporting the reused EXACT-GEN labels

Location: §1 and §5.

The registration says the source JSON file's SHA-256 will be checked against the Stage 0 frozen-input manifest.

That is not necessarily sufficient.

An EXACT-GEN result depends on the two methods and their certificates, not just the summary JSON. If the JSON references separate rank certificates, root-isolation outputs, elimination results, or other proof artifacts, those must also be pinned.

Required change: Require hashes and manifest verification for:

- the source result file;
- every certificate file on which its EXACT-GEN status depends;
- any auxiliary file necessary to establish domain coverage or candidate completeness.

The 46 × 2 table should identify the exact source record and certificate bundle, not merely a directory or a status label.

R5 — Correct the Z-A⁻ mutant's false assertion

Location: §6, Z-A⁻.

The registration states:

> “It equals \(-r\) only at \(\tau=0\), and never \(r\) (\(2r=-\tau/7\) has no real root).”



The second assertion is false.

The equation is

\[
2\sqrt{1-\tau^2}=-\frac{\tau}{7}.
\]

Squaring gives

\[
196(1-\tau^2)=\tau^2,
\]

so

\[
\tau^2=\frac{196}{197}.
\]

The negative solution is

\[
\boxed{\tau=-\frac{14}{\sqrt{197}}}
\]

and it lies strictly inside \((-1,1)\).

At this value,

\[
2r=-\frac{\tau}{7}.
\]

Thus the shifted eigenvalue can coincide with \(+r\) at an interior value of \(\tau\). Whether that point is admissible additionally depends on \(d_0\), but the equation certainly has a real solution.

This does not automatically invalidate the mutant's generic-rank purpose. The coincidence occurs at an isolated value, not identically over the curve. At generic \(\tau\), the shifted target need not coincide with either light-cone eigenvalue.

But the current proof of the mutant's expected behaviour is incorrect.

Required change: Remove the claim that the shifted eigenvalue never equals \(+r\). Establish the expected generic rank by an exact argument, preferably including an exact admissible evaluation point where the shifted target has the required multiplicity and the mutant's rank differs from the intended rank.

The mutant must still be shown to fail for the reason claimed, rather than relying on the incorrect no-root assertion.

R6 — Reconcile the four-hour budget with the job timeouts

Location: §8.

The stated budget is four hours with two workers.

But the stated maximums imply:

Component	Stated allocation

R0-C N	30 minutes
E1 at six values	90 minutes
Step D: eight jobs, two workers, 90 minutes each	360 minutes
Step S	5 minutes
Total	485 minutes


That is 8 hours and 5 minutes, before any additional overhead.

The statement that Step D should finish in under 15 minutes in practice does not resolve the discrepancy in the registered limits.

With two workers, eight jobs each allowed 90 minutes require up to four 90-minute batches.

Required change: Specify a coherent wall-clock budget. For example:

- retain the four-hour total budget but set a compatible Step D global timeout and per-job timeout; or
- increase the total registered budget to accommodate the stated worst case.

Also specify what happens if the global budget expires while a job is still running. It should have a deterministic TIMEOUT outcome and must not silently become a successful classification.

R7 — Make the global semisimple-search certificate requirement explicit

Location: §0 and §5.

The distinction between u-ZERO and u-NONZERO is sensible:

- u-ZERO requires at least one certified simple crossing with \(u=0\);
- u-NONZERO requires \(u\ne0\) at every simple crossing on the entire admissible set.

However, the reuse rule says:

> “u-NONZERO when the source record's simple-crossing status is COMPLETE with no u = 0 candidate (L5).”



The absence of a candidate is not automatically a proof that no zero exists.

For u-NONZERO, the source must establish that the search for zeros was exhaustive over the admissible set.

Required change: Define exactly what COMPLETE means for the L5 semisimple search. It must include:

- a complete candidate-generation argument;
- proof that all possible admissible zeros of \(u\) were covered;
- exact treatment of every candidate;
- verification that no admissible simple crossing with \(u=0\) remains.

If the L5 certificate already establishes these points, the registration should identify that certificate explicitly.

Otherwise, a COMPLETE status with no reported candidate is insufficient for u-NONZERO.

R8 — Strengthen the must-detect calibration specifications

Location: §6.

Most of the calibration design is sensible, but two details need tightening.

RC-M2

The intended failure is plausible: using \(\Gamma^1\Gamma^2\) instead of the four-gamma product does not implement the full spatial sign reversal.

However, unlike RC-M1, the registration does not provide an exact residual or nonzero witness demonstrating failure of (b).

Required change: Identify an exact symbolic residual component, or an exact choice of symbolic \(\xi\), demonstrating that RC-M2 fails (b).

C1⁻–C7⁻

The mirrored calibration construction is appropriate in principle: target blocks at \(-r\), with remainder blocks shifted to \(-r-k\).

But C7 previously required careful handling of its selected algebraic embedding.

Required change: Reference the exact C7 embedding and root expression from the corrected Stage 2 results record, rather than relying only on the phrase “Stage 2's expected answers, mirrored.”

Also state explicitly which routes run the C1⁻–C7⁻ calibrations. Since Step D requires E2/N agreement, the calibration plan should test the relevant implementations rather than leave route coverage implicit.


---

2. Assessment of the main mathematical components

R0-C maps and identities

Assessment: mathematically plausible and sufficient, conditional on the exact identities being verified.

The product of four spatial gamma matrices is the correct candidate for reversing all four spatial directions while leaving the time direction unchanged.

The vector-spinor map is consistent with that transformation.

The checks (a)–(d), together with the common-kernel argument, are sufficient for the intended D2 similarity and D3 Jordan-type equality.

The important qualification is that this is a proof about the induced operator on the constrained kernel. The record should show that the map is invertible on that kernel and that the reduced operators are represented consistently.

Does R0-4a carry over to general \(b_2\)?

Yes, provided the proposed symbolic identities hold.

The original R0-4a reasoning does not intrinsically depend on \(b_2=1/3\). If the identities are proved with \(b_1,b_2,m,\widetilde\lambda,q,\pi'\), and \(\xi\) independent, then the resulting similarity applies at the frozen parameter values as well.

That is the main strength of R0-C.

The six E1 checks are useful corroboration at the five uncovered values and the positive control. They do not replace the general symbolic N proof.

Step D: direct \(-r\) classification at \(b_2=1\)

Assessment: sound in principle.

For the \(-r\) eigenvalue, the appropriate shifted matrices are

\[
M_j=(A+r)^j.
\]

The use of

\[
m_Q^-=\operatorname{mult}_{x=-r}\widehat Q
\]

is also appropriate.

The crossing-set reuse is justified if \(\widehat Q\) is exactly even in \(x\):

\[
\widehat Q(-r)=\widehat Q(r).
\]

The multiplicities agree as well, so the same crossing set and multiplicity data can be reused after the evenness identity is rechecked.

The new sign parameter and wiring are acceptable as a limited implementation change, but the registration should explicitly require all sign-sensitive components to be rebuilt or verified for the \(-r\) target. It should not assume that a \(+r\) certificate automatically certifies the \(-r\) local Smith calculations.

The two-route requirement is appropriate.

Fallback and reuse

Assessment: mostly sound, subject to R1, R3, R4 and R7.

Copying results rather than recomputing them is sensible. It reduces unnecessary changes to frozen computations.

The issue is not reuse itself. It is ensuring that the copied result actually supports the new claim, with matching domain, source, certificates and coverage.

The fallback is transparent, but it must not be represented as satisfying the full two-branch classification if four entries remain inconclusive.


---

3. Answers to Q1–Q5

Question	Answer	Reason

Q1. Is R0-C adequate for the five uncovered points?	YES, conditionally.	A general symbolic N proof plus independent E1 checks at the five uncovered values and a positive control is a strong approach. The kernel/similarity derivation and domain invariance must be explicit.
Q2. Is the Step F fallback acceptable?	PARTLY.	It is acceptable as a transparent stopping rule, but not as completion of the original minimum scope. Four entries remaining inconclusive require an owner-approved scope reduction or a later direct-classification registration.
Q3. Should Step D still run if R0-C is proved?	YES.	It is a valuable independent cross-check at \(b_2=1\), where Stage 2 already provides a strong \(+r\) reference. It tests the sign-specific implementation and provides direct evidence.
Q4. Are the calibrations and mutants sufficient?	NOT QUITE.	The general design is good. Z-A⁻ contains a false mathematical assertion, RC-M2 needs an exact failure witness, and calibration route coverage should be explicit.
Q5. Is u-NONZERO the correct interpretation of the +r records?	YES, IF L5 CERTIFIES GLOBAL ABSENCE.	COMPLETE with no reported \(u=0\) candidate is sufficient only if the L5 certificate proves exhaustive candidate coverage over the whole admissible simple-crossing set. A mere absence of reported candidates is not enough.



---

4. Optional suggestions

These are not additional acceptance blockers.

1. Rename NO CROSSINGS to NO SIMPLE CROSSINGS. The current definition is explicit, but the shorter label could be mistaken for an assertion that the entire crossing set is empty, including multiple crossings.

2. Include a source-to-table traceability column. For every one of the 92 entries, identify the source record, certificate bundle, domain, and method. This will make the final coverage table substantially easier to audit.

3. Separate proved, derived and directly computed outcomes visually. In particular, distinguish:

   - direct \(-r\) classifications;
   - \(-r\) results derived from Stage R R0;
   - \(-r\) results derived from R0-C.

4. Keep boundary statements consistent. The exclusion of \(\tau=\pm1\) should remain explicit in the final results table, not just in the general scope paragraph.

5. Preserve the Stage 2 boundary distinction. The direct Step D calculation should not accidentally turn the post-run chart-free endpoint diagnostics into registered endpoint classifications.


---

5. Final verdict

ACCEPT WITH CHANGES

The mathematical foundation of Stage 3/4 is promising. In particular, R0-C is a reasonable way to extend the reflection result to the five points not covered by Stage R, and Step D is a worthwhile independent check.

However, I would not authorise execution of v1 as written.

The required revisions are:

Finding	Required correction

R1	Resolve the four-point fallback versus plan v5.2's direct-classification requirement.
R2	Make the full R0-C kernel/similarity proof and E1 verification scope explicit.
R3	Add the covector-half and full-domain coverage gate for reused \(+r\) results.
R4	Hash-pin every source certificate, not just the summary JSON.
R5	Correct the false Z-A⁻ equation claim and establish its generic-rank result exactly.
R6	Reconcile the four-hour budget with the job limits and worker count.
R7	Define the global certificate required for u-NONZERO.
R8	Specify an exact RC-M2 failure witness and complete the calibration route/embedding details.


Execution status: NOT AUTHORISED.

After these corrections, the revised pre-registration should receive another AI review. Even an ACCEPT at that point would not authorise execution; the owner must separately give the go-ahead, including the separate authorisation required for R0-C.