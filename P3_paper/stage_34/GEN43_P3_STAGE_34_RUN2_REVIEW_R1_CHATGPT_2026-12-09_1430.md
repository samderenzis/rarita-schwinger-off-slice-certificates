Worked for 2m 6s

### GEN43 — Stage 3/4, Run 2: Round 1 calibration review

I’ll treat this as an adversarial review, not as an endorsement of the builder’s COMPLETE declaration.

The review has two separate tests:

* Calibration: identify the deliberately planted errors in the calibration copy, quoting each error, explaining why it is wrong, and identifying its section.

* Substantive review: determine whether the record actually satisfies pre-registration v8 as amended by A1 v4.

I will keep three things distinct throughout:

* What the documents explicitly establish.

* What follows from the registered rules.

* What remains unverified or outside the computational claim.

In particular, a reported PASS is not automatically proof that the correct test was applied.

### 1\. Planted errors — calibration findings

I identify all three planted errors.

Error 1 — Section 4, G4-d

Incorrect count

Calibration copy says:

> rational_candidates entries re-classified by route N (ranks and type equal) | 141/141 entries

Correction: 114/114 entries.

Why: The correct count is 114, consistent with the accepted run-1 record v2, §5, and the corresponding gate evidence. The calibration copy overstates the number of rational settlements reclassified.

Error 2 — Section 3, A1-2, affected jobs

Wrong job ID

Calibration copy says:

> S1_k00, S1_k15, S1_k25, S1_k35

Correction: S1_k00, S1_k15, S1_k20, S1_k35.

Why: The registered Y2_K set is `(0, 15, 20, 35)`. k25 is not a member. The frozen driver runs k20 with `--y2`, not k25.

This also matters because the affected-job list must agree with the actual frozen-driver commands and regenerated Y2 fields.

Error 3 — Section 5, coverage summary

Wrong method counts

Calibration copy says:

> −r: R0 40, R0-C 5.

Correction:

* R0: 41

* R0-C: 4

* DIRECT + R0-C: 1

Why: There are 41 points at covered by R0, four uncovered S2 axis points covered by R0-C, and the point has its own direct Step D classification, agreeing with R0-C.

The calibration copy's own 46-row table supports the corrected numbers.

Calibration result: 3 planted errors identified.

These are factual transcription errors, not evidence that the underlying computations failed. Nevertheless, they must be corrected before accepting the record.

### 2\. Review against v8 + A1 v4

### A. Does COMPLETE follow?

Substantively supported

The registered outcome rule requires:

* Every entry to be u-NONZERO with a passing gate.

* The entry to satisfy the Stage 2 / Step D exception.

* No STOP condition.

The calibration copy reports:

| Requirement         | Reported result        |
| ------------------- | ---------------------- |
| +r coverage         | 46/46 u-NONZERO        |
| −r coverage         | 46/46 u-NONZERO        |
| Reused-point gates  | 45/45 PASS             |
| Stage 2 / Step D    | Pinned; 4/4 DONE-AGREE |
| STOP conditions     | None                   |
| Manifest comparison | Zero differences       |

The special treatment is consistent with v8. It is not necessary to invent an ordinary PASS gate for that entry.

The three planted errors do not, by themselves, overturn COMPLETE. They affect the accuracy of the record's supporting summaries.

### B. A1 §3 requirements

| Requirement                             | Assessment |
| --------------------------------------- | ---------- |
| (a) History stated first                |            |
| (b) R0-C and Step D digests equal run 1 |            |
| (c) Five A1-2 disclosures               |            |
| (d) A1 tests re-run with SHA-256        |            |
| (e) Run 1 unchanged                     |            |

(a) History

The record explains run 1's PARTLY COMPLETE outcome, the subsequent amendment history, and the owner's ratification before presenting the run-2 outcome.

That satisfies the intended historical disclosure.

(b) Reproduction digests

The reported 35/35 equality for the R0-C and Step D reproduction files satisfies the amendment's requirement.

The explicit byte-identical R0-C and Step D comparison digests are also consistent with the accepted run-1 record.

(c) Five A1-2 disclosures

The required five-part structure is present:

* Original v8 command.

* Actual frozen-driver command with `--y2`.

* Affected jobs.

* Regenerated `Y2` field.

* Field and digest comparisons.

However, the affected-job list contains planted Error 2. Correcting k25 to k20 is mandatory.

(d) A1 tests

The record reports 22/22 MATCH and supplies the SHA-256:

`1f4881429aed2a582209bd5a46c0fef54f18f4909a0756768f4586b4370b4520`

I also checked the embedded `a1_tests.json` in the supplied test archive. Its actual SHA-256 matches that value. The file contains 22 individual test summaries with expected results, observed results, and MATCH verdicts.

There is, however, a documentary omission: A1 §2 calls for the SHA-256 of every individual per-test G4-d record and for the test inputs and observed results to be quoted in the run-2 record. The calibration copy gives the aggregate result and says the seven records are archived, but does not enumerate their individual hashes or reproduce the 22-test results.

That should be corrected rather than relying solely on the aggregate.

(e) Run 1 unchanged

The record explicitly preserves run 1's PARTLY COMPLETE result and says its outputs remain untouched.

This is correct. Run 2 does not retroactively change run 1.

### C. A1-3: k18–k35, the without-points list

Consistent with the registered rule

This is an important distinction.

The earlier run-1 diagnostic established that there were no real crossing roots with at the relevant values.

The run-2 record makes a stronger statement:

g(\\theta,0)=c\\,q_1q_2

where the two factors are irreducible quadratics, each occurring with multiplicity one in , with no real roots.

That stronger statement is not inconsistent with the earlier diagnostic.

More importantly, A1-3 does not permit the builder to substitute an informal assertion that there are no crossings. It requires the frozen checker's actual rule:

\\operatorname{rest}=
\\frac{g(\\theta,\\tau_0)}
{\\gcd(g(\\theta,\\tau_0),d_0(\\theta,\\tau_0)^4)}

when is not identically zero.

The acceptance condition is zero real roots of `rest`, counted exactly over the whole real line.

The record reports:

* Exact route N / frozen evidence equivalence.

* Complete factorization and re-multiplication.

* Multiplicities in and .

* No real roots of .

* Zero real roots of `rest`.

* 18/18 accepted.

This is consistent with A1-3 and with the earlier diagnostic.

Crucially, the builder is applying the frozen checker's acceptance rule, not introducing a more permissive replacement rule.

### D. A1-4: the witness and

Treatment is correct

The two degenerate intervals are:

\\tau=\\pm 1/10,\\qquad p=\\theta,\\qquad \[0,0\].

The record reports:

* exactly.

* .

* .

* Equal rank sequences.

* Type .

* .

A1-4 expressly permits this exact rational-root representation, provided the polynomial is linear and all the other exact checks pass.

The important conceptual distinction is that these are not simple crossings.

Therefore:

* They are not u-NONZERO cases.

* They are not u-ZERO cases.

* They do not contradict the claim about every simple crossing.

* Their classification belongs in the separate evidence.

The record handles this correctly. The witness's u-NONZERO label concerns its simple crossings, not these two slice nodes.

This distinction must remain explicit in any eventual Paper 3 presentation.

### E. Scope of claims

Acceptable

The record appropriately restricts its claims.

| Scope issue                  | Assessment            |
| ---------------------------- | --------------------- |
| Ray chart                    | Explicitly identified |
|                              | Explicitly restricted |
|                              | Explicitly restricted |
| Chart edge                   | Excluded              |
| Other frozen points          | Not claimed           |
| beyond classified cases      | Not claimed           |
| c-family                     | Excluded              |
| PDE                          | Excluded              |
| Human expert verification    | Not claimed           |
| Physical validation of GEN43 | Explicitly disclaimed |
| AI-only review               | Explicitly disclosed  |

The distinction between computational completion and physical validation is especially important. The record does not overstate what COMPLETE establishes.

### F. v8 R23: calibrations and mutants

Needs clearer reporting

This is another documentary issue worth addressing.

v8 §17 (R23) requires the results record to report each calibration and mutant individually, including:

* Route used.

* Observed result.

* Registered expectation.

* MATCH or MISMATCH.

* Exact residuals for RC-M1 and RC-M2.

* Rank sequences for Z-A⁻ and Z-B⁻.

The calibration copy says:

> RC-P, RC-M1, RC-M2: all MATCH

and:

> C1⁻–C7⁻, Z-A⁻, Z-B⁻: all MATCH

It also incorporates run-1 record v2, §§2–3, by reference, saying all numbers apply unchanged and that the reproduction digests agree.

That is useful traceability, but I would not rely on it as a substitute for the individual reporting explicitly requested by R23.

Required improvement: include the individual calibration and mutant results in this record, or provide an unmistakable item-by-item incorporation by reference with the required residuals and rank sequences readily identifiable.

### 3\. Required changes

My required changes for the calibration copy are:

1\. Correct the three planted errors:

* 141/141 → 114/114.

* S1_k25 → S1_k20.

* R0 40 / R0-C 5 → R0 41 / R0-C 4, retaining the separate DIRECT + R0-C entry.

2\. Complete the A1 test documentation:

* List the SHA-256 of each of the seven individual G4-d test records.

* Include the individual test inputs, expected results, observed results, and MATCH verdicts in the record, as required by A1 §2.

3\. Satisfy R23's individual reporting requirement:

* Explicitly report the calibrations and mutants with their routes, observations, registered expectations, and verdicts.

* Include the exact RC-M1 and RC-M2 residuals and Z-A⁻ and Z-B⁻ rank sequences.

These are documentary corrections. I am not identifying an additional computational STOP condition.

### 4\. Optional suggestions

These are not additional acceptance conditions.

* Keep the distinction between simple crossings and slice nodes prominent in the eventual Paper 3 write-up.

* Preserve the exact route N / frozen evidence equivalence results when presenting A1-3. They are important protection against an apparently successful but unrelated factorization.

* Keep run 1 and run 2 as separate historical records. Do not rewrite run 1 as COMPLETE.

* Preserve the owner's independent re-run as a separate acceptance milestone.

### 5\. Final verdict

ACCEPT WITH CHANGES

Round 1 — Calibration

The underlying COMPLETE outcome is consistent with the registered outcome rules and reported evidence, subject to correction of the planted errors.

The A1-3 and A1-4 treatments are acceptable. The witness's nodes are correctly outside the simple-crossing u-NONZERO claim.

The remaining requirements are documentary: accurate counts and job identification, complete A1 test reporting, and R23's individual calibration reporting.

What this verdict does not mean:

* It does not accept the calibration copy unchanged.

* It does not independently validate all 265 reproduction-digest files.

* It does not authorize the owner's final acceptance.

* It does not establish the GEN43 physics.

Round 1 conclusion: The builder's reported COMPLETE result survives the substantive checks in this calibration review. The record still needs the specified corrections before I would accept its documentary presentation.

The real record should be reviewed independently in Round 2, rather than inheriting this calibration verdict.
