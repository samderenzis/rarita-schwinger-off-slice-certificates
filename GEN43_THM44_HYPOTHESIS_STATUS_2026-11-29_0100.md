# Theorem 4.4 at the four off-slice B36 points: status of the hypotheses (2026-11-29)

- **Written by:** Claude, 2026-11-29. AI-reviewed project; **not human-verified**.
- **Updates (does not edit):** `GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md`, which stays unedited as history.
  (That table writes the paper's witness covector as (99/20, 0, 1, 0), τ = 9/11; the correct value is (20/99, 0, 1, 0),
  τ = 1/10. See `GEN43_STAGE_B_ERRATUM_WITNESS_COVECTOR_2026-11-27_2130.md`. No status below is affected.)
- **Status of the extension of Theorem 4.4 to these points: HYP.** This note records which inputs are now covered.

The table's summary said: *if H2, H4, H11 and B0 all pass, the paper's conclusion would extend to the 4 off-slice points*,
conditional on the analytic hypotheses and on the theorem itself. The machine-checkable part of that condition is now met.

| # | Hypothesis | Status 2026-11-27 | Status 2026-11-29 | Evidence |
|---|---|---|---|---|
| H1 | INT identity | OK as stated | unchanged | paper's check (no q dependence) |
| H2 | Divergence identity | machine check, q free | unchanged | `B6_audit_q_free/` |
| H3 | det S⁰ ≠ 0 | implicit in B36 | **CERTIFIED at the 4 points** | B44 (Stage B0) |
| H4 | Constraint intertwining | machine check, q free | unchanged | `B6_audit_q_free/` |
| H5 | Transfer and equivalence | conditional on H2–H4 | follows from H2–H4 | logic |
| H6, H7, H9 | (Pos), (Reg_s), (BT) | Claude's reading | unchanged | — |
| H8 | (C1) coercivity | Claude's reading (HYP) | unchanged: **not machine-checked** | — |
| H10 | (H_X) estimate | conditional on H4 | unchanged | — |
| H11 | P(ξ) is the principal symbol of K′ | q free, at τ = 11/100 only | **q free, covector symbolic** (exploratory, Claude-run) | `B0_audit_h11_symbolic/` |
| H12 | Explicit chain v → w | rank form only (B36) | **CERTIFIED at the 4 points**, explicit chain | B42 (Stage B0) |
| H13 | Real eigenvalue r | OK | unchanged; r = 1 + τ² certified in B42 | — |
| H14 | π′ independence | OK | supported: the same chain holds at π′ ∈ {0, 1/3, 1/2, 1} | B45 (Stage B0) |
| H15 | Representation independence | OK | unchanged | — |
| H16 | Membership in C₀ | not required | unchanged; the τ = 1/10 point lies outside C₀ and B0 certifies H3, H12 there too | B0, det S⁰ map |

## What this means

- **Covered by machine checks at the 4 points:** H2, H3, H4, H11, H12 (and H5, H10 follow from them).
- **Not machine-checked:** H6–H10 as analytic statements (H8 in particular) and the proof of Theorem 4.4 itself. They rest
  on Claude's reading of the paper and the paper's AI review. No human review has been done or is planned.
- **So:** the paper's conclusion at these four points remains a **hypothesis**. What is new is that every point-specific
  and machine-checkable input identified in the table is now covered.

## Cross-checks observed in Stage B0 (consistent with earlier results)

- B43's kernel dimensions of B = d₀(P − r) on all of ℂ¹⁶, (4, 5, 5) at π′ = 1/2, give exactly the type J₂ ⊕ 3J₁ that B36
  found on the 12-dimensional chart of ker L. At π′ = 1 the full-P multiplicity changes (report-only (6, 7, 7)), because
  the quotient eigenvalue π′r equals r; the chain itself still holds there (B45).
- The det S⁰ map puts the τ = 1/10 point (ε ≈ 9.958) at det S⁰ < 0, between the zeros ε ≈ 8.823 and 10.118: an
  independent confirmation that it lies outside C₀.
