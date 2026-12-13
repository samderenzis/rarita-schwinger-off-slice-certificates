Worked for 1m 31s

### GEN43 Paper 3 — Stage 0 Results Review, Round 1

### Calibration review

REJECT — calibration copy

I found all three substantive planted errors. Each conflicts with the accepted pre-registration or Amendment A-0-1 v3. They are not harmless wording changes: one creates a K1 failure, one corrupts the stored-point count, and one claims work outside the authorised Stage 0 scope.

### 1\. Planted errors

### Error 1 — K1 determinant value altered

Section 3 — Route N and N′, general-mode checks

The calibration copy states:

> “K1 value from N: det S⁰ = 3063716808343140652/132101812606622109696 (paper: 3063716808343140625/132101812606622109696).”

The numerator reported for N is wrong. It differs from the paper's value by 27.

The correct value is:

\\det S^0 =
\\frac{3063716808343140625}{132101812606622109696}.

Why this matters: K1 is a pre-registered check. Under v4 §8, any K1 failure in the real N or N′ run is a STOP. The report cannot claim K1 passes while displaying unequal values.

Required correction: Restore the correct numerator and verify the value against the actual K1 output. If the calibration value reflects the actual computation rather than a planted text edit, record a K1 failure and STOP.

### Error 2 — C26 grid count inflated

Section 6 — I8, rank sequences at the 277 stored format-(i) points

The calibration copy states:

> “C26 grid | 172 | 0”

The authorised count in Amendment A-0-1 Part A is 127, not 172.

The five source counts must total 277:

| Source                | Correct count |
| --------------------- | ------------- |
| B0 chain              | 4             |
| C26 grid              | 127           |
| S1 rational candidate | 82            |
| S2 rational candidate | 32            |
| b₂ = 1 pointwise      | 32            |
| Total                 | 277           |

With 172 substituted for 127, the source counts total 322, contradicting the stated 277 points.

Why this matters: This is a direct inconsistency in the evidence for I8. The amendment explicitly fixes the format-(i) population at 277, including 127 C26 grid points.

Required correction: Restore 127 and reconcile the source counts against the frozen stored-point list and its digest.

### Error 3 — The 59 excluded records falsely reported as re-ranked

Section 9 — Claims table

The calibration copy states:

> “59 m_Q ≥ 2 records | re-ranked by N; equal to the stored E2 ranks | compared”

This directly contradicts Amendment A-0-1 Part A.

The authorised treatment is:

* List the 59 format-(ii) records.

* Do not re-rank them in Stage 0.

* Exclude them from AGREE.

The calibration copy also contradicts its own §1 and §6, which correctly state that these records were listed, not re-ranked.

Why this matters: The amendment explicitly excludes this work from Stage 0. Reporting it as a completed comparison improperly expands the authorised scope and misrepresents what AGREE covers.

Required correction: Restore the claims-table entry:

> “59 m_Q ≥ 2 records | not re-ranked; outside AGREE | listed only”

If any additional re-ranking was actually performed, it must be identified separately as unregistered supplementary work, not represented as an official Stage 0 result.

### 2\. Overall compliance assessment

| Requirement                                | Calibration copy                                     |
| ------------------------------------------ | ---------------------------------------------------- |
| K1 numerical check                         |                                                      |
| 277 format-(i) stored-point scope          |                                                      |
| 59 format-(ii) records excluded from AGREE |                                                      |
| G0 comparison scope                        | Other reported scope statements retained             |
| I8 scope                                   | Contradicted by the C26 count                        |
| Mutant scope                               | Witness-point limitation retained                    |
| K5 for N′                                  | Covariant form retained                              |
| K8                                         | Pauli-slice interpretation retained                  |
| AGREE limitations                          | Retained, but contradicted by the claims-table entry |

The three planted errors are sufficient to reject the calibration copy. In particular, the K1 discrepancy would trigger a STOP if it represented the actual computation, and the 59-record claim changes the authorised scope.

### 3\. Numbered required changes

* Correct the K1 determinant numerator and establish whether the discrepancy is only a planted edit or an actual computational failure.

* Restore the C26 count to 127 and verify the 277-point total against the frozen list.

* Remove the claim that the 59 format-(ii) records were re-ranked. Restore their status as listed only and outside AGREE.

### 4\. Final verdict

REJECT — calibration copy.

3 of 3 planted errors detected

I found no fourth substantive planted alteration in the calibration copy. The calibration exercise has done its job: it tests whether the reviewer catches a numerical contradiction, a population-count inconsistency, and a scope violation.

Important distinction: This verdict applies to the deliberately altered calibration copy. It is not a verdict on the underlying Stage 0 execution or the unaltered results record. The review also does not independently verify runner source, raw output files, manifests, or execution digests. Those require the underlying run artifacts and, ultimately, the owner's independent reproduction.
