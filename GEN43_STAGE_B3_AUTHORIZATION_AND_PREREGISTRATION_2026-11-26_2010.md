# GEN43 Track B — B3 authorization record and pre-registration

- **Recorded:** 2026-11-26 20:10 CT, by Claude.
- **This file is written and hashed BEFORE any C1 (root classification) or J2/J3 (Jordan) computation is run.**

## Owner authorization (verbatim, 2026-11-26 20:08 CT)

> I authorize his improvements and any you find worthwhile

Here "his improvements" means Perplexity's plan "GEN43 TRACK B — STAGE B REVISION B3 (CONSOLIDATED)", as supplied by the owner at 20:07 CT.

## Scope taken from that authorization

| Item | Taken? | Note |
|---|---|---|
| P0: R1–R6 | yes | with the corrections in §Corrections |
| P1: C1, C2, C3, C5 | yes | C1's "superluminal / luminal" labels are replaced by neutral root-location labels (frozen CONVENTIONS: characteristic speeds are not signal speeds) |
| P1: C4 free limit | partial | the spectrum in the free limit is computed. Perplexity's 8-mode expectation is 4-D counting and is **not** used, because G-5 is 5-D |
| P2: J1–J4 | yes | exact, at specific points only; no open-set claim |
| P3: X1–X5 | only the parts checkable from the frozen definitions | everything else is recorded as not done, with the reason |
| P4: N1, N3, N4, N5 | yes | |
| P4: N2 (second implementation) | **no** | needs a different author, ideally human |

**Still in force:**
- Phase 2.1 is CLOSED and FROZEN; no frozen file is modified.
- No commit or push.
- No human-verification claim.
- B1 (`10a69f1a…9624`) and B2 (`8bb98459…0088`) stay unchanged.

## Corrections to the supplied plan (applied)

1. **R1:** no intertwiner T is needed. d₀·A is entrywise invariant under (μ, ε) → (−μ, −ε) (B07), so T = I. B3 certifies the same for d₀·P.
2. **R1:** d₀ is det S⁰ by definition.
3. **C4:** "massive spin-3/2 ⇒ 8 propagating modes" is 4-D helicity counting. It does not transfer to the 5-D G-5 model.
4. **X1/X3:** S^ρ already contains the curvature term ½G^ρ_ρΓ^ρ (Einstein tensor of the sphere product). The background is curved and fixed; there is no dynamical gravity.

## N3 pre-registration (refutation thresholds; fixed before running)

The **witness family** is m² = 823/142944, b₁ = 1, b₂ = 1/3, λ² = 1/2 (μ² = 823/47648), along the ray ξ′(τ), with the crossings in τ ∈ (−1, 1) and ε in the frozen ranges.

- **T-J (Jordan structure at the slice crossing τ = 1/10, ε = 0).** The frozen record (JORDAN_STRUCTURE_COMPLETE) states alg 6, geo 4, J₂ ⊕ J₂ ⊕ J₁ ⊕ J₁. B3 computes the exact rank sequence ρ_k = rank(A − r)ᵏ.
  - **Agreement:** ρ = (12, 8, 6, 6, …) gives Weyr characteristic (4, 2), i.e. J₂ ⊕ J₂ ⊕ J₁ ⊕ J₁.
  - **Pre-registered refutation of the record:** any other stabilized sequence. Example: (12, 8, 7, 6) would mean J₃ ⊕ J₁ ⊕ J₁ ⊕ J₁, and geo ≠ 4 is also a refutation.
  - **Pre-registered "witness not useful":** no Jordan block at the crossing, i.e. ρ₁ = ρ₂.
- **T-J′ (one off-slice crossing point, if an exact one can be constructed).** The record says J₂ ⊕ 3J₁, i.e. ρ = (12, 8, 7, 7). Any other result is a finding against the record.
- **T-C (root location of Q̂ in y = x²).** No threshold decides a physics claim; C1 is data only.
  - **Pre-registered "uninteresting witness" statement (Perplexity N3):** "all Q̂ roots y are real and lie strictly inside 0 ≤ y < |ξ′|² at every grid point tested". If this happens, it is reported as such.
  - **Grid:** τ ∈ {0, 1/10, 1/5, 1/2, 9/10}, ε ∈ {−1, −1/2, 0, 1/2, 1}, at the witness μ. Fixed now.
