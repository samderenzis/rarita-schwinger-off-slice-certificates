# Reduction independence of the Jordan block — draft lemma (Claude, 2026-11-29 15:30 CT)

**Status:** DERIVED (a short exact argument from already-certified facts) plus NUM checks C9–C11.
AI work; not human-reviewed; **not yet seen by ChatGPT or Perplexity.** Passing checks ≠ mathematical correctness.
The paper (Phase 2.1) is frozen and is not changed by this note.

## Why this matters

The paper says its Jordan chain is independent of the constraint-addition parameter π′ "but only for this one-parameter
family of constraint additions; it says nothing about other formulations" (paper §5, after Table 2). An obvious
referee objection is that some other way of combining the evolution and constraint equations removes the block.
This lemma closes that objection for every *algebraic* recombination (the class Abalos calls reductions).

## Setting (paper §3 and §5)

After the algebraic elimination ψ₀ = 𝒲Φ, the first-order system for the 16 unknowns Φ has 20 equations: the 16
evolution equations R_sp and the 4 constraint equations R⁰. Its principal symbol, as a pencil in the eigenvalue z, is

  T(z) = K(ξ) − zB,  K(ξ) = [E(ξ) ; L(ξ)],  B = [M ; 0]   (20 × 16),

with E(ξ) = Σⱼ ξⱼ [Γ^{ijk} − Γ^{0ij}(S⁰)⁻¹S^k], M = [Γ^{0ik}] (invertible) and L(ξ) the constraint symbol.
The paper's symbol is P_{π′} = M⁻¹(E + π′ T L), i.e. the reduction h = M⁻¹[1, π′T].

A **reduction** here is any 16 × 20 matrix h (it may depend on ξ, not on z) with hB invertible; its reduced symbol is
A_h(ξ) = (hB)⁻¹ h K(ξ). This is Abalos's class (JHDE 16 (2019) 193–221, arXiv:1707.05011, Theorems 6–7).

## Lemma

Let r be real and v, w ∈ ker L(ξ) with (P_{π′}(ξ) − r)v = w ≠ 0 and (P_{π′}(ξ) − r)w = 0 for one π′. Then for every
reduction h, (A_h(ξ) − r)v = w and (A_h(ξ) − r)w = 0. So A_h(ξ) has a Jordan block at the real eigenvalue r, and no
reduction in this class is strongly hyperbolic in the direction ξ.

**Proof.** On ker L, P_{π′} = M⁻¹E. So (E − rM)v = Mw and (E − rM)w = 0. With Lv = Lw = 0 these say
T(r)v = Bw and T(r)w = 0. Multiply by h: hKv − r hBv = hBw and hKw = r hBw. Multiply by (hB)⁻¹. ∎

(This is the elementary direction of Abalos's Theorems 6–7: w is a right-kernel vector of his matrix
L₇ = Uᴴ B W, because Bw = T(r)v lies in the range of T(r), which is orthogonal to the left kernel U.)

## Where the hypothesis holds (certified, not new)

- **The paper's witness** (ε = 0, ξ* = (20/99, 0, 1, 0), r = 101/99): the chain v → w lies in ker L (paper, Table 2 and
  the paragraph after it; certified exactly in Q(i)). Jordan data dim ker(P − r)ʲ = 4, 6, 6: two J₂.
- **The four off-slice points** (B36): the type J₂ ⊕ 3J₁ of P restricted to ker L (12 × 12 chart), certified exactly
  (B36, C1).

## Exact check at the paper's witness (C12, EXACT in Q(i); added 2026-11-29 18:40)

`B1_h11_and_limits/c12_exact_unreduced_chain_witness.py` recomputes the lemma's input from scratch, exactly. At the
witness all entries of E, M, L lie in Q(i); det M ≠ 0; rank T(r) = 12; Abalos's L₇ (8 × 4) has rank 2, so dim ker L₇ = 2;
both chains T(r)v = Bw are solved exactly with zero residual, and a kernel vector outside W ker L₇ has no solution
(control); the paper's reduction and three random rational reductions all give dim ker (A_h − r)ʲ = 4, 6, 6.
Exact for this one point only; the four off-slice points rest on B36/C1 plus the lemma.

## Numerical cross-checks (NUM)

- **C9:** singular values of T(r + δ) at the four points scale as δ², δ, δ, δ, 1, 1; controls have no δ².
- **C10:** the same pattern at 24 points along the crossing curves (inside the C5 ranges) and at 100 digits;
  at the paper's witness δ², δ², δ, δ (two blocks); 25 controls: no δ².
- **C11:** Abalos's L₇ has dim ker = 1 at the four points, 2 at the witness, 0 at the 5 controls; the explicit chain
  T(r)v₁ = Bw has residual < 1e-47; the paper's reduction and a random h both give rank(A − r), rank((A − r)²) =
  12, 11 (four points) and 12, 10 (witness).

## What this does NOT say

- It does not extend the paper's Main Theorem (failure of existence + uniqueness + loss-free L² bound) to other
  reductions. That theorem needs the analytic hypotheses H1–H16 for the reduced system; only the algebraic part
  (a Jordan block at a real eigenvalue) is shown to be reduction-independent. "Not strongly hyperbolic" is weaker than
  the paper's ill-posedness statement.
- Outside the class: reductions that differentiate the constraints, change the unknowns with derivatives, keep ψ₀
  as an independent unknown instead of eliminating it algebraically, or add gauge/auxiliary fields. The algebraic
  elimination ψ₀ = 𝒲Φ is exact (paper §3, elimination lemma), but a formulation that never performs it is not covered.
- It says nothing about loss-of-derivatives well-posedness, which a Jordan block does not exclude
  (Papallo–Reall 2017; Ivrii–Petkov 1974).

## Proposed wording for the note (§8)

"Reduction independence (DERIVED, with numerical checks). Every reduction h of the constrained first-order system
(any z-independent 16 × 20 matrix with hB invertible) has a Jordan block at r wherever the paper's chain lies in
ker L: at the paper's witness and at the four certified points (Lemma; cf. Abalos, Theorems 6–7). This removes the
restriction to the π′-family for the algebraic statement only; the analytic Main Theorem is not extended."
