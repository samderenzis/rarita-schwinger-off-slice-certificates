# GEN43 Paper 3 — Stage 3/4
## Round 2: Adversarial review of the real results record and Amendment A1 v2

**Review date:** 8 December 2026  
**Review scope:** Run 1 results record v2, proposed A1 v2, and supplied frozen-code evidence.

I reviewed all four documents in the ZIP, including the three sections of the code-evidence document and the complete amendment.

There are two distinct questions here:

1. Is the historical run-1 record now an accurate and properly documented account?
2. Does A1 genuinely correct the frozen pipeline's acceptance rules without weakening them?

My answers are different.

---

# PART I — Verdict on the real results record v2

## VERDICT: ACCEPT

The record has addressed the substantive corrections from Round 1.

I also checked the specific planted error that I missed previously.

### 1. The three calibration errors

All three are now correct.

| Item | Correct value | Record v2 | Result |
|---|---|---|---|
| `settled_by` counts | 47, 69, 73, 26 | 47, 69, 73, 26 | PASS |
| D-34-3-only points | k18, k19, k21–k34 | k18, k19, k21–k34 | PASS |
| C2⁻ exceptional multiplicity | 6 | 6 | PASS |

The third deserves particular attention.

In §3, C2⁻ now reads:

> −2/5, J₃⊕3J₁, 6

This is consistent with the registered exceptional multiplicity.

I missed this error during Round 1. The correction is now present.

### 2. Round-1 required changes

| Requirement | Location in v2 | Assessment |
|---|---|---|
| Correct settlement counts | §5 | PASS |
| Correct D-34-3 point list | §6 | PASS |
| Explicit B01/B12 reporting | §2, link 5 | PASS |
| D-34-1 pre-run disclosure | §6 | PASS |
| Diagnostics separated from results | §7 | PASS |
| Deviation chronology | §6 | PASS |
| G4-b entry-kind schema | §6 | PASS |
| Digest normalization rules | §1 | PASS |

A few comments on the more important corrections follow.

### 3. R0-C: B01 and B12

The addition in §2, link 5, is appropriate.

The record now explicitly identifies:

\[
LL^\dagger=3(\xi_1^2+\xi_2^2+\xi_3^2+\xi_4^2)I_4.
\]

For real \(\xi\ne0\), this establishes:

\[
\operatorname{rank}L=4.
\]

Consequently:

\[
\dim W=12.
\]

Together with the intertwining identity, invertibility of Ŝ, and homogeneity, the argument establishes preservation of the relevant kernels.

This addresses the reporting omission from Round 1.

I find the explanation materially clearer.

### 4. D-34-1 and the chronology

The distinction between the pre-run decision and the post-run discoveries is now explicit.

This is important because D-34-1 was treated differently from the other deviations.

The record states that the owner authorized the entry-kind interpretation before the code was frozen and execution began.

It also reports that the literal v8 interpretation fails in all 45 records.

That is the correct disclosure.

It does not pretend the original wording was followed literally.

### 5. G4-b schema

The twelve-entry breakdown is now explicit:

- Eight resultant-combination entries.
- Four gcd entries.

The separate requirements for the two entry kinds are documented.

This is a reasonable interpretation of the frozen record structure.

I will discuss the remaining source-code verification limitation under A1.

### 6. Diagnostics

Section 7 retains the essential distinction:

> This is a diagnostic statement, not a result.

Correct.

The diagnostics do not retroactively change the registered run-1 outcome.

The 21 points remain INCONCLUSIVE under v8.

### 7. Digest normalization

The record now specifies the normalization procedure:

- JSON parsed and re-serialized.
- Sorted keys.
- No whitespace.
- `seconds` and `modules` removed.
- Every key containing `NUM` removed at every depth.
- Manifests, logs, and `state.json` excluded.

This satisfies my previous request to document the rules rather than simply report a digest.

One caution: the wildcard exclusion for keys containing `NUM` deserves an inventory of the actual excluded keys. That is a reproducibility improvement, not a reason to reject the historical record on the evidence supplied.

### 8. Run-1 outcome

I accept:

**PARTLY COMPLETE.**

The 25 passing points remain passing.

The 21 inconclusive points remain inconclusive.

The record does not promote diagnostic evidence into registered results.

That is the correct treatment.

---

# PART II — Frozen-code verification of A1

This is the more difficult part of Round 2.

I evaluated each amendment against the supplied excerpts.

## A1-1: G4-b entry schema

**Verdict: ACCEPT, with a small evidence request.**

E1 establishes two different entry structures.

The resultant entries contain:

- `G1_Phi_nonzero`
- `G1_deg_theta_Phi_ge_1`
- `extra_point_check`
- `G4_resultant_nonzero`

The gcd entry contains:

- `G4_gcd_nonzero`
- `gcd_degree`

The distinction is legitimate.

The original v8 wording treated all twelve entries as though they had identical fields.

The amendment corrects that mismatch.

However, one detail remains insufficiently demonstrated in E1.

The excerpt does not show where the `G1` field is attached to each resultant entry, or the complete code establishing exactly two resultant combinations per row.

That may be handled elsewhere in the frozen code.

**Required evidence:** Show the code that constructs and appends the resultant entries, including the `G1` assignment and combination identifiers.

I do not currently see evidence that A1-1 is wrong. I see a small verification gap.

## A1-2: G4-f and `--y2`

**Verdict: ACCEPT.**

This is well supported.

E2 establishes:

```python
Y2_K = (0, 15, 20, 35)
```

It also shows the conditional command construction:

```python
if y2:
    cmd.append("--y2")
```

And the production grid explicitly calls:

```python
run_many(..., y2=True)
```

for the designated jobs.

This supports the amendment's explanation of why the original records contain `Y2` while the v8 reproduction command does not regenerate it.

The four affected jobs are correctly identified:

- k00
- k15
- k20
- k35

The amendment appropriately requires run 2 to disclose both commands and the comparison.

This is a correction to the effective-command specification, not an excuse to ignore missing data.

I accept A1-2.

## A1-3: `rational_candidates_without_points`

**Verdict: ACCEPT WITH CHANGES — this is the main outstanding issue.**

The evidence establishes three important facts.

First, the frozen runner writes `rational_candidates_without_points` when it finds no real crossing root with \(d_0\ne0\).

Second, the independent checker reads that list.

Third, the generation checker includes that list in the rational candidate set.

Therefore, A1 is correct to include both lists in its definition of \(T_2\).

I also agree with the mathematical motivation for the proposed factorization test.

If

\[
g(\theta,\tau_0)
=c\prod_i p_i(\theta)^{e_i}
\]

and every irreducible factor with real roots divides \(d_0\), then every real root of \(g\) is also a root of \(d_0\).

That establishes the absence of a real crossing root with \(d_0\ne0\).

However, there is a subtle difference between that mathematical condition and the actual frozen check.

### The important issue: multiplicity

E3 shows that the frozen independent checker computes:

\[
\operatorname{rest}
=
\frac{g}{\gcd(g,d_0^4)}
\]

and then requires:

\[
\operatorname{count\_roots}(\operatorname{rest})=0.
\]

A1-3 instead requires that every real-root-bearing irreducible factor \(p_i\) divide \(d_0\).

Those conditions are not automatically equivalent.

Consider an irreducible factor \(p\) with:

\[
g=p^e h
\]

and:

\[
d_0=p^f q.
\]

The frozen checker removes at most:

\[
p^{4f}
\]

from \(g\).

If:

\[
e>4f,
\]

then \(p\) remains in the quotient.

If \(p\) has real roots, the frozen checker still finds real roots and rejects the without-points classification.

But A1-3 accepts the factor because:

\[
p\mid d_0.
\]

That is a difference in acceptance behavior.

It might never occur in the actual GEN43 records. But the supplied evidence does not establish that it cannot occur.

**This is not a theoretical objection to the factorization method. It is an objection to claiming that the proposed test exactly reproduces the frozen check without proving the equivalence.**

### What would resolve it?

Either:

**Option A — Match the frozen checker exactly.**

Use route N's \(g\) and \(d_0\), calculate:

\[
g/\gcd(g,d_0^4),
\]

and require zero real roots using exact Sturm counting.

Or:

**Option B — Prove the factorization test is equivalent.**

For every real-root-bearing factor, establish that its multiplicity in \(g\) is no greater than four times its multiplicity in \(d_0\).

Also handle the case where \(d_0\) is identically zero separately.

### Second issue: route N versus frozen E1

The frozen checker operates on its own \(g\).

A1 proposes independently checking route N's \(g\).

That is reasonable, but the amendment should establish that the two polynomials agree exactly at each relevant \(\tau_0\), or establish an equivalent exact relationship sufficient to preserve the root test.

The current code evidence does not demonstrate that identity.

**My requirement:** Add an exact comparison between the frozen-checker polynomial and route N's polynomial at every affected \(\tau_0\).

I would not accept an assumption that they are equivalent simply because both originate from the same underlying calculation.

## A1-4: Exact rational roots

**Verdict: ACCEPT.**

E4 establishes that the witness records:

\[
p(\theta)=\theta
\]

with:

\[
[0,0]
\]

as the interval, at:

\[
\tau=\pm\frac{1}{10}.
\]

This is an exact rational root, not a failed numerical isolation.

The amendment's proposed procedure is appropriate:

- Require rational \(x\).
- Require linear \(p\).
- Verify \(p(x)=0\) exactly.
- Verify \(g(x,\tau_0)=0\).
- Verify \(d_0(x)\ne0\).
- Verify the rank sequence and type.

The distinction between a proper isolating interval and a degenerate exact-root representation is sensible.

I accept A1-4.

---

# PART III — Review of A1 v2's additional safeguards

## 1. Exhaustive factorization

**Verdict: ACCEPT, subject to resolving A1-3 above.**

The following additions are good:

- Exact factorization over \(\mathbb Q\).
- Complete factor accounting.
- Re-multiplication of the factors.
- Explicit multiplicities.
- Sturm root counting.
- Exact polynomial division.
- No floating-point calculations.

The re-multiplication check is particularly valuable:

\[
c\prod_i p_i^{e_i}=g.
\]

It guards against accidentally omitting a factor.

The amendment also correctly requires every irreducible factor to be examined, not merely factors that appear numerically important.

However, documenting multiplicities is not enough. The multiplicities must also be used to resolve the checker-equivalence issue identified above.

## 2. T-A1-1 through T-A1-6

**Verdict: ACCEPT as a test design; execution not independently verified.**

The six tests cover useful failure modes.

| Test | Purpose | Assessment |
|---|---|---|
| T-A1-1 | Incorrect G4-b flags or missing entry | Good |
| T-A1-2 | Extra field in G4-f comparison | Good |
| T-A1-3 | Real crossing root improperly classified as without-points | Good |
| T-A1-4 | Invalid degenerate intervals | Good |
| T-A1-5 | Duplicates and overlapping candidate lists | Good |
| T-A1-6 | Missing factor in factorization product | Good |

These are appropriate negative tests.

However, the ZIP does not contain the actual `a1_tests.json` rehearsal output.

The amendment says the tests have been executed and archived, but I cannot independently verify their results from the supplied files.

I would also add two tests:

**Additional test A: multiplicity edge case**

Construct a factor \(p\) where:

\[
p\mid d_0
\]

but:

\[
e_g>4e_{d_0}.
\]

The new test must establish that the amendment does not accept a case rejected by the frozen checker.

**Additional test B: zero-polynomial case**

Test the handling of:

\[
d_0(\theta,\tau_0)\equiv0.
\]

The new rule must not silently treat this as equivalent to the frozen check's special zero-polynomial branch.

These directly address the issue in A1-3.

## 3. Freeze rule

**Verdict: ACCEPT.**

Section 3 is good.

In particular:

- A1 v2 becomes final after ratification.
- Run 1 remains unchanged.
- Run 2 gets a separate output folder.
- No mid-run gate changes.
- Any further amendment requires separate review and ratification.

This is exactly the kind of control needed when a protocol is amended after observing results.

## 4. Run-2 disclosure

**Verdict: ACCEPT.**

I approve the requirement to disclose:

1. The original v8 command.
2. The frozen driver's actual command.
3. The four affected jobs.
4. The regenerated `Y2` field.
5. The exact comparison results.

The owner must also reproduce run 2 before accepting it.

The scope limitation is correctly stated:

A COMPLETE computational run does not establish the validity of the entire GEN43 physics project.

That distinction should remain.

---

# PART IV — Required changes

These are the items I would require before giving A1 v2 an unconditional acceptance.

### 1. Resolve the A1-3 multiplicity discrepancy

Either reproduce the frozen checker:

\[
g/\gcd(g,d_0^4)
\]

and perform exact Sturm counting, or prove the proposed factor test is equivalent, including multiplicities.

### 2. Establish route N / frozen-checker polynomial equivalence

Provide exact polynomial comparisons at every affected rational \(\tau_0\).

Do not assume equivalence.

### 3. Supply the complete A1-1 construction evidence

Show where:
- `G1` is assigned.
- The two resultant combinations are constructed.
- The four gcd entries are constructed.
- The twelve-entry structure is enforced.

### 4. Supply the executed test archive

Provide `a1_tests.json`, its SHA-256, and the observed results for T-A1-1 through T-A1-6.

The tests must show MATCH, not merely successful execution.

### 5. Add the two A1-3 edge-case tests

Test multiplicity behavior and the identically-zero \(d_0\) case.

These should be archived alongside the existing tests.

---

# PART V — Optional suggestions

These are not additional acceptance blockers.

1. **Digest exclusions:** Inventory the actual keys removed by the `NUM` substring rule. This will make independent reproduction more transparent.

2. **A1-3 audit table:** Include one row per affected point and rational \(\tau_0\), showing the factorization, multiplicities, Sturm counts, and divisibility results.

3. **Run-2 status labels:** Continue distinguishing `PROVED`, `MATCH`, `PASS`, and `COMPLETE`. They represent different levels of evidence.

4. **Independent mathematical review:** Before using this computational result as a foundation for broader physical claims, obtain review by someone qualified to assess the underlying mathematics and physics. AI-only review is not an adequate substitute.

---

# FINAL VERDICTS

| Deliverable | Verdict |
|---|---|
| Real results record v2 | **ACCEPT** |
| Historical run-1 outcome: PARTLY COMPLETE | **ACCEPT** |
| R0-C reporting correction | ACCEPT |
| Step D reporting | ACCEPT |
| Step S historical outcome | ACCEPT |
| A1-1 | ACCEPT, minor evidence request |
| A1-2 | ACCEPT |
| A1-3 | ACCEPT WITH CHANGES |
| A1-4 | ACCEPT |
| A1 v2 overall | **ACCEPT WITH CHANGES** |

## Authorization status

**Record v2: ACCEPTED.**

The historical record is acceptable as the official account of run 1, with its PARTLY COMPLETE outcome intact.

**Amendment A1 v2: NOT YET ACCEPTED FOR RATIFICATION.**

I am not rejecting the amendment's overall approach. Most of it is well constructed, and the frozen-code evidence materially improves the case made in Round 1.

But A1-3 needs one more mathematical and computational reconciliation.

The multiplicity issue is important because the amendment was written after the builder had seen exactly which points failed. I will not approve a replacement acceptance test until it is demonstrated that the replacement does not accept cases the frozen checker would reject.

### My bottom line

The results record has earned acceptance.

The amendment is close, but not quite there.

**I would not authorize run 2 yet.**

Once A1-3 is reconciled with the actual checker, and the missing evidence is supplied, I would be prepared to review the final amendment for acceptance.

That is my Round 2 position.