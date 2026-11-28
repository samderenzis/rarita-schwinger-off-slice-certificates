# GEN43 Track B — revision B4: deep exploration and promotions

- **Date:** 2026-11-26 22:30 CT.
- **Author:** Claude.
- **Review status:** none. Not human verification; AI agreement is not human review.
- **Authorization:** owner, 2026-11-26 21:03 CT, verbatim: *"…we want a heavy hitting py to really show details we may need or miss in adjacent areas or deeper in the same ones, i authorize it all."*
- **Pre-registration:** `GEN43_DEEP_EXPLORE_PREREGISTRATION_2026-11-26_2110.md`, sha256 `768f41fc4851fb134ac70245363cdb7b108dd48e464801d485aaeed88004da32` (including the S6′ addendum), written before any section ran.
- **Preserved unchanged:** B1–B3. No frozen file modified; no commit or push.

**Tags:**

| Tag | Meaning |
|---|---|
| **CERT** | M-V checked it exactly |
| **EXACT-GEN** | exact SymPy on the generator side |
| **NUM** | floating-point (mpmath); never upgrades a verdict |
| **DERIVED** | written reasoning |
| **HYP** | hypothesis |

The script is `tools/g5_deep_explore.py`: sections S1–S13; it writes `deep_results.json` and `DEEP_LOG.txt`.

## 1. Totals

| Item | Result |
|---|---|
| Certificates | **85/85 CERTIFIED**: 57 from B1–B3 + **28 new** (B29–B35) |
| Negative controls | **64/64** (12 new). One expectation was corrected after the run, see §6 |
| Unit tests | **67/67** (1 new) |
| Planted bugs | **57/57**: B1–B3 47 + B4 10, see §7. All 57 patterns re-checked to apply exactly once. Stage A harness: 51/51 |
| Deterministic digest | `439b5e0ebba96631f302d807cbe284a004d5d68cc73a2a24acb76d7048568069` (Linux, Python 3.13.18; reproduced twice; regeneration byte-identical) |
| Stage A self-test on this code | ALL PASS, digest `6d7ba018…8eaf` (version strings only) |

## 2. Results against the pre-registration

| § | Pre-registered | Result | Tag |
|---|---|---|---|
| S1 | frozen ε_L, ε_U | **Agrees exactly.** g(μ_w, ε, 0) is exactly the frozen quadratic (823v − 34404)² − 12²·5659689 in v = ε², and g(μ_w, ε, 1) is exactly (823v − 58228)² − 20²·1645345. ε_L = 2.667449016, ε_U = 6.291211595 | **CERT (B29)** |
| S2 | 2 crossings for small ε ≠ 0 near μ_w | **Agrees.** Near μ_w: 2 crossings for 0 < \|ε\| ≲ 2, 1 between ε_L and ε_U, 0 at \|ε\| = 8, 1 on the slice. **New:** no crossings at all at λ² ≈ 0.07 and 0.29, nor at λ² ≈ 1.16 and 1.81 for small ε | EXACT-GEN (Sturm) |
| S3/S4 | unknown | 5,250 grid points. Non-real or negative extra roots occur **only beyond a det S⁰ = 0 curve** (§3). The largest y/r² near the witness grows with \|ε\|: 1.020 at ε = 0, 1.12 at ε = 6, 2.37 at ε = 8 (→ ∞ as det S⁰ → 0) | EXACT-GEN; ratios NUM |
| S5 | triple crossings at ε ≈ 10.133, 10.397 | **Agrees.** ε = 10.132984 (τ = ±0.74850 and ±1.33601; τ → −τ and τ → 1/τ are related by certified rotations, B14) and ε = 10.396918 (τ = ±0.40389, ±2.47594). The other resultant roots (5.68, 7.38, 8.73) have no real common τ | EXACT-GEN (resultant) + NUM (τ) |
| S6 | J₂ ⇒ δ^{1/2} splitting | **The pre-registered criterion was ill-posed.** Splitting is linear (slope 1.000) in both ε and τ. Reason: one eigenvalue of each J₂ is pinned at r by the certified light factor (x² − r²)⁴, so the generic Puiseux √δ does not apply (DERIVED). The block itself is established by the exact ranks (B22), not by S6 | NUM |
| S6′ | unknown | **Semisimple.** On the slice the extra double root y₀(τ) has ranks (A² − y₀)ᵏ = (12, 8, 8) at τ = 0, 1/20, 1/5, 1/2, 9/10. There is no open-set Jordan structure on the slice | **CERT (B34)** |
| S7 | at π′ = 1, the constraint roots hit the light cone | Full 16×16 P at r: π′ = 1/2 and 2 give the same structure as A (geo 4; J₂ ⊕ J₂ at the crossing). π′ = 1 gives geo 6: two extra eigenvectors and **no new Jordan block** at the points tested | **CERT (B33)** |
| S8 | unknown | Zero blocks, R8 and the light factor hold for (b₁, b₂) = (1, 1/2), (1, 1), (1/2, 1/3), (2, 1/5) | R8: **CERT (B35)**; light factor EXACT-GEN (M-V code) |
| S9 | cond(V) power law | cond(V) ∝ δ⁻¹ (slope −1.00) approaching an off-slice crossing. This fits a Jordan block forming with one eigenvalue pinned | NUM |
| S10 | (added) | **0 of 54,366** exact points in the slice component C₀ have non-real or non-positive extra roots | EXACT-GEN |
| S11 | (added) | **Slice crossing window: λ² ∈ (0.4704131137, 0.7726539245)**, where the crossing direction reaches τ = 0 and τ = 1. The witness λ² = 1/2 is inside | **CERT (B30)**, exact enclosures |
| S12 | (added) | N1 redone at full precision gives the same norms. B3's N1 had passed entries through float64; the norms were adequate, but B3's "cond ≈ 10³²" was a precision artifact | NUM |
| S13 | (added) | See §4 | EXACT-GEN |

## 3. Main new picture: where the principal symbol is hyperbolic (data; interpretation HYP)

The det S⁰ = 0 locus consists of four explicit conics in (μ, εμ), certified in B04. Near the slice, f₁ = 0 and f₂ = 0 cross in an X at λ² ≈ 0.92165, ε = 0. Call the region containing the slice segment 0 < λ² < 0.92165 **C₀**.

**Inside C₀, all characteristic roots of A are real.**
- **CERT (B31),** on these boxes:
  - μ ∈ [0.13, 0.133] × ε ∈ [−8, 8] × τ ∈ [0, 1], the witness band almost up to the det S⁰ zero at 8.82;
  - μ ∈ [0.05, 0.13] ∪ [0.14, 0.17] × ε ∈ [−1, 1] × τ ∈ [0, 1].
- **EXACT-GEN:** the 54,366-point scan.
- In C₀ the only failure of diagonalizability found is the Jordan block at light-cone crossings (B22, and the frozen records).
- The extra roots can lie outside the light cone: y > r² near τ = 0 (B26). This is a root-location statement only; characteristic speeds are not signal speeds (frozen CONVENTIONS).

**Beyond a det S⁰ = 0 curve, the roots become non-real.** **CERT (B32)** gives two exact points:
1. **(μ, ε, τ) = (1/5, 0, 1/2):** on the slice just past the X point, the extra pair is a double root with y < 0, so A has purely imaginary eigenvalues.
2. **(13/100, −12, 1/5):** a complex pair.

There, the principal symbol has non-real eigenvalues. The system is not hyperbolic in any sense at those points, which is stronger than weak hyperbolicity.

**Mechanism (DERIVED from certified facts):**
- The leading coefficient of Q̂ is a₂ = d₀ (B09), and the product of the y-roots is a₀/d₀.
- When d₀ changes sign with a₀ fixed, one root runs through ∞ and returns negative.
- **HYP:** the det S⁰ = 0 locus bounds the hyperbolic region, a Velo–Zwanziger-type mechanism. This is not a transfer from R-4; it is a hypothesis to test, for example by certifying a₀ ≠ 0 along the locus.

**Coverage gap:** μ ∈ [0.133, 0.14] at |ε| ≤ 1 is not certified. The reason is §4.

## 4. S13: an off-light degenerate direction (new; EXACT-GEN)

**D is a perfect square along τ = 0.** At ξ ∝ (0, 0, 1, 0), the factor D in disc_y = ε²μ²D satisfies D(μ, ε, 0) = (polynomial)²/constant. So D ≥ 0 there, with a double zero along a curve that passes through μ ≈ 0.138049 at ε = 0, i.e. μ² = 44793421/567582976.

**Along that curve, the two extra roots coincide off the light cone**, at y₀/r² ≈ 1.07–1.10. Bernstein cannot prove strict positivity at a tangential zero, which explains the uncovered strip.

**Exact rank test**, ranks of (A² − y₀)ᵏ over ℚ(i, √v) with SymPy DomainMatrix (not M-V):
- μ = 1/10, ε ≈ 13.013: (12, 8, 8), semisimple;
- μ = 13/100, ε ≈ 9.144: semisimple;
- μ = 137/1000, ε ≈ 4.866: semisimple. This point is inside C₀.

**No new Jordan obstruction was found.** The frozen analysis only examined the light eigenvalue, so this off-light check is new coverage. M-V cannot certify it yet, because it needs arithmetic over ℚ(i)(√v).

## 5. What this means, and what it doesn't

- **At the witness family, the obstruction is confined.** Jordan blocks occur only at isolated light-cone crossing directions, which exist only for λ² in a window (on the slice, (0.4704, 0.7727)). Everywhere else tested inside C₀ the constrained symbol is diagonalizable with real roots.
- **Strong hyperbolicity needs uniform diagonalizability in ξ.** Jordan blocks at crossing directions break it. For constant-coefficient systems that means L² ill-posedness; for variable coefficients, lower-order (Levi-type) terms matter (LIT, as in B3 §4 J4). Nothing here decides well-posedness on the curved patch.
- **Not established:**
  - real roots on all of C₀; only the certified boxes and the grid;
  - the HYP about the det S⁰ boundary;
  - Jordan symmetry under ε → −ε;
  - the fixed-q question;
  - the gap strip;
  - T-J′ off-slice exactly;
  - S10's lower-order terms.

## 6. Corrections and disclosures

1. **S6's pre-registered criterion** ("exponent ≈ 1 ⇒ no block") was wrong for a block with a pinned eigenvalue. Disclosed above; the exact rank certificate decides the question.
2. **Negative control `window-wrong-interval`.** The first draft used (0.01, 0.02), which does contain the root μ² ≈ 0.01625, so CERTIFIED was correct. It was corrected to (0.02, 0.04) after the run. This is the third expectation of mine that needed correction, after the π′ positive control and a dispersion unit-test perturbation in the B1/B2 work.
3. **The B3 N1 float64 issue** (see S12).
4. **N3 (B3)** is unchanged: the "uninteresting witness" statement is false.

## 7. Planted bugs (B4)

**First run: 7/10 caught.** The three misses were checks whose existing controls were rejected earlier by another check:
- the box "accepts unproven";
- the box "ignores d₀ sign";
- "double-root y₀ not checked".

**Fixes:**
- **Control `real-roots-gap-strip`:** the genuinely inconclusive strip μ ∈ [0.13, 0.14].
- **Control `double-root-y0-isolated`:** y₀ = 1 with the true rank sequence (12, 12), so only the y₀ check can refute it.
- **Unit test `test_real_roots_box_needs_d0_sign`:** only the d₀ sign proof is made to fail.

**Rerun of the 3:** all caught. **B4: 10/10. Total: 57/57.**

## 8. Still open

- **N2:** an independent second implementation, ideally by a human. This is still the most valuable check.
- **M-V support for algebraic-extension ranks.** That would allow certifying T-J′ and S13 exactly.
- **Real roots on all of C₀.** This needs a proof method that handles the tangential zero at τ = 0, for example certifying the factorization D(μ, ε, 0) = square plus positivity elsewhere.
- **The HYP on the det S⁰ boundary.**
- **A symbolic-b version of S8.**
- **Lower-order (Levi) terms.**
- **X3.**
- **The owner's Windows run.**
- **U1–U31:** no status changed. **U15:** no human verification.
