# GEN43 / BHMAP Track B — Stage B Adversarial Review
**Audit date:** November 27, 2026  
**Owner:** Sam DeRenzis  
**Implementer:** Claude (Anthropic)  
**Auditor:** ChatGPT (OpenAI), GPT-6  
**Review type:** AI-assisted adversarial audit; not human verification.

## Executive verdict

**NOT ACCEPTED — insufficient release artifacts supplied for a complete technical audit.**

There is one immediately reproducible package-integrity discrepancy:

The first uploaded ZIP is not the Stage B release package identified in the review instructions. It is a review kit.

Its actual SHA-256 does not match the expected release digest.

The frozen paper bundle passes its SHA-256 check and its internal checksum manifest.

I inspected the supplied review materials and verified their internal checksums. However, I cannot honestly certify the Stage B implementation, verifier soundness, mutation classifications, or mathematical bounds without the actual Stage B source package.

This is an incomplete audit, not a finding that the underlying mathematics or implementation is incorrect.

---

# A. EXECUTED / READ ONLY / NOT CHECKED

## 1. EXECUTED

These operations were actually performed.

| Operation | Result |
|---|---|
| Open release-review ZIP | PASS |
| Calculate release-upload SHA-256 | PASS — calculated |
| Compare release-upload digest with expected digest | **FAIL — mismatch** |
| Test release-review ZIP integrity | PASS |
| Extract release-review ZIP | PASS |
| Calculate frozen paper ZIP SHA-256 | PASS |
| Compare frozen paper digest with expected digest | PASS |
| Test frozen paper ZIP integrity | PASS |
| Extract frozen paper bundle | PASS |
| Verify review-kit SHA256SUMS | PASS — 10/10 entries |
| Verify frozen paper SHA256SUMS.txt | PASS — 129/129 entries |
| Read release record | PASS |
| Read review instructions | PASS |
| Read supplied code-review prompt | PASS |
| Read supplied blind determinant derivation prompts | PASS |

### Actual SHA-256 results

**Package 1: Uploaded first ZIP**

Expected:

```text
b41063b7e5854fd809e4f4a0df4ab1fb8f7a4ef6e5ee586715825600eb911fff
```

Actual:

```text
62b7b91dbd58f488e6b5e823447986e8e4a22fbf006a52c5d554757e9f657021
```

Result: **MISMATCH**

The uploaded archive is named:

```text
GEN43_STAGE_B_REVIEW_KIT_2026-11-27_1545.zip
```

Its contents confirm that identification.

It contains:
- Release record.
- Review instructions.
- ChatGPT review prompts.
- Perplexity review prompts.
- Review-kit SHA256SUMS.

It does not contain the Stage B implementation.

**Package 2: Frozen paper bundle**

Expected:

```text
5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4
```

Actual:

```text
5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4
```

Result: **PASS**

The archive also passed ZIP integrity testing.

Its internal checksum manifest passed all 129 entries.

### Important distinction

The review-kit SHA256SUMS is valid.

However, that manifest verifies the review kit's ten files. It does not verify the missing Stage B release package.

These are different artifacts.

## 2. READ ONLY

I inspected the following supplied materials:

| File | Result |
|---|---|
| GEN43_STAGE_B_B6_RELEASE_RECORD_2026-11-27_1545.md | Read |
| 00_README_FOR_SAM.md | Read |
| SHA256SUMS | Read and verified |
| chatgpt/C4_FULL_AUDIT.md | Read |
| perplexity/P2_CODE_REVIEW.md | Read |
| chatgpt/C1_BLIND_DERIVATION_detS0.md | Read |
| perplexity/P4_BLIND_DERIVATION_detS0_OPTIONAL.md | Read |

The release record provides useful information about the claimed results.

In particular:

- 213 unit tests reportedly passed.
- Stage B reportedly passed its 98 negative controls.
- The planted-bug runner reportedly passed 144/144.
- Mutation scanning reportedly scored 521/556 (93.7%).
- Theorem 4.4 off-slice remains HYP.
- Human expert review remains outstanding.

These are recorded owner results, not independently reproduced results.

## 3. NOT CHECKED

The following requested operations could not be completed because the actual release archive was not supplied.

| Requested operation | Status | Reason |
|---|---|---|
| Unit tests | NOT CHECKED | Source package missing |
| Stage A selftest | NOT CHECKED | Source package missing |
| Stage B pipeline | NOT CHECKED | Source package missing |
| g5_svscaling.py | NOT CHECKED | Source package missing |
| Verifier soundness audit | NOT CHECKED | Implementation files missing |
| Bernstein enclosure audit | NOT CHECKED | boxcheck.py missing |
| Interval arithmetic audit | NOT CHECKED | interval.py missing |
| Algebraic evaluator audit | NOT CHECKED | aeval.py missing |
| G5 B5/B6 handler audit | NOT CHECKED | Handler files missing |
| M0 provenance audit | NOT CHECKED | Implementation file missing |
| Mutation survivor classification | NOT CHECKED | B6.5 addendum missing |
| det S⁰ closed-form verification | NOT CHECKED | B6.4 addendum missing |
| B6 strip-bound verification | NOT CHECKED | Certificates and implementation missing |

The three specifically requested reports also were not present:

```text
GEN43_STAGE_B_B6_REPORT_2026-11-27_0200.md

KNOWN_ISSUES_B6.md

GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md
```

I will not substitute the release record for those documents.

---

# B. FINDINGS TABLE

| ID | File / section | Severity | Description | How to reproduce | Suggested fix |
|---|---|---|---|---|---|
| B-01 | Uploaded release ZIP | HIGH | Uploaded artifact does not match the expected release SHA-256. | Calculate SHA-256 of uploaded ZIP. | Supply the actual release archive. |
| B-02 | Review-kit README | MEDIUM | The uploaded archive is explicitly a review kit, not the Stage B implementation. | Inspect ZIP contents. | Upload the implementation package separately. |
| B-03 | Release record §1 | MEDIUM | Owner execution results are recorded but cannot be independently reproduced from supplied artifacts. | Attempt to locate `gen43_trackb/`. | Include source, tests, scripts and reference outputs. |
| B-04 | B6.5 addendum §2c/2d | HIGH | The 35 mutation survivors cannot be individually assessed. | Attempt to locate B6.5 addendum and mutation report. | Supply the addendum and complete mutation results. |
| B-05 | Verifier implementation | HIGH | Soundness cannot be established without inspecting the actual handlers and supporting arithmetic. | Attempt to locate `mv/verifier.py`. | Supply the implementation and certificates. |
| B-06 | B6.4 addendum | HIGH | The determinant identity and strip bounds cannot be independently compared. | Attempt to locate B6.4 addendum and relevant certificates. | Supply the exact polynomial expressions and certificates. |

### B-01 deserves particular attention

The expected release digest is:

```text
b41063b7e5854fd809e4f4a0df4ab1fb8f7a4ef6e5ee586715825600eb911fff
```

The actual uploaded archive digest is:

```text
62b7b91dbd58f488e6b5e823447986e8e4a22fbf006a52c5d554757e9f657021
```

This is not a minor discrepancy.

The release record identifies the implementation archive separately from the review kit.

I cannot establish that the supplied review kit corresponds to the exact implementation that produced the recorded results.

---

# C. OVERCLAIMS LIST

Because the implementation reports and certificates were not included, these are provisional audit observations about the supplied release record, not findings that the underlying claims are false.

### C-01 — Characteristic roots

Release record §2:

> All characteristic roots real on certified boxes covering about 97.5 % of C₀ for μ ∈ [0.10, 0.17], all directions (B40 + B14 equivariance)

**Actually supported by supplied material:**

The release record reports this result and assigns EXACT (M-V) + DERIVED status.

I cannot independently establish:
- Whether the boxes cover the stated percentage.
- Whether the certificates establish the claimed inequalities.
- Whether B14 equivariance covers every direction.
- Whether the domain boundaries are handled correctly.

**Disposition:** NOT INDEPENDENTLY VERIFIED.

### C-02 — Jordan classification

Release record §2:

> Off-slice light-cone crossings (B36): Jordan type J2 ⊕ 3J1

**Actually supported by supplied material:**

The owner reports an EXACT classification agreeing with numerical cross-checks.

The numerical agreement is corroboration, not an independent proof.

The actual Jordan certificates were unavailable.

**Disposition:** NOT INDEPENDENTLY VERIFIED.

### C-03 — Semisimplicity

Release record §2:

> τ = 0 double roots (B37) and zero-speed points (B41): semisimple

**Actually supported by supplied material:**

The release record reports exact classifications.

It does not provide the certificates needed to establish whether the result holds:
- At every point on the claimed surface.
- Only at selected points.
- Under the complete set of parameter restrictions.

The release record itself identifies whole-surface zero-speed rank as an open item.

That distinction must remain explicit.

**Disposition:** NOT INDEPENDENTLY VERIFIED.

### C-04 — Determinant factorization

Release record §2:

> det S⁰ = ∏ over σ₀, σ₁₂ of [s + i(σ₀g + σ₁₂c₁₂ + σ₀σ₁₂c₃₄]; τ-independent; all 35 B6 strip bounds inside C₀

**Actually supported by supplied material:**

The release record claims an exact determinant identity and reports that both transcriptions agree.

However, both transcriptions were AI-written from the same frozen text.

Their agreement establishes code consistency, not independent mathematical confirmation.

The supplied review kit contains blind derivation prompts, but not the corresponding derivation results.

**Disposition:** NOT INDEPENDENTLY VERIFIED.

### C-05 — Mutation testing

Release record §1:

> 521/556 = 93.7 %

**Actually supported by supplied material:**

The release record reports a 93.7% mutation score.

That number does not independently establish that the 32 survivors classified as equivalent really are equivalent.

Nor does it establish that the three unresolved Miller–Rabin survivors are harmless.

The classification arguments require inspection.

**Disposition:** NOT INDEPENDENTLY VERIFIED.

### C-06 — Theorem 4.4

Release record §5:

> Theorem 4.4 off-slice | HYP

This classification is appropriately conservative.

**Disposition:** RETAIN HYP.

There is no justification in the supplied material for upgrading it.

---

# D. FINAL DISPOSITION

## NOT ACCEPTED

This disposition concerns the requested adversarial acceptance of Stage B, not the correctness of the underlying research.

### Items preventing acceptance

1. **Release integrity:** The supplied first ZIP does not match the expected release digest.

2. **Missing implementation:** The actual Stage B source package was not supplied.

3. **Missing reports:** The B6 report, B6.1–B6.5 addenda, known-issues document and hypothesis table were unavailable.

4. **Missing certificates:** The mathematical certificates necessary to check the determinant and strip bounds were unavailable.

5. **Unverified mutation classifications:** The 35 survivors could not be individually audited.

6. **Unverified verifier soundness:** No conclusion about false claims receiving CERTIFIED can responsibly be made without examining the implementation.

### What this verdict does cover

I accept the following limited findings:

- The frozen paper ZIP has the correct SHA-256.
- Its ZIP integrity check passed.
- Its 129 internal checksums passed.
- The uploaded review kit has internally consistent checksums.
- The uploaded review kit is not the expected Stage B release ZIP.
- The supplied release record preserves HYP for the off-slice Theorem 4.4.
- Owner-reported test results cannot be represented as independently reproduced results.

### What this verdict does NOT cover

I am not accepting or rejecting:

- The mathematical correctness of the Stage B model.
- The soundness of the certificate verifier.
- The correctness of the 35 mutation survivor classifications.
- The exact determinant factorization.
- The B6 strip bounds.
- The reported 97.5% coverage.
- The claimed Jordan classifications.
- The correctness of the owner-reported execution results.

Those remain unaudited.

---

## What I need to finish the audit

Please upload the actual file:

```text
GEN43_TRACKB_STAGE_B_B6_FINAL_2026-11-27_1545.zip
```

Expected SHA-256:

```text
b41063b7e5854fd809e4f4a0df4ab1fb8f7a4ef6e5ee586715825600eb911fff
```

The review kit is already available, and the frozen paper bundle passed verification. There is no need to upload those two again.

**My recommendation:** Do not record Stage B as AI-audited or accepted yet. The correct status is **RELEASED FOR REVIEW — AUDIT INCOMPLETE**.

Once the correct implementation archive is supplied, the verifier soundness audit should take priority over the mutation score. A single false CERTIFIED result is substantially more consequential than a lower mutation score.