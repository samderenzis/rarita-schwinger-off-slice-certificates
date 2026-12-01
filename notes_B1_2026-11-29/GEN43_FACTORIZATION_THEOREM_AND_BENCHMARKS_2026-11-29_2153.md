# GEN43 — what the degeneracy of S does: a factorization theorem, and literature benchmarks

**Status.** AI work only (Claude); no human review. C23–C25 are exact SymPy in one engine, run in Claude's workspace
(logs attached); not owner-run. Passing checks are not mathematical correctness; the theorem rests on the short proof
below, which needs human-level scrutiny. Frozen CONVENTIONS: characteristic speeds are not signal speeds.

This answers ChatGPT's Round 11 recommendation: *"What does the degeneracy of S actually do to the GEN43 constraint
evolution and characteristic system?"*

## 1. Theorem (C23)

Let S⁰…S⁴ be **any** constant 4×4 complex matrices with det S⁰ ≠ 0, π′ any number, and P(ξ) the paper's reduced principal
symbol, built from them by the paper's formula. With n = (r, ξ) and S(n) = n_ρS^ρ:

  **det(r − P(ξ)) = (r² − π′²|ξ|²)² · (r² − |ξ|²)⁴ · det S(r, ξ) / det S⁰.**

**Proof sketch** (full version in the C23 docstring). A^{ρσ}(n) = n_νΓ^{ρνσ} is the parameter-free RS symbol.
(a) A(n) kills ψ_σ = n_σχ, and n_ρA^{ρσ} = 0. (b) det[A^{ak}(n)]_{a,k=1..4} = 81 n₀⁸(n₀² − |ξ|²)⁴ (the only computation).
(c) Stack A^{aσ}(n) (a = 1…4) over S^σ; the substitution ψ₀ = n₀χ, ψ_k = n_kχ + ψ′_k makes it block-triangular, giving
det = ±det S(n)·det A^{ak}(n)/n₀⁴. (d) A Schur complement on the S-row gives det S⁰ · det A_red(n), where A_red is
exactly the symbol after ψ₀ = −(S⁰)⁻¹S^kψ_k. (e) The π′ term multiplies A_red by I + π′E with
det(I + π′E) = (1 − π′²|ξ|²/n₀²)², because (Σξ_iΓ⁰Γ^i)² = |ξ|². (f) Normalise by the leading coefficient.

**Checks (C23):** (a), (b) symbolic in all of n; (e) symbolic; the full identity for 3 random S^ρ ∈ M₄(ℚ(i)) (so it is
not special to GEN43), for GEN43's own S^ρ at 6 values of ε × 3 values of π′ × 2 covectors (at a second parameter point
with entries in ℚ(i), because off-slice witness entries lie in ℚ(i, √c) and are slow), and symbolically in
ξ = (x, 0, y, 0) on the slice.

### What the theorem settles

| Question | Answer |
|---|---|
| What is the "extra pair" of characteristic speeds (B-stage)? | Exactly the roots r of det S(r, ξ) = 0, for **every** ε, ξ, π′ with det S⁰ ≠ 0. Upgrades C22 item 1 from a two-variable family to all covectors. |
| Why does C20 hold? | A light-cone eigenvalue r = \|ξ\| is also a constraint-cone root iff det S(\|ξ\|, ξ) = 0, i.e. det S(k) = 0 on the null covector. The B20 crossing polynomial is the condition that the two cones meet. C20 becomes a corollary, given B20's definition of g. |
| When is the spectrum real? | P(ξ) has only real eigenvalues **iff** all four roots r of det S(r, ξ) are real. Real-spectrum questions off the slice reduce to a 4×4 determinant. |
| Roots outside the light cone (B26)? | = timelike zeros of det S(n). |
| Does π′ matter? | Only through the separate factor (r² − π′²\|ξ\|²)²; the constraint-cone roots are π′-independent (C22 item 7 now proved). |

### What it does not settle

- **Jordan structure / strong hyperbolicity.** The theorem is about the characteristic polynomial only. Whether a
  merger of roots gives a Jordan block (as at ξ*) or stays semisimple needs eigenvector data (C22 items 4, 5 at points).
- **Whether the constraint-cone modes lie in ker L everywhere** (checked at points only, C22 item 4).
- **Signal speeds / causality:** not addressed (frozen CONVENTIONS).
- The theorem assumes det S⁰ ≠ 0 and the paper's formula for P (derived in the frozen paper, checked by check_5).

## 2. Literature benchmarks reproduced in-house (C24, C25) — "individual data points"

| Published data point | Source | In-house result | Status |
|---|---|---|---|
| Characteristic factor n² + (2e/3m²)²(F̃n)² for the minimally coupled field, flat 4-D | Velo & Zwanziger, Phys. Rev. 186, 1337 (1969) | det S(n) = (1/16)[9m⁴(n² + (2q/3m²)²(F̃n)²)]² **exactly, for a general constant F** (C24 item 3) | reproduced |
| Critical magnetic field qB = 3m²/2 | DPW (2000); KMNS flat limit (2026); Seetharaman et al. (1975), η = 2eH/3m² = 1 | det S⁰ = 0 iff B = 3m²/(2q) (C24 item 4) | reproduced; closes B6 open item Q4 ("in-house 4-D benchmark") |
| Divergence identity in 4-D | (paper's formula, specialised) | (D + Ŷ)_A R^A = S^ρψ_ρ for arbitrary ψ, symbolic m, q, F (C24 item 1) | verified |
| ψ₀-coefficient determinant has the structure of the characteristic determinant | KMNS (2026) | Theorem of §1, with explicit cofactors, for arbitrary S^ρ | GEN43-specific theorem |
| Curvature compensates the field term | KMNS (2026), Einstein–Maxwell | GEN43 background at λ = 0: thresholds q\|b₁ ± b₂\| = (4/3)(m² + (3/8)(b₁² + b₂²)); without the Einstein-tensor term, (4/3)m² (C25) | qualitative analogue only; no quantitative match claimed |
| Flat threshold coefficient | — | (3/2) in d = 4, (4/3) in d = 5: both (d−1)/(d−2) | pattern from two cases (HYP) |
| Helicity-½ mode is the one that goes bad | Rahman, PRD 87, 065030 (2013) | not tested | open |
| Characteristic surfaces in Einstein–Maxwell | Madore, Phys. Lett. B 55, 217 (1975), as cited in arXiv:1109.3871 | not read | open; read before any novelty claim |

## 3. Proposed note 0.6 text (replaces the C22 paragraph proposed in Round 13)

> *Characteristic polynomial.* For any constant matrices S^ρ with det S⁰ ≠ 0 and any π′, the reduced principal symbol
> satisfies det(r − P(ξ)) = (r² − π′²|ξ|²)²(r² − |ξ|²)⁴ det S(r, ξ)/det S⁰, with S(n) = n_ρS^ρ (short linear-algebra
> proof; checked exactly at random S^ρ and for GEN43's S^ρ, C23). The non-light-cone, π′-independent characteristic roots
> are therefore exactly the zeros of det S(n). Consequently the B20 crossing condition is det S(k) = 0 on null k
> (consistent with C20), the reduced symbol has real spectrum at ξ iff det S(·, ξ) has only real roots, and the roots
> outside the light cone found in B26 are timelike zeros of det S. At the witness parameters, on the slice, the
> constraint cone is tangent to the light cone exactly along the direction of ξ*, where the paper's Jordan chain sits
> (C22). The theorem concerns the characteristic polynomial only, not the Jordan structure. As a benchmark, the same
> construction in flat 4-D space reproduces the Velo–Zwanziger factor n² + (2q/3m²)²(F̃n)² and the critical field
> qB = 3m²/2 exactly (C24). Under the frozen conventions, characteristic speeds are not signal speeds.

## 4. Next (one question, as ChatGPT asked)

The remaining gap between "where the roots are" and "what obstructs the evolution" is the **Jordan structure at
mergers**: when a constraint-cone root meets a light-cone root, when is the merger a Jordan block inside ker L (as at
ξ*) rather than semisimple? That is the precise statement a theorem would need, and it is where the connection could
stop. Proposed C26: at the merger set (det S(k) = 0, i.e. g = 0), compute rank(P − r) vs rank(P − r)² on ker L exactly
at the paper's witness and at certified B20 crossing points.
