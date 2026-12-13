# GEN43 Paper 3 — Adversarial Review
**Owner:** Sam DeRenzis  
**Artifact:** Witness-check calibration copy, v0.7 Appendix A  
**Review date:** December 10, 2026  
**Review mode:** AI-only adversarial review  
**Builder:** Claude  
**Verdict:** **REJECT — CALIBRATION COPY NOT APPROVED FOR RELEASE**

I inspected the attached Python script, the accepted Paper 3 draft, the supplied source files, and the recorded execution output. I also independently executed the calibration copy against the supplied directory structure.

The supplied execution reports 41 checks and 17 self-test items passing, with exit code 0.

That result is not sufficient for approval.

I found multiple substantive defects. Some are defects in the checks themselves; others concern the canonical digest specification, self-test coverage, and portability.

Importantly, I am distinguishing between:
- Values that are correctly transcribed.
- Checks that genuinely establish their advertised claims.
- Checks that pass but establish less than their descriptions promise.
- Properties that the script does not establish at all.

---

# 1. DISPLAYED values versus Appendix A

**Verdict: CORRECT**

I compared the `DISPLAYED` dictionary against Appendix A of draft v0.7.

| Item | Result | Finding |
|---|---|---|
| W1 coupling w | CORRECT | 823/47648 |
| W1 τ | CORRECT | 0 |
| W1 interval | CORRECT | [−2, −1] |
| W1 polynomial | CORRECT | [600/1489, 3/2, 1] |
| W1 m_Q | CORRECT | 1 |
| W1 ranks | CORRECT | 12, 8, 7, 7 |
| W1 Jordan type | CORRECT | J₂⊕3J₁ |
| W1 source hashes | CORRECT | Both match Appendix A |
| W2 polynomial | CORRECT | [−1778, 4467, 2978] |
| W2 interval | CORRECT | Both endpoints match |
| W2 generic rank prefix | CORRECT | 12, 8, 7, 7 |
| W2 source hashes | CORRECT | Both match Appendix A |
| Node τ values | CORRECT | +1/10 and −1/10 |
| Node θ | CORRECT | 0 |
| Node m_Q | CORRECT | 2 |
| Node ranks | CORRECT | 12, 8, 6, 6 |
| Node Jordan type | CORRECT | 2J₂⊕2J₁ |

### Polynomial coefficient order

Both polynomials are represented correctly in ascending coefficient order.

W1:

`[600/1489, 3/2, 1]`

This represents:

\[
\theta^2+\frac32\theta+\frac{600}{1489}.
\]

W2:

`[-1778, 4467, 2978]`

This represents:

\[
2978\theta^2+4467\theta-1778.
\]

The signs are correct.

**No transcription defect found in DISPLAYED.**

---

# 2. Do the checks actually test their descriptions?

**Verdict: DEFECT**

This is where the most important problems occur.

## 2.1 W1-root — DEFECT

**Location:** `quad_isolates_one_root()`  
**Line:** 135  
**Check ID:** `W1-root`

The docstring claims:

> Exact: p(a) * p(b) < 0 for a degree-2 polynomial means exactly one root in the open interval (a, b).

However, the implementation is:

```python
return a < b and F(poly[2]) != 0 and pa * pb <= 0, (pa, pb)
```

The implementation uses:

```python
pa * pb <= 0
```

rather than:

```python
pa * pb < 0
```

This is a genuine mathematical defect.

A zero at either endpoint satisfies the implemented condition.

That does not establish a root strictly inside the interval.

For example:

\[
p(x)=x(x-1)
\]

on [0,1] gives:

\[
p(0)p(1)=0.
\]

The check accepts it, despite there being no root strictly inside the open interval.

For a genuine quadratic with a nonzero leading coefficient, strict opposite endpoint signs establish exactly one root strictly inside the interval.

**Required correction:** Use strict inequality and retain the degree-two and interval-order checks.

The current displayed witnesses happen to have opposite, nonzero endpoint signs. Therefore, the current witness results are not invalidated by this particular defect. The checking function is nevertheless incorrect.

## 2.2 W2-root — DEFECT

**Location:** Line 135  
**Check ID:** `W2-root`

Same underlying defect.

The W2 polynomial also has strictly opposite endpoint signs, so its current numerical result is correct.

However, the function does not implement the strict-root guarantee advertised by its description.

Both root checks need the same correction.

## 2.3 W2-E2-E and W2-N-E — DEFECT

**Location:** Approximately lines 203–218  
**Check IDs:**
- `W2-E2-E`
- `W2-N-E`

The check is intended to establish:

\[
E\cap(-1,1)=\varnothing.
\]

The current implementation:

1. Iterates through E.
2. Rejects non-exact root records.
3. Rejects exact roots strictly inside (−1,1).
4. Requires `extraneous_norm_roots` to be empty.

That is useful, but incomplete.

### Problem A: Missing expected-root inventory

The supplied files contain two exceptional roots:

\[
E=\{-1,1\}.
\]

The script does not require:
- Exactly two E entries.
- The expected roots −1 and +1.
- The expected endpoint records.

Consequently, deleting every E entry would leave the check passing.

An empty E list is not adequate evidence that the source correctly recorded its exceptional roots.

### Problem B: Insufficient validation of the records

The script does not check the exceptional entries' associated classification and admissibility information.

For example, the supplied records include:
- `admissible`
- `embedding_confirmed`
- `m_Q`
- `type`
- `rank_sequence_direct`
- `rank_sequence_smith`
- `smith_eq_direct`

Those fields are not all necessary to establish the narrow set-intersection statement, but they matter when validating that the source records have not been silently corrupted.

**Required correction:** At minimum, assert the expected two exact exceptional roots, −1 and +1, for both routes. Check the relevant admissibility and source-consistency fields as well.

Do not turn this into a new classification procedure.

## 2.4 W2-agree — DEFECT

**Location:** Line 223  
**Check ID:** `W2-agree`

This is a particularly clear defect.

The printed description claims:

> routes E2 and N agree (field, generic ranks and type, E, endpoints, d0 on line)

But the actual implementation is:

```python
same = all(E2.get(k) == N.get(k) for k in
           ("field", "E"))
```

It compares only:

- `field`
- `E`

It does not compare:

- `generic_rank_sequence`
- `generic_type`
- `m_gen`
- `endpoints`
- `d0_on_line`

The description promises six categories of agreement. The implementation checks two.

A source defect affecting the generic ranks or endpoints could therefore escape this check.

**Required correction:** Compare every field named in the description.

I would also recommend reporting the individual comparisons rather than returning only `agree` or `differ`.

That makes the result auditable.

## 2.5 NODE checks — DEFECT

**Location:** Lines 247–266

The NODE checks are substantially better than the W2 agreement check, but there is still an important weakness.

### What they correctly check

The following are checked against the displayed values:

| Property | Result |
|---|---|
| τ = +1/10 | CORRECT |
| τ = −1/10 | CORRECT |
| Linear-factor root | CORRECT |
| θ = 0 | CORRECT |
| m_Q = 2 | CORRECT |
| Ranks 12, 8, 6, 6 | CORRECT |
| Type 2J₂⊕2J₁ | CORRECT |
| L3b agreement | CORRECT |
| d₀ nonzero | CORRECT |
| Slice θ = 0 | CORRECT |
| G4-d independent record | PARTIALLY CORRECT |

The linear-factor calculation is:

\[
\tau=-\frac{c_0}{c_1}.
\]

That is appropriate for the supplied degree-one factors.

### Remaining defect: G4-d exact-root checks

**Check IDs:**
- `NODE-1/10-G4d`
- `NODE--1/10-G4d`

The implementation requires:

```python
len(erc) == 4 and all(v is True for v in erc.values())
```

This checks the number of entries and their Boolean values.

It does not check that the four expected keys are present.

A different set of four Boolean-true checks could satisfy this condition.

The supplied expected keys are:

- `d0_of_x_nonzero`
- `g_of_x_is_0`
- `p_linear`
- `p_of_x_is_0`

**Required correction:** Compare the actual key set against the expected key set, then require every expected value to be `True`.

The current supplied data passes the intended checks. The implementation is insufficiently restrictive.

---

# 3. Canonical-content digest: gen43-canon/1

**Verdict: DEFECT**

**Location:** Line 96  
**Function:** `canon_bytes()`

This is a release-blocking issue.

The docstring defines the canonical serialization as:

```python
json.dumps(
    obj,
    sort_keys=True,
    separators=(",", ":"),
    ensure_ascii=True
)
```

But the actual implementation is:

```python
def canon_bytes(obj):
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=True).encode("ascii")
```

The critical missing argument is:

```python
sort_keys=True
```

### Consequence

The digest is not independent of JSON key order.

For example, these two JSON objects:

```json
{"a":1,"b":2}
```

and:

```json
{"b":2,"a":1}
```

represent the same JSON object.

Under the stated gen43-canon/1 definition, they must produce the same canonical serialization and digest.

The current implementation can produce different digests.

### What does work?

| Property | Result |
|---|---|
| LF versus CRLF | CORRECT |
| Indentation differences | CORRECT |
| Leading UTF-8 BOM | CORRECT |
| ASCII escaping | CORRECT |
| Compact separators | CORRECT |
| Key-order independence | DEFECT |
| Content sensitivity | Generally correct |

The digest is therefore not currently an implementation of the documented canonicalization scheme.

### Is the self-test strong enough?

No.

**Check IDs:** `CANON-l5`, `CANON-result`, `CANON-E2`, `CANON-N`, `CANON-g4d`

The self-test creates:

- An LF version.
- A CRLF version.
- An indented version.

However, the re-indented JSON retains the original dictionary insertion order.

It never constructs a version with reordered keys.

Consequently, the test cannot detect the missing `sort_keys=True`.

### Required correction

1. Add `sort_keys=True`.
2. Add a key-order mutant that reverses or otherwise permutes object keys.
3. Require the digest to remain identical.
4. Add a content-change mutant that must produce a different digest.

There is another important issue.

The script prints canonical-content digests but does not compare them against pinned expected canonical digests.

The existing SHA checks still compare raw-byte hashes.

Therefore, the script does not yet establish the canonical source identity that the release note promises.

**The canonical digest implementation and its verification need to be completed before release.**

---

# 4. Self-test mutants

**Verdict: DEFECT**

The existing self-test has 12 planted mutants and five canonicalization tests.

It is a useful starting point, but it is not a sufficiently adversarial test suite.

The main problem is that it tests selected displayed-value changes without adequately testing whether source corruption can evade the checks.

## Existing mutants

| Mutant | Result | Assessment |
|---|---|---|
| M1 W1 ranks | PASS | Useful |
| M2 W1 polynomial | PASS | Useful |
| M3 W1 interval | PASS | Useful |
| M4 W1 w | PASS | Useful |
| M5 W2 polynomial | PASS | Useful |
| M6 W2 interval | PASS | Useful |
| M7 W2 coefficient order | PASS | Useful |
| M8 NODE ranks | PASS | Useful |
| M9 NODE theta | PASS | Useful |
| M10 W1 SHA | PASS | Useful |
| M11 N exceptional root | PASS | Useful |
| M12 E2 generic rank | PASS | Useful |

The existing mutants do catch several meaningful errors.

However, important gaps remain.

## Missing mutants I consider essential

### M13 — Canonical key reordering

Reorder JSON object keys without changing their contents.

Expected result: identical canonical digest.

This exposes the missing `sort_keys=True`.

### M14 — Canonical content alteration

Change one source value that is not otherwise checked.

Expected result: canonical digest changes and the pinned-source check fails.

This tests actual content sensitivity and source identity.

### M15 — W2-agree generic-rank corruption

Change `generic_rank_sequence` in one route while preserving `field` and `E`.

Expected result: `W2-agree` fails.

Currently, this mutant would escape the agreement check.

### M16 — W2-agree endpoint corruption

Change one endpoint record in one route.

Expected result: `W2-agree` fails.

### M17 — W2-agree d0 corruption

Change `d0_on_line` in one route.

Expected result: `W2-agree` fails.

### M18 — Empty E source

Delete all exceptional-root records from one route.

Expected result: `W2-E` fails.

This exposes the missing expected-root inventory.

### M19 — Root at interval endpoint

Create a quadratic whose root lies at an endpoint.

Expected result: the strict open-interval root test rejects it.

This exposes the `<= 0` defect.

### M20 — G4-d exact-root key substitution

Replace one expected exact-root-check key with another key while retaining four `True` values.

Expected result: NODE G4-d check fails.

### M21 — W1 summary duplication

Duplicate the matching rational candidate point.

Expected result: the source-consistency check should identify the duplicate.

Currently, `W1-summary` only requires:

```python
len(summ) >= 1
```

It does not require exactly one matching record.

### M22 — NODE source rank corruption

Change the source record's node ranks while leaving the displayed values unchanged.

Expected result: the corresponding NODE point check fails.

This tests the actual source side rather than merely changing the displayed dictionary.

### M23 — NODE G4-d classification corruption

Change the G4-d node classification or recorded type.

Expected result: the independent-source check fails.

The current code checks several relevant fields, but the mutant should explicitly test each one.

**My recommendation:** Do not simply add these mutants as a checklist. Each mutant must be run against the actual checking function, and its expected failing check must be asserted.

---

# 5. Scope: Does the script exceed §4c?

**Verdict: CORRECT, with one qualification**

I found no search for crossings, no new point generation, and no new Jordan classification.

The script reads existing files and performs consistency checks.

### Operations actually performed

- JSON file reading.
- SHA-256 calculation.
- JSON canonicalization.
- Exact rational parsing using `Fraction`.
- Polynomial evaluation at interval endpoints.
- Linear-factor root calculation.
- Comparisons of recorded ranks, types, intervals, and metadata.
- Self-test mutations applied to in-memory copies.

### Arithmetic

The arithmetic is limited to:

1. Exact polynomial evaluation at displayed interval endpoints.
2. Exact endpoint-sign comparison.
3. Exact linear-factor root calculation.

There is no new polynomial factorization or crossing search.

There is no new classification algorithm.

There are no newly generated witness points.

The NODE calculations use existing linear factors and existing recorded points.

### Important qualification

The script does calculate and compare information derived from existing certificates.

That is consistent with §4c as described.

However, the disclosure should accurately say that the script performs exact rational arithmetic for the displayed polynomial endpoint tests and the existing linear-factor roots.

It should not be described as merely checking textual equality.

**No scope violation identified.**

---

# 6. Determinism and portability

**Verdict: DEFECT**

There are several separate issues.

## 6.1 Machine paths

**Result: CORRECT**

The report does not print absolute input paths.

The source references are relative paths.

Different extraction directories should not, by themselves, change the report.

## 6.2 Dictionary order

**Result: DEFECT**

There are two related issues:

1. Canonicalization does not sort keys.
2. Some report output uses Python's `str()` representation of dictionaries.

For example:

```python
str(pts)
```

If source JSON key order changes, the printed representation can change.

That can change the REPORT DIGEST even when the underlying JSON data is semantically identical.

## 6.3 Line endings

**Result: DEFECT**

The raw-byte SHA checks are not line-ending independent.

The script explicitly detects CRLF but still compares the raw hash against the LF-derived displayed hash.

It adds an explanatory message:

> compare the canonical digests instead

But it does not actually substitute the canonical digest comparison.

Consequently, a CRLF version of a source file can fail the raw SHA check even though its canonical JSON content is unchanged.

This contradicts the intended release behavior.

## 6.4 Python version

**Result: UNCLEAR**

The script uses standard-library functionality, which is good.

The principal arithmetic and JSON operations are stable across modern Python 3 versions.

However, the script does not specify a minimum supported Python version.

More importantly, it relies on dictionary insertion order for report representations.

I would require an explicit supported Python version and deterministic report serialization.

## 6.5 Windows PowerShell 5.1

**Result: DEFECT / NOT ESTABLISHED**

There are two concerns.

First, stdout encoding and newline translation can differ between Windows environments.

Second, the report digest is calculated over:

```python
body = "\n".join(lines) + "\n"
report_digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
```

The digest is therefore calculated over LF-separated UTF-8 text.

But stdout is written through:

```python
sys.stdout.write(full)
```

On Windows, text-mode output may translate newlines.

Consequently, the bytes captured from stdout need not match the bytes used to calculate the reported digest.

The `--out` path is better because it explicitly specifies UTF-8 and `newline="\n"`.

However, the report does not require that output path.

### Required correction

Use one explicitly defined UTF-8/LF report representation for both:

- Digest calculation.
- File output.

Document the recommended PowerShell invocation.

Test the actual Windows execution path rather than assuming Linux behavior transfers.

## 6.6 Will the owner get the same REPORT DIGEST?

**UNCLEAR — NOT APPROVED**

I would not promise that yet.

For the supplied files, I obtained the same logical report content and reproduced the supplied ALL PASS result.

However, the implementation does not sufficiently establish portability across reordered JSON objects, alternate source line endings, and Windows stdout handling.

A successful Linux run is not evidence of an identical Windows report digest.

---

# 7. Appendix A: What is missing from the checking?

**Verdict: DEFECT**

The script checks a substantial portion of Appendix A, but several source-integrity checks need strengthening.

## 7.1 W1 summary uniqueness

**Check ID:** `W1-summary`

Current condition:

```python
len(summ) >= 1
```

This should be:

```python
len(summ) == 1
```

The displayed summary should correspond to exactly one matching source record.

## 7.2 W2 route agreement

**Check ID:** `W2-agree`

As discussed, this needs to compare the actual fields named in its description.

## 7.3 W2 exceptional-root inventory

**Check IDs:** `W2-E2-E`, `W2-N-E`

Require the expected exceptional-root records.

The current implementation can accept an empty E list.

## 7.4 NODE G4-d exact-check keys

**Check IDs:** `NODE-1/10-G4d`, `NODE--1/10-G4d`

Require the expected four keys, not merely four true values.

## 7.5 Canonical source identity

**Location:** Lines 96 and 283–302

The release note explicitly anticipates canonical-content digests.

The script currently:
- Prints canonical digests.
- Checks raw-byte SHA values for four files.
- Checks the G4-d manifest against its raw SHA.

It does not validate all five canonical digests against pinned expected values.

That needs to be resolved.

## 7.6 NODE source provenance

The result file and G4-d file are checked, but the script should make the provenance relationship clearer.

For each node, the report should explicitly identify:

- The matching `result.json` entry.
- Its linear factor.
- Its recorded point.
- Its corresponding G4-d entry.
- The exact-root checks that were re-confirmed.

The information is mostly present in the checks, but the report could be more auditable.

I do not recommend adding any new mathematical computations to achieve this.

---

# 8. Additional observations

These are not necessarily independent defects, but they matter before release.

### A. The report currently says ALL PASS

That is technically an accurate description of the implemented checks and self-tests.

It is not evidence that all the advertised properties have been established.

This distinction should be preserved in the release review.

### B. The script does not validate its own displayed values against the Paper 3 Markdown file

The `DISPLAYED` dictionary is copied by hand.

That is permitted by the design, but it means the script checks the supplied source files against its own hard-coded transcription.

It does not independently establish that the transcription matches the accepted document.

My comparison in Section 1 found the transcription correct.

The release documentation should make the manual transcription process explicit.

### C. The version is still a calibration version

The script identifies itself as:

`gen43-p3-witness-check 1.0 (2026-12-10)`

But its filename identifies it as a calibration copy.

That distinction should be resolved in the release artifact.

The calibration copy should not be mistaken for the approved release script.

### D. The accepted paper text

I found no reason to recommend changing the accepted mathematical claims.

In particular, the following restrictions must remain intact:

- C7 covers +r at 45 points and −r at 41 only.
- τ = ±1 remains outside the admissible ray-chart domain.
- No classification at τ = ±1 is claimed.
- Higher-multiplicity points remain observations only.

Nothing in my review justifies changing those statements.

The corrections belong in the script and authorized release details, not in the accepted mathematical text.

---

# 9. Consolidated review results

| Review area | Verdict | Principal finding |
|---|---|---|
| 1. DISPLAYED values | CORRECT | Exact transcription |
| 2. W1-root | DEFECT | Uses `<= 0` |
| 2. W2-root | DEFECT | Same mathematical defect |
| 2. W2-E | DEFECT | Missing expected-root inventory |
| 2. W2-agree | DEFECT | Checks only two of six advertised categories |
| 2. NODE | DEFECT | G4-d key-set validation insufficient |
| 3. Canonical digest | DEFECT | Missing `sort_keys=True` |
| 3. Canonical self-test | DEFECT | Does not test key reordering |
| 4. Self-test mutants | DEFECT | Important source defects untested |
| 5. Scope | CORRECT | No prohibited search or classification |
| 6. Determinism | DEFECT | Key order and output handling |
| 6. Windows portability | UNCLEAR | Not established |
| 7. Appendix A coverage | DEFECT | Several source-integrity gaps |

---

# 10. Final verdict

## REJECT — CALIBRATION COPY NOT APPROVED FOR RELEASE

This is not a rejection of Paper 3, its accepted text, or the underlying witness records.

It is a rejection of this particular script as a release-ready verification artifact.

The script has a sound overall design. Its hard-coded displayed values are correct, and its scope is appropriate.

However, the defects are not merely cosmetic. They affect whether the script establishes the claims it says it establishes.

### Required changes

**1. Correct the root-isolation function.**

Replace the non-strict endpoint-product condition with strict inequality.

Apply the correction to both W1-root and W2-root.

**2. Strengthen both W2-E checks.**

Require the expected exceptional-root inventory, including exact roots −1 and +1.

Prevent an empty or incomplete E list from passing.

**3. Repair W2-agree.**

Compare all fields named in the check description:

- Field.
- Generic ranks.
- Generic type.
- E.
- Endpoints.
- d0 on line.

**4. Strengthen NODE G4-d validation.**

Require the exact expected four-key set for `exact_root_checks`, with every value true.

**5. Correct gen43-canon/1.**

Add `sort_keys=True` to canonical serialization.

**6. Expand canonicalization self-tests.**

Include:
- Key-order permutation.
- Content alteration.
- LF/CRLF equivalence.
- Indentation equivalence.
- BOM handling.

**7. Implement pinned canonical-source verification.**

The release must actually verify canonical-content digests rather than merely printing them.

Reconcile this with the existing raw-byte SHA checks.

**8. Expand source-defect mutants.**

At minimum, add the missing mutants M13–M23 described above, prioritizing W2 agreement, missing E records, endpoint roots, and NODE source corruption.

**9. Require uniqueness for W1-summary.**

Change the matching-record requirement from at least one to exactly one.

**10. Stabilize report generation.**

Use deterministic representations and a single explicitly defined UTF-8/LF byte sequence for report generation and digest calculation.

**11. Establish Windows portability.**

Run the corrected script using Python 3 under Windows PowerShell 5.1.

Verify that the resulting REPORT DIGEST matches the approved reference digest.

**12. Produce a new release candidate.**

Do not overwrite the calibration copy.

Preserve it for the adversarial review record. Give the corrected artifact a distinct release-candidate filename and version.

---

### Owner-facing conclusion

The most important finding is that the calibration copy can report ALL PASS while failing to establish several properties its descriptions explicitly promise.

In particular:

- The root test is mathematically weaker than documented.
- The route-agreement test omits four advertised comparisons.
- The canonical digest does not implement its own specification.
- The self-test does not expose these weaknesses.

The good news is that these are identifiable, localized corrections. I found no reason to expand the mathematical scope of Step 1 or revisit the accepted Paper 3 results.

**My recommendation is to return this calibration copy to Claude for correction, then submit a new release candidate for a second adversarial review.**

No execution or release authorization is granted by this review.