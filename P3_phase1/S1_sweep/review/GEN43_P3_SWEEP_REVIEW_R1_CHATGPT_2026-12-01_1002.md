# GEN43 sweep pre-registration v1 review

## 1. Scope — **OK, with a clarification**

Restricting v1 to S1 is the right decision. It keeps the sweep within the mathematical machinery already developed and reviewed for C26.

The roadmap is also sensible:

- **S2:** Correctly requires re-deriving and validating the model at new background parameters.
- **S3:** Correctly requires parameterizing the cure coefficient rather than assuming the existing hard-coded value covers the family.
- **S4:** The restriction is justified. If the Porrati–Rahman model requires an all-orders \(G(F),T(F)\) completion, the current GEN43 model, which is linear in \(F\), cannot represent it as written. KMNS also needs its mapping derivation before comparison.
- **S5:** Correctly classified as numerical illustration, not evidence about the PDE.

One wording adjustment: say Porrati–Rahman **cannot be represented within the current GEN43 model as presently formulated**. That is more precise than implying it could never be represented.

## 2. Grid — **OK for S1; limited for locating transitions**

The 36 rational couplings plus the witness make a reasonable, fixed grid.

It is particularly useful for:
- Checking the four C26 couplings again.
- Testing whether the witness results generalize.
- Looking for changes in Jordan structure across sampled couplings.

However, the grid does **not** establish what happens between sampled couplings. Two changes could occur between adjacent grid points and go undetected.

That is acceptable if Y5 and Y6 are explicitly limited to exact results at sampled couplings and brackets around *observed* changes.

I would not call this grid sufficient to locate every exceptional coupling.

Also clarify the notation: write \(w_k=\mu_k^2\), and distinguish the rational witness value \(w_w=823/47648\) from the irrational \(\mu_w\).

## 3. Calibration — **FIX**

The calibration plan is directionally good, but I would strengthen two details.

**First: resolve the 13/14 statement.**

You report 13/14 planted bugs caught, with M3 described as equivalent and M3b caught. If one mutant is genuinely equivalent to another, say explicitly that there are 13 applicable, distinct mutants and all 13 are caught. Otherwise, explain the uncaught mutant.

Do not describe calibration as a full pass while leaving that ambiguous.

**Second: strengthen S-M1.**

A job hash based on the intended coupling does not, by itself, prove the computation actually used that coupling.

Require the output to record the actual \(w\) used, and verify that it matches the job's expected \(w\). The cache should bind the result to that value as well.

The other sweep-layer tests are reasonable, provided the independent candidate check verifies that every generated candidate is accounted for—not merely that the final summary looks consistent.

## 4. Expectations Y1–Y6 — **Mostly OK**

| ID | Assessment | Reason |
|---|---|---|
| Y1 | **OK — regression** | Already known from C26; this is a reproducibility requirement, not a new prediction. |
| Y2 | **OK — regression** | Also already known from C26. It checks consistency between the old results and the sweep. |
| Y3 | **OK — genuine prediction** | Could fail. A semisimple simple-root point would be an important finding. |
| Y4 | **OK — genuine prediction** | Could fail. Other Jordan structures or higher multiplicities would be meaningful discoveries. |
| Y5 | **OK — no prediction** | The number and locations of multiple-root points across coupling are not established. |
| Y6 | **OK — no prediction** | The behavior of the Pauli-slice node at other couplings is not established. |

I agree with having no prediction for Y5 and Y6. It is better to leave those questions open than manufacture expectations from one witness coupling.

One improvement: explicitly state that Y1 and Y2 are **known regression checks**, not discoveries or independent predictions.

## 5. Labels — **FIX**

The principle is right: exact statements at the 37 sampled couplings do not automatically become exact statements over the continuous coupling interval.

The Addendum A wording should now be updated in §6 to the settled label:

> **EXACT-GEN; candidate completeness independently confirmed by two exact implementations using different methods, and settlement certificates independently verified (EXACT-X on the same stated mathematical model).**

The owner rerun matching all three digests supports closing that outstanding confirmation.

For Y5 and Y6, exact counts at each sampled coupling are appropriate. Exceptional coupling locations should be reported as brackets unless a separate exact-location calculation is performed.

Make clear that these are brackets around **observed transitions**, not proof that every possible transition has been found.

## 6. Other over-claims or under-tests

Three additional points:

1. **Irreducibility at every coupling:** The pre-registration should make clear that this is checked independently at each \(w\), not inferred from the witness result.
2. **NUM corroboration:** Keep the 90-digit slopes explicitly secondary. They do not establish the Jordan classification; the exact rank sequence and L3b do.
3. **INCONCLUSIVE handling:** Good that inconclusive couplings are retained rather than dropped. The final summary should distinguish COMPLETE, INCONCLUSIVE, and ERROR clearly.

---

# 7. Verdict: **GO WITH FIXES**

I support proceeding with the S1 sweep after these pre-registration clarifications:

1. Resolve the 13/14 calibration-mutant accounting.
2. Make S-M1 verify the actual coupling used, not just the intended job hash.
3. Clarify that Y5/Y6 brackets cover observed changes only.
4. Update §6 with the settled Addendum A label.
5. Clarify the \(w=\mu^2\) notation and identify Y1/Y2 as regression checks.

**Bottom line:** This is a well-contained next step. It tests whether the C26 mathematical structure persists across a predetermined coupling grid without pretending to answer questions that the current model cannot yet address.

This is approval of the pre-registration plan after the listed fixes—not authorization to run it. Sam's explicit acceptance remains the trigger for computation.