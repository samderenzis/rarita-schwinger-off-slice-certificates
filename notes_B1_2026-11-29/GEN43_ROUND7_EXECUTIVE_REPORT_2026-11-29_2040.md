# GEN43 Round 7 — executive report (2026-11-29)

**Status.**
- AI work: Claude wrote the code and reports; Sam ran the experiments on his PC.
- No human mathematical review.
- No frozen file, registered output, historical report or Round 6 snapshot was modified. All new work is in
  `GEN43_ROUND7_LITERATURE/`.

**Outcome category (the brief's decision rule).**
- **A — NEW SUPPORT**, for the C13 Kronecker structure. It is now reconstructed by independent algorithms and a
  different code path, and the left structure is extended exactly to every covector and charge.
- **E — CONTEXT ONLY**, for the physics literature examined.
- No B (contradiction) and no C (narrower claim) arose from new data. One unresolved comparison (Porrati–Rahman and
  Deser–Pascalutsa–Waldron) could still produce B or C.
- **The release assessment is unchanged.**

## Ten strongest findings, ranked

1. **The C13 Kronecker structure at the witness is reconstructed by Wong sequences** (Berger–Trenn 2012).
   - Data: right V* of dimension 12, W* = 0; left V* ∩ W* of dimension 8, built in steps of 4, 4.
   - Tests: C13.
   - Exact. Independent in algorithm and code path, but shares the model.
   - Strengthens C13. Could have exposed a matrix-construction bug.
2. **The same structure from exact Toeplitz nullities** [0, 4, 8, 12] / [0, 0, 0], and **exact degree-1 left null
   vectors** found without the closure formula. Exact; algorithmically independent.
3. **The constraint closure L M⁻¹ E = 0 holds identically in a symbolic covector ξ and charge ε** (J1), and
   rank L = 4 away from ξ₂ = ξ₃ = ξ₄ = 0 (J2).
   - So the left minimal indices (1,1,1,1) hold at every covector and charge (with det S⁰ ≠ 0), at the paper's λ, m.
   - Exact.
   - This **widens** C13's structural statement from one point to the whole parameter set. It does not widen the
     Jordan-block statement.
4. **The local Jordan structure 2J₂ ⊕ 2J₁ at the witness from the unreduced pencil**, by block-Toeplitz chains: dims
   4, 6, 6. Exact. It agrees with the paper's Table 2 by a different route.
5. **J₂ ⊕ 3J₁ (dims 4, 5, 5) at all four off-slice points from the unreduced pencil.** NUM at 60 digits, with gaps
   of 10⁻⁵⁷ against ≥ 10⁻⁶.
6. **The float64 Toeplitz ranks agree under three tolerances and random scaling.** NUM. It shows the structure is not
   numerically fragile.
7. **Two machines** (Linux and Windows, Python 3.13 and 3.14) gave identical results. Reproducibility only.
8. **Two published thresholds agree:** Seetharaman et al. 1975 and KMNS eq. 42 both give qB/m² > 3/2. Contextual
   only, since they use minimal coupling in flat 4D.
9. **The Fisk–Tait contrast** (Seetharaman et al. 1975b): an alternative spin-3/2 equation without complex modes.
   Context: the pathologies depend on the equation.
10. **The boundary of the no-go is now precisely referenced.** Abalos, Reula & Hilditch 2025 treat extensions (evolved
    constraint variables), which GEN43 does not cover. It narrows nothing, but sharpens the wording.

## At most five next experiments, by expected value

See `RECONSTRUCTION_PLAN.md`:
1. Porrati–Rahman and Deser–Pascalutsa–Waldron, term by term;
2. exact C13 at the four points;
3. exact C3;
4. a library staircase or GUPTRI;
5. the second-order pencil before the ψ₀ elimination.

## Not done (stated plainly)

- Experiments 3, 4 and 5.
- A library staircase or RGSVD.
- Full-text extraction from most papers.
- Three DOIs in the brief unverified, and a fourth not checked.

## Files

| File | Contents |
|---|---|
| `EXPERIMENT_RESULTS.md` | the experiment results |
| `PAPER_INVENTORY.md` | 18 papers |
| `SINGLE_DATA_LEDGER.csv` | single data items |
| `DUAL_DATA_COMPARISONS.md` | paired comparisons |
| `GEN43_COMPATIBILITY_MATRIX.csv` | compatibility of each paper with GEN43 |
| `CONTRADICTIONS_AND_LIMITATIONS.md` | contradictions and limitations |
| `RECONSTRUCTION_PLAN.md` | next experiments |
| `INDEPENDENCE_AND_EVIDENCE_LEDGER.md` | independence of each result |
| `experiments/` | scripts, build logs, and the owner log `OWNER_RUN_ROUND7_2026-11-29_2030.txt` |
| `SHA256SUMS.txt` | checksums |
