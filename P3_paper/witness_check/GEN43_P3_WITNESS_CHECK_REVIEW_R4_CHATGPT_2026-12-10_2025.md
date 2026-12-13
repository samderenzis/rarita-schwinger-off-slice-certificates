# GEN43 Paper 3 — Adversarial Review R4

**Owner:** Sam DeRenzis  
**Builder:** Claude  
**Artifact:** `GEN43_P3_WITNESS_CHECK_V1_2_2026-12-10_2010.py`  
**Version:** 1.2 — Release version  
**Review mode:** AI-only  
**Review date:** December 10, 2026

# Executive verdict: ACCEPT

I inspected the complete version 1.2 script, its diff from RC2, Claude's response, the builder's report, and both Windows execution files supplied by the owner.

I also independently executed version 1.2 against the supplied source files.

**My independently reproduced result:**

| Item | Result |
|---|---|
| Checks | 55 |
| Self-test items | 60 |
| Overall result | ALL PASS |
| Exit code | 0 |
| REPORT DIGEST | `ebb68e296096cc290602321c2b0361a54024ba7c2ae4f854353d62822cde8d67` |

This matches the builder's report and the owner's Windows version 1.2 report.

---

## 1. Status of the five R3 required changes

**Verdict: ALL FIVE MADE**

| # | Required change | Status | Finding |
|---|---|---|---|
| 1 | Make NODE linear-factor expectation literal | MADE | Line 379 uses `["0", "1"]` |
| 2 | Replace floating-point sorting with exact Fraction sorting | MADE | Lines 340 and 352 |
| 3 | Clarify row-rendering disclosure | MADE | Docstring identifies `CONTEXT["W2_b2"]` |
| 4 | Include owner's Windows execution record | MADE | Both Windows reports are supplied |
| 5 | Preserve RC2 unchanged and issue distinct release version | MADE | Version 1.2 is a separate artifact |

No outstanding R3 requirement remains.

## 2. Does the diff change anything beyond the authorized changes?

**Verdict: CORRECT**

I inspected the complete diff.

It contains:

- Three code corrections requested in R3.
- The version-string update.
- The corresponding docstring and invocation updates.

The three code corrections are:

1. Exact Fraction sorting.
2. Literal NODE linear-factor expectation.
3. No additional mathematical operation.

I found no unrelated changes to:
- DISPLAYED values.
- Source hashes.
- Canonicalization.
- Witness checks.
- Self-test mutants.
- Report generation.
- Mathematical classifications.

**The diff is appropriately limited.**

## 3. Owner's two Windows execution files

**Verdict: CORRECT**

Both files reached me and were inspected.

### Windows RC2 run

File: `GEN43_P3_WITNESS_CHECK_RC2_OWNER_RUN_2026-12-10_1827.txt`

| Item | Result |
|---|---|
| Checks | 55 |
| Self-test items | 60 |
| Overall result | ALL PASS |
| REPORT DIGEST | Matches RC2 builder |

Digest:

`fd408ab0009cbe65117da2752e6bedd9e491751219b251b3df90a6e246ba2c7b`

### Windows version 1.2 run

File: `GEN43_P3_WITNESS_CHECK_V1_2_OWNER_RUN_2026-12-10_1833.txt`

| Item | Result |
|---|---|
| Checks | 55 |
| Self-test items | 60 |
| Overall result | ALL PASS |
| REPORT DIGEST | Matches version 1.2 builder |

Digest:

`ebb68e296096cc290602321c2b0361a54024ba7c2ae4f854353d62822cde8d67`

### Cross-platform comparison

| Version | Linux builder | Owner's Windows PC | Match |
|---|---|---|---|
| RC2 | fd408ab0…a2c7b | fd408ab0…a2c7b | YES |
| 1.2 | ebb68e29…d8d67 | ebb68e29…d8d67 | YES |

This is the cross-platform reproduction evidence that was missing in R3.

**One precision note:** The supplied `--out` files establish the reported ALL PASS results and matching digests. They do not independently record the operating-system process exit status. My own execution returned exit code 0.

I found no discrepancy in either Windows report.

## 4. Any new defect?

**Verdict: NO**

I checked the three code changes individually.

### Exact Fraction sorting

The revised implementation uses:

```python
sorted(F(r[1]) for r in roots)
```

and:

```python
sorted(ep.keys(), key=F)
```

This removes unnecessary floating-point conversion.

It is appropriate for the exact-rational checking design.

### NODE linear-factor expectation

The revised implementation uses:

```python
theta_p = ["0", "1"]
```

This correctly represents the recorded linear polynomial for the displayed value:

\[
\theta=0.
\]

It removes the additional calculation identified in R3.

### Row-rendering disclosure

The docstring now explicitly identifies the separately pinned:

```python
CONTEXT["W2_b2"]
```

and explains its source comparison.

This accurately describes the implementation.

I found no new mathematical or technical defect.

---

# 5. Final release assessment

The earlier review rounds identified and resolved the following issues:

| Review round | Principal issues | Status |
|---|---|---|
| R1 | Three planted defects | Corrected |
| R2 | Canonicalization, source agreement and transcription weaknesses | Corrected |
| R3 | Exactness, disclosure and Windows evidence | Corrected |
| R4 | Final confirmation | Passed |

The accepted Paper 3 text remains untouched.

The following restrictions remain respected:

- C7 covers +r at 45 points and −r at 41 only.
- τ = ±1 remains outside the admissible ray-chart domain.
- No classification at τ = ±1 is claimed.
- Higher-multiplicity points remain observations only.
- No new witness points or Jordan classifications are introduced.

The script remains within outline v3, §4c.

---

# FINAL VERDICT

## ACCEPT — VERSION 1.2 APPROVED AS THE RELEASE VERSION

**No further changes are required by this adversarial review.**

The release artifact is:

`GEN43_P3_WITNESS_CHECK_V1_2_2026-12-10_2010.py`

The approved reference REPORT DIGEST is:

```text
ebb68e296096cc290602321c2b0361a54024ba7c2ae4f854353d62822cde8d67
```

The owner can reproduce this result on his Windows PC using the supplied command and his source archive copies.

**Final assessment:** The script has passed four rounds of adversarial review, its original planted defects have been corrected, its source and transcription checks are in place, and the Linux and Windows reports agree exactly.

The Appendix A witness-check script is accepted as release version 1.2.

This approval concerns the script only; it does not authorize any subsequent release or execution work beyond the scope already specified.