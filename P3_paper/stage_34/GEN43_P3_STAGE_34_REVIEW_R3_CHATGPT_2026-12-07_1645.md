# Stage 3/4 — Review round 3

## 1. R9 status: RESOLVED

Version 3 addresses the specific R9 requirement.

G3 now:
- identifies the shared S1/S2 `result.json` schema;
- makes every listed field mandatory;
- specifies the required passing value for each field;
- explicitly treats missing or failing fields as INCONCLUSIVE;
- explains why `l5_status_engine` need not be COMPLETE when candidates are handed to E1 settlement;
- identifies the witness's C26 evidence link and requires the relevant C26 files to be pinned.

That resolves the missing-field ambiguity raised in round 2. It does not, by itself, establish that the underlying search is exhaustive; I address that separately below.

## 2. New issues

### R10 — G3 still needs to validate the actual exhaustive-search evidence

**Severity: substantive; changes required.**

G3 now checks that:
- candidate generation passed;
- the independent L5 checker passed;
- there are no unsettled candidates;
- listed candidates have a nonempty `settled_by`;
- rational simple-crossing candidates have the required Jordan type.

Those are useful gates, but the stated checks do not fully specify what makes the candidate set exhaustive or what constitutes a valid settlement.

In particular:

1. A nonempty `settled_by` establishes that a candidate has a settlement reference, not that the settlement proves it is J₂⊕3J₁.
2. The requirements do not explicitly establish that every candidate in `candidates` and `l5_candidates_E1` is accounted for in the final classification, including candidates that are not rational.
3. `status_L5="COMPLETE"` and `l5check_pass=true` are status fields. The preregistration should say which exact evidence in the pinned L5 files certifies the exhaustive elimination and independent checking, rather than relying on those flags alone.

**Required change:** Specify the certificate-level checks Step S must perform. At minimum, require every candidate to have a verifiable settlement reference and a certified outcome; require the candidate lists and settlement records to reconcile completely; and require the pinned L5 evidence to establish that the elimination covers the entire admissible real crossing curve. A missing or unverifiable certificate must produce INCONCLUSIVE.

This is not a request to invent new fields without checking the actual schema. The builder should map the required checks to the real `l5.json`, `l5_evidence.json`, and `gen_audit.json` structures.

### R11 — G1's “every file” wording conflicts with its file list

**Severity: clarification required.**

G1 says every file in the source job folder is pinned, but then lists three files for S1/S2 and four for C26. It is unclear whether those are the complete contents of the relevant folders or merely the files selected for pinning.

**Required change:** Either state that these are the complete, exhaustive file lists, or change the wording to say that these specified evidence files are pinned. If other files are necessary to validate the result, they must also be pinned.

This matters because the reuse decision depends on the integrity and provenance of the source evidence.

### R12 — Step D timeout needs an explicit distinction between the result and the cross-check

**Severity: clarification required.**

Section 8 allows the b₂ = 1 result to rest on R0-C alone if a Step D route times out and R0-C is PROVED. That is logically reasonable: the reflection proof can establish the result independently.

But the table and results record should distinguish:
- the **−r classification**, derived through R0-C; and
- the **Step D direct cross-check**, which was attempted but remains unresolved.

A timeout must not be reported as successful direct verification or as agreement between E2 and N.

**Required change:** Require the results table to record the Step D route status separately from the classification method. If R0-C is PROVED, the classification may remain supported by R0-C, but the direct cross-check must be marked TIMEOUT/UNRESOLVED.

## 3. Review of the main mathematical and procedural choices

| Question | Assessment |
|---|---|
| Q1 — R0-C adequacy | **Yes, conditionally.** The stated N symbolic identities and the kernel-restriction argument provide a plausible general proof of D2; combined with D1, they imply D3. E1 is corroboration at the frozen values, not a second general proof. |
| Q2 — fallback | **Yes.** The four uncovered points must remain INCONCLUSIVE and the stage PARTLY COMPLETE if R0-C fails. This does not meet the plan's minimum two-branch finish line. |
| Q3 — Step D | **Yes.** Retain it as an independent cross-check even if R0-C passes. |
| Q4 — calibrations and mutants | **Reasonable as a preregistered minimum**, subject to reproducing their exact expected results and ensuring the calibration actually exercises the relevant −r code paths. |
| Q5 — u-NONZERO reuse | **Conditionally yes.** No u=0 candidate is not sufficient by itself. The complete exhaustive-search and certificate checks in R10 must pass. |

### Mathematical checks

The R0-C derivation is internally coherent as written, conditional on the stated identities and supporting rank/kernel facts:

- Homogeneity gives \(L(-\xi)=-L(\xi)\), so the two kernels coincide.
- The L identity and invertibility of \(S_\pi\) show that \(\hat S\) preserves that kernel.
- The P identity induces the similarity on the restricted 12-dimensional space.
- D1 then makes the operator at \(-\xi\) equal to the negative of the operator at \(\xi\).
- Similarity to the negative operator gives equality of the Jordan types at \(+r\) and \(-r\).

The Z-A⁻ correction is also algebraically correct:
\[
-r-\frac{\tau}{7}=r
\quad\Longrightarrow\quad
14\tau^2+\tau+14=0,
\]
whose discriminant is \(-783\). There is no real solution.

The ray-chart formula \(r=1+\tau^2\) is consistent with the stated chart. The boundary exclusion and the distinction between simple and multiple crossings are also appropriately retained.

## 4. Verdict: ACCEPT WITH CHANGES

Version 3 resolves R9 and is materially improved. I do **not** recommend REJECT: the overall scope, fallback, reflection strategy, and independent Step D check are reasonable.

I cannot give an unconditional ACCEPT while R10 remains open. The central u-NONZERO claim requires more than checking that status flags have passing values: the actual evidence must establish exhaustive candidate coverage and certified settlement. R11 and R12 are smaller but worthwhile traceability clarifications.

**Required before acceptance:**
1. Resolve R10 by specifying the certificate-level exhaustive-search and candidate-set reconciliation checks.
2. Resolve R11 by making G1's pinning scope unambiguous.
3. Resolve R12 by separating the Step D cross-check status from the classification result when a route times out.

**Execution status:** This is a text-only AI review. Nothing has been run, no hashes or source files have been independently verified, and this review does not authorise execution. The preregistration should remain **NOT AUTHORISED** until the changes are made, reviewed, and the owner separately gives the go-ahead.