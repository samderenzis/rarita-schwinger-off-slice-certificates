# Literature leads v2: Perplexity check folded in (2026-11-29 10:15 CT)

- **Written by:** Claude. Updates `GEN43_LITERATURE_LEADS_AND_CHECKS_2026-11-29_0400.md` (v1, unchanged).
- **Sources of this update:** Perplexity's two replies (pasted by the owner), checked by Claude against the abstracts
  and pages it could reach. **Not human-verified.**

## 1. Novelty (most important)

Perplexity found **no prior work** (confidence: medium; limited search) showing a non-diagonalisable principal symbol
(Jordan block) on the constraint surface of a charged massive spin-3/2 field, or a proof of L² ill-posedness, either at
a point or on an open parameter set. The closest results are different failures:
- Velo–Zwanziger: superluminal characteristics, and loss of hyperbolicity at a critical field;
- Porrati–Rahman: non-minimal fixes that propagate inside the light cone;
- Siahaan 2026 (below): an exceptional point in the lower-order Landau spectrum.

**Suggested wording:** "To our knowledge, a Jordan block of the principal symbol inside the constraint kernel has not
been exhibited before for this system." Keep "to our knowledge"; Perplexity's search was limited.

## 2. New closest related work: Siahaan, arXiv:2611.30225 (23 Nov 2026)

"Charged spin-3/2 in a chiral Feshbach–Villars model: hyperbolic propagation, Landau-level instability, and exceptional
points" (H. M. Siahaan). What the abstract confirms (read by Claude):
- the spin-j Landau spectrum is real at every field strength exactly when |g|j ≤ 1;
- at g = 2 the spin-3/2 channel reaches zero at |qB| = m²/2, where each chiral block has a second-order exceptional point;
- the paper "separate[s] spectral instability from loss of hyperbolicity".

Further details reported by Perplexity, **not read by Claude:**
- the model is a 4-D second-order Pauli-coupled wave equation on (3/2, 0) ⊕ (0, 3/2), not the Rarita–Schwinger system;
- its principal symbol is k²·identity, so it is normally hyperbolic for any g;
- the exceptional point sits in the lower-order Landau Hamiltonian, not in the principal symbol.

**Use:** a clean contrast. Siahaan's failure is lower-order and spectral; the paper's failure is at the principal-symbol
level, a Jordan block on ker L that breaks strong hyperbolicity. These are different mechanisms. Cite it in the
"relation to prior work" paragraph. Read the full text before quoting equation numbers.

**On the g-factor note:** Siahaan's |g|j ≤ 1 criterion is for his model. Applying it to our g_R = 3 (j_R = ½ part) is
an analogy only, and it is consistent with our flat-space finding that the lowest level moves toward E² < 0.

## 3. Corrections to v1

| v1 item | Correction |
|---|---|
| arXiv:1207.4063, "complex energies for B > m²/2n\|q\|" | **Drop.** Perplexity reports that the paper's eq. (21), E = √(p_z² + m² + 2n\|q\|B), is real for all B, so its stated threshold does not follow from its own formula. Not a reliable source for a critical field |
| Porrati–Rahman, "critical \|B\| = √3 m²/e" | That value is for **minimal N = 2 supergravity** (their footnote, citing Deser–Pascalutsa–Waldron), not the minimal model. Perplexity reports √(3/2) m²/e for the minimal model in their normalisation. Elsewhere: \|qB\|/m² = 3/2 (Krawczyk et al. 2026, "B⃗² = (3m²/2q)²", confirmed by Claude; Siahaan 2026). The 1.5 vs √(3/2) difference is **unresolved**, probably conventions |
| Witness "4.4× beyond √3" | Restate: the witness, qB/m² ≈ 7.6 and 2.5, exceeds every candidate flat-space threshold (√(3/2) ≈ 1.22, 3/2, √3 ≈ 1.73). Transfer to ℝ × S² × S² is not checked; heuristic only |
| Abalos 2017 (C7's motivation) | The statement "a perturbed matrix has an l-Jordan block if and only if it has a singular value of order O(εˡ)" **appears verbatim in the paper's conclusions**, in the search snippet Claude saw on 2026-11-29. Perplexity could not fetch the page. Read the full statement and its conditions before citing. C7 itself does not depend on it: for J_k − δI the smallest singular value is of order δᵏ, which is elementary |
| g = 2/3 (minimal 4-D RS) | Stated in Siahaan 2026 (Belinfante's g = 1/j). Primary sources (Belinfante; Ferrara–Porrati–Telegdi, PRD 46, 3529 (1992)) not retrieved. C8/g-factor code reproduces 2/3 numerically |
| (D − 1)/(D − 2) mass coefficient | Not stated in any source found. It is **our** derivation, checked exactly by C8 at D = 4 (3/2, matching Krawczyk et al.) and D = 5 (4/3). Present it as derived, not cited |
| m² > 2q²/(3κ²) − Λ/3 (Krawczyk et al. eq. 2) | Confirmed. Its factor 2/3 resembles the slice's √(2/3), but κ is gravitational and λ is a Pauli coefficient: **no link claimed** |

## 4. Status of the open literature questions

- The supergravity meaning of the slice: none found (Perplexity, Q6 in the first reply).
- Constrained hyperbolic systems with failures on open sets, in general: not searched. A possible later search.

## Sources

- [Siahaan 2026, arXiv:2611.30225](https://arxiv.org/abs/2611.30225)
- [Krawczyk–Meissner–Nicolai–Sikorski 2026, arXiv:2606.17139](https://arxiv.org/abs/2606.17139)
- [Porrati–Rahman 2009, arXiv:0906.1432](https://arxiv.org/abs/0906.1432)
- [Abalos 2017, arXiv:1707.05011](https://arxiv.org/abs/1707.05011)
- [arXiv:1207.4063](https://arxiv.org/abs/1207.4063)
