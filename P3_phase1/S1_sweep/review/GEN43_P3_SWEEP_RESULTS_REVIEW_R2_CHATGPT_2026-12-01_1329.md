# GEN43 S1 results record v2 — Review

**Verdict: NOT YET — two issues need correction or reconciliation.**

This version is substantially improved. The three problems identified in v1 have been addressed, and the expanded D-S4 explanation makes the mathematical argument much clearer.

I do, however, see two remaining issues.

## 1. Errors and inconsistencies

### Issue 1 — §1, Y2: The 0.140 point count changed

Version 1 reported:

| Coupling | Points |
|---|---:|
| 0.100 | 28 |
| 0.130 | 28 |
| 0.140 | 28 |
| 0.170 | 16 |

Version 2 now reports:

| Coupling | Points |
|---|---:|
| 0.100 | 28 |
| 0.130 | 28 |
| 0.140 | 24 |
| 0.170 | 16 |

The record says the results match C26, but the count at 0.140 has changed from the previous record.

**Verdict: NEEDS RECONCILIATION.**

If 24 is correct, identify why the v1 count was wrong and provide the corresponding C26 source evidence. If 28 is correct, restore it.

This is not necessarily a mathematical error, but it is an unexplained change in a regression result.

### Issue 2 — §4, Y3: Ambiguous and contradictory use of COMPLETE

Y3 says:

> L5 is COMPLETE everywhere.

But §2 D-S3 explicitly says that the engine's own `l5.json` status is INCONCLUSIVE at 18 couplings.

The explanation is reasonable: the engine has a quadratic-only branch, while the general \(m_Q\geq2\) treatment settles those cases separately.

The problem is the wording. A reader could reasonably interpret Y3 as claiming that the original engine's L5 status was COMPLETE at every coupling.

**Correction:**

Replace the Y3 explanation with something like:

> The sweep-level L5 candidate-completeness and settlement checks are COMPLETE at all 37 sampled couplings. At 18 couplings, the engine's legacy quadratic-only `l5.json` status is INCONCLUSIVE; those multiple-root cases are separately settled by `sweep_mq2.py`.

That preserves the result without hiding the distinction.

---

## 2. D-S4 — E1 algebraic candidate exclusion

**Verdict: ACCEPTABLE based on the mathematical argument and verification described.**

This is a meaningful improvement over v1.

The argument now has the necessary logical steps:

1. Define \(d\) through the extended-gcd chain.
2. Store the Bézout identity:
   \[
   \sum_{i=0}^{48}u_iP_i=d.
   \]
3. Show that every common root of the \(P_i\) must therefore be a root of \(d\).
4. Establish:
   \[
   d_0(2a_2r^2+a_1)=qd.
   \]
5. Conclude that a common root must satisfy \(d_0=0\) or \(Q'(r)=0\).
6. Use \(g=\widehat Q(r)\) to establish that the latter is a multiple-root case.

The row-0 argument also makes sense: a semisimple simple-root point must satisfy the row-0 conditions, so excluding all such common roots excludes semisimple simple-root points.

The checker reportedly rebuilds the relevant polynomials and verifies both identities exactly.

**One small audit improvement:** Have the evidence explicitly record that \(d\) divides every \(P_i\), if it is being described as the gcd. The Bézout identity is already sufficient for the common-root implication used in this exclusion, but documenting the full gcd verification makes the certificate easier to audit.

I do not see a mathematical blocker in D-S4 from the supplied explanation.

---

## 3. D-S1, D-S2, D-S3 and D-S5

| Deviation | Verdict | Reason |
|---|---|---|
| D-S1 | ACCEPT | Expected-\(w\) checking and read-back address the wrong-parameter problem. |
| D-S2 | ACCEPT | G1–G4 audit is retained. |
| D-S3 | ACCEPT WITH CLARIFICATION | General \(m_Q\geq2\) treatment settles the cases that the original engine marks inconclusive. The disclosure is important and should remain. |
| D-S5 | ACCEPT | Exact checking for the absence of real crossing roots is appropriate. |

D-S3 is especially important. The record should continue distinguishing the engine's individual status from the overall sweep's status.

---

## 4. Y3 and Y4

### Y3 — Supported, with the wording correction

The reported evidence supports the prediction at all 37 sampled couplings, provided the sweep-level candidate-completeness checks and settlements are valid.

The result is:

\[
\boxed{\text{Every classified simple-root crossing is }J_2\oplus3J_1.}
\]

No semisimple simple-root point was found.

### Y4 — Supported at the sampled couplings

The record reports 25 couplings with off-slice \(m_Q\geq2\) points:

- 24 ordinary grid couplings.
- The witness coupling.

All reported off-slice multiple-root points have:

\[
\boxed{J_3\oplus3J_1.}
\]

No other type or \(m_Q\geq3\) point was found.

The wording correctly limits this to the sampled couplings.

---

## 5. Y5, Y6 and the brackets

**Y5: FIXED.**

The bracket is now correctly stated as:

\[
(0.122,\ 0.124).
\]

**Y6: ACCEPT.**

The reported brackets are consistent with the table:

- Appearance: \((0.126,0.128)\)
- Disappearance: \((0.162,0.164)\)

The record also correctly states that the exact transition mechanisms have not been computed.

The warning that additional changes could occur between sampled values is appropriate.

---

## 6. The v1 corrections

| Previous issue | v2 status |
|---|---|
| Incorrect Y5 bracket | FIXED |
| Contradictory omitted-row description | FIXED |
| Unsupported continuous-interval claim | FIXED |
| D-S4 insufficient explanation | FIXED, subject to certificate audit |

The omitted-row arithmetic also checks out:

\[
12+9+1+4+11=37.
\]

The 37-coupling accounting is internally consistent.

---

## 7. Overclaim check

The corrected §5 is much better.

It now explicitly limits the findings to the 37 sampled couplings.

It does not claim to establish:

- Strong hyperbolicity.
- The Main Theorem off the slice.
- Causality or signal speeds.
- Results for other \(m,b_1,b_2\), or coupling structures.
- Porrati–Rahman or KMNS.
- The full 16×16 operator.
- Exact transition locations or behavior between grid points.

**No additional overclaim identified in the revised scope section.**

---

# Final review decision

| Review item | Result |
|---|---|
| D-S4 mathematical logic | ACCEPT |
| D-S1, D-S2, D-S3, D-S5 | ACCEPT |
| Y3 | ACCEPT with wording correction |
| Y4 | ACCEPT |
| Y5 | ACCEPT |
| Y6 | ACCEPT |
| Scope limitations | ACCEPT |
| Y2 count at 0.140 | NEEDS RECONCILIATION |
| Y3 L5 status wording | NEEDS FIX |

## Verdict: NOT YET

I would ask Claude to make just two changes:

1. Reconcile the 0.140 Y2 count against the original C26 evidence.
2. Clarify the distinction between the engine's INCONCLUSIVE `l5.json` status and the sweep-level COMPLETE status.

**One final distinction:** Sam's PC rerun is still pending in this record. This review evaluates the supplied mathematical explanation and reported results; it does not independently verify the ZIP files, hashes, or computations.

Once those two points are resolved, I would be comfortable moving to a final acceptance review.