# Persistence checks C3 and C5: results (2026-11-29 02:45 CT)

- **Written by:** Claude, 2026-11-29. **Status:** exploratory, Claude-run; owner re-run pending. **Not human-verified.**
- **Labels:**
  - **C3:** resultants and gcd by SymPy 1.14 (EXACT-GEN); the real points found are classified numerically (NUM,
    50 digits).
  - **C5:** numerical only (NUM).
- **Supports:** `GEN43_PERSISTENCE_ARGUMENT_DRAFT_v2_2026-11-29_0145.md`, §4 ("finitely many exceptions") and §5
  (sizes of the charge intervals).
- **Scope:** everything here is at the witness m, λ, b (μ = μ_w), in the chart |τ| < 1. The chart edge τ = ±1 is
  excluded, because the kernel chart degenerates there (B06).

## C3: every exceptional point on the witness crossing curve

**Method.** Put θ = μ_w ε. Then the curve G(θ, τ) = 0, the minors and the other conditions are polynomials in
(θ, τ). An exceptional θ must be a root of a resultant in τ.
- **Rank condition.** I used three different 8 × 8 minors, the ones C1 found at the four points. If rank drops below 8,
  all three minors vanish, so any such θ is a root of the gcd of their three resultants (degree 260).
- **Checking the candidates.** For each real root of the gcd, every real τ on the curve was tested by SVD.

| Condition | Real points of the curve where it fails (ε ≈) | What they are |
|---|---|---|
| rank(A − r) = 8 | **none with d₀ ≠ 0**. It fails only at the 12 points where d₀ = 0 | No rank exception anywhere in the crossing set 𝒞 |
| d₀ ≠ 0 (H3) | ±8.82287 (τ = ±0.01780); ±10.11812 (τ = ±0.11511, ±0.79942) | The zeros of det S⁰. They match the certificates repository's 8.823 and 10.118 |
| r a simple root of Q̂ (exact type J₂ ⊕ 3J₁) | **0** (τ = ±1/10); ±10.13298 (τ = ±0.74850); ±10.39692 (τ = ±0.40389) | **ε = 0 is the Pauli slice, at the paper's own witness covector τ = 1/10**: the two split crossings merge there. ±10.133 and ±10.397 are the known **triple crossings**, where the type is J₃ ⊕ 3J₁ (GEN43 certificate; off-slice repo) |
| ∂g/∂τ ≠ 0 (curve is a graph over ε) | ±2.66745 (τ = 0); 0 (τ = ±1/10, a node) | ε_L ≈ 2.6674, where the lower crossing reaches τ = 0, and the node at the slice |

**What C3 says:**
1. On the whole real witness curve inside |τ| < 1, **H3 and H12 hold at every point with d₀ ≠ 0.** The rank never drops
   inside 𝒞.
2. The exact type is J₂ ⊕ 3J₁ everywhere except at the slice node (ε = 0) and the four known triple crossings.
3. Every exceptional point is one already known by independent means: the det S⁰ zeros, ε_L, the triple crossings, and
   the slice. C3 found nothing new and nothing contradicting.

## C5: how far each curve continues

| Certified point | Curve component | Graph τ(ε) continues for | Ends because |
|---|---|---|---|
| τ = 11/100, ε ≈ 0.3447 | upper split crossing | 0 < ε ≤ 6.2912 | ε → 0: slice node; ε → 6.2912: τ → 1, the chart edge (ε_U) |
| τ = 9/100, ε ≈ 0.3533 | lower split crossing | 0 < ε ≤ 2.6674 | ε → 0: slice node; ε → 2.6674: fold at τ = 0 (ε_L) |
| τ = 1/20, ε ≈ 1.7454 | lower split crossing (same component as τ = 9/100) | 0 < ε ≤ 2.6674 | as above |
| τ = 1/10, ε ≈ 9.9579 | crossing between the det S⁰ zeros | 8.8229 < ε < 10.1181 | d₀ = 0 at both ends |

Along every path the numerical rank of A − r is exactly 8 (s₉/s₁ < 10⁻³⁸), and the simple-root condition and d₀ ≠ 0
hold. The curve is even in ε and in τ, so the mirror ranges (ε < 0) behave the same way.

## How this relates to the frozen off-slice repository

At the witness m, λ, b, the frozen repository (`rarita-schwinger-off-slice`, tag `frozen-2026-11-25`) already
box-certified J₂ ⊕ 3J₁ along both split crossings:
- the lower crossing for 0 < |ε| ≤ ε_L ≈ 2.6674;
- the upper crossing for 0 < |ε| ≤ ε_U ≈ 6.2912.

It used two arithmetic engines and is AI-checked. C3 and C5 **reproduce exactly those ranges and endpoints** by an
independent route: the certificates repository's verified objects, the persistence argument, and resultants. This is
consistency evidence, not new territory, at μ = μ_w.

**What is genuinely new in the persistence argument** is Corollary C with μ free (draft v2, §5, last paragraph):
- H3 and H12 hold on an **open set of (λ, q)** at fixed m and b around each certified point.
- The frozen repository lists "anything on an open set of parameters" as **not shown**.

That claim rests on Proposition A and on C1 and C2 (EXACT-X), which do not depend on μ = μ_w.

## Files

`B1_persistence_checks/`:
- scripts `c3_exceptional_set.py` and `c5_interval_sizes.py`;
- outputs `c3_result.json`, `c5_result.json`;
- logs `RUN_LOG_C3_C5_build_machine.txt`.

Run time on the build machine: C3 about 9 minutes, C5 about 1 minute.
