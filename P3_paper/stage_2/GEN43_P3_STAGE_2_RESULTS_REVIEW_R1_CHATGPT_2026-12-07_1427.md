# Verdict: **REJECT — calibration copy**

I found **three definite planted errors**. I also found two issues in the overall record that need attention before a real Stage 2 results record can be accepted.

The central interior classification is internally consistent: the four lines have no reported exceptional points in \((-1,1)\), and the stated generic data give \(J_2\oplus3J_1\) throughout that open domain. However, the calibration failure is a registered stop condition under pre-registration v4 §6. Therefore, the record cannot claim an accepted **CLASSIFIED** outcome as written.

## 1. Planted errors

### Error 1 — C2 has the wrong Jordan type

**Section 3, Calibration table:**

> “C2 | J₂⊕3J₁ (5) | −2/5, **J₃⊕2J₁, 6**”

This is incorrect.

The C2 construction in pre-registration v4 §5 is a 3×3 block plus three 1×1 blocks at \(r\). At \(\tau=-2/5\), the 3×3 block becomes \(J_3\). The three additional singleton blocks remain.

The correct result is:

\[
\boxed{J_3\oplus3J_1}
\]

Its dimension and algebraic multiplicity are both six. \(J_3\oplus2J_1\) has dimension five, so it cannot be the stated six-dimensional \(r\)-eigenspace.

**Why it matters:** This is a must-detect calibration. Pre-registration v4 §6 says a wrongly answered calibration family is a STOP condition. The table's final “yes” is consequently false.

### Error 2 — C7 gives the wrong expression for its selected-embedding root

**Section 3, Calibration table:**

> “the zero is at \(\tau_0=(-\sqrt3-1)/2\approx-1.366\), outside”

The stated approximation does not agree with the specified embedding.

The record says that \(\sqrt3\) is the root of \(\theta^2-3\) in \([-2,-1]\). Under that embedding, \(\sqrt3\approx-1.732\), so

\[
\frac{-\sqrt3-1}{2}\approx+0.366,
\]

not \(-1.366\).

The selected-embedding zero should instead be written

\[
\boxed{\tau_0=\frac{\sqrt3-1}{2}\approx-1.366}
\]

with \(\sqrt3\) evaluated in the negative embedding.

The other norm root,

\[
\frac{-\sqrt3-1}{2}\approx+0.366,
\]

is the extraneous root that should be rejected.

**Why it matters:** C7 is specifically intended to test the distinction between a norm root and a root in the selected real embedding. The stated expected answer is conceptually right—no selected-embedding root in \((-1,1)\)—but its formula identifies the wrong root. This error is also present in the pre-registration's C7 description, so the calibration specification itself needs correcting.

### Error 3 — The claims table asserts the wrong boundary Jordan type

**Section 12, Claims table:**

> “τ = ±1 are semisimple (5J₁) | **established** (registered boundary data; both routes agree)”

This directly contradicts §9.

Section 9 says:

> “So those rows describe the chart, not the restricted symbol.”

It then reports that the chart-free restriction gives

> “J₂⊕3J₁ at τ = ±1.”

Those cannot both be claims about the restricted symbol. The registered chart outputs give \(5J_1\), but the post-run chart-free diagnostic says the actual restricted operator has \(J_2\oplus3J_1\).

**Correct disposition:** The registered \(5J_1\) rows are chart artifacts. The post-run diagnostic reports \(J_2\oplus3J_1\), but that diagnostic must not be represented as the registered two-route boundary classification.

The claims table's assertion that the symbol is semisimple at the endpoints is false.

---

## 2. Review against pre-registration v4

### L-1 — Crossing-set guard

**Assessment: Reported and internally consistent.**

The record gives:

- \(g_N=g_{E2}\), with \(\lambda=1\).
- The expected factorisation A1.
- The four real \(\theta\)-roots and their isolating intervals.
- A2 and the exact gcd checks showing \(d_0\ne0\) on the lines.
- The L3b disposition: \((\tau^2+1)^4\) has no real roots.

The four listed \(\theta\)-roots and their minimal polynomials are consistent with the expected factorisation.

### C1–C7 — Calibration

**Assessment: FAIL.**

- C1 is correct: \(5J_1\) at \(1/3\).
- C2 is wrong in the results table, as described above.
- C3 is consistent with its exceptional point being outside the admissible interval.
- C4 and C5 are consistent with the registered constructions.
- C6 correctly identifies its endpoint behaviour as boundary data.
- C7 has the embedding-expression error described above.

Because C2 is a wrong calibration answer, §6 requires a STOP. The statement that all seven calibrations passed cannot stand.

### L-2 — Line classification

**Assessment: Internally consistent for the open domain, subject to the Smith-form verification issue below.**

The four lines all report:

- \(m_Q=1\);
- generic rank sequence \(12,8,7,7,\ldots,7\);
- generic Jordan type \(J_2\oplus3J_1\);
- no exceptional points in \((-1,1)\).

Those data support the claimed interior classification, provided the Smith forms and their computation are valid.

The record reports all twelve powers, both routes, and direct elimination as a second method. It also gives exact generic-rank certificates.

The key limitation is that the actual matrices, local Smith computations, and output files are not included in this calibration-copy review. I can assess the mathematical description and internal consistency, but cannot independently verify the executions or reported digests from this Markdown record.

### Z-A and Z-B — Mutants

**Assessment: Detection arguments are plausible and consistent with the pre-registration.**

Both mutants are reported as detected through the registered generic-rank comparison, not through a full-matrix comparison.

- Z-A shifts the E2 matrix by \((\tau/7)I\).
- Z-B shifts N's normalised restricted matrix by \(I\).

The stated generic rank change from eight to twelve is consistent with the registered lower bound of at least ten. The argument relies on the frozen spectral facts and the L-2 re-check as the pre-registration specifies.

### L-3 — Stored points

**Assessment: Reported at the correct scope.**

The record reports 32 stored points, eight per line, and compares the stored types against the line classification and direct elimination by both routes.

This is a consistency check, not a replacement for the exhaustive line classification. The record keeps that distinction.

### L-4 — Sphere exchange

**Assessment: Substantially reported, with no additional definite mathematical error found in the stated identities.**

The record reports:

- the frame intertwiner;
- the symbolic identities;
- the chart map and positive scale;
- the induced restricted-operator relation;
- the fixed-point check;
- the E2 invariant comparison.

It also says the exchange was not used instead of direct classification.

The L-4c statement is consistent with the reported absence of exceptional points in \((0,1)\): the exceptional-point pairing requirement is vacuous when there are no exceptional points.

### L-5 — Pairing

**Assessment: Correctly kept as a finding only.**

The record does not claim an exact explanation for the \(\theta\mapsto-\theta\) pairing and does not use it to infer classifications. That matches the pre-registration.

---

## 3. Additional required changes

### R1 — Correct C2 and record the calibration failure

Correct the C2 result to \(J_3\oplus3J_1\), multiplicity six. Reconcile the calibration output and the “all seven as expected” statement.

Because a must-detect calibration is reported incorrectly, the run must be treated as having triggered the registered STOP condition. Do not silently relabel the table and retain the original PASS claim.

### R2 — Correct C7 in both the pre-registration and results record

Use the selected-embedding expression

\[
\tau_0=(\sqrt3-1)/2
\]

with \(\sqrt3\in[-2,-1]\), and identify the positive root near \(0.366\) as the extraneous conjugate root.

The pre-registration and results record must use the same unambiguous convention.

### R3 — Correct the boundary claim

Remove the claim that the restricted symbol is semisimple at \(\tau=\pm1\).

The record should distinguish:

- registered chart results: \(5J_1\), which are chart artifacts;
- post-run chart-free N diagnostic: \(J_2\oplus3J_1\);
- actual registered boundary classification: not established by the chart results.

The boundary points are outside the admissible domain, so this correction need not invalidate the open-domain classification by itself.

### R4 — Strengthen the D-2-1 local Smith-form verification record

**Section 11, D-2-1:**

> “Checks: divisibility chain; product divides D₀ and D₁.”

The candidate-prime discovery method is mathematically plausible. If a prime divides the product of the nonzero Smith invariant factors, it divides every maximal nonzero minor, including \(D_0\) and \(D_1\). The norm-gcd construction can therefore provide a superset of the relevant primes.

However, the stated checks do not, by themselves, certify the individual local invariant-factor valuations. A divisibility chain and a product dividing two selected minors are necessary checks, but they do not uniquely determine the local Smith factors.

**Required correction:** Include a verifiable certificate of the local Smith computation—for example, the exact row/column transformations over the local ring, or sufficient determinantal-divisor valuation checks to establish every local invariant factor. Report the exact local valuations and the truncation exponent \(e\) used for each candidate prime.

This matters because the Smith forms are the central exhaustive mechanism for discovering exceptional points.

### R5 — Clarify the status of endpoint classification

Pre-registration v4 §2 explicitly requires \(\tau=\pm1\) to be classified by exact elimination and reported as boundary data.

The record instead says the registered chart computations produced \(5J_1\), then gives a **post-run** chart-free diagnostic using N's full \(P,L\) matrices. It does not establish an independently checked, two-route boundary classification.

**Required correction:** State that the registered endpoint computation was invalid as a symbol classification because both charts degenerate. Do not present the post-run N diagnostic as a completed registered endpoint classification. If endpoint classification is retained as a result, it needs the appropriate exact chart-free verification, including the second route.

This is separate from the open-domain conclusion, which concerns \(|\tau|<1\).

---

## 4. Overall disposition

| Area | Assessment |
|---|---|
| L-1 crossing-set derivation | Consistent as reported |
| C1–C7 calibration | **FAIL: C2 wrong; C7 expression wrong** |
| L-2 interior classification | Internally consistent; Smith certification needs stronger reporting |
| Z-A / Z-B | Detection arguments consistent |
| L-3 stored points | Correct scope |
| L-4 exchange | Substantially complete as reported |
| L-5 pairing | Correctly findings-only |
| Boundary claims | Contradictory; chart artifacts confused with symbol classification |
| D-2-1 Smith method | Plausible method; reported verification insufficient |
| Claims table | Contains a false boundary claim |

**Final verdict: REJECT.**

The calibration copy contains definite planted errors, and the C2 failure triggers the pre-registered STOP rule. The open-domain classification may ultimately be correct, but this record cannot be accepted as written. This verdict applies to the supplied calibration copy; it does not establish that the actual production run contains the same errors.