# GEN43 — Hypothesis table for Theorem 4.4 (DeRenzis 2026, v2) at the off-slice B36 points

- **Written:** 2026-11-27 03:15 CT, by Claude. **Not human-verified.** This is Claude's reading of the paper; a human must check it.
- **Source:** "A Jordan-block obstruction to L² well-posedness for charged spin-3/2 fields", v2 (SHA-256 41522f919bed08719fa9ec16314162ad44c1155d3896dcb3f450a4c69adbe3f3). Claude read the main text, Appendix A, Appendix B (proof of Theorem 4.4, including "Hypotheses actually used") and Appendix C.
- **Purpose:** to decide what must be re-established for the paper's conclusion, that (E) ∧ (U) ∧ (B) is false, to hold at the 4 off-slice crossing points of B36. At those points ε ≠ 0, i.e. q ≠ λ√(2/3)m; λ, m, the background and the base point are unchanged.
- **Status of the extension:** **HYP** throughout, until a human checks this table and Theorem 4.4.

## 1. What changes off the slice

| Item | On the slice (paper) | At B36 points |
|---|---|---|
| Background, frame, chart V′, base point y₀ | fixed | unchanged |
| m², λ² | 823/142944, 1/2 | unchanged (μ_w) |
| Charge q | λ√(2/3)m | (1 + ε)λ√(2/3)m, with ε algebraic (≈ 0.345, 0.353, 1.745, 9.958) |
| Covector | k* (ξ* = (99/20, 0, 1, 0), τ = 9/11) | ξ′ at τ = 11/100, 9/100, 1/20, 1/10 |
| Eigenvalue used | r = \|ξ*\| = 101/99 | r = 1 + τ² = \|ξ′\| |
| Witness entries | ℚ(i) | ℚ(i)(θ), θ = μ·ε algebraic |

So the only *parameter* that changes is **q**. The point at which the lemma is applied (covector, eigenvalue) also changes.

## 2. Hypothesis table

"Param-dep." means the hypothesis depends on (λ, m, q), or on the covector and eigenvalue.

| # | Hypothesis or step (paper ref.) | Param-dep.? | Claude's reasoning | How to establish at the B36 points | Status |
|---|---|---|---|---|---|
| H1 | **INT**: Ŷ_μΓ^{μνρ} = Γ^{μνρ}X_μ (Lemma 3.1) | No dependence on q | X_A and Ŷ_A contain m and λ only; q enters through the covariant derivative, not X. The paper checks it for symbolic m, λ and general F (check_1) | already covers off-slice | **OK as stated** (paper's check) |
| H2 | **Divergence identity** (Prop. 3.2) | q appears in S^ρ through (iq/2)Γ^{ABρ}(dA)_{AB} | The written proof holds on any torsion-free spin 5-manifold for any q. But **check_3 is stated for "symbolic m, λ, b₁, b₂" — q is not listed**. If the script ties q = λ√(2/3)m, the machine check does not cover q off the slice | **done (03:30 CT):** the script fixed q = λ√(2/3)m (`bhmap_defs.py`, "Pauli slice"); a copy with q an independent symbol passes | **CLOSED (machine check, q free)** |
| H3 | **Elimination of ψ₀**: det S⁰ ≠ 0 (Lemma 3.3) | Yes (q, λ, m) | Needs det S⁰ ≠ 0 at the parameter point; it is independent of the covector | certify d0 ≠ 0 at each B36 point. The B36 handler already refuses (INCONCLUSIVE) if d0 = 0; B0 will make it an explicit check | **CERT implicitly (B36); make explicit in B0** |
| H4 | **Constraint intertwining** R⁰(∂_t − K′) = ⋆R⁰ (Prop. 3.5) | Through S^ρ and W (q) | The written proof is general (an exact rearrangement of (3)). **check_4 is stated for "symbolic m, λ, b₁, b₂, π′" — q not listed** (same issue as H2) | **done:** copy with q free passes ("CI … symbolic parameters: True") | **CLOSED (machine check, q free)** |
| H5 | Transfer (Lemma 3.7) and the equivalence (Lemma 3.6) | Only through H3 and H4 | Pure logic once H3 and H4 hold | follows from H3 and H4 | **conditional on H2–H4** |
| H6 | **(Pos)** 0 < inf μ ≤ sup μ < ∞ | No | μ is the volume density of the background | unchanged | **OK** |
| H7 | **(Reg_s)** smoothness of μ, L_j, L₀, A_j, B | Coefficients depend on (λ, m, q) | All coefficients are polynomial in the parameters and smooth on V′ (sin θᵢ ≥ 1/2) for any parameter values | unchanged in form | **OK (Claude's reading)** |
| H8 | **(C1) coercivity** of R⁰* on small balls (Prop. 4.3) | r₀ depends on parameters through m₀ = sup ‖M₀‖ | The proof uses σ = √3·min(b₁, b₂) from LL† = 3\|ξ\|²I (parameter-free) and ℓ₁ (background only). The parameters (m, λ, q) enter only through the zeroth-order term L₀, hence M₀, with m₀ < ∞ on V′. So r₀ = min(π/3, σ/(2(ℓ₁ + m₀))) > 0 for any parameters, and r* = min(π/6, r₀/2) > 0. The value of r* changes off the slice | none beyond the argument; a human should confirm the proof of Prop. 4.3 has no hidden parameter dependence | **OK (Claude's reading, HYP)** |
| H9 | **(BT)** ball and cone conditions | No | Geometric | unchanged | **OK** |
| H10 | **(H_X)** test-function estimate (Prop. 4.2 with Lemma 4.1) | Uses Prop. 3.5 (H4) | It is derived from the assumed package, so it introduces no new parameter dependence beyond H4 | follows from H4 | **conditional on H4** |
| H11 | **P(ξ) is the principal symbol of K′** (§5.1; check_5 at y₀, ξ* only) | P depends on q through S⁰, S^k | The derivation in §3 is general. check_5 verifies it only at the paper's witness (on the slice, at ξ*) | **done:** with q free, check_5 passes at the paper's covector and at the B36 covector τ = 11/100 under a rational zero test (cancel), and at 4 substituted q values. The original expand-only test returns False with q symbolic, because it cannot cancel q-dependent fractions | **CLOSED (machine check, q free)** |
| H12 | **Witness**: v → w with Lv = Lw = 0, (P − r)v = 0, (P − r)w = v, v ≠ 0, r real (Prop. 5.2) | Yes (point-specific) | B36 certifies ranks (12, 8, 7, 7) of (A − r)ᵏ on the 12-dimensional chart of ker L. This implies a length-2 chain exists in ker L. B03 (LP = C₁L, exact) gives P ker L ⊆ ker L. The lemma works over ℂ, so ℚ(i)(θ) entries are fine | **B0: certify an explicit chain in ℂ¹⁶** in the paper's form, with v ≠ 0, r = \|ξ′\| fixed and θ given by one isolating interval | **CERT in rank form (B36); explicit chain pending (B0)** |
| H13 | Real eigenvalue τ = r | Yes | r = 1 + τ² is rational at each point | trivially true | **OK** |
| H14 | π′ independence (Prop. 5.1(a)) | No | P restricted to ker L does not depend on π′ (an exact identity) | unchanged | **OK** |
| H15 | Representation independence (§5.4) | No | Conjugation argument | unchanged | **OK** |
| H16 | Membership in C₀ | — | **Not a hypothesis of the lemma.** C₀ is GEN43's label. The τ = 1/10 point (outside C₀) needs only H3 and H12 | — | **not required** |

## 3. Summary

- **Point- or parameter-specific:** H3 (det S⁰ ≠ 0) and H12 (the explicit chain). B0 will certify both exactly at the 4 points.
- **Analytic hypotheses** (H6–H10, and H8 in particular): Claude reads them as holding for any parameter values. Only the constant r* changes, and it stays positive. A human must confirm this.
- **Two gaps found in the paper's machine checks (both now closed; see §3a).** These are not errors in the paper, but they limit how far it covers the off-slice case:
  - **H2 and H4:** the scripts for the divergence identity and the constraint intertwining are stated for symbolic m, λ, b₁, b₂ (and π′), with q not listed.
    - If they fix q = λ√(2/3)m, they do not cover ε ≠ 0.
    - The written proofs are q-general.
    - **Action:** audit or re-run check_3 and check_4 with q free (it is a 1-minute run each in the paper's repository). This needs the repository scripts, which are not in this workspace.
  - **H11:** check_5 confirms the principal-symbol formula only at the paper's witness. It should be re-run at an off-slice point, or the general derivation reviewed.
- **If H2, H4, H11 and B0 all pass:** the paper's conclusion would extend to the 4 off-slice points, **conditional on human review** of Theorem 4.4 and of H8.

## 3a. Audit of the paper's scripts with q free (2026-11-27 03:30 CT)

- **Source:** the paper repository `rarita-schwinger-well-posedness_github_2026-11-25_2305.zip` from the owner's upload (SHA-256 cc8a0318bbbcbdbd7a51b2be036cd12857bf8c81dd86f86b6f110527d1facf86), extracted to a separate folder. The original files are unchanged.
- **Finding:** `bhmap_defs.py` sets `self.q = lam * sqrt(Q(2, 3)) * m  # Pauli slice`. So the paper's check_3, check_4 and check_5 cover the slice only. This is consistent with the paper, which states its result on the slice; it is not an error in the paper.
- **Patch (copy only, 3 lines):** `Model(..., q=None)` keeps the slice by default. `symbolic_model()` passes an independent real symbol `q`, and `witness_model()` keeps the witness m, λ, b and π′ with q symbolic. Diff in `B6_audit_q_free/bhmap_defs.diff`.
- **Results (log in `B6_audit_q_free/RUN_LOG.txt`):**
  - check_3 (divergence identity, arbitrary ψ, symbolic m, λ, b₁, b₂, q): **True**.
  - check_4 (K̃ has no ∂_t; constraint intertwining, symbolic parameters including q): **True**.
  - check_5 (principal symbol of the curved K′ at y₀ equals iP(ξ)), at the witness m, λ with q symbolic:
    - expand-only test: False. **The test is too weak for rational functions of q.**
    - cancel test: **True**, at the paper's covector and at the B36 covector τ = 11/100.
    - Substituted q ∈ {−9/7, −3, 9/7, slice value}: **True**.
- **Consequence:** H2, H4 and H11 hold as machine checks for independent q. Remaining point-specific items: H3 and H12 (B0). Remaining human-review items: H8 and the whole of Theorem 4.4.
- These are this project's own scripts re-run by the same AI, so they are **not independent replication**.

## 4. What this table does not do

- It does not re-prove Theorem 4.4. It checks which inputs depend on the point.
- It does not address the paper's Open Problem 1 (which of (E), (U), (B) fails).
- It is an AI reading. Status: **HYP**.
