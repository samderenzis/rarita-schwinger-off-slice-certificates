# B1_constraint_cone — the secondary-constraint matrix, DPW map and characteristic polynomial (C17–C25, C23b, C23c)

Exploratory checks written by Claude (2026-11-29/30), reviewed adversarially by ChatGPT in rounds 8–16 (round 16 verdict: go) (AI only; no
human review). None is part of the pre-registered, certified pipeline. Run from the repository root, e.g.
`python B1_constraint_cone/c23_characteristic_factorization.py .` (C17 and C19 need no argument; C22 takes `. .`).
Needs SymPy (all) and NumPy (C22). Each `RUN_LOG_*.txt` is Claude's run (Linux, Python 3.13, SymPy 1.14). The owner
re-ran C17–C25 on Windows (see `reference_outputs/owner_run_B1_2026-11-29/`); C23b and C23c are Claude-run only.

| Check | What it computes | Label | Review |
|---|---|---|---|
| C17 | GEN43's Pauli operator in the 5-D lift of the Deser–Pascalutsa–Waldron basis: λc₁(8, −2, −4, 2, 0); `--control` uses a wrong coefficient | EXACT-GEN | rounds 8–9 |
| C18 | L does not depend on ε; rank L = 4 for every real ξ ≠ 0 | EXACT-GEN | round 8 |
| C19 | the one-parameter coupling family: DPW conditions identically; l₅ = 0 iff c = −1/3 | EXACT-GEN | rounds 9–10 |
| C20 | det S(k(τ)) = g (the B20 crossing polynomial) on the null ray, symbolic λ, ε, τ; S built by two implementations; one construction of g | EXACT-GEN | rounds 10–11, 15 |
| C21 | Einstein tensor is the mixed G^A_A; ∇X = 0 with the full connection; X₀ terms matter; the two S implementations agree in all 80 entries (implementation corroboration, not an independent derivation) | EXACT-GEN | rounds 12, 15 |
| C22 | at the witness: charpoly of P = (r² − ξ·ξ)⁴(4r² − ξ·ξ)²Q²/(16A²), det S = Q²/const; at the covector direction of ξ* the constraint cone and the light cone **intersect transversally**; one exact outside-cone point (semisimple, in ker L) and the witness Jordan chain | EXACT-GEN (items 6–7 NUM) | rounds 13, 15 — see erratum |
| C23 | det(r − P(ξ)) = (r² − π′²ξ·ξ)²(r² − ξ·ξ)⁴ det S(r, ξ)/det S⁰ for any constant S^ρ with det S⁰ ≠ 0, ξ·ξ = Σξ_j²; proof in `notes_B1_2026-11-29/PROOF_C23_LINE_BY_LINE.md` (one computer-checked polynomial identity, step b) | DERIVED + one EXACT-GEN step | rounds 14–15 |
| C23b | the corollary for real nonzero ξ: det(r − P\|ker L) = (r² − ξ·ξ)⁴ det S(r, ξ)/det S⁰; checked exactly at 6 points incl. random S^ρ (uses (BᵀB)⁻¹ as a left inverse of the ker L basis, valid at the tested bases; not a general-purpose routine) | EXACT at points (corollary DERIVED) | rounds 15–16 |
| C23c | L P = C₁L for every constant S^ρ: S enters P only through −M⁻¹A₀(S⁰)⁻¹[S^k], and L M⁻¹A₀ = 0, L M⁻¹(B₀ + π′E) = C₁L are S-free; symbolic in ξ and π′. The decomposition of P is taken from the cited reduced-symbol formula; its implementation is sanity-checked against `Model.Psym` at one generic exact sample only. The two S-free identities are checked symbolically, which establishes the S-independence conditional on that formula | EXACT-GEN (conditional on the formula for P) | round 16 |
| C24 | flat 4-D minimal-coupling benchmark: Velo–Zwanziger factor and critical field q\|B\| = 3m²/2 | EXACT-GEN | rounds 14–15 |
| C25 | GEN43 background at λ = 0: det S⁰ thresholds and the Einstein-tensor shift (qualitative KMNS analogue only) | EXACT-GEN | rounds 14–15 |

**Erratum (round 15).** Round 13's report, C22's docstring and the round-14 note text said the constraint cone is
*tangent* to (touches) the light cone at the witness direction. That is wrong: the cones Q = 0 and r² = ξ·ξ intersect
transversally at the covector direction of ξ*. det S restricted to the null cone has a double zero only because det S = Q²/const on the slice.
The Jordan chain at ξ* sits where the (double) constraint-cone root meets the light-cone root; it is not explained by
geometric tangency. The scripts and logs are left unchanged as records; see
`notes_B1_2026-11-29/GEN43_ERRATUM_CONSTRAINT_CONE_TANGENCY_2026-11-30_1918.md`.

Frozen conventions apply: characteristic speeds are not signal speeds; no causality claim. Real-spectrum statements
assume real ξ and real π′.
