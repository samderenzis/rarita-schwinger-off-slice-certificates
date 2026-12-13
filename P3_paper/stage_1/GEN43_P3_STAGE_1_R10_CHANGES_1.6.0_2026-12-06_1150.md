# runner 1.6.0: changes from runner 1.5.0 (code hash ccbaf9d9…fe78)

Made 2026-12-05 by Claude on the owner's instruction (19:34 CT): "examine the weaker areas of this and possible
expansions, review online sources, see what we can learn. Then upgrade and rerun." Reviewed by AI only (pending).
Runners 1.0.0 to 1.5.0 are kept unchanged. New code hash: 7adfa31b…874e.

## The weakest area: the ladder is all straight lines

Every crossing curve in the pre-registered ladder is a union of straight lines (θ = τ, θ = ±τ, θ = constant). So the
engine was never tested on:
- curved pieces, where moving along the tangent stays close to the curve, so g vanishes to order 2 or more along it;
- pieces that do not factor into lines over Q, which put irrational points on every sampled τ line (the engine typed
  those points but measured no k there);
- singular points other than 4e's clean node: cusps, and tangential crossings (tacnodes);
- a coupling p that varies with τ, in particular one whose zero set touches the crossing curve.

The real model's crossing curves are expected not to be all lines (an expectation, not a finding; see the 2026-12-06
qualification below), so this is the gap that matters most for Stage 0 onward.

## What the literature says

- **k along a tangent.** Along a line through an exceptional point, the Puiseux order drops when the line is tangent
  to the exceptional surface (e.g. arXiv:2306.04044, "Locality and Exceptional Points in Pseudo-Hermitian Physics").
  The engine's k law predicts the matching effect for the projector: moving along a tangent raises m_g, the contact
  order, so k = max(0, m_g − m_F) should rise with it. This is now tested.
- **Cusps.** Higher-order exceptional points generically sit at cusps of curves of second-order exceptional points
  (same source; Pugliese et al., arXiv:2507.15762, on generic cuspidal points). In this construction a cusp of the
  curve does not change the Jordan type, since only one block crosses there. It does change k by direction, which is
  now measured.
- **Contact order and tangent cones** (standard algebraic geometry): the tangent directions at a point are the linear
  factors of the lowest-degree part of g there. A smooth point has one tangent; a cusp has one double tangent; a node
  has two.

## New: extension families X1–X5 (`ladder_lib/ladder_ext.py`; not pre-registered)

| Family | h1, h2, p | What it tests |
|---|---|---|
| X1 | θ − τ², 1, 1 | a curved piece; the τ path is tangent at (0, 0) |
| X2 | θ² + τ² − 1/2, 1, 1 | an irreducible conic; irrational points at τ = 0, −1/5, 1/20, … |
| X3 | θ² − τ³, 1, 1 | an ordinary cusp at (0, 0) |
| X4 | θ − τ², 1, θ − τ + 1/4 | u = 0 where the line p = 0 touches the parabola, at (1/4, 1/2) |
| X5 | θ − τ², θ + τ², 1 (q = 1) | a tacnode: two parabolas tangent at (0, 0), both blocks crossing (2J2+2J1) |

The extension truth is written in the truth step, before any pipeline call, and digest-logged (EXT TRUTH DIGEST).
Every listed type is re-derived by SymPy rank sequences. A new step, `rung4x`, runs X1–X5 after rung 5 through the
same per-family job as rung 4. Its evaluator:
- checks every issued type against a SymPy rank sequence at the point;
- requires each special point (u = 0, multiple crossing) to be found with its type;
- compares all measurements with an extension supplement: supplements 1–4 built for X1–X5 (EXT SUPPLEMENT DIGEST).

`rung4x` is findings only. It cannot change the Stage 1 outcome, which rungs 1–5 decide.

## New in `c26/sharp.py`

- **`tangent_dirs`** computes, with FLINT, the tangent cone of {g = 0} at a rational point: the multiplicity of the
  point and the rational tangent directions. The driver measures the projector along each tangent line (+r, k law).
- **`alg_point_measure`** is generalised: τ0 may be any element of K. The driver uses this for every irrational
  sampled point (θ0 a root of an irreducible factor of g(θ, τ0) of degree ≥ 2, τ0 rational). It measures k, the
  leading rank and the law over K(ε)(i) along θ0 + ε, and k on −r. One computation covers all real roots of the
  factor.

## Supplements and evaluators

- **SUPPLEMENT 4** (ladder) and the extension supplement's part s4: the tangent cones and tangent paths, and the
  irrational sampled points. They use SymPy only; the irrational points are computed over QQ⟨θ0⟩(ε) for each real
  root separately.
- **`compare_ladder`** gains `evaluate_tangent` and `evaluate_ext`, and `evaluate_sharp` now matches an irrational
  critical τ by its factor and isolating interval (D-1-32).
- **`figures/ext_families.png`** shows each curved family with k across the curve and k along the tangent.

## Qualification added 2026-12-06 (ChatGPT run-9 review, required change 9 and 1.3)

- "The real model's crossing curves will not be all lines" is an **expectation and a design consideration**, not a
  finding. Stage 1 has not examined the model's crossing curves.
- The extension families X1–X9 and the branch rule are findings only. They are not pre-registered acceptance
  criteria, and nothing about the real model (its crossing curves, its Kreiss condition, or the 45 historical results)
  follows from them.
