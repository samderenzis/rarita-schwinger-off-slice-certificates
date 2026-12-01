# GEN43 S1 results record v1 — Calibration review

**Verdict: NOT YET.**

I found **three definite errors or inconsistencies**, plus one item in D-S4 that needs a clearer mathematical certificate before I can approve it. The overall results may be sound, but the record as pasted is not ready to accept.

## 1. Errors found

### Error 1 — §4, Y5: Incorrect transition bracket

The record says:

> One observed change, bracketed in (0.124, 0.126).

But the table and summary say:
- No off-slice points at \(\mu \leq 0.122\).
- Eight off-slice points at \(\mu \geq 0.124\).

Therefore, the observed change is bracketed by:

\[
\boxed{(0.122,\ 0.124)}
\]

**Correction:** Change the Y5 bracket from `(0.124, 0.126)` to `(0.122, 0.124)`.

### Error 2 — §3, Rows left out: Contradicts the table

The record says:

> Every coupling from 0.134 to 0.158 has the same counts and types as its neighbours.

But the table explicitly includes:
- \(\mu=0.140\)
- \(\mu=0.150\)

Those cannot simultaneously be rows left out.

**Correction:** Specify the omitted ranges as:

- 0.134–0.138
- 0.142–0.148
- 0.152–0.158

That accounts for the 11 omitted grid couplings without contradicting the displayed rows.

### Error 3 — §5: Unsupported claim about the entire interval

The record says:

> Shown for every μ in [0.100, 0.170], because the grid is fine enough to rule out changes between sampled couplings.

This is a serious overclaim.

The pre-registration explicitly limited conclusions to the 37 sampled couplings. It also acknowledged that changes between grid points could occur and that two changes could cancel inside a bracket.

A grid, even a fairly dense one, does not rule out changes between its points.

**Correction:** Replace the claim with:

> Shown at all 37 sampled couplings in [0.100, 0.170]. No conclusion is established for unsampled coupling values.

This correction is essential.

---

## 2. D-S4 — E1 algebraic candidate exclusion

**Verdict: FIX — the mathematical idea is sound, but the certificate description needs clarification.**

The proposed reasoning can work:

1. A semisimple simple-root point must satisfy the relevant row conditions.
2. Therefore, its \(\theta\) must be a common root of \(g\) and those conditions.
3. If every such common root also satisfies
   \[
   d_0 Q'(r)=0,
   \]
   then it cannot be a simple-root point in the domain \(d_0\ne0\).

That is a valid exclusion argument.

However, the stated certificate

\[
d_0Q'(r)=q\,d
\]

does not, by itself, tell me why every common root must be a root of \(d\).

The record needs to define \(d\) explicitly and establish that it captures all common roots of \(g\) and the row-0 conditions over the stated number field.

**Required clarification:**
- Define \(d\) and how it is constructed.
- Show that every common root is a root of \(d\).
- Show the polynomial identity is exact in the stated quotient ring.
- Explain how the checker verifies those facts.

If \(d\) is the appropriate common gcd and the identity is verified as described, the exclusion logic is sound. I am not saying D-S4 is mathematically wrong; I am saying the pasted record does not yet provide enough detail to independently validate it.

---

## 3. D-S1, D-S2, D-S3 and D-S5

| Deviation | Verdict | Assessment |
|---|---|---|
| D-S1 | ACCEPTABLE | Expected-\(w\) checking and read-back address the wrong-parameter risk. |
| D-S2 | ACCEPTABLE | The generation audit retains the G1–G4 requirements. |
| D-S3 | ACCEPTABLE WITH CONDITION | Marking repeated roots or zero divisors UNSETTLED is safer than crashing, provided the general \(m_Q\geq2\) procedure genuinely settles them before COMPLETE. |
| D-S5 | ACCEPTABLE | Recording rational candidates with no real crossing root is reasonable if the exact checker verifies the stated exclusion. |

I do not see an obvious weakening of the pre-registered checks in these four deviations from the descriptions provided.

---

## 4. Y3 and Y4

**Y3: Supported at the 37 sampled couplings, conditionally on the completeness checks.**

The record reports:
- All 37 couplings COMPLETE.
- L5 candidate completeness checks passed.
- No simple-root point was classified as semisimple.
- Every classified simple-root point had \(J_2\oplus3J_1\).

That supports the stated sampled-grid result, assuming D-S4 is valid wherever it is used.

**Y4: Supported at the 25 sampled couplings where off-slice \(m_Q\geq2\) points were found.**

The record reports:
- 24 grid couplings plus the witness.
- Eight off-slice points at each of those couplings.
- All classified as \(J_3\oplus3J_1\).
- No other type and no \(m_Q\geq3\) point found.

The wording should continue to say **sampled couplings**. It must not imply that all possible coupling values have been covered.

---

## 5. Y5, Y6, brackets and mechanisms

**Y5:** The bracket is wrong, as described in Error 1.

**Y6:** The two brackets are consistent with the reported observations:

- First appearance: \((0.126,0.128)\)
- Disappearance: \((0.162,0.164)\)

The record correctly says these are observed changes, not exact transition locations.

The mechanism disclaimer is also appropriate. It does not claim to have established whether points leave the domain, meet \(d_0=0\), or pass through another exceptional condition.

---

## 6. Overclaim check

| Subject | Assessment |
|---|---|
| Strong hyperbolicity | Correctly excluded |
| Main Theorem off the slice | Correctly left as a hypothesis |
| Causality and signal speeds | Correctly excluded |
| Couplings between grid points | Correctly excluded elsewhere, but contradicted by §5 |
| Other \(m,b_1,b_2,c\) parameters | Correctly excluded |
| Porrati–Rahman and KMNS | Correctly excluded |
| Full 16×16 operator | Correctly excluded |

The main overclaim is the statement that the grid rules out changes between sampled couplings. Remove it.

---

## 7. Final verdict

### NOT YET — three corrections and one mathematical clarification required.

| Item | Status |
|---|---|
| Y5 bracket | FIX |
| Omitted-row description | FIX |
| §5 continuous-interval claim | FIX |
| D-S4 certificate explanation | NEEDS CLARIFICATION |
| D-S1, D-S2, D-S3, D-S5 | ACCEPTABLE |
| Y3 | Supported at sampled couplings, conditional on D-S4 |
| Y4 | Supported at sampled couplings |
| Scope limitations | Mostly correct |

### What should happen next

Have Claude revise the results record without changing the underlying computations:

1. Correct the Y5 bracket.
2. Correct the omitted-row ranges.
3. Remove the unsupported continuous-interval claim.
4. Expand the D-S4 explanation and its exact certificate verification.
5. Recheck the summary and table for consistency.

**One important distinction:** I reviewed the pasted results record, not the runner ZIP, output ZIP, or the actual certificate files. I have not independently rerun the calculations. Sam's separate PC rerun is also still listed as pending in this record.

Once the corrections are supplied, the next review can determine whether the results record is ready for acceptance.