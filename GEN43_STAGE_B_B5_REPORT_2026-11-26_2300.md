# GEN43 Track B — Stage B, revision B5: self-review, corrections and new exact results

- **Written:** 2026-11-26, by Claude. **Not human-verified.** AI agreement is not human review. Passing tests is not mathematical correctness.
- **Owner instruction (verbatim, 2026-11-26 22:07 CT):** *"Good i cannot use chagpt yet, do further analysis on the results see what you want to correct or enhance"*. This falls under the 21:03 CT authorization (*"i authorize it all"*). The work was pre-registered in `GEN43_B5_PREREGISTRATION_2026-11-26_2215.md` before any B5 computation.
- **Scope unchanged:**
  - Phase 2.1 is frozen; the frozen bundle is read only through the M0 record (129/129 MATCH).
  - No N0b or Phase 2.2 work was done.
  - Nothing was committed or pushed; Sam updates GitHub.
  - U1–U31 are unchanged.
- **Tags:**
  - **CERT:** M-V certificate, exact.
  - **EXACT-GEN:** exact arithmetic in the generator, not re-checked by M-V.
  - **NUM:** floating point.
  - **DERIVED:** follows from certificates by a short argument stated here.
  - **HYP:** hypothesis.

## 1. Summary

| ID | Pre-registered expectation | Outcome |
|---|---|---|
| E1 | τ = 0 off-light double roots semisimple, ranks (12, 8, 8) | **Met. CERT** at 3 points (B37) |
| E1′ | An exact off-slice crossing has ranks (12, 8, 7, 7) = J₂ ⊕ 3J₁ (frozen Theorem J); otherwise T-J′ stays NOT DONE | **Met. CERT** at 4 points (B36). Three lie inside C₀; one lies outside (see §3.1) |
| E2 | Tiling of C₀ for μ ∈ [1/20, 17/100], \|ε\| ≤ 0.9 × first det S⁰ zero; the τ = 0 tangency is handled by D = c·S² + τ²·R | **Partly met. CERT** for μ ∈ [1/10, 17/100] and \|ε\| ≤ min(0.9 × zero, 3): 39/39 leaves and 7 tilings (B38). **The scope is narrower than pre-registered** (see §3.3) |
| E3 | "det S⁰ = 0 bounds hyperbolicity": inside, real roots; just outside, one y < 0 | **No contradiction.** EXACT-GEN at 96 exact crossings of the curve, plus **CERT** at 2 pairs (B39). It remains **HYP** as a general statement |
| E4 | Wording audit of the B1–B4 reports | **6 errata** (§5). Nothing earlier was rewritten; the frozen reports stand as written, corrected here |

**Pipeline totals:**
- 142 certificates (85 from B1–B4 and 57 new), all CERTIFIED with inputs VERIFIED against the M0 record.
- 80/80 negative controls, 16 of them new.
- Regeneration is byte-identical.
- Deterministic digest `aa224dc949126321303c7ad6a3d2ad0ce041ebd0d1e96f93147724f9a52a7964`, the same on two runs (one with regeneration).

## 2. Corrections made to the code during B5

These are found by self-review and disclosed rather than silently fixed.

1. **The simple-root condition was computed but not enforced.**
   - The `g5_point_spectrum_theta` docstring said that `require_crossing` certifies r as a *simple* root of Q̂, and so algebraic multiplicity 4 + 1 = 5 at the light root via B09. The code computed `simple_root_of_Qhat` but never acted on it.
   - It is now enforced: a multiple root gives REFUTED.
   - No shipped certificate was affected, because all four B36 points do have a simple root. No negative control can reach this check (a genuine double crossing is not available), so a broken-object unit test covers it (`test_crossing_needs_simple_root`).
2. **Claim IDs containing "~" were rejected.**
   - The first integration run gave `batch_structure_status: FAIL`. The four B36 IDs contained `~`, which the claim-ID pattern rejects.
   - The single-certificate verification had certified them; only the batch structure check caught it. The IDs were renamed to `…-eps-approx-…`.
   - A unit test pins this behaviour (`test_claim_id_charset_enforced_in_batch`).
3. **The R > 0 proof could not be tested by any control.**
   - Its failure always coincides with a d0-sign failure on every true or perturbed box, so removing it would go unnoticed.
   - A broken-object unit test was added (`test_sq_box_needs_R_positive`). The standing lesson applies again: a check that no control can trip is untested.
4. **First B5 mutant run: 9/12 caught.** Three checks had no isolating control:
   - `require_crossing` ignored: the τ = 1/7 control was refuted anyway by its rank claim.
   - `A2_minus_y0` skipped: the y₀ = 1 control was refuted anyway by its ranks.
   - The square box accepting an unproven sign: no control reached the UNPROVEN path.
   - Fix: isolating controls whose rank claim is *true*, so only the targeted check can refute: τ = 1/7 with the true ranks [12, 8, 8], and y₀ = 1/2, which is not an eigenvalue, with [12, 12].
   - For the third, my pre-run expectation (a true leaf at max_depth 0 gives INCONCLUSIVE) was **wrong**: the leaf is proven without subdivision. That control was kept as a disclosed positive control. The unproven path is covered by a broken-object unit test (`test_sq_box_unproven_is_inconclusive`).
   - Re-run: 12/12 caught.

## 3. New results

### 3.1 T-J′ — off-slice light-cone crossings are J₂ ⊕ 3J₁ (CERT, B36)

- **Setup:** the witness λ, w = μ_w² = 823/47648, at rational τ.
  - ε is an algebraic number: the root of the crossing condition Q̂(r) = 0, with θ = μ·ε isolated by a rational interval of width 10⁻¹².
  - M-V works in ℚ(i)[θ]/(p), with no irreducibility assumed (AEVAL from Stage A), and ranks come from the real 2n realification.
  - For each point M-V certifies three things:
    1. Q̂(r) = 0 (a crossing);
    2. ∂_y Q̂(r) ≠ 0 (a simple root of Q̂);
    3. the ranks of (A − r)ᵏ.

| τ | ε (numerical label) | Position | Ranks of (A − r)ᵏ |
|---|---|---|---|
| 11/100 | 0.3447… | inside C₀ | (12, 8, 7, 7) |
| 9/100 | 0.3533… | inside C₀ | (12, 8, 7, 7) |
| 1/20 | 1.7454… | inside C₀ | (12, 8, 7, 7) |
| 1/10 | 9.9579… (ε² = 81608/823) | **outside** C₀ (the first det S⁰ zero at μ_w is about 8.82) | (12, 8, 7, 7) |

- **DERIVED:** algebraic multiplicity 5 = 4 (B09) + 1 (simple root), with geometric multiplicity 12 − 8 = 4. This gives J₂ ⊕ 3J₁ at the light root, as the frozen Theorem J predicts.
- **On the slice the type is different:** B3 certified (12, 8, 6, 6) = J₂ ⊕ J₂. So the off-slice type differs from the slice type, as the record says. This closes the B3 item "T-J′ NOT DONE".
- **Limits:**
  - Four points, not a proof for all off-slice crossings.
  - The τ = 1/10 point is outside C₀, so it shows the block type persists past det S⁰ = 0. It is not evidence about C₀.

### 3.2 τ = 0 off-light double roots are semisimple (CERT, B37)

- At τ = 0, D(μ, ε, 0) = c·S(μ, ε)² exactly (S has degree 6, c > 0), so the extra y-roots collide on the curve S = 0.
- At three rational μ values, with ε² = v rational, M-V certifies two things:
  - Q̂ = d0·(y − y₀)² with y₀ rational;
  - ranks of (A² − y₀)ᵏ equal to (12, 8, 8), which is semisimple.

| μ | ε (label) | First det S⁰ zero | y₀ |
|---|---|---|---|
| 1/10 | 13.0130 | 13.0346 | 977939781/994062673 ≈ 0.98378 |
| 13/100 | 9.1438 | 9.1477 | 22000792941/20568089053 ≈ 1.06966 |
| 137/1000 | 4.8656 | 7.5943 | 533444626929/485195632282 ≈ 1.09944 |

- All three points are inside C₀, but the first two lie within 0.2 % of det S⁰ = 0.
- The rank statement is about A² − y₀. Two remarks:
  - When y₀ > 0 and y₀ ≠ r², semisimplicity of A² at y₀ implies semisimplicity of A at ±√y₀ (DERIVED: the map x ↦ x² is a local diffeomorphism at x ≠ 0).
  - When y₀ < 1, at μ = 1/10, the double root lies inside the light cone (y₀ < r² = 1).

### 3.3 Real characteristic roots on a tiled part of C₀ (CERT, B38)

- **New handler `g5_real_roots_box_sq`:**
  - Write D = disc_y / (ε²μ²).
  - M-V checks D(μ, ε, 0) = c·S² with the claimed S and c > 0.
  - It forms R = (D − D|τ=0)/τ² by exact division.
  - It proves R > 0, s·d0 > 0, s·a0 > 0 and −s·a1 > 0 on the box by Bernstein subdivision.
  - Then D ≥ 0 on the whole box, so both extra y-roots are real. Their signs make them positive, so all 12 eigenvalues of A are real.
  - This removes the B4 obstruction: the gap strip [0.133, 0.14] was INCONCLUSIVE because of the tangential zero at τ = 0.
- **Coverage, all τ ∈ [0, 1] (39/39 leaves CERTIFIED, 7 tiling certificates):**

| μ strip | \|ε\| ≤ |
|---|---|
| [0.10, 0.15] (5 strips) | 3 |
| [0.15, 0.16] | 2.7 |
| [0.16, 0.17] | 1.2 |

- **Narrower than pre-registered:**
  - The first attempt, from μ = 1/20 up to the full 0.9 × det S⁰ zero (|ε| up to about 19), was too slow.
  - It gave many INCONCLUSIVE leaves from the polynomials' dynamic range, not from counterexamples.
  - It was stopped and rescoped. The excluded region is still covered only by the EXACT-GEN point sample S10 (54,366 points, none non-real).
- **What a tiling certificate does not check:** it certifies only that the leaves cover the strip. That each leaf is CERTIFIED is a separate batch result.
- **Finding: the decomposition proof cannot reach the boundary layer near μ ≈ 0.13.**
  - While looking for an unproven true box, the box μ ∈ [0.130, 0.131], ε ∈ [0, 9.056], about 0.99 × the det S⁰ zero, was **REFUTED for R > 0**. The exact point is (μ, ε, τ) = (131/1000, 1132/125, 0), with R < 0.
  - So close to det S⁰ = 0, D = c·S² + τ²·R holds with R < 0 in places, and positivity of D comes from c·S² alone. **This is a limitation of the proof method, not a counterexample.**
  - An exact scan (EXACT-GEN) found **no** negative discriminant and **no** non-real root at 29,547 points: μ ∈ [0.120, 0.140] in steps of 0.001; ε from 0.80 to 0.9999 × the first det S⁰ zero; τ ∈ {1/1000, 1/200, 1/50, 1/10, 1/4, 1/2, 1}. This included a fine grid around the B37 point where S = 0.
  - The boundary layer remains NOT CERTIFIED. Certifying it needs a different argument, for example proving D ≥ 0 as c·S² + τ²·R on boxes where R < 0 is bounded by c·S².
- **Real eigenvalues are necessary for hyperbolicity, not sufficient.** Strong hyperbolicity also needs uniform diagonalizability, which fails at crossings (§3.1 and B3).

### 3.4 E3 — the first det S⁰ = 0 curve as the boundary (EXACT-GEN; CERT at 2 pairs, B39)

- **Exact scan:** 6 μ values in [0.10, 0.16]; both signs of ε; offsets 1 % and 0.1 % to each side of the curve; τ = k/20 (21 values); exact rational arithmetic in the generator.

| Location | Real extra roots |
|---|---|
| Just inside the first curve | 24/24 crossings (all τ) |
| Just outside the first curve | none in 24/24: one y < 0, so x = ±i√\|y\| |
| Second curve (already outside C₀) | non-real on both sides |
| On the curve | a2 = d0 = 0 exactly, with a1 ≠ 0 and a0 > 0 at every τ tested |

- **Contradictions to the hypothesis:** 0.
- **CERT (B39):** inside/outside pairs at (μ, τ) = (13/100, 1/10) and (4/25, 1/2). Inside, all roots are real; outside, one y-root is negative.
- **Interpretation (HYP):** as d0 → 0 one y-root goes to infinity and comes back from −∞. That is a loss of hyperbolicity through the leading coefficient. This fits the frozen picture but is not proven beyond the tested points.

## 4. Verification of the verifier (B5 part)

- **Negative controls, 16 new (80 total), each with its expectation fixed before running.** The last three were added after the first mutant run, and one expectation was wrong (§2 item 4).
  - T-J′ point claiming slice type (12, 8, 6, 6) → REFUTED.
  - Non-isolating θ interval (0, 10) → ERROR.
  - Same θ at τ = 1/7 with require_crossing → REFUTED.
  - Claiming semisimple (12, 8, 8, 8) at a crossing → REFUTED.
  - τ = 0 point with wrong y₀ → REFUTED; τ = 0 point claiming a Jordan block → REFUTED.
  - Square box: wrong c → REFUTED; c ≤ 0 → ERROR; perturbed S → REFUTED; wrong d0 sign → REFUTED; box extended past det S⁰ = 0 → REFUTED or INCONCLUSIVE.
  - Tiling with a missing leaf → REFUTED.
  - Outside boundary point claimed with the inside class → REFUTED.
  - Isolated non-crossing → REFUTED; isolated wrong y₀ → REFUTED; depth-0 leaf → CERTIFIED (positive control).
- **Planted-bug mutants:** 12 new (69 total). The first run caught 9/12; after the fixes in §2, 12/12.
- **Unit tests:** 4 new broken-object tests (71 total, all OK). They are listed in §2.

## 5. E4 errata to earlier reports

The earlier files are not modified. Read them with these corrections.

1. **B4 report §3, bold line "Inside C₀, all characteristic roots of A are real".**
   - Correct to: CERT on the certified boxes only (B4's B31, and now B38's μ ∈ [0.10, 0.17] with the |ε| limits of §3.3).
   - Elsewhere in C₀ it is EXACT-GEN point evidence (S10), not a proof.
2. **B4 chat summary "every characteristic root is real" in the witness region.**
   - This was an overclaim; the same correction as item 1 applies.
3. **"Light-cone crossings only in a λ² window".**
   - CERT on the slice only (B30). Off the slice it was not certified.
4. **Diagonalizability away from crossings.**
   - This is DERIVED, not CERT. Where D > 0 and ε ≠ 0 the extra roots are simple. The light eigenvalue is semisimple when g ≠ 0, by R8 with algebraic multiplicity 4.
   - Exceptions are certified only at the tested points.
5. **S2 "no crossings at λ² ≈ 0.07, 0.29".**
   - This holds on the tested ε grid only (NUM/EXACT-GEN), not for all ε.
6. **B3 "T-J′ NOT DONE".**
   - Now done for 4 points (§3.1). It is still not a statement for all off-slice crossings.

## 6. Open items

- Certify the boundary layer between 0.9 × and 1 × the det S⁰ zero (§3.3 finding).
- Extend the tiling to μ ∈ [1/20, 1/10] and to larger |ε|, using rescaled variables or a higher subdivision depth (the cause was dynamic range).
- Prove a crossing-type theorem off the slice symbolically, rather than at points: for example, the rank of (A − r) on the curve g = 0 as a polynomial identity.
- E3 as a theorem: a sign analysis of a0 and a1 on the curve d0 = 0 over a whole box.
- Strong hyperbolicity (uniform eigenvector bounds) is not addressed. S9 (NUM) shows cond(V) ∝ δ⁻¹ near crossings, which is consistent with weak hyperbolicity there.
- An independent human review of all of the above.

## 7. Reproduction (expected on Windows)

- **`stageb`:**
  - 142 certificates CERTIFIED and `negative controls: 80/80`.
  - It ends with `STAGE B CHECKS ALL PASS` and digest `aa224dc949126321303c7ad6a3d2ad0ce041ebd0d1e96f93147724f9a52a7964`.
- **`unittest`:** 71 tests OK.
- **`selftest`:** ALL PASS with digest `387f48b6eab1661b653df987df73a3010f74b1298f8cc87a64e2eb43544fc7ac`.
  - It differs from B4's `6d7ba018…8eaf` only in the version strings `0.6.0-stageB-B5` and `gen43-mv/0.6.0-B5`. This was checked by a full diff: 208 changed lines, all version strings or hashes.
- **`planted_bug_check_b --only " B5 "`:** 12/12 (`--only " B5 "`). The B2–B4 mutants (57) were **not re-run** on the B5 code. B5 only adds handlers, certificates and controls, which can only add ways to catch a mutant, but the 57/57 figure is from B4. Expected full run: 69/69.
- **`planted_bug_check` (Stage A harness):** 51/51.
