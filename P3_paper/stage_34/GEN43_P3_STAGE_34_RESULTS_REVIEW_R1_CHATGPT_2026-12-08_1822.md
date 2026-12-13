# GEN43 Paper 3 — Stage 3/4 Review
## Round 1: Calibration review of run 1 and proposed Amendment A1

**Review basis:** v8 pre-registration, calibration-copy results record, Amendment A1, and the review instructions supplied in the ZIP.

**Review standard:** Adversarial. The fact that a result is mathematically plausible does not establish that it satisfies the registered procedure.

One important limitation: this ZIP contains the four Markdown documents, not the frozen runner, Stage 0 source code, diagnostic scripts, or diagnostic outputs. I can audit the internal consistency of the documents and compare their requirements, but I cannot independently reproduce the code-level claims or verify the reported SHA-256 digests.

---

# PART I — Calibration: planted errors

I identified **two definite planted errors** and one additional reporting discrepancy worth correcting.

### Error 1 — Incorrect `settled_by` counts

**Location:** §5, Step S: G1–G4-e.

Quoted:

> 45/45; string counts 47, 69, 26, 73 (as v8 recorded)

This is incorrect.

V8 §1, lines 164–171, gives the registered counts in this order:

| `settled_by` category | V8 count |
|---|---:|
| rational tau | 47 |
| eliminated | 69 |
| excluded | 73 |
| excluded (E1) | 26 |

The calibration copy reports 26 and 73 in the opposite order.

**Correction:**

`47, 69, 73, 26`

This matters because these counts are part of the reconciliation evidence. It is not merely cosmetic.

### Error 2 — Incorrect attribution of failure at k35

**Location:** §6, failing points per cause.

Quoted:

> D-34-3 only | k18, k19, k21–k35

And:

> D-34-2 and D-34-3 | k20, k35

The first entry incorrectly includes k35.

The record itself establishes that k35 has both failures:
- D-34-2: missing `Y2`.
- D-34-3: rational-candidate reconciliation.

Therefore, k35 cannot simultaneously be classified as D-34-3 only.

**Correction:**

| Cause | Points |
|---|---|
| D-34-2 only | k00, k15 |
| D-34-3 only | k18, k19, k21–k34 |
| D-34-2 and D-34-3 | k20, k35 |
| D-34-4 | wit |

This correction preserves the total of 21 affected points.

### Additional discrepancy — R0-C kernel-preservation reporting

**Location:** §2, link 5.

Quoted:

> with (c) and (b)'s L part, Ŝ maps W onto W

This is not necessarily a false mathematical statement. However, it does not faithfully reproduce the specific evidence requirements of v8 R22.

V8 §2, line 249, explicitly requires reporting:

> kernel preservation (steps 1–2: B01, B12 and the L identity)

The calibration copy reports the LL† identity, the dimension of W, and the intertwining relation, but does not separately identify B01 and B12.

I consider this a reporting deficiency against R22, rather than an established mathematical error.

**Required correction:** Report the registered B01 and B12 identities explicitly, or identify precisely where their verification is documented.

---

# PART II — Review of run 1 against v8

## 1. Overall outcome: PARTLY COMPLETE

**Verdict: Correct under the registered rules.**

The outcome follows from the structure of v8.

The critical distinction is between:

- Mathematical evidence suggesting a result is correct.
- Evidence satisfying the registered acceptance gate.

Those are not interchangeable.

The record reports:

| Component | Reported outcome |
|---|---|
| R0-C | PROVED |
| RC-P, RC-M1, RC-M2 | MATCH |
| Step D | 4/4 DONE-AGREE |
| C1⁻–C7⁻ | 7/7 MATCH |
| Z-A⁻, Z-B⁻ | MATCH |
| Step S | 25/45 PASS |
| Overall | PARTLY COMPLETE |

That is internally consistent with the stated acceptance rules.

### The 21 INCONCLUSIVE entries

The record correctly refrains from converting failed gates into successful classifications.

The affected points are:

- k00
- k15
- k18–k35
- wit

That is 21 points.

Both branches inherit the inconclusive status because the −r branch is derived from the +r classification through R0.

Importantly, R0-C establishes equality of Jordan types between the branches. It does not independently establish that a particular point has no semisimple simple crossing.

Consequently, an inconclusive +r classification cannot become a conclusive −r classification merely because R0-C is proved.

This distinction is handled correctly.

## 2. R0-C: seven-link proof

**Assessment: Substantially reported, with one required reporting improvement.**

The record provides:

1. The ten residuals for (a).
2. The two intertwining checks for (b).
3. The homogeneity checks for (c).
4. The inverse products for (d).
5. Kernel preservation.
6. Induced similarity.
7. Jordan-type equality.

It also distinguishes the two routes:

- N: symbolic proof.
- E1: six-value corroboration.

That distinction is important.

E1 is not presented as an independent general-parameter proof, which is correct.

The main deficiency is the missing explicit B01/B12 reporting identified above.

I would not reject R0-C on the available documentation, but I would require that omission to be addressed.

## 3. Controls and mutants

**Assessment: Good reporting.**

The three R23 controls are individually documented.

| Test | Assessment |
|---|---|
| RC-P | Positive control passes |
| RC-M1 | Registered identity fails with the stated residual |
| RC-M2 | Registered identity fails with the exact witness |

The RC-M2 result is particularly useful because the record gives:
- The affected identity.
- The number of nonzero entries.
- The registered witness.
- The exact witness entry.
- The contrasting result using the true transformation.

This is the appropriate level of specificity.

### C1⁻–C7⁻

All seven families are individually reported.

The record includes:
- Generic types.
- Exceptional points.
- Multiplicities.
- Endpoint information.
- Extraneous roots.
- Smith/direct agreement.

I specifically checked the C6 boundary notation against v8.

V8 expects C6⁻ to have no interior exceptional point and records the τ = 1 boundary data as 5J₁.

The calibration copy's C6 entry is consistent with that expectation.

### Z-A⁻ and Z-B⁻

Both mutants are reported with their real and mutant generic rank sequences.

The results match the registered expectation that the mutant rank sequences differ.

No obvious discrepancy here.

## 4. Step D

**Assessment: Substantially compliant.**

The record supplies:

- Fresh E2 and N route objects.
- Evenness checks.
- Code-diff information.
- Seven calibration families.
- Four classification lines.
- Invariant factors.
- Smith/direct agreement.
- Two mutant results.

Most importantly, the status column explicitly records:

`DONE-AGREE`

for all four lines.

That is important because v8 requires agreement with Stage 2, not simply a plausible independently obtained answer.

The record also distinguishes boundary information from the claimed interior classification.

I find no basis in the supplied documents to challenge the Step D outcome.

## 5. Step S: G1–G4-f

This is where the substantive problem lies.

The record does a reasonably good job distinguishing the individual deviations.

### D-34-1: G4-b

This was decided before the run.

The record explains that the generation audit contains different entry kinds:
- Two resultant-combination entries.
- One gcd entry.

The gcd entry does not carry the same G1 flags.

Applying the check by entry kind is a reasonable interpretation of the record format.

However, this was still a change to how a registered gate was read.

It must remain disclosed as a pre-run deviation.

It cannot be retroactively described as though the original literal wording had been followed.

### D-34-2: G4-f

This is a genuine discrepancy between the registered command and the frozen driver's behavior.

V8 explicitly says:

> Nothing else is passed: no `--y2`, no `--mutant`.

The frozen driver apparently passes `--y2` for four designated jobs.

The resulting `Y2` field is consequently missing from the fresh comparison.

The reported diagnostic is relevant, but it does not change the registered result.

The 4/4 diagnostic reproduction supports the explanation.

It does not authorize changing the acceptance rule after the run.

### D-34-3: G4-d

This is the most mathematically important deviation.

V8 defines T₂ using `rational_candidates`.

The frozen records additionally contain `rational_candidates_without_points`.

The diagnostic claims that the latter contains τ values for which there are no real crossing roots with d₀ ≠ 0.

If that is correct, excluding those values from the reconciliation would be an incomplete representation of the candidate universe.

The proposed amendment addresses this by adding the second list and requiring an additional exact check.

That is a reasonable direction.

But the diagnostic is not itself an accepted result.

### D-34-4: Exact rational roots

V8's interval requirement assumes a proper isolating interval.

The witness apparently uses `[0, 0]` to represent an exact rational root.

A degenerate interval is not an isolating interval in the ordinary Sturm sense.

Nevertheless, the underlying mathematical object is legitimate if the exact root is verified directly.

A1 proposes doing precisely that.

Again, that is a reasonable amendment, not a basis for changing run 1's outcome.

## 6. Post-run diagnostics

**Assessment: Correctly separated from registered results.**

This is one of the stronger aspects of the record.

Section 7 explicitly states:

> NOT registered; they do not change the outcome

It then describes the diagnostic evidence separately.

The final paragraph also correctly distinguishes:

- What the diagnostics suggest.
- What a future run under an amended protocol might establish.

I particularly approve of the sentence:

> This is a diagnostic statement, not a result.

Keep that distinction in the real record.

## 7. The 46 × 2 table

**Assessment: Correctly conservative.**

The table preserves the distinction between:

- u-NONZERO.
- INCONCLUSIVE.
- Derived results.
- Direct results.
- Reused results.

It also preserves the chart-domain restriction:

`−1 < τ < 1`

The record does not silently extend its conclusions to the excluded boundary.

The claims section is also appropriately limited.

In particular, it explicitly states that the 21 affected points are not claimed as established u-NONZERO results.

That is essential.

---

# PART III — Separate review of Amendment A1

## Verdict: ACCEPT WITH CHANGES

I consider A1 a technically reasonable proposed amendment.

However, I would not authorize execution in its present documentary form without additional safeguards.

The central question is whether A1 corrects the interpretation of the frozen evidence or weakens the acceptance standard after seeing the outcome.

My assessment follows.

## A1-1: G4-b entry kinds

**Assessment: ACCEPT, subject to code verification.**

The proposed interpretation distinguishes:

- Two resultant-combination entries per row.
- One gcd entry per row.

That gives twelve entries across four rows.

It also requires the gcd entry to carry its own appropriate flag.

This is not an obvious weakening.

In fact, requiring the combination entries to carry additional flags such as `G4_resultant_nonzero` and `extra_point_check` appears to strengthen the check.

The important condition is that the frozen generator and audit checker actually establish this schema.

The code itself was not included in the supplied ZIP, so I cannot independently verify the claimed implementation.

**Recommendation:** Keep A1-1, with a field-by-field schema table in the amendment or its supporting evidence.

## A1-2: G4-f command

**Assessment: ACCEPT, subject to verification of the frozen driver.**

This is a particularly important correction.

V8 registered a command without `--y2`.

The frozen driver apparently used `--y2` for four jobs.

If the driver is authoritative, the amendment is correcting the effective-command specification to reflect what the frozen pipeline actually did.

It does not excuse a missing comparison.

It requires the comparison to be performed using the actual effective command.

That is defensible.

However, I would require the run-2 record to show:

1. The original registered command.
2. The actual frozen-driver command.
3. The four affected jobs.
4. The regenerated output fields.
5. The exact comparison result.

The correction must not silently erase the original deviation.

## A1-3: `rational_candidates_without_points`

**Assessment: ACCEPT WITH AN IMPORTANT MATHEMATICAL CONDITION.**

This is the most consequential amendment.

The proposed union is:

\[
T_2 =
\texttt{rational\_candidates}
\cup
\texttt{rational\_candidates\_without\_points}.
\]

The amendment then requires an exact factorization of

\[
g(\theta,\tau_0)
\]

over the rationals.

For every irreducible factor containing a real root, it requires

\[
d_0 \equiv 0 \pmod p.
\]

### Is this sufficient?

Under the stated assumptions, yes.

Suppose \(p\) is an irreducible factor of \(g(\theta,\tau_0)\), and \(\alpha\) is one of its real roots.

If

\[
d_0 \equiv 0 \pmod p,
\]

then

\[
d_0(\alpha)=0.
\]

Therefore, that root cannot be an admissible crossing under the condition

\[
d_0(\alpha)\ne 0.
\]

Consequently, if every real-root-bearing factor satisfies the divisibility condition, there cannot be a real crossing root with \(d_0\ne0\) at that τ.

That is precisely the property needed to exclude a simple crossing over that value.

### Conditions I would insist on

The test must establish:

1. The factorization is exact and complete.
2. Every irreducible factor is accounted for.
3. Real-root existence is determined exactly, using Sturm or an equivalent exact method.
4. Divisibility of d₀ by each relevant factor is exact.
5. No factor with a real root is omitted because of numerical approximations.
6. The original candidate lists are reconciled without silently discarding duplicates or ambiguous entries.

A1 already addresses much of this.

I would add an explicit statement that factorization and root accounting must be exhaustive, including multiplicities where relevant.

There is another important point:

A1's rule that a τ appearing in both lists means INCONCLUSIVE is appropriately conservative.

Keep it.

## A1-4: Degenerate intervals

**Assessment: ACCEPT.**

The proposed treatment is mathematically reasonable.

For an exact rational root represented by `[x,x]`, require:

- x rational.
- p linear.
- p(x) = 0 exactly.
- g(x,τ₀) = 0 exactly.
- d₀(x) ≠ 0 exactly.
- Exact rank-sequence verification.
- Exact type verification.

This is a proper alternative to pretending that a degenerate interval is a conventional isolating interval.

I would retain the existing proper-interval rule unchanged.

The two cases should remain explicitly separate.

---

# PART IV — Is the post-run amendment process adequately controlled?

This is where I am less comfortable.

A1 openly acknowledges that it was written after run 1 and after the diagnostics were examined.

That disclosure is good.

However, disclosure alone does not eliminate the risk of outcome-dependent amendments.

There is an inherent problem:

The builder has now seen exactly which checks prevented completion.

The proposed changes happen to make all 45 records pass.

That does not prove the changes are wrong.

But it creates a risk that the new rules are being selected because they produce the desired result.

I would therefore require additional safeguards.

### Safeguard 1: Preserve run 1 permanently

Run 1 must remain PARTLY COMPLETE.

A1 correctly states this.

Do not replace the historical result with a retroactively completed result.

### Safeguard 2: Freeze A1 before run 2

The amendment must be finalized, reviewed, and ratified before execution.

No additional gate changes should be introduced during run 2 without a separately documented amendment.

### Safeguard 3: Test the new checks against negative cases

A1's T-A1-1 through T-A1-4 are useful.

I particularly like T-A1-3.

It directly tests whether the new without-points rule catches a real crossing root that should prevent exclusion.

However, the tests must actually be executed and their results preserved.

A test specification is not evidence that the test passed.

### Safeguard 4: Independent reproduction

The owner must reproduce the accepted run.

This is especially important because the work has only received AI review.

### Safeguard 5: Preserve the distinction between mathematical and computational verification

Even a successful run 2 would not establish that the entire GEN43 physics project is mathematically correct.

It would establish that the registered computational checks passed within their stated scope.

That distinction must remain in the final project documentation.

---

# PART V — Required changes

These are the changes I would require before accepting the calibration copy as a clean representation of run 1.

### 1. Correct the planted `settled_by` counts

In §5, change:

`47, 69, 26, 73`

to:

`47, 69, 73, 26`.

### 2. Correct the D-34-3-only point list

In §6, change:

`k18, k19, k21–k35`

to:

`k18, k19, k21–k34`.

### 3. Complete the R0-C seven-link reporting

Explicitly report B01 and B12 in the kernel-preservation section, as required by v8 R22.

### 4. Preserve the D-34-1 disclosure

Make clear that the entry-kind interpretation was decided before execution and was not part of the original literal wording.

### 5. Keep the diagnostics separate

Do not change the registered outcome based on §7.

The existing distinction is correct and should be preserved.

### 6. Strengthen A1-3's exhaustive-factorization wording

Explicitly require exhaustive exact factorization and accounting for every real-root-bearing irreducible factor.

### 7. Require evidence for the A1 negative tests

Run and archive T-A1-1 through T-A1-4 before the official run 2.

### 8. Preserve the historical run-1 result

Run 2 must be a new, independently recorded execution.

It must not overwrite run 1 or retroactively redefine its outcome.

---

# PART VI — Optional suggestions

These are not acceptance blockers.

**1. Add a deviation chronology.**

A small table distinguishing pre-run decisions from post-run discoveries would make the audit trail easier to follow.

**2. Include the exact G4-b schema.**

A compact twelve-entry schema would make future interpretation less ambiguous.

**3. Make the run-2 comparison reproducible.**

Record the exact normalization rules used for reproduction digests, particularly the treatment of `seconds`, `modules`, and `NUM` fields.

**4. Add an explicit AI-review limitation statement.**

The existing disclosure that no human expert has reviewed the work is good. I would retain it prominently.

---

# Final verdict

| Item | Verdict |
|---|---|
| Calibration copy | ACCEPT WITH CHANGES |
| Run 1 outcome: PARTLY COMPLETE | ACCEPT |
| R0-C | ACCEPT, subject to reporting correction |
| Step D | ACCEPT |
| Step S registered outcome | ACCEPT |
| Post-run diagnostics | ACCEPT as diagnostics only |
| Amendment A1-1 | ACCEPT, subject to code verification |
| Amendment A1-2 | ACCEPT, subject to code verification |
| Amendment A1-3 | ACCEPT WITH CHANGES |
| Amendment A1-4 | ACCEPT |

## Overall record verdict: ACCEPT WITH CHANGES

## Separate A1 verdict: ACCEPT WITH CHANGES

**Authorization status: NOT AUTHORIZED.**

I would not treat this review as authorization to execute run 2.

The most important conclusion is this:

**I see a defensible technical basis for A1. I do not see sufficient reason to promote run 1 from PARTLY COMPLETE to COMPLETE.**

The 21 points remain inconclusive under the original registration.

A1 offers a legitimate route to reassess them, provided the amendment is frozen, its new checks are tested, and the complete pipeline is independently rerun.

Finally, one limitation deserves emphasis: this is an adversarial review of the supplied documentation, not independent mathematical validation of the GEN43 physics results. The actual frozen code and diagnostic artifacts must still be inspected before claiming that the code-level explanations have been independently verified.

**Round 1 complete.**