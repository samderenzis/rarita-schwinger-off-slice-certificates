# Fresh review: Stage 3/4 pre-registration v7

**Overall verdict: ACCEPT WITH CHANGES.**

V7 incorporates R20–R22 correctly. I find no new mathematical defect in the reflection argument, and the three changes close the specific gaps identified in the v6 review.

There is one remaining reporting requirement I would add before unconditional acceptance.

## 1. Round 5 issues: R14–R19

| Issue | Status | Assessment |
|---|---|---|
| R14 — Regenerated evidence bound to original results | **RESOLVED** | Regenerated digests and substantive result fields must match the pinned originals. |
| R15 — E1 factor matching | **RESOLVED** | Canonical full-factor matching is preferred; the fallback is constrained by degree, prefix and root intervals. |
| R16 — Algebraic root linked to crossing | **RESOLVED** | Exact divisibility and nonvanishing checks connect the isolated algebraic root to the crossing. |
| R17 — Rational-candidate reconciliation | **RESOLVED** | Two-way reconciliation and a crossing-root-to-entry bijection are required. |
| R18 — Reproduction command and environment | **RESOLVED** | The effective commands, runner identities and relevant package versions are specified. |
| R19 — Ambiguous E1 matches | **RESOLVED** | Exactly one match is required; zero or multiple matches produce INCONCLUSIVE. |

These are resolved at the pre-registration level. Their successful execution still has to be demonstrated.

## 2. Round 6 issues: R20–R22

| Issue | Status | Assessment |
|---|---|---|
| R20 — `l5_candidates_E1` reconciliation | **RESOLVED** | V7 specifies shared-field equality, unique matching, two-way reconciliation and canonical full-factor equality where available. |
| R21 — Rational-settlement multiplicity | **RESOLVED** | Distinct rational τ records and the required bijections prevent set equality from hiding duplicate or missing records. |
| R22 — R0-C proof dependencies | **RESOLVED** | The seven links must be reported separately with supporting residuals or certificates. |

The R20 change is particularly useful: it no longer leaves the E1-list comparison dependent on an undefined matching convention.

The R21 change also closes the multiplicity gap. It distinguishes the rational τ records from the potentially multiple crossing roots associated with each τ.

The R22 change improves auditability without expanding the mathematical scope.

## 3. New issue

### R23 — Require explicit calibration results in the final results record

**Location:** §§6–8, particularly §8, “Review and closure.”

V7 specifies the calibrations and STOP conditions, but it does not explicitly require the results record to preserve the observed outcome of every individual calibration and mutant.

The earlier review identified this as a reservation: the registered expected answers do not demonstrate that the implementation actually exercises and detects the intended cases.

**Required change:** Add an explicit results-record requirement covering:

- RC-P: the observed positive-control result.
- RC-M1 and RC-M2: the actual failed identity and exact nonzero residual.
- C1⁻–C7⁻: the observed result for each calibration.
- Z-A⁻ and Z-B⁻: the actual generic rank-sequence differences.
- The route used for each test and whether its observed result matched the registered expectation.

A failed calibration must remain a STOP, not be summarized away as a general calibration failure.

This is a reporting and traceability requirement. It does not require new parameter points, new machinery or a broader research scope.

## 4. Final assessment

| Area | Assessment |
|---|---|
| R0-C mathematical argument | ACCEPT |
| N proof / E1 corroboration distinction | ACCEPT |
| Four-point fallback | ACCEPT |
| Direct −r check at b₂ = 1 | ACCEPT |
| Reuse and certificate verification | ACCEPT |
| Rational and E1 reconciliation | ACCEPT |
| Calibration design | ACCEPT WITH RESERVATION |
| Budget and timeout rules | ACCEPT |
| Reporting and traceability | ACCEPT WITH R23 |

## VERDICT: ACCEPT WITH CHANGES

**Only R23 remains.**

I do not recommend reopening R14–R22, expanding the frozen point set, or building the direct −r fallback unconditionally.

Once R23 is incorporated, I would be prepared to give the pre-registration an unconditional **ACCEPT**, subject to the owner's separate execution authorisation.

**Execution remains NOT AUTHORISED.** This review assesses the written protocol only; I have not run the jobs, inspected the underlying certificates or independently verified the computational results.