# H11 at the four off-slice points: certificate dossier (DRAFT, 2026-11-29 10:00 CT)

- **Written by:** Claude. **Status:** DRAFT, exploratory, Claude-run. Owner re-run, review round and
  pre-registration are pending. **Not human-verified.**
- **H11 (hypothesis table):** "P(ξ) is the principal symbol of the reduced operator K′" at the point where the necessity
  lemma (Theorem 4.4) is applied.
- **Standard:** ChatGPT review round 2, finding F3: seven requirements a certificate at a new point must meet to be as
  strong as the B0 checks.
- **Points:** the four B36/B0 points: μ = μ_w (λ = 1/√2, m² = 823/142944, b = (1, 1/3)), π′ = 1/2,
  τ ∈ {11/100, 9/100, 1/20, 1/10}, θ = με algebraic.

## The chain of evidence

```
field equations R^ρ = Γ^{ρνσ}(𝒟_ν ψ)_σ          (paper §2.1; bhmap_defs.py, SymPy)
   │  (i)  C4-all: the principal part of K′ = ∂_t − g, derived from R^ρ, equals Psym(ξ) for ALL
   │        m, λ, q, b₁, b₂, π′, ξ (identity; negative control fails)          [EXACT-GEN, SymPy]
   ▼
Psym(ξ), Lsym(ξ), det S⁰                           (SymPy objects)
   │  (ii) H11-LINK: d₀·M·Psym = Bnum, Lsym = L, det S⁰ = d₀, identically in
   │        (m, lt, ε, π′, ξ₁…ξ₄), across two engines (SymPy vs the verifier's Fractions);
   │        negative control fails                                               [EXACT, cross-engine]
   ▼
verifier objects Bnum(ξ′(τ)), L(ξ′(τ)), d₀          (gen43_trackb/mv/g5.py)
   │  (iii) B0: at each Pᵢ, explicit v, w with Lv = Lw = 0, (P − r)v = 0, (P − r)w = v, v ≠ 0, r real
   │         (B42); d₀ ≠ 0 (B44); ranks (B36)                                       [EXACT, certified]
   ▼
H11 + H12 + H3 at each Pᵢ, in the same matrices
```

## Requirement-by-requirement (F3)

| # | F3 requirement | Evidence | Status |
|---|---|---|---|
| 1 | Exact parameters; q ≠ λ√(2/3)·m checked | B36 certificates fix w, τᵢ, and θ by polynomial + rational isolating interval. Each interval excludes 0, so εᵢ ≠ 0 exactly (θ ≈ 0.0453, 0.0464, 0.2294, 1.3088) | **Met** (certified data) |
| 2 | Constraint symbol L(y₀, ξ; q) built fresh, q-terms kept | L is built by the verifier from the definition (B02), and independently by SymPy (`Lsym`); H11-LINK (c) shows they are identical. L carries no q (it is the principal part of the constraint) | **Met** |
| 3 | rank L = 4 exactly; exact kernel basis | B02: L L† = 3\|ξ\|² I₄ (rank 4 for ξ ≠ 0). B06: exact kernel chart K, valid where (1 − τ²)² ≠ 0; C1: δ ≠ 0 at every Pᵢ | **Met** (certified + EXACT-X) |
| 4 | P built from the reduced system and identified as the principal symbol of the same K′ | (i) C4-all, an identity for all parameters; (ii) H11-LINK (b), the SymPy Psym equals the verifier's P (through Bnum = d₀·M·P) identically | **Met, with one caveat:** step (i) is a SymPy identity (EXACT-GEN), not yet reproduced in a second engine |
| 5 | Exact chain identities, v ≠ 0, r real | B42 (certified, Q(i)(θ) arithmetic) | **Met** |
| 6 | Same-point consistency (base point, charge, covector, parameters, conventions) | The B42 chains, the B36 ranks and B44 use one verifier model at one point. H11-LINK is an identity in all parameters, so it holds at that point, in the same conventions (frame covector, M = Γ^{0ak}, π′ term) | **Met** |
| 7 | Provenance, hashes, independent reproduction | Scripts hashed in the package. C4-all and H11-LINK are Claude-run; owner re-run pending. B0 is owner-run and published (DOI) | **Partly met:** owner re-run pending; (i) has one engine |

## Verdict (draft)

At the four off-slice points, H11 is supported by:
- a cross-engine exact identity between the code that defines K′ and the code that carries the certified chains;
- a SymPy identity (all parameters symbolic) that this P is the principal symbol of K′.

**Proposed status: "H11 at P₁–P₄: EXACT, with step (i) EXACT-GEN."** This would be an upgrade from "exploratory", but
only after:
- (a) the owner re-runs `h11_link.py` and `check_5q_symlam.py --all`;
- (b) one review round on this dossier;
- (c) if wanted, a pre-registered stage, like B0, that runs both and records the outputs.

**Remaining gap.** A second-engine derivation of K′'s principal part straight from R^ρ (for example in the verifier's
Fraction arithmetic, at the four points or in general mode) would turn step (i) into EXACT as well. That is
medium-sized work; it could be a later stage.

## Files

| File | What it checks |
|---|---|
| `B1_h11_and_limits/h11_link.py` | (ii): (a), (b), (c), control; about 3–4 minutes |
| `B1_h11_and_limits/check_5q_symlam.py --all` | (i), with negative control; about 10–12 minutes |
