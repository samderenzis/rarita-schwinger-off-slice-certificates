# C23 — proof of the characteristic-polynomial identity, line by line

**Status.** Written by Claude; AI work only; no human review. This file expands the proof in the C23 docstring and the
Round 14 report. It was written for the review bundle; the Round 14 package itself is unchanged.

## Setting and notation

- Γ⁰…Γ⁴: the paper's 4×4 gamma matrices, {Γ^A, Γ^B} = 2η^{AB}, η = diag(−1, 1, 1, 1, 1). Γ^{ABC} = unit-weight
  antisymmetrised product (= Γ^AΓ^BΓ^C for distinct indices, 0 otherwise).
- Field: ψ₀ ∈ ℂ⁴, Φ = (ψ₁, …, ψ₄) ∈ ℂ¹⁶. Indices a, i, k ∈ {1, …, 4}; ρ, σ, ν ∈ {0, …, 4}.
- Symbol convention: ∂_j → ξ_j (as in `bhmap_defs.Psym`). Covector n = (n₀, ξ), |ξ|² = Σξ_j².
- **A^{ρσ}(n) := Σ_ν n_ν Γ^{ρνσ}** (4×4 blocks). Parameter-free: no mass, charge, curvature or Pauli coupling enters.
- **S⁰, …, S⁴**: arbitrary constant 4×4 complex matrices with det S⁰ ≠ 0. S(n) := Σ_ρ n_ρ S^ρ.
- **M**: 16×16, blocks M_{ik} = Γ^{0ik} (the code's `MMmat`).
- **P(ξ)** = M⁻¹B(ξ), with blocks B_{ik} = Σ_j ξ_j(Γ^{ijk} − Γ^{0ij}(S⁰)⁻¹S^k + π′Γ⁰Γ^iΓ^{0jk}): the paper's formula
  (paper, eq. for P; `bhmap_defs.Model.Psym`; C23's `Pform`).

**Claim.** det(r I₁₆ − P(ξ)) = (r² − π′²|ξ|²)² (r² − |ξ|²)⁴ det S(r, ξ) / det S⁰, as polynomials in r, for every
ξ ∈ ℂ⁴ and every π′ ∈ ℂ.

## Step (a): two annihilation identities (exact algebra)

(a1) Σ_σ A^{ρσ}(n) n_σ = Σ_{ν,σ} n_ν n_σ Γ^{ρνσ} = 0, since Γ^{ρνσ} is antisymmetric in (ν, σ).
(a2) Σ_ρ n_ρ A^{ρσ}(n) = 0, since Γ^{ρνσ} is antisymmetric in (ρ, ν).
Special cases used below: A^{00} = 0; (a2) at σ = k gives **A^{0k} = −(1/n₀) Σ_a ξ_a A^{ak}** (n₀ ≠ 0); (a2) at σ = 0
gives **Σ_a ξ_a A^{a0} = 0**. C23 item 1 checks (a1), (a2) symbolically.

## Step (b): the only computation

det[A^{ak}(n)]_{a,k=1..4} (16×16) = 81 n₀⁸ (n₀² − |ξ|²)⁴, an identity of polynomials in n₀…n₄. C23 item 1 checks it
exactly with all five n's symbolic. This is a computer-assisted verification of a polynomial identity, not a hand
derivation. At n = (1, 0, 0, 0, 0): A^{ak} = Γ^{a0k} = −Γ^{0ak}, so det M = det(−M) = 81.

## Step (c): block-triangularisation (exact algebra)

Let N(n) be 20×20: rows = block rows a = 1…4 (each 4 rows) of A^{aσ}(n), then 4 rows of S^σ; columns = ψ₀ (4) then Φ (16):

  N = [ A^{·0} (16×4) | A^{·k} (16×16) ]
      [ S⁰     (4×4)  | S^k    (4×16)  ]

Change of variables T: (χ, ψ′) ↦ (ψ₀, Φ) with ψ₀ = n₀χ, ψ_k = n_kχ + ψ′_k:

  T = [ n₀ I₄       | 0   ]      det T = n₀⁴.
      [ col(n_k I₄) | I₁₆ ]

N·T has first block column A^{·0}n₀ + Σ_k A^{·k}n_k = Σ_σ A^{·σ}n_σ = 0 by (a1) in the top 16 rows, and
S⁰n₀ + Σ_k S^k n_k = S(n) in the bottom 4 rows. The second block column is unchanged:

  N T = [ 0    | A^{·k} ]
        [ S(n) | S^k    ]

Moving the 4 χ-columns past the 16 ψ′-columns is a column permutation of sign (−1)^{4·16} = +1, giving a block lower
triangular matrix [[A^{·k}, 0], [S^k, S(n)]]. Hence

  **det N(n) · n₀⁴ = det A^{ak}(n) · det S(n).**   (c)

## Step (d): Schur complement (exact algebra; uses det S⁰ ≠ 0)

Moving the 4 S-rows above the 16 A-rows has sign (−1)^{4·16} = +1. Then
det [[S⁰, S^k], [A^{·0}, A^{·k}]] = det S⁰ · det(A^{·k} − A^{·0}(S⁰)⁻¹S^k). Define the 16×16 reduced symbol
A_red^{ak}(n) := A^{ak}(n) − A^{a0}(n)(S⁰)⁻¹S^k. So **det N(n) = det S⁰ · det A_red(n).**   (d)

From (b), (c), (d): **det A_red(n) = 81 n₀⁴ (n₀² − |ξ|²)⁴ det S(n) / det S⁰**   (for n₀ ≠ 0).

## Step (e): relating rM − B to A_red, and the π′ factor

Put n₀ = r. Using Γ^{i0k} = −Γ^{0ik} and Γ^{ij0} = Γ^{0ij} (cyclic):
A^{ik}(r, ξ) = −rΓ^{0ik} + Σ_jξ_jΓ^{ijk} and A^{i0}(r, ξ) = Σ_jξ_jΓ^{0ij}. Hence, block by block,

  (rM − B)_{ik} = −A_red^{ik} − π′ Γ⁰Γ^i Σ_j ξ_j Γ^{0jk} = −A_red^{ik} − π′ Γ⁰Γ^i A^{0k}.

By (a): A^{0k} = −(1/r)Σ_a ξ_a A^{ak}, and Σ_a ξ_a A^{a0} = 0, so A^{0k} = −(1/r) Σ_a ξ_a A_red^{ak}. Therefore

  rM − B = −(I₁₆ − (π′/r) U V) A_red,   U = [Γ⁰Γ¹; …; Γ⁰Γ⁴] (16×4),   V = [ξ₁I₄, …, ξ₄I₄] (4×16).

Sylvester: det(I₁₆ − t UV) = det(I₄ − t VU) = det(I₄ − t X), X := Σ_a ξ_a Γ⁰Γ^a.
X² = |ξ|² I₄ (Γ⁰Γ^aΓ⁰Γ^b = Γ^aΓ^b, symmetrised over a, b), and tr X = 0 (tr Γ⁰Γ^a = 0, since Γ⁰Γ^a = −Γ^aΓ⁰). So the
eigenvalues of X are ±|ξ|, each with multiplicity 2 (for |ξ| ≠ 0; the formula extends by continuity), and
det(I₄ − tX) = (1 − t²|ξ|²)². C23 item 2 checks this symbolically. det(−I₁₆) = 1.

  **det(rM − B) = (1 − π′²|ξ|²/r²)² · det A_red(r, ξ).**   (e)

## Step (f): assemble

det(rI − P) = det(M⁻¹(rM − B)) = det(rM − B)/det M = (1 − π′²|ξ|²/r²)² · 81 r⁴ (r² − |ξ|²)⁴ det S(r, ξ) / (81 det S⁰)
= (r² − π′²|ξ|²)² (r² − |ξ|²)⁴ det S(r, ξ) / det S⁰.

Both sides are polynomials in r and agree for every r ≠ 0, hence identically. Degree and leading coefficient: the
right side has degree 4 + 8 + 4 = 16, and its r¹⁶ coefficient is det S⁰/det S⁰ = 1 (the r⁴ coefficient of
det S(r, ξ) is det S⁰). So it is monic of degree 16, as the left side must be. ∎

## Hypotheses actually used

1. det S⁰ ≠ 0 (to define P and in (d)).
2. det M ≠ 0 (det M = 81, from (b)).
3. Nothing about S^ρ beyond being constant 4×4 matrices. **The theorem does not use the divergence identity or any
   property of GEN43's S^ρ.** The GEN43 content enters only through which S^ρ are plugged in, and through the paper's
   derivation that this P is the reduced principal symbol (frozen paper; check_5).
4. Divisions by r (= n₀) occur only for r ≠ 0, and are removed by the polynomial-identity argument in (f).

## Consequences and their extra assumptions

- **Spectrum.** The eigenvalues of P(ξ), with algebraic multiplicity, are ±π′|ξ| (×2 each), ±|ξ| (×4 each), and the
  four roots of det S(·, ξ). For real π′: P(ξ) has only real eigenvalues ⇔ det S(·, ξ) has only real roots. *This is
  a statement about eigenvalues only; it says nothing about diagonalisability or strong hyperbolicity.*
- **C20.** A light-cone eigenvalue r = ±|ξ| is also a root of det S(·, ξ) iff det S(±|ξ|, ξ) = 0, i.e. det S(k) = 0 for
  the null covector k = (±|ξ|, ξ). That C20's g equals det S(k(τ)) is C20's computed identity; the theorem explains why
  such an identity is expected *if* g is the condition for a light-cone root to meet another root. Whether g is exactly
  that condition depends on B20's definition of g (to be checked against B20).
- **B26.** Roots with |r| > |ξ| are the real zeros of det S(r, ξ) at timelike n = (r, ξ). Root location only (frozen
  CONVENTIONS).
- **Not consequences:** geometric multiplicity, Jordan blocks, whether eigenvectors lie in ker L, anything about the
  constrained (ker L) subspace specifically. The characteristic polynomial of P on ℂ¹⁶ does not determine its
  restriction to ker L.
