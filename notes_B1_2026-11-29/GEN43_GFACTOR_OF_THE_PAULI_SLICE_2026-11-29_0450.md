# What is the Pauli slice physically? The g-factor of the paper's Pauli coupling (2026-11-29 04:50 CT)

- **Written by:** Claude. **Status:** NUMERICAL, exploratory, Claude-run; owner re-run optional. **Not human-verified.**
- **Question:** the literature (Benakli 2026; gauged N = 2 supergravity) ties the Pauli coupling to g = 2. Is the
  paper's Pauli slice, q = λ√(2/3)·m, the g = 2 point?
- **Short answer: no.** In this 5-D model the magnetic moment has **two** g-factors. The Pauli term changes only one of
  them. The slice is exactly the point where that one equals **3**.

## Method

The setting is flat 5-D Minkowski space, with a weak constant magnetic field F₁₂ = B (qB = 10⁻⁴ m²) and the paper's
field equations Γ^{ρνσ}(𝒟_ν ψ)_σ = 0, with X_A = −(m/3)Γ_A + λc₁(F̸Γ_A − ⅓Γ_A F̸).

1. Expand the field in Landau levels n = 0 … 40 and solve the resulting generalized eigenvalue problem for E.
2. For each positive-energy level, compute v = (E² − m²)/(qB), the Landau index ⟨n⟩, and the spin labels
   j_L = ⟨(S₁₂ + S₃₄)/2⟩ and j_R = ⟨(S₁₂ − S₃₄)/2⟩. In 5-D the little group is SO(4) = SU(2)_L × SU(2)_R, and
   S₁₂, S₃₄ are the rotation generators on the vector-spinor.
3. Fit the Zeeman pattern v = 2n + 1 − (g_L j_L + g_R j_R).

**Validation (same code):**
- the 4-D Dirac field gives g = 2;
- the minimally coupled 4-D Rarita–Schwinger field gives **g = 2/3, the textbook value**;
- the 5-D Dirac field gives g = 2 for its active chirality.

## Result

The particle states of the massive spin-3/2 field form the 6-dimensional multiplet (1, ½): j_L ∈ {1, 0, −1},
j_R = ±½. Fits have residuals of about 10⁻⁴.

| λ·m/q | g_L | g_R | Note |
|---|---|---|---|
| 0 (minimal coupling) | 1.000 | 0.000 | |
| 0.5 | 1.000 | 1.225 | |
| √(2/3) ≈ 0.8165 | 1.000 | **2.000** | g_R = 2 point: q = λ√(3/2)·m |
| 1.0 | 1.000 | 2.449 | |
| **√(3/2) ≈ 1.2247** | 1.000 | **3.000** | **the Pauli slice, q = λ√(2/3)·m** |
| 1.5 | 1.000 | 3.674 | |

Empirically, **g_L = 1** for every λ, and **g_R = √6·λ·m/q** exactly (to fit precision).

## What it means

1. **The slice is not "g = 2".** The paper's Pauli term is **chiral**: it changes only the SU(2)_R half of the
   magnetic moment and leaves g_L at its minimal-coupling value 1. A universal g = 2 (g_L = g_R = 2) is therefore not
   reachable in this family. This echoes Benakli 2026, who notes that flat-space Pauli couplings for charged spin 3/2
   are "chiral-asymmetric" while the supergravity ones are symmetric.
2. **The slice is the point g_R = 3** (with g_L = 1). At integer g_R, the Landau ladders of the j_R = +½ and j_R = −½
   families line up exactly. At the slice the weak-field spectrum is the evenly spaced lattice v = −1.5, −0.5, 0.5, 1.5,
   …, with extra degeneracies. This is suggestive of the slice being an **accidental-degeneracy point**. It matches, in
   flat space, what the curved-space checks found: on the slice two crossings coincide (a double root, two J₂ blocks),
   and off the slice they split. **An analogy, not a proof.**
3. **Weak-field instability hint.** At the slice, the lowest level has E² ≈ m² − (3/2)·qB, so at this order E² < 0 once
   qB > (2/3)m². At the witness, qB/m² ≈ 7.6 (b₁) and 2.5 (b₂), far beyond. This is a linear-order, flat-space
   extrapolation, so it is only a heuristic. It agrees with the "strong-field regime" reading in
   `GEN43_LITERATURE_LEADS_AND_CHECKS_2026-11-29_0400.md`, §4.

## Caveats

- Flat space, weak field, numerical (truncated Landau basis). The paper's background is curved (S²(1) × S²(3)) with
  field in both planes, and the curvature is comparable to the field. These numbers describe the coupling, not the
  witness itself.
- "g_L, g_R" is the natural 5-D generalisation of the gyromagnetic ratio for an SO(4) little group. A 4-D reader's
  single "g" corresponds to g_L = g_R.

## Suggested use

At most one or two sentences in a future version or companion note: "The Pauli term used here is chiral. In flat space
it shifts only the SU(2)_R magnetic moment, g_R = √6·λm/q, while g_L = 1; the Pauli slice is g_R = 3." Plus the
analogy in point 2, if a human reviewer finds it worthwhile.

## Files

`gfactor_scripts/`:
- `gfactor.py`, `gfit.py`: Landau-basis solver and per-state fits;
- `g_slice.py`: validations and the table above;
- `dirac5.py`: 5-D Dirac calibration;
- `RUN_LOG_build_machine.txt`.

These need numpy and scipy and run in about a minute each.

## Sources

- [Benakli 2026, arXiv:2603.24670](https://arxiv.org/abs/2603.24670)
- [Seetharaman–Prabhakaran–Mathews 1975 / 1207.4063 (Landau levels of spin 3/2)](https://arxiv.org/abs/1207.4063)
- [arXiv:2605.04146 (Pauli coupling fixed in gauged N = 2)](https://arxiv.org/abs/2605.04146)
