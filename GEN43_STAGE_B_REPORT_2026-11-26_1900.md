# GEN43 Track B — Stage B report: M2-B symbolic prerequisites (B1)

- **Date:** 2026-11-26 19:00 CT.
- **Author:** Claude (implementer).
- **Review status:** none. This is not human verification. AI agreement is not human review, and passing tests do not establish mathematical correctness.
- **Authorization:** `GEN43_STAGE_B_AUTHORIZATION_2026-11-26_1742.md`. Owner's words: *"Stage B authorized: M2-B symbolic prerequisites only, read-only access to the frozen G-5 definitions."*
- **Baseline:**
  - Plan v0.2.7 (`293a85cf…3939d`).
  - Stage A R3 (`7ad6f647…a0fb`), frozen and unmodified. Stage B is a new package derived from a copy.
- **Frozen input:** `rarita-schwinger-off-slice_github_2026-11-25_2230.zip` (`5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4`).
  - It was read as text and data only.
  - **No frozen code was executed.** No frozen file was modified.

## 1. Summary

| Plan step | Result |
|---|---|
| 1. Authorization record | written |
| 2. M0 on the real bundle | **PASS**: 129/129 manifest entries match |
| 3. First Stage B commit (B1) | done: `fullmatch` fix, `input_hashes` binding, consumer rules |
| 4. Variable-dependence review | done: certified dependence for every object (§4) |
| 5. M2-B prerequisite certificates | **12/12 CERTIFIED** by M-V (§5) |
| 6. Owner Windows re-run, reviewer | **pending** |
| 7. U-item reclassification | **not done**; proposals only (§8) |

Test evidence on Linux (Python 3.13.18, SymPy 1.14.0 for generation only):

- **Stage B pipeline:** ALL PASS. Deterministic digest `db04567d36af0ce9646634a428fbbf50f711676bf5bf3d7bf1d4ec5c0da4d152`. This was reproduced twice, and regenerated certificates are byte-identical to the shipped ones.
- **Negative controls:** 30/30 give the expected verdict.
  - 29 are mutated certificates.
  - 1 is a positive control. Its pre-set expectation was wrong; see §6.
- **Unit tests:** 57/57 OK (28 Stage A + 29 Stage B).
- **Stage B planted bugs:** 28/28 caught.
- **Stage A regression:**
  - Self-test ALL PASS. All 219 Stage A verdict files are unchanged; only version and status strings differ.
  - 51/51 Stage A planted bugs caught. Two mutant patterns were updated to the B1 code with the same effect.

## 2. M0 on the real bundle

- **Trust anchor (Option B, owner decision; deviation from §3 M0 item 1, see the authorization record):**
  - Owner zip digest `5d92969c…62d4`, computed by the owner with `certutil` on his PC. It matches the uploaded copy.
  - Derived anchor (SHA-256 of `SHA256SUMS.txt` from the verified zip bytes): `4cd4f3c1740b00ec2b5143965d1c02b2f22da8e59f45af715d8f506376c13dcc`.
- **Staging layout:** the manifest lists paths as `rarita-schwinger-off-slice/<file>`, relative to the folder above it (CONVENTIONS.md says so). M0 requires a plain manifest name in the bundle root, so the staging root is that folder, and the manifest bytes, unchanged, are also placed at the root.
  - M0's own logic was not changed for this.
  - The only unlisted file is the manifest's in-tree copy, which by design does not list itself.
- **Fail-closed behaviour:** a wrong owner digest stops the run before anything in the zip is read. This is tested, both with a consistent file-plus-entry replacement inside the zip and with traversal, backslash and outside-top member names.
- **Verified bytes only:** callers use the bytes M0 returns. Each M0 input is cross-checked against the verified zip member.

## 3. First Stage B commit (B1), carried over from the Stage A acceptance

1. **`m0_provenance`:** `MANIFEST_NAME_RE` and `HEX64` now use `fullmatch`. With `.match`, the name `"SHA256SUMS\n"` was accepted; this was confirmed before the fix.
2. **`input_hashes` binding** (`verify(cert, verified_inputs, input_bytes)`):

   | Condition | Result |
   |---|---|
   | Malformed `input_hashes` | ERROR |
   | Name not in the M0 record, or digest differs | ERROR (MISMATCH) |
   | Every entry matches | status `VERIFIED against M0 record` |
   | A `system: "G-5"` claim with no or unverified binding | CERTIFIED is lowered to INCONCLUSIVE |

   A handler receives frozen bytes only for files named in that certificate's `input_hashes` whose SHA-256 equals both the certificate and the M0 record.
3. **Consumer rules** (`dependency_uses`):
   - A consumer of a `krawczyk` certificate must state existence, uniqueness or regularity. The dependency's `requested` set must include {K-Y, K-EX}, {K-Y, K-EX, K-UN} or {K-RG} respectively.
   - A consumer of `algebraic_generators` must name the generators it uses, and each must be present exactly once.
   - An unstated use gives INCONCLUSIVE.

## 4. Variable-dependence review (plan §3 table; U6, U29)

### Declared coordinates (exact reparametrizations; recorded in every certificate)

- λ̃ = √6·λ, so λc₁ = iλ̃/16 (c₁ = i√(3/128)) and q = (1 + ε)λ̃m/3.
- **Ray mode** fixes m² = 823/142944 (the witness) and uses **μ := λ̃m = √6·m·λ**. Then λ̃² = μ²/m², ελ̃m = εμ and λ̃m = μ. M-V checks that every monomial mᵃλ̃ᵇ has a − b even.
  - Every G-5 object lies in ℚ(i)[μ, ε, π′, τ], with no irrational constants.
  - **Branch:** λ > 0 ⇔ μ > 0.
  - λ² = μ²/(6m²). Witness λ² = 1/2 ⇔ μ² = 3m² = 823/47648.
- **Ray:** ξ′ = (2τ, 0, 1 − τ², 0) = (1 − τ²)·(s, 0, 1, 0), with s = 2τ/(1 − τ²), as in the frozen records.
  - P and L are homogeneous of degree 1 in ξ, so statements transfer via the factor 1 − τ² ≠ 0.
  - |ξ′| = 1 + τ² > 0 for every real τ.
  - **Name clash (GEN10):** this τ is GEN10's s. The off-slice s is s = 2τ/(1 − τ²).
- **General mode** (symbolic m, λ̃, ε, π′, ξ₁..ξ₄; b₁ = 1, b₂ = 1/3) is used for LL† and LP = C₁L. An identity in indeterminates holds at the witness in particular.

### Certified dependence (exact variable occurrence, computed by M-V)

| Object | Depends on | Certificate |
|---|---|---|
| L(ξ) | ξ only (linear); on the ray, τ only. No parameters, no π′ | B01, B02 |
| C₁(ξ) | ξ, π′ | B03 |
| S⁰ | μ, ε only; diagonal; no τ, no π′ | B04 |
| det S⁰ = d₀ | μ, ε only. Even in μ. Invariant under (μ, ε) → (−μ, −ε). Product of four quadratics in (μ, εμ) | B04 |
| d₀·P (numerator) | μ, ε, π′, τ (general mode: m, λ̃, ε, π′, ξ) | B03, B07 |
| K̂ (kernel chart) | τ only (general ξ: ξ only); no parameters | B06 |
| chart denominator δ | τ only: δ = (1 − τ)²(1 + τ)² = (1 − τ²)² | B06 |
| d₀·A | μ, ε, τ; **not π′** (frozen R5 re-certified on the ray); has odd powers of μ | B07 |
| M_r = A − rI₁₂ | the above, with r = \|ξ′\| = 1 + τ² | B08 |
| Q̂ (dispersion factor) | x, μ, ε, τ; even in x | B09 |

### Findings for the parameter declaration (U6)

- **P depends on λ, not only on λ², at fixed ε.** d₀A contains odd powers of μ (B07). The transcription is invariant under (λ, ε) → (−λ, −ε) (B07, for d₀A and d₀) and under (m, λ) → (−m, −λ), which was SymPy exploration only and is not certified.
  - **Proposal (not applied):** declare λ as the primary coordinate, used here as μ ∝ λ, with λ > 0. T2 rectangles would then be in the plan's (λ, ε) form, or equivalently (μ, ε).
  - A rectangle written in λ² must evaluate at λ = +√(λ²), which makes μ irrational at most points. The (λ, ε) form avoids this.
- **The off-slice offset enters through εμ ∝ q − q_slice.**
  - It is certified that d₀ (all four of its factors) depends on (μ², εμ).
  - Whether *all* of P depends only on (λ², q − q_slice) is **NOT established**. Invariance under the joint flip is certified; expressibility in (μ², εμ) alone is not checked for P.
- **det S⁰ is independent of the crossing variable** (no τ; B04). By the D-rule it is a parameter-only quantity: P at a T1 point, U over the parameter leaf Λ for T2.
  - Its zero set is the union of four explicit conics in (μ, εμ).
  - At the witness, d₀ is a constant multiple of the frozen (9803576ε² − 763140625)(39214304ε² − 4014616321) (B10).
- **The kernel chart is parameter-free.** Its denominator δ = (1 − τ²)² depends only on the crossing variable and vanishes exactly at τ = ±1, which is s = ∞, outside the ray chart.
- **D_n analog:** with the polynomial chart K̂, the denominator-clearing factor for (P − r)K̂ is d₀ alone, since K̂ already contains δ. At the witness this reproduces the frozen D_n = (τ² − 1)²(4η² − 27625²)(16η² − 63361²) exactly, up to a constant (B11). Here η = 11912·εμ, i.e. 35736·(q − q_slice).

## 5. M2-B certificates (all `system: "G-5"`, `QQI`, bound to M0-verified inputs)

M-V rebuilds every G-5 object itself from the definitions (`mv/g5.py`, exact Fraction arithmetic). Certificates supply only constants, claimed factorizations, Q̂, zero patterns, a box and the claimed dependence.

The **sources transcribed**, read as text from the bundle, are:
- `scripts/rs_model.py`: Γ, F, X, S^ρ, M = Γ^{0ak} (code `MMmat` = −`Mmat`), P = Psym, L = Lsym;
- `audit/RESTRICTED_SYMBOL_PROOF.md`: C₁.

| Plan M2-B item | Certificate | Statement certified (exact) | Class (D-rule) |
|---|---|---|---|
| Clifford (U1) | B00 | {Γᵃ, Γᵇ} = 2ηᵃᵇI; M = Γ^{0ak} = −Mmat; **det M = 81** | G |
| (a) rank L = 4 | B01, B02 | L L† = 3\|ξ\|² I₄ for real ξ (general and ray). Hence rank L = 4 for every ξ ≠ 0, and on the whole ray | G |
| (b)–(d) chart | B06 | K̂ = [−L₁L₂₃₄; δI₁₂] with L₁² = δI₄, L K̂ = 0, rows 4..15 = δI₁₂, δ = (1 − τ²)². So rank K̂ = 12 and span K̂ = ker L wherever τ ≠ ±1 | G with stated denominator; δ ≠ 0 ⇔ τ ≠ ±1 |
| (e) LP = C₁L | B03 | L·(d₀P) = d₀·C₁·L identically in (m, λ̃, ε, π′, ξ); hence LP = C₁L wherever d₀ ≠ 0 | G (d₀ ≠ 0) |
| (f) PK = KA | B07 | K̂Â = δN with N = M⁻¹(d₀P)K̂ and Â = rows 4..15 of N. Â/δ exact; A := Â/(δd₀). d₀A polynomial and π′-free. Zero blocks: rows 0–3 supported in columns 0–3, rows 8–11 in columns 8–11 | G (d₀, δ ≠ 0) |
| (g) R8 | B08 | The outer 4×4 diagonal blocks of A − r have rank ≤ 2 identically (all 3×3 minors vanish). With the zero blocks, rank M_r ≤ 2 + 4 + 2 = **8**. This is a new structural proof; it does not use the frozen grid argument | G (d₀ ≠ 0) |
| (h) det S⁰ | B04, B05 | d₀ = c·∏ of four quadratic factors in (μ, εμ) (B04). **Example only:** every factor has a strict sign on μ ∈ [13/100, 133/1000] (it contains μ_w ≈ 0.13143) × ε ∈ [−8, 8], so d₀ ≠ 0 there (B05) | parameter-only (P/U over Λ) |
| (i) dispersion (U17) | B09 | char_A = det(x − A₀₀)·det(x − A₁₁)·det(x − A₂₂) by block structure. **d₀·det(x − A) = (x² − \|ξ′\|²)⁴·Q̂(x)** exactly, with Q̂ even in x and lc_x Q̂ = d₀ | G (d₀ ≠ 0) |
| transcription check | B10 | At the witness: d₀ = const × frozen lc_x(Q) (RESTRICTED_SYMBOL_PROOF R6). At the slice crossing (τ = 1/10, ε = 0): Q̂(r) = ∂ₓQ̂(r) = 0 and ∂ₓ²Q̂(r) ≠ 0, i.e. alg = 4 + 2 = 6, as in JORDAN_STRUCTURE_COMPLETE | — |
| transcription check | B11 | M-V's own D_n(P − \|ξ\|)K equals the **frozen recorded matrix M(τ, η)** (`data/m2_extended_certificate.json`, read from M0-verified bytes) in all 192 entries | — |

**What B10/B11 do and do not show.** They detect errors in *this* transcription relative to the frozen pipeline's own outputs. They cannot detect an error in the frozen definitions (`rs_model.py`) themselves: shared input. They are code consistency, not independent confirmation.

**Not done in Stage B, each with its reason:**

- **The 8×8 minor of D_n(P − r)K:** this is a T1/T2 leaf item (Stage E). It depends on τ through r, so its class is U over the crossing domain.
- **det(a̸ + b̸γ⁵) = (a² + b²)² (U2):** this is an R-4 convention (γ⁵ in four dimensions), so it belongs to M2-A, which is not authorized.
- **General-ξ chart, A, R8 and dispersion (U7):** these are certified on the ray only. Off-ray coverage relies on the frozen rotation-equivariance result, which is SymPy-only and is not re-certified here.
- **m, b₁ and b₂ are fixed at the witness** in ray mode, as the plan specifies. π′ is symbolic in LP = C₁L. A is certified π′-free on the ray, and B11 at π′ = 1/3 confirms (P − r)K's π′-independence against the frozen matrix.

## 6. Verification of the verifier

**Negative controls (30):** wrong det M, wrong LL† factor, perturbed or dropped det S⁰ factors, wrong dependence claims, boxes containing a zero of det S⁰, wrong δ, oversized zero blocks, a false "even in μ" claim, perturbed and odd-in-x Q̂, a wrong slice point, wrong b₂ and m², a wrong π′/constant/η map, the QQ representation, the negative branch, wrong variable order, an input-hash mismatch, empty or unbound inputs. All give the expected verdict.

**Correction disclosed:** for B11 at π′ = 1/3, I pre-set "REFUTED". The run gave CERTIFIED, which is mathematically correct, because K ⊂ ker L and P_π′ − P_π″ vanishes on ker L (frozen R5). The control is now a positive control, labelled as corrected after the run.

**Planted bugs in the Stage B code (28/28 caught):**

- 12 transcription mutants. These are: the λc₁ factor, the q factor, the sign of Ein, the order in X, the sign of the (S⁰)⁻¹Sᵏ term, a dropped π′ term, F₃₄, Γ⁴, η₀₀, the sign of M, the coefficient of the q term, and the chart sign.
- 16 check-weakening mutants.

The first run caught 24/28. Two kinds of gap were closed:

1. **The (S⁰)⁻¹Sᵏ sign flip** passed every spectral check, including B10. B11's entry-level comparison now catches it. **Lesson:** spectral agreement with records does not pin the transcription.
2. **Three check-weakening mutants** (reduction comparison, the INCONCLUSIVE path of the det S⁰ box, R8 with vacuous 4×4 minors) had nothing to catch because every genuine claim is true. Unit tests that feed M-V deliberately broken objects now catch them.

## 7. Limitations and new code needing review

- **New M-V code (needs reviewer attention):**
  - `mv/gpoly.py`: Gaussian-rational polynomials.
  - `mv/g5.py`: the G-5 construction, a second transcription.
  - `mv/g5_claims.py`: 11 claim types.
  - The `QQI` representation, allowed only for `g5_*` claims; no sign or interval claims over ℚ(i).
  - The binding code in `verifier.py`.
- **One author:** the generator (SymPy) and M-V (Fractions) were both written by Claude from the same frozen text. Their agreement is code consistency.
- **SymPy is used only to generate certificates.** The verify path is standard library only.
- **Domain choices are deferred:** chart, det S⁰ and |ξ| domains for Stage E remain the owner's choice. B05 is an example box, not a selected domain.
- **The authorization's anchor deviation** (Option B) needs the reviewer's acknowledgement.

## 8. U-items: proposals only (no status changed)

| Item | Proposed disposition for the owner and reviewer |
|---|---|
| U1 | det M = 81: CERTIFIED by M-V (B00) in this representation; hand derivation still NOT VERIFIED by a human |
| U5 | LP = C₁L, R8, the det S⁰ formula and dispersion: CERTIFIED (B03, B08, B04, B09); the R8 proof is new and structural |
| U6 | Dependence table §4; propose primary coordinate λ (μ), λ > 0; P is not λ²-only at fixed ε |
| U7 | Ray chart valid for τ ≠ ±1 (B06); general-ξ chart: OPEN |
| U12 | Every M2-B item done here reduced to exact polynomial checks; no transcendental functions appeared |
| U17 | CERTIFIED on the ray, in the form d₀·char_A = (x² − \|ξ′\|²)⁴Q̂ (B09) |
| U18 | On the ray, \|ξ′\| = 1 + τ² > 0 identically; off the ray: OPEN |
| U26 | Partly: the crossing variable is τ (s = 2τ/(1 − τ²)) and \|ξ′\| = 1 + τ² is exact; the crossing function φ is not yet fixed (Stage C/E) |
| U29 | rank L: global (ξ ≠ 0). rank K and chart: τ only (δ). det S⁰: parameter-only. D_n: d₀ (parameter-only) × chart. 8×8 minor: OPEN, expected U over the crossing domain |

All other U-items are unchanged. **U15 stands:** no human verification exists for any item.

## 9. Status

- Stage A: ACCEPTED (frozen at R3).
- Stage B: work complete pending the owner's Windows run and review. Not self-declared accepted.
- U1–U31: OPEN / NOT VERIFIED (proposals above only).
- No G-5 or R-4 conclusion beyond the exact claims stated in §5.
- Phase 2.1 is CLOSED and FROZEN; no frozen file was modified.
- Stages C, D, E-T1, E-T2, Stage A-F, M2-F and M2-A are not authorized.
