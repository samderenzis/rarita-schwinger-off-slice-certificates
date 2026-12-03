## Critical referee review — v1.1

The second version is substantially better. It corrects the planted algebra error, withdraws the false Jordan conclusion, supplies the deviation log, and provides stronger checker evidence. I would not reject the computational outcome outright, but there are still qualifications to the claim of strict preregistration compliance.

### 1. Errors and inconsistencies

**A. Stale deviation metadata.**

The v1.1 header still says:

> “Deviations and interpretations are in `DEVIATIONS_S3.md` (D-S3-1 to D-S3-6, I-1 to I-3).”

That is outdated. I-3 has become D-S3-7, and I-1 has been replaced by A-1. The document should identify the actual revised log and amendment set. This is a documentation error, not a mathematical one.

**B. The all-\(c\) statement is insufficiently qualified in §1.**

The record says:

> “A divergence operator \(\hat Y\) of the frozen form exists only at \(c=-1/3\).”

That is stronger than the registered grid result. The report later correctly labels the all-\(c\) obstruction as outside registered scope in §6, but the opening summary should carry that qualification too. Otherwise a reader may mistake an extrapolation from the symbolic calculation for a registered result.

**C. X4 is now handled correctly.**

The earlier false claim that the Jordan defect persists at all new values has been removed. The revised statements are:

> “X4 and X5 have no data.”

and:

> “X4 | not evaluated: no new c is COMPLETE.”

These are consistent with the results table and v9 §5. No new value is COMPLETE, and the Jordan question was not evaluated. Importantly, NOT APPLICABLE is not evidence that the Jordan defect persists, disappears, or has any particular structure.

I find no contradiction between §§1, 4, 5 and 6 on this point in v1.1. Pasted text(1).txt

### 2. Amendment A-1 (§4.1)

**Mathematically, A-1 is reasonable. Procedurally, it is post-hoc.**

V9 already provides a no-solution route for a grid value: if the direct system has no solution, conditions (i)–(iv) determine whether NOT APPLICABLE is justified. Requiring 2(b) to pass when there is no derived operator to compare against would make that route logically impossible.

A-1 makes explicit a sensible distinction:

- If a derived solution exists, compare it with the proposed operator.
- If no derived solution exists, the comparison is not evaluable; use the no-solution route.

That is a coherent reading of the intended procedure. Extending it to the symbolic \(K(c)\) case is also reasonable, since v9 did not explicitly anticipate an empty generic solution space.

However, A-1 was approved after the results were seen. It therefore cannot be described as part of the original preregistration. It changes the operational interpretation of 2(b) and 2(c), particularly the boundary between a STOP and a no-solution outcome.

I accept it as a **disclosed post-hoc amendment**, not as proof that the original procedure was followed without modification.

### 3. Outcome handling

**On the evidence reported, the eight NOT APPLICABLE classifications satisfy the amended no-solution route.**

| Requirement | Assessment |
|---|---|
| (i) Symbolic/direct comparison | Pass reported: symbolic solve valid at each new grid value and both solution spaces empty. |
| (ii) Direct exact solve | Pass reported: direct exact solve in \(K\) decides. |
| (iii) Inconsistency certificate | Pass reported: \(yM=0\), \(yb\ne0\), with support 4. |
| (iv) Implementation-error exclusion | Pass reported: \(-1/3\) regression contains frozen \(Y\); P-M1–P-M8 caught. |
| Independent checker | Strengthened by A-S3-1: exact row equality on the chart for all nine grid values and certificate re-verification on the checker's rows. |

A-S3-1 is particularly important. The earlier two-point checker evidence was not enough to establish the required independent reconstruction. The reported symbolic audit addresses that concern by demonstrating identity on the chart rather than agreement at selected points.

I would still describe these as **reported computational checks**, not independently verified by this review: I cannot rerun the code or inspect the audit artifacts themselves. But the record now describes the required evidence much more convincingly. 

### 4. Scope and labels

**All-\(c\) obstruction:** Correctly labelled in §6 as an exact observation outside the registered claim scope. It is not one of v9's registered grid conclusions. The residual is now internally consistent:

\[
r(c)=-12i\sqrt3(c+1/3).
\]

The all-\(c\) conclusion should remain explicitly qualified in §1 as well.

**C19 \(l_5\):** Correctly labelled as an observation, with no derivation claimed linking it to the divergence identity. The shared factor is interesting, but does not establish a mathematical connection.

**Structure data:** Correctly presented as information at NOT APPLICABLE values. The report says the structure has the same shape, the \(g_c\) values differ, and the C26 method is not applied. This is compatible with reporting the §2.3 structural recomputation without pretending that X4 or X5 was evaluated.

One wording precaution: “SAME” in the table should continue to mean the reported factorisation shape, not that the Jordan structure is known to be the same.

### 5. Deviations

My assessment of the revised log is:

- **D-S3-1 — runtime model installation:** Acceptable as a disclosed implementation deviation, provided the regression and independent checker genuinely validate the installed model rather than merely repeating its assumptions.
- **D-S3-2 — certificate guard:** Acceptable. It enforces the registered prohibition on loading pinned certificates away from \(-1/3\).
- **D-S3-3 — `--c` option:** Acceptable implementation change, with the S1 compatibility and regression checks reported.
- **D-S3-4 — guarded APPLICABLE branch:** A material deviation. V9 specified a complete APPLICABLE branch; the implementation instead stops if that branch is reached. The fact that it was never reached means it does not invalidate the eight reported NOT APPLICABLE outcomes, but the registered conditional workflow was not fully implemented.
- **D-S3-5 — zero test:** Acceptable on the stated evidence. The report says the coefficients reduce to constants, making the chart-polynomial test equivalent for this run.
- **D-S3-6 — structure reporting at NOT APPLICABLE values:** Acceptable. It preserves useful §2.3 information without assigning a Jordan outcome.
- **D-S3-7 — order of work:** Properly disclosed and reclassified. Computing solvability at three grid values before S3-0 violates the registered order. The fact that no Jordan, L5, or structure quantities were computed early limits the consequence, but does not erase the deviation.

The two builder STOPs are also adequately disclosed as command-line/driver mistakes, rather than mathematical failures. The final clean run is the relevant run, although the STOP records should remain in the audit trail.

Overall, the deviations are acceptable as disclosed deviations for assessing this run. They do mean the work should not be described as having followed every detail of v9 unchanged.

### 6. §8 — next steps

**Yes. The narrowed reading is fair.**

The registered C26 procedure depends on the frozen-form divergence identity. At the eight new grid values, the reported no-solution certificates establish that no constant-matrix operator of that form exists.

Consequently, S3 cannot answer its registered Jordan question at those values through that procedure.

The report correctly avoids claiming that:

- the model is inconsistent;
- no other divergence operator can exist;
- the Jordan defect persists or disappears;
- no other method could answer the Jordan question.

A different family or method would require its own derivation and preregistration. That is a fair conclusion, not an overstatement.

---

### Verdict

**ACCEPT WITH FIXES**

1. Correct the stale deviation/interpretation references in the v1.1 header.
2. Qualify the all-\(c\) statement in §1 as an observation outside the registered grid claims.
3. Retain the explicit post-hoc status of A-1 and the fact that D-S3-4 and D-S3-7 are deviations—not preregistered procedure.
4. Keep X4 and X5 explicitly **not evaluated**. Do not infer any Jordan result from NOT APPLICABLE or from the structure observations.

With those changes, I consider v1.1 a defensible results record, subject to the stated limitation that this is an AI-only review and the owner's independent rerun remains outstanding.