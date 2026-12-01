# Literature leads, and three small checks they suggested (2026-11-29 04:00 CT)

- **Written by:** Claude, 2026-11-29. **Status:** exploratory. Literature search by Claude (web search); checks are
  Claude-run. **Not human-verified.**
- **Purpose:** find published work that touched our questions in passing and can add evidence, comparisons or
  context, and act on what can be acted on now.

## 1. What the paper already cites

The paper (version 2, §1) already cites most of the closest work:
- Kreiss, Strang, Ivrii–Petkov and Métivier for L² well-posedness and diagonalisability;
- Abalos–Reula 2020 and Abalos 2022 for constrained systems;
- Porrati–Rahman 2009, Deser–Waldron 2002 and Deser–Pascalutsa–Waldron 2000 for non-minimal spin 3/2;
- Benakli 2026 and Krawczyk et al. 2026, with the explicit note that a full comparison with these two is **not done**.

So the search mainly yields **checks and comparisons**, not missing citations. Three exceptions might be worth a
sentence in a future version:
- **Abalos 2017** (arXiv:1707.05011), for the singular-value characterisation used in C7 below;
- **Choquet-Bruhat 1985** (CMP 97), and the classical result that N = 1 supergravity is well posed when the fields are
  Grassmann-valued. The paper's fields are c-number fields, and saying so pre-empts a "but supergravity is well posed"
  objection;
- the **Ω⁻ magnetic-moment** data point (arXiv:2512.10001 cites the PDG value μ_Ω = −2.02 ± 0.05 μ_N), as physical
  context only.

## 2. Leads and what each could give

| # | Source | What it touched | Use for us | Done here? |
|---|---|---|---|---|
| L1 | Abalos 2017, arXiv:1707.05011 | A perturbed matrix has an l-Jordan block iff it has a singular value of order O(εˡ) | An independent numerical test of J₂ ⊕ 3J₁ | **Yes: C7** |
| L2 | Porrati–Rahman 2009, arXiv:0906.1432 | In N = 2 gauged supergravity, flat-space trouble at the critical field \|B\| = √3 m²/e | Where the witness sits relative to a "strong field" scale | **Yes, heuristic** (§4) |
| L3 | Krawczyk–Meissner–Nicolai–Sikorski 2026 (PRD; arXiv:2606.17139) | The characteristic determinant of a charged massive RS field in Einstein–Maxwell backgrounds; BPS bound = causality bound for the supergravity Pauli coupling | An outside check of our dispersion polynomial in a matching limit | No: needs a convention map (proposed, §5) |
| L4 | Velo–Zwanziger 1969 (classical) | The characteristic surfaces of the minimally coupled field | Same as L3, in the λ = 0 limit, flat space | No (§5) |
| L5 | PDG via arXiv:2512.10001 | μ_Ω measured, g ≈ 2 for a real charged spin-3/2 state | Whether physical baryons sit near the Pauli slice | No: needs a non-relativistic reduction of the 5-D Pauli term (§5) |
| L6 | arXiv:2303.04162 (5-D gauged supergravity) | The gravitino charge is tied to the other couplings in 5-D gauged supergravity | A possible physical meaning of q = λ√(2/3)·m | No: needs a convention map; only a lead |
| L7 | Choquet-Bruhat 1985; N = 1 supergravity well-posedness | Well-posed when the fields are Grassmann-valued | Scope sentence (c-number fields) | Text suggestion only |

## 3. C7: the singular-value test for J₂ ⊕ 3J₁ (L1). NUMERICAL, passes

`B1_persistence_checks/c7_svd_pencil.py` computes the singular values of A − (r + δ)I at each of the four points, for
δ = 10⁻⁴, 10⁻⁶, 10⁻⁸ (60 digits).
- **J₂ ⊕ 3J₁ predicts** that the four smallest scale like δ², δ, δ, δ and the fifth stays of order 1.

| Point | Scaling exponents of the 5 smallest singular values | Verdict |
|---|---|---|
| τ = 11/100 | 2.0, 1.0, 1.0, 1.0, 0.0 | J₂ ⊕ 3J₁ |
| τ = 1/10 | 2.0, 1.0, 1.0, 1.0, 0.0 | J₂ ⊕ 3J₁ |
| τ = 1/20 | 2.0, 1.0, 1.0, 1.0, 0.0 | J₂ ⊕ 3J₁ |
| τ = 9/100 | 2.0, 1.0, 1.0, 1.0, 0.0 | J₂ ⊕ 3J₁ |

- **Control** (`--control`): moving ε off the crossing by 10⁻³ gives exponents ≈ 1, 1, 1, 1, 0 at every point, with no
  δ² singular value, as expected. Off the crossing, r keeps a semisimple 4-fold eigenvalue from the factor (x² − r²)⁴.
- **Meaning:** a third independent route to the Jordan type, after the exact rank sequences (B36) and the explicit
  chains (B42). It uses only singular values, no ranks and no chain vectors. It is numerical evidence, not a
  certificate.

## 4. Where the witness sits relative to the critical field (L2). HEURISTIC

At the witness, m = √(823/142944) ≈ 0.07588 and q = λ√(2/3)·m = m/√3 ≈ 0.04381 (λ = 1/√2). The field strengths are
b₁ = 1 and b₂ = 1/3. Porrati–Rahman's flat-space N = 2 critical value, in their normalisation, is eB/m² = √3 ≈ 1.732.

| Field component | qB/m² at the witness | Relative to √3 |
|---|---|---|
| b₁ = 1 | 7.61 | 4.39 × |
| b₂ = 1/3 | 2.54 | 1.46 × |

Also, the Compton length 1/m ≈ 13.2 is large compared with both sphere radii (1 and 3).

**Reading:** the witness lies in a **strong-field, strongly-curved** regime, beyond the scale at which the literature
expects trouble for charged spin 3/2 even in supergravity. This is consistent with the paper's "no physical claim"
stance and gives it context. **It is a heuristic comparison:** dimension (5 vs 4), the coupling and the normalisation
differ, so the numbers are indicative only. Worth one sentence at most, with that caveat.

## 5. Proposed next comparisons (not done)

- **L3/L4, the dispersion check in a known limit (most valuable).** At λ = 0 (no Pauli term) the model is the
  minimally coupled field, whose characteristic determinant is classical (Velo–Zwanziger; rederived by Krawczyk et al.
  in Einstein–Maxwell). The certificates repository's ray coordinates tie q to μ = √6·λ·m, so λ = 0 with q ≠ 0 needs
  the general-mode objects (variables m, λ·√6, ε, covector). Plan:
  1. build the characteristic polynomial at λ = 0 with q free;
  2. compare its light-cone and Velo–Zwanziger factors with the published formula, adapted to five dimensions and the
     product background.

  A match would be an outside check of our symbol; a mismatch would expose a convention issue early. **Medium size;
  Claude can do it here.**
- **L5, the g-factor of the Pauli term.** A non-relativistic reduction of X_A = −(m/3)Γ_A + λc₁(F̸Γ_A − ⅓Γ_A F̸),
  c₁ = i√(3/128), would translate λ into an effective g. Then: is the slice near g = 2 (the PDG Ω⁻ value)? Medium
  size; context only.
- **L6, the supergravity meaning of the slice.** Requires mapping our (λ, q, m) to a specific 5-D gauged supergravity.
  Research-level. Hold until L3 is done.

## 6. A transcription correction found while checking (no effect on any result)

The rendered paper (page 10, Prop. 4.3(c)) defines **ℓ₁ := 6√(b₁² + b₂²)**. ChatGPT's round-1 and round-2 replies wrote
"ℓ₁ = √(6b₁² + b₂²)", most likely another plain-text extraction error, and Claude's review record
(`GEN43_OFFSLICE_REVIEW_RECORD_2026-11-29_0145.md`, line for F1(c)) copied it. **The paper is right; the record's
transcription is wrong.**

Claude also checked the derivation that R2 asked to see (F1(c), UNCLEAR):
1. Only E₂ = b₁/sin θ₁ and E₄ = b₂/sin θ₂ vary.
2. On V′, sin θ ≥ 1/2, so |∂_θ(1/sin θ)| = |cos θ|/sin²θ ≤ (√3/2)/(1/4) = 2√3.
3. For fixed a, the 4 × 16 block row [Γ^{0ak}]_k has three unitary blocks (k ≠ a), so its operator norm is at most √3.
4. Hence ‖L₂(y) − L₂(y₀)‖ ≤ 2√3 · √3 · b₁ r = 6b₁ r, and likewise 6b₂ r for L₄.
5. So (Σⱼ‖Lⱼ(y) − Lⱼ(y₀)‖²)^{1/2} ≤ 6√(b₁² + b₂²) r = ℓ₁ r.

**F1(c) can be closed as NO ISSUE FOUND** (Claude's check; AI only). A future paper revision could add this
three-line computation.

## Sources

- [Abalos 2017, arXiv:1707.05011](https://arxiv.org/abs/1707.05011)
- [Abalos–Reula, arXiv:1811.05558](https://arxiv.org/abs/1811.05558)
- [Porrati–Rahman 2009, arXiv:0906.1432](https://arxiv.org/abs/0906.1432)
- [Krawczyk–Meissner–Nicolai–Sikorski 2026, arXiv:2606.17139](https://arxiv.org/abs/2606.17139)
- [Deser–Waldron, arXiv:hep-th/0112182](https://arxiv.org/abs/hep-th/0112182)
- [Deser–Pascalutsa–Waldron, arXiv:hep-th/0003011](https://arxiv.org/abs/hep-th/0003011)
- [arXiv:2512.10001 (Ω⁻ data)](https://arxiv.org/abs/2512.10001)
- [arXiv:2303.04162 (5-D gauged supergravity)](https://arxiv.org/abs/2303.04162)
- [Choquet-Bruhat 1985, CMP 97](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-97/issue-4/The-Cauchy-problem-in-extended-supergravity-N1d11/cmp/1103942186.pdf)
