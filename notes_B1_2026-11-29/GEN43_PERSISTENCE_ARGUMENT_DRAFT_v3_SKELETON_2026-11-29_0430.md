# Persistence of the off-slice Jordan block — DRAFT v3 (SKELETON, pending review round 4)

- **Written by:** Claude, 2026-11-29 04:30 CT. **Status: SKELETON / HYP.** It will become v3 once ChatGPT's round-4
  findings (items G1–G6) are answered. **Not human-verified.**
- **Builds on:** `GEN43_PERSISTENCE_ARGUMENT_DRAFT_v2_2026-11-29_0145.md`. §§1–5 of v2 (setting, facts, Propositions A
  and B, Corollary C) carry over unchanged unless round 4 finds a problem. This skeleton records only what changes.
- **Slots for round 4** are marked ⟦R4⟧.

## 0. Changes from v2

1. **New checks, all reproduced on the owner's PC:**
   - C3: the exceptional set on the witness curve;
   - C5: interval sizes;
   - C7: the singular-value test of the Jordan type.

   Also new, and Claude-run only so far:
   - C4: H11 with λ symbolic;
   - C8: the structure of the λ = 0 constraint.
2. **Corrected framing** (§3): at the witness m, λ, b, the results reproduce what the frozen off-slice repository
   already box-certified. **The genuinely new claim is the two-parameter one** (open sets in (λ, q)).
3. **Observation, already known** (§4): the crossing curves through the certified points end at the paper's own witness
   on the Pauli slice, where the two crossings merge. The repository already certifies multiplicity 6 there (B16) and
   type J₂ ⊕ J₂ ⊕ 2J₁ on ker L (B22), and samples the merge numerically. New here are only the exact factorisation of g
   at ε = 0 and the curve (node) picture from C3/C5.
4. **Transcription fix:** ℓ₁ = 6√(b₁² + b₂²), as in the paper, not √(6b₁² + b₂²) as copied into the round-1–3
   record. Claude checked the derivation, which closes F1(c). See
   `GEN43_LITERATURE_LEADS_AND_CHECKS_2026-11-29_0400.md`, §6.
5. ⟦R4⟧ Responses to G1–G6.

## 1. Evidence table (replaces v2 §6)

| # | Check | Result | Label | Reproduced |
|---|---|---|---|---|
| C1 | Chart valid at the Pᵢ; explicit nonzero 8 × 8 minor; 9 × 9 control | PASS | EXACT-X | owner PC, identical |
| C2 | g = 0, simple root of Q̂, ∂g/∂τ ≠ 0 (signs +, −, −, −) | PASS | EXACT-X | owner PC, identical |
| C6 | g irreducible over ℚ (line restriction + modular test; control) | PASS | EXACT-X | owner PC, identical |
| C3 | Exceptional set on the whole witness curve, \|τ\| < 1 | No rank exception inside 𝒞. The simple-root condition fails only at the slice node (ε = 0, τ = ±1/10) and the known triple crossings (ε ≈ ±10.133, ±10.397). d₀ = 0 at ε ≈ ±8.823, ±10.118. Folds at ε ≈ ±2.6674 (τ = 0) and the node | EXACT-GEN (resultants, gcd) + NUM (classification) | owner PC, identical |
| C5 | Size of the τ(ε) graph through each Pᵢ | 0 < ε ≤ 6.2912 (τ = 11/100); 0 < ε ≤ 2.6674 (τ = 9/100, 1/20); 8.8229 < ε < 10.1181 (τ = 1/10); mirror for ε < 0 | NUM | owner PC, identical |
| C7 | Singular values of A − (r + δ)I scale as δ², δ, δ, δ, 1 (J₂ ⊕ 3J₁); control off the crossing gives δ, δ, δ, δ, 1 | PASS at all 4 points | NUM | owner PC, identical |
| C4 | CHECK 5 (H11: P is the principal symbol of K′) with λ, q and the covector symbolic, at the witness m, b, π′; negative control (q + 1) fails as it should | PASS (Claude's run) | exploratory SymPy (not the F3 standard) | ⟦owner re-run pending⟧ |
| C4-all | Same, with m, b₁, b₂, π′ symbolic as well (about 12 min) | PASS (Claude's run); negative control fails as it should | exploratory SymPy (not the F3 standard) | ⟦owner re-run pending⟧ |
| C8 | At λ = 0, S^ρ = ½G^ρ_σΓ^σ + (iq/2)Γ^{ABρ}F_AB + c m²Γ^ρ with \|c\| = 4/3 = (D − 1)/(D − 2) for D = 5. The same code gives \|c\| = 3/2 in D = 4, the coefficient in Krawczyk et al. 2026, eq. (12). The G and F terms have the same form as theirs | PASS (Claude's run) | EXACT (SymPy, symbolic m, q, b) | ⟦owner re-run pending⟧ |

## 2. Statements (unchanged from v2 unless ⟦R4⟧)

- **Proposition A** (local persistence with exact type J₂ ⊕ 3J₁): inputs F1–F9 as in v2.
- **Proposition B** (all of the crossing set except a set of real dimension ≤ 1): as in v2, now quantified at the
  witness by C3. On the real witness curve inside |τ| < 1, **H3 and H12 hold at every point with d₀ ≠ 0**. The exact
  type is J₂ ⊕ 3J₁ except at the slice node and the triple crossings.
- **Corollary C** (open intervals of charges): as in v2. C5 sizes the intervals numerically.
- **Corollary D (new, the two-parameter statement).** Proposition A gives neighbourhoods Uᵢ in (μ, ε, τ); C2 gives
  ∂g/∂τ ≠ 0 at each Pᵢ. By the implicit function theorem in (μ, ε), H3 and H12 hold with type J₂ ⊕ 3J₁ at the covector
  ξ′(τᵢ(μ, ε)) for **every (μ, ε) in an open neighbourhood of (μ_w, εᵢ)**. Since μ = √6·λ·m and
  q = (1 + ε)·λ√(2/3)·m at fixed m > 0, (μ, ε) ↦ (λ, q) is a local diffeomorphism. So the statement holds on an
  **open set of (λ, q)** around each certified point.

  H11 there is supported by C4 (exploratory, λ, q and ξ symbolic), not certified to the F3 standard. ⟦R4: G3⟧

## 3. Relation to the frozen off-slice repository (corrected framing)

At the witness m, λ, b, the frozen repository (tag `frozen-2026-11-25`) box-certified J₂ ⊕ 3J₁ along both split
crossings, for 0 < |ε| ≤ ε_L ≈ 2.6674 and 0 < |ε| ≤ ε_U ≈ 6.2912, in two arithmetic engines (AI-checked). C3 and C5
reproduce exactly these ranges and endpoints by an independent route. **This is consistency evidence, not new ground,
at fixed m, λ.**

The new ground is Corollary D. The frozen repository lists "anything on an open set of parameters" as not shown.

## 4. Observation (already known; new detail only): the off-slice blocks come from the paper's witness

At ε = 0 the crossing polynomial factors exactly as g(μ_w, 0, τ) = 4(τ − 10)²(τ + 10)²(10τ − 1)²(10τ + 1)²/1616281209
(SymPy, from the certified B20 g). The real crossing τ = 1/10 is a
**node** where two curve branches meet:
- the "upper" branch carries P₁ (τ = 11/100);
- the "lower" branch carries P₃ and P₄ (τ = 1/20, 9/100).

At the node, r = 1 + τ² = 101/100 is a double root of Q̂, so its algebraic multiplicity is 6. Rescaled, the covector
ξ′(1/10) = (1/5, 0, 99/100, 0) is the paper's ξ* = (20/99, 0, 1, 0), and r becomes the paper's eigenvalue 101/99.

The paper's table of exact witness data (§5) gives dim ker(P − r)ʲ = 4, 6, 6 there: two J₂ blocks and two J₁. **Off the slice, this double J₂
structure splits into two crossings, each carrying one J₂.** The repository README already records this: B16 and B22
certify the slice point, and 38 sampled crossings show J₂ ⊕ J₂ ⊕ 2J₁ where the two crossings merge (NUM). What C3
adds is the exact factorisation above and the identification of τ = 1/10, ε = 0 as a node of the crossing curve. This
is not a new certificate.

## 5. What stays open

- ⟦R4⟧ findings G1–G6.
- H11 at any off-slice point to the F3 standard: the certificate specification is in the round-2 reply (F3).
- C4 and C4-all owner re-runs. With C4-all, the principal-symbol identity of CHECK 5 holds with every parameter and
  the covector symbolic; what remains for H11 is the certificate form (F3), not the identity itself.
- Human review of the analytic part (Prop. 4.3, Prop. 4.2, Appendix B, Theorem 4.4) and of everything here.
- **Status of the extension of Theorem 4.4: HYP.**
