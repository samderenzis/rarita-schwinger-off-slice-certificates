Worked for 53s

### GEN43 Paper 3 — Stage 0 Results Review, Round 2

ACCEPT WITH CHANGES

The real record is substantially consistent with pre-registration v4 and Amendment A-0-1 v3. The reported results support AGREE, subject to completing the reporting corrections below.

I found no equivalent of the three planted calibration errors in the real record. In particular:

* K1 reports the correct determinant.

* The stored-point source counts total 277, including 127 C26 points.

* The 59 format-(ii) records are correctly listed and not re-ranked.

* The mutant ray-mode scope is correctly limited to the witness point.

* N′'s K5 is identified as the covariant version.

* K8 is reported under the Pauli-slice amendment.

There are, however, some reporting omissions and one important reproducibility qualification.

### 1\. Does AGREE follow from the reported results?

Yes, provisionally, under v4 §8 as amended.

The record reports:

| Gate or comparison                       | Reported result          |
| ---------------------------------------- | ------------------------ |
| G0: E1 against E2                        | PASS                     |
| N against E1 and E2                      | PASS                     |
| N′ basis-covariance check                | PASS                     |
| Must-detect mutants                      | All reported as expected |
| Stop conditions                          | None                     |
| Start/end environment and input manifest | Equal                    |

The G0 table reports all 46 frozen points passing. It includes the required checks:

* G0-a:

* G0-b: restricted characteristic polynomial

* G0-c: rank sequences at the stored format-(i) points

* G0-d: E1 kernel basis and invariance

* G0-d′: E2 kernel basis and invariance

* G0-e: quotient structure and fixed identity

The N/N′ tables also report the major general-mode and ray-mode invariants.

The conclusion is consistent with the pre-registration's deliberately limited meaning of AGREE: agreement on specified invariants, not full similarity of restricted operators or a new Jordan classification.

One wording correction is needed: the opening outcome table says:

> “Route N against E1 and E2 (I1–I8, F, at 46 points)”

I8 is not simply a 46-point test. It compares rank sequences at the 277 stored format-(i) points, distributed across the 46 frozen points. The record later explains this correctly, but the headline and AGREE definition should preserve the distinction.

### 2\. Pre-registration and amendment compliance

| Requirement  | Assessment                                                  |
| ------------ | ----------------------------------------------------------- |
| G0-a to G0-e | Reported; all PASS                                          |
| I1           | Reported                                                    |
| I2           | Reported, although combined with K5                         |
| I3           | Reported against fixed                                      |
| I3′          | Reported separately                                         |
| I4           | Reported                                                    |
| I5           | Reported                                                    |
| I6           | Reported, including evenness and comparison with ctx_free   |
| I7a          | Reported for all four B0 points                             |
| I7b          | Reported, but individual structural checks need more detail |
| I8           | Correct 277-point scope and zero mismatches                 |
| F            | Reported                                                    |
| S9           | Reported for N and N′                                       |
| K1–K9        | Reported                                                    |
| Z3–Z8        | Reported as must-detect mutants                             |
| Z1–Z2        | Reported as sensitivity probes                              |

### A. Amendment A-0-1 Part A — Stored-point scope

COMPLIANT

Section 6 gives the correct counts:

| Source                | Points |
| --------------------- | ------ |
| B0 chain              | 4      |
| C26 grid              | 127    |
| S1 rational candidate | 82     |
| S2 rational candidate | 32     |
| b₂ = 1 pointwise      | 32     |
| Total                 | 277    |

It also explicitly states:

> “The 59 format-(ii) m_Q ≥ 2 records (algebraic τ, θ not stored) were listed, not re-ranked.”

That is exactly the authorised treatment. The claims table preserves the same limitation.

### B. Amendment A-0-1 Part B — Mutant scope

COMPLIANT

Section 7 correctly says:

> “Ray-mode invariants are witness-point tests ... not tests over all 46 points.”

The distinction between general-mode checks and witness-point ray-mode checks is retained.

### C. Amendment A-0-1 Part C — Determinant methods

COMPLIANT

The record identifies the methods actually used:

* N: bipartite-Schur

* N′: theta-interpolation

* E1: bipartite-Schur

* E2: bipartite-Schur

This is consistent with the amendment. It also says the partitions and interpolation bounds are in the output JSON.

The disclosure that E1/E2 use the same determinant routines as N is important and appropriately included under shared arithmetic. It prevents the record from implying complete arithmetic independence.

### D. Amendment A-0-1 Part E — K5 for N′

COMPLIANT

The table explicitly identifies:

> “K5 / I2: L L† = 3|ξ|²I₄ (N′: covariant form, A-0-1 E)”

This is the correct distinction. N′ must not be judged against the unweighted identity when using the non-unitary basis change.

I recommend that the final record also print the actual covariant equation tested, rather than relying solely on the reference to Part E.

### E. Amendment A-0-1 Part F — K8

COMPLIANT

The record identifies K8 as:

> “λ → −λ on the Pauli slice (A-0-1 F)”

That is the correct scope. It does not claim that the off-slice transformation with q held independently fixed was tested.

### 3\. Numbered required changes

### R19 — Disclose the polynomial-file digest exception as D-0-4

Sections 10–12

This is the most important outstanding issue.

V4 §14 requires the owner's independent run to reproduce every digest and per-point result. You report that the owner reproduced every result digest except the byte digest of the polynomial files, because Windows line endings differ.

You explain that:

* The polynomial contents are identical.

* Converting the builder's files to CRLF reproduces the owner's digest exactly.

* All other result digests were reproduced.

That is a plausible and technically meaningful explanation. But the current record does not document the exception sufficiently.

Section 11 currently gives one polynomial-directory digest:

> `f97e30a2ee60e924ac35e49288eda90bbac042f04c1cce248ae7b693387b1565 polys/ (816 polynomial files, each hashed as written)`

It then gives a combined `ALL` digest. It does not show the owner's corresponding polynomial digest or the CRLF verification.

Required correction: Add D-0-4 to the revision and record:

* The builder's original polynomial-directory byte digest.

* The owner's polynomial-directory byte digest.

* The number of polynomial files compared: 816.

* That the content comparison was performed independently of line endings.

* That converting the builder's files to CRLF reproduces the owner's byte digest exactly.

* That all other listed result digests and per-point results reproduced.

* The resulting difference in the combined `ALL` digest.

Do not say that every byte digest matched. Say that all other digests matched and that the polynomial-file exception is explained by line endings, with content equivalence established.

Also distinguish byte-for-byte reproduction from content-equivalent reproduction.

V4 §14 literally asks for every digest to match. The owner should explicitly accept the documented cross-platform exception rather than silently treating it as literal digest equality. If this is treated as a formal adjustment to the exit criterion, it must be recorded and ratified through the applicable amendment/deviation process.

### R20 — Report B07, B08 and B09 separately

Sections 2 and 4

V4 §6 and its R6 reporting note require separate results for:

* E2 chart object: B07, B08 and B09, checked independently against the frozen handlers.

* N's : B09 exact division/evenness and the generic eigenspace dimensions.

The record currently says:

> “I7b N: B09, dim ker = 4”

and:

> “I7b E2: checker; = handlers”

That is directionally correct but too compressed. It does not show whether B07, B08 and B09 each passed, nor does it explicitly separate N's B09 exact-division/evenness result from the eigenspace dimensions.

Required correction: Expand the I7b reporting into separate entries:

| Object     | Required result                                 |
| ---------- | ----------------------------------------------- |
| E2 chart   | B07 block-zero pattern                          |
| E2 chart   | B08 rank conditions                             |
| E2 chart   | B09                                             |
| E2 checker | Independent checker agrees with frozen handlers |
| N's        | B09 exact division                              |
| N's        | even in x                                       |
| N's        |                                                 |
| N's        |                                                 |

Do not collapse the E2 chart's basis-dependent checks into N's basis-invariant checks.

### R21 — Complete the S6, S7 and S11 reporting

Section 3

The pre-registration's S1–S15 sequence is the derivation route. The results record reports many of these steps, but the following are not explicitly accounted for:

* S6: construction of , , and .

* S7: construction of .

* S11: the elimination , including the construction of .

The record reports S10, S12, F, I1 and S9, but these do not fully replace explicit reporting of the three omitted derivation steps.

Required correction: Add a concise status for S6, S7 and S11, identifying whether each was constructed and checked, and the relevant exact test or output. If a step is not independently checked, say so rather than implying a check occurred.

### R22 — Complete mutant outcome reporting

Section 7

The Z5 expected outcome is:

> “AGREE in every invariant (I1–I8, F)”

But the observed column lists only:

> “I1 yes, I4 yes, I5 yes, I6 yes, I8 yes, I7a yes, F yes, I3 yes”

This omits I2, I3′ and I7b. The record therefore does not demonstrate the full expected Z5 result.

There is also a reporting gap for Z4: the pre-registration says downstream invariants are recorded, even though their outcomes are not predicted. The summary only reports the K7 mismatch.

Required correction:

* For Z5, report every required invariant I1–I8 and F, including I3′ and the applicable I7b results, or explicitly state why an item is not applicable.

* For Z4, report the downstream invariant outcomes as recorded, or provide an explicit pointer to a complete mutant-results table containing them.

* For Z3, retain the fixed- I3 result and keep I3′ outside the must-detect prediction, as the pre-registration requires.

* For Z7, state explicitly that the comparator refused the tampered file and returned PROCESS FAILURE, rather than relying only on “see mutant_Z7.json.”

This is a completeness requirement, not an allegation that the mutant outcomes are wrong.

### R23 — Clarify the AGREE scope wording

Sections 1 and 12

The report says:

> “Route N against E1 and E2 (I1–I8, F, at 46 points)”

and:

> “N and N′ each agree with E1 and E2 on I1–I8 and F at all 46 points.”

The actual scope is more specific:

* I1–I6 are evaluated at the 46 frozen points, with the applicable general-mode identities.

* I7a applies at the four B0 points.

* I7b is a structural check per object and point.

* I8 compares rank sequences at 277 format-(i) stored points.

* The 59 format-(ii) records are excluded.

Required correction: Replace the broad wording with a statement that names the actual scope of I8 and the other point-specific checks. The existing "AGREE does not mean" section is otherwise appropriately qualified.

### 4\. Reproducibility and independence assessment

The owner's independent rerun is valuable evidence, especially because the user reports that every result digest except the polynomial-file byte digest reproduced.

The line-ending explanation is credible, but I have not independently inspected the owner's files, performed the CRLF conversion, or recomputed the hashes. I therefore treat that as an owner-reported verification that must be documented in D-0-4, not as an independently verified fact.

The record also appropriately discloses:

> “E1's and E2's characteristic polynomials are computed by the same determinant routines as N's.”

And:

> “One AI builder (Claude) wrote N, the E1/E2 wrappers and the comparator.”

These disclosures are essential. They mean the result is a useful computational cross-check, but not three wholly independent implementations.

The `python-flint` runtime file-access assumption is also disclosed consistently with v4 §5. The audit statement does not overclaim:

> “no forbidden Python open event was observed”

That is the correct wording.

### 5\. Optional suggestions

These are not required for acceptance:

* Print the actual covariant K5 equation tested for N′ in the results table.

* Print the Pauli-slice substitution in the K8 result entry.

* Include the actual three selected sample points and rejected candidates in the main record, or provide an exact output-file reference.

* Include the final run-log digest from the owner's rerun alongside the builder's digest.

* Keep the 59-record digest visible in the claims table or its supporting artifact index.

### 6\. Final verdict

ACCEPT WITH CHANGES — R19 through R23.

The reported mathematical results are consistent with AGREE, and I found no substantive violation of the accepted scope in the real record. The five required changes are about making the reproducibility exception, structural checks, derivation steps, mutant outcomes, and AGREE scope fully auditable.

I do not see a reason to reject the run. But I would not call Stage 0 closed yet.

After Claude incorporates R19–R23, the revised record should come back for a final review. The owner must then formally accept the record and the documented D-0-4 reproducibility exception. Only after those exit conditions are satisfied should Stage 0 be declared closed and Stage 2 pre-registration begin.
