# GEN43 Track B, stage B0: pre-registration v2 (2026-11-27 22:30)

**Supersedes** `GEN43_B0_PREREGISTRATION_2026-11-27_2215.md` (v1, kept unedited; SHA-256 f4f7c5104e5b95b980c0f320519d0167c1bab89fdd0ab451a2f2d1bf129b98b8). v2 adds the parts of Perplexity's "B0 v5 delta" that hold up when checked (§10 gives the reason for each accepted, changed or rejected item).
**Owner:** Sam DeRenzis. **Implementer:** Claude (Anthropic). **Independent review:** ChatGPT, Perplexity.
**Status:** PLAN ONLY. Nothing has been run. B0 starts only after the owner authorizes it in writing.
**Review policy (owner's decision):** AI-only review; no human expert review is planned. Results are labelled AI-reviewed, not human-verified.
**Evidence rule (adopted from the delta, V5):** an AI statement counts as evidence only if it gives a pinned location (file and line, or paper section and equation) or a reproducible exact check.

## 1. Goal

Make the paper's Theorem 4.4 formally applicable at the 4 certified off-slice crossings (B36), by certifying exactly the two point-specific hypotheses still open (`GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md`, §2):
- **H3:** det S⁰ ≠ 0 (Lemma 3.3), made explicit;
- **H12:** an explicit Jordan chain v → w in ℂ¹⁶ with Lv = Lw = 0, (P − r)v = 0, (P − r)w = v, v ≠ 0, r real (Prop. 5.2).

Already closed with q free, and not repeated: H2, H4, H11. The analytic hypothesis H8 and the proof of Theorem 4.4 go to AI proof review (§7).

## 2. Pinned inputs (V5)

| Input | Pin |
|---|---|
| Paper version 2 | `paper/main.pdf` of rarita-schwinger-well-posedness at tag v1.0.11; SHA-256 recorded from that tag's `SHA256SUMS` at build time |
| Code and data archive | Zenodo release v1.0.11, DOI 10.5281/zenodo.24446736 (concept DOI 10.5281/zenodo.24413647) |
| Frozen off-slice bundle | `rarita-schwinger-off-slice_github_2026-11-25_2230.zip`, SHA-256 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 |
| Stage B base | B6.6.1, package SHA-256 7629505fdd64ebf47ed1c9439b2b8e6aa930079e896dc4caa726e191b841dbae |

## 3. The 4 points (fixed in advance)

These are the B36 points at the witness m² = 823/142944, λ² = 1/2, b₁ = 1, b₂ = 1/3, with q = (1 + ε)λ√(2/3)m, ξ′(τ) = (2τ, 0, 1 − τ², 0) and r = 1 + τ²:

| τ | ε (label) | Region |
|---|---|---|
| 11/100 | ≈ 0.3447 | inside C₀ |
| 9/100 | ≈ 0.3533 | inside C₀ |
| 1/20 | ≈ 1.7454 | inside C₀ |
| 1/10 | ≈ 9.9579 (ε² = 81608/823) | outside C₀ (C₀ membership is not a hypothesis of the lemma) |

ε is the same algebraic number as in B36: the same defining polynomial p and the same isolating interval. No points are added or swapped after results are seen.

## 4. Convention binding (V1)

Every B0 certificate records the chart covector k at y₀ and the frame covector ξ. The verifier checks:
- **ξ = E(y₀)ᵀk**, with E(y₀) the paper's frame at y₀; at the witness background this means k₁ = ξ₁ (b₁ = 1) and k₃ = 3ξ₃ (b₂ = 1/3);
- **ξ = ξ′(τ)**, exactly.

As a fixed reference, the verifier also checks the paper's own normalisation: ξ* = (20/99, 0, 1, 0) = ξ′(1/10)/(99/100), with k* = (20/99, 0, 3, 0), as in `B6_audit_q_free/check_5q.py`. This binds the convention that the 2026-11-27 erratum (witness covector) corrected in two documents.

Boundary negative controls, each expected to be **REFUTED**:
- k₃ with the b₂ factor wrong (k₃ = ξ₃);
- components 1 and 3 swapped;
- the sign of ξ₄ flipped, with ξ₄ ≠ 0 in the control.

## 5. What will be built

1. **Generator (SymPy; generates, never proves).** Exact v, w ∈ ℂ¹⁶, entries in ℚ(i)[θ]/(p), in the paper's form (the full 16×16 P). New certificates `G5-B42-explicit-chain-<point>`.
2. **Verifier check `g5_explicit_chain`** (standard library only):
   - (a) **d₀ ≠ 0** at the isolated root (H3 explicit);
   - (b) **L v = 0, L w = 0**, reduced modulo p;
   - (c) **Bnum·v − r·d₀·v = 0 and Bnum·w − r·d₀·w = d₀·v**, reduced modulo p;
   - (d) **v ≠ 0** at the isolated root;
   - (e) **r = 1 + τ²**, rational and real;
   - (f) **the convention binding** in §4;
   - (g) inputs bound to the M0 record and to B36's p and interval (`depends_on`: B36 at the same τ, and B03).

   Identities reduced modulo p hold at every root of p, so irreducibility of p is not assumed.
3. **Structure checks (V2, Prop. 5.1 of the paper),** each with an expected value stated now:
   - **Algebraic multiplicity of r for the full P(ξ′) at π′ = 1/2: expected 5. dim ker(P − r)ʲ for j = 1, 2, 3: expected (4, 5, 5).** These are reported beside the paper's on-slice values (6; 4, 6, 6). Expected: one J₂ instead of two, consistent with B36's ranks on the ker L chart.
   - **π′-invariance:** the same v, w satisfy (b) and (c) for π′ ∈ {0, 1/3, 1/2, 1}. This follows from Prop. 5.1(a) (P_{π′} − P_{π″} vanishes on ker L), so it holds for every π′, including π′ = 1. At π′ = 1, the multiplicities of the full P change (the quotient eigenvalue equals r, as in B33); these are reported but not used as a pass criterion.
   - **P(ker L) ⊆ ker L** at each point: L·P·n = C₁·L·n = 0 for a basis n of ker L. This re-checks Prop. 5.1(b), which B03 already certifies symbolically.
4. **det S⁰ map (V3, retained part).** The exact real roots of det S⁰ in ε at the witness (from the B10 factorisation: ε ≈ ±8.823, ±10.118, with isolating intervals). For each of the 4 points, report the distance to the nearest root and the sign of det S⁰. Context only; not a pass criterion.
5. **Negative controls**, each with a fixed expected verdict:
   - w perturbed → REFUTED;
   - v = 0 → REFUTED;
   - w outside ker L → REFUTED;
   - wrong r → REFUTED;
   - a d₀ interval containing a zero → INCONCLUSIVE;
   - an interval that is not isolating → INCONCLUSIVE;
   - plus the 3 convention controls in §4.
6. **Planted bugs (new group B7)** in the new checker: skip Lw; accept v = 0; skip the reduction modulo p; compare with 0 instead of v; drop d₀; accept a non-isolating interval; skip the ξ = E(y₀)ᵀk check; use b₂ instead of 1/b₂.
7. Unit tests, and the mutation scan extended to the new code.

## 6. Pass criteria (decided now)

B0 passes only if **all** of these hold:
- all 4 explicit-chain certificates are CERTIFIED by `verify_batch`;
- the structure checks give the expected values in §5.3 at π′ = 1/2;
- every negative control gives its pre-stated verdict;
- every new planted bug is caught, and the existing 147 are still caught;
- the 328 existing verdicts and 98 negative-control results are unchanged (only version strings may change);
- the mutation scan on the new code has no unexplained survivor;
- **reproduction:** the owner's run on his own PC gives the same results. This is reported as a *reproduction*, not an audit (V4).

A point that fails is reported as not certified, with the reason. The criteria are not changed afterwards.

## 7. AI review (V4, V6)

- **C1, blind chain (ChatGPT).** Given only the model definition and the τ = 11/100 point, derive v and w. Their w is checked against the same equations by our verifier.
- **C2, proof review (ChatGPT).** Confirm or refute, with pinned locations:
  - "Prop. 4.3 depends on the parameters only through m₀ = sup‖M₀‖, so only r₀ changes off the slice";
  - the same question for Prop. 3.2, Lemma 3.3 and Lemma 4.1;
  - every step of Theorem 4.4 is independent of q given H2–H12.
- **C3, calibration.** A copy with planted defects: one in a chain, one in the H8 argument, one overclaim. The answer key is committed by SHA-256 before the review starts.
- **C4, second verifier (ChatGPT, written from the specification only).** ChatGPT writes its own standard-library checker for the B42 certificates, without seeing Claude's code. The owner runs it on his PC. To count, it must:
  - certify the 4 points;
  - reject every negative control.
- **P1, claims check (Perplexity).** The wording of the result against the evidence.
- **F5, literature (Perplexity).** Compare with the recent charged spin-3/2 work the paper cites, Deser–Waldron (hep-th/0112182), and the necessity results of Ivrii–Petkov and Métivier for multiple characteristics. List overlaps and differences with pinned sources. No priority claim.
- **Findings are classified** as **T** (a printed typo or wording error; no result affected) or **C** (a certificate or computation error).
- All replies are saved and hashed, as in `review/`.

## 8. Dependency map (V5), to be filled in with each edge's status at the end of B0

```
H3 (det S0 != 0)  --+
H12 (chain v->w)  --+--> Prop 5.2 (witness) --+
H2, H4, H11 (q free) ------------------------+--> Thm 4.4 (necessity) --> Main theorem at the point
H8 (coercivity), H5-H10 (analytic) ----------+
```

Edge status: **M** = machine-checked (exact certificate or exact script), **R** = AI-reviewed (pinned), **O** = open. Target at the end of B0:
- H3, H12, H2, H4, H11: **M**;
- H8 and the Theorem 4.4 proof steps: **R**;
- nothing left **O** at the 4 points.

## 9. What may be claimed if B0 passes

> At the 4 certified off-slice crossings, every point-specific hypothesis of the paper's Theorem 4.4 is certified exactly (H3, H12), and the parameter-dependent machine checks hold with q free (H2, H4, H11). Accepting the analytic hypotheses (H8) and the proof of Theorem 4.4 on AI review only, the paper's conclusion (existence, uniqueness and the loss-free L² bound cannot all hold) extends to these 4 off-slice parameter points. AI-collaborative: built with Claude, reviewed by ChatGPT and Perplexity; not human-verified.

**Not claimed:** anything between the points (the family statement is a separate, later step); an open set; which property fails; physics.

**Rules kept:**
- Phase 2.1 is frozen.
- No existing file is edited; B0 adds files only.
- SHA-256 for every file, and date-time file names.
- The owner uploads; Claude does not commit or push.
- Personal paths are removed from anything public.
- The release goes to `rarita-schwinger-off-slice-certificates` as package 0.8.0-stageB-B0.

## 10. Review of Perplexity's "B0 v5 delta" (each item tested, not taken on trust)

| Item | Decision | Reason |
|---|---|---|
| V1 convention binding (ξ = E(y₀)ᵀk, k₃ = 3ξ₃; boundary controls; ξ* = ξ′(1/10)/0.99) | **Accepted** (§4) | Correct: 0.2/0.99 = 20/99, and k* = (20/99, 0, 3, 0) matches `check_5q.py`. Directly guards against the error class in the 2026-11-27 erratum. |
| V2 multiplicity and dim ker(P − r)ʲ beside 4, 6, 6 | **Accepted, with expected values added** (5; 4, 5, 5) | Pre-registering the expected numbers makes it a test, not just a report. |
| V2 π′-invariance "skip ±1" | **Changed:** include π′ = 1 | Prop. 5.1(a) makes the chain equations on ker L hold for every π′. Only the full-P multiplicities change at π′ = 1, so these are reported, not used as a criterion. |
| V2 P ker L ⊆ ker L | **Accepted** | Cheap pointwise re-check of B03. |
| V2 "sign symmetry: λ → −λ, q → −q leaves S, P, L, v, w unchanged" | **Rejected (false)** | Checked exactly on 2026-11-27: with λ → −λ (and so q → −q) at ε = 1/3 and a generic ξ, S⁰ and P both **change** (G-5 model, SymPy). This agrees with B3's exact certificate that P is not even in λ (entry (4,2) of d₀A changes at (μ, ε, τ) = (1/7, 1/3, 1/5)). A pass/fail test built on this claim would fail by construction. |
| V3 det S⁰ roots, distances, signs | **Accepted** (§5.4) | Already exact (B10); reporting it is cheap and useful context. |
| V3 "5D sanity case: reproduce a known failure in a matching 5D reference" | **Deferred to B1** | No specific reference is named, so it cannot be pre-registered as a test. The flat-space Velo–Zwanziger / Deser–Waldron benchmark is already the scope of B1 (separate authorization), including the open Porrati–Rahman √(3/2) normalisation question. |
| V4 second verifier from the specification only | **Accepted** (C4) | A genuinely independent author for the checker. It counts only if it also rejects the negative controls. |
| V4 call the owner's run a "reproduction" | **Accepted** | Matches existing practice; now stated explicitly. |
| V5 pins, dependency map, T/C classes, evidence rule | **Accepted** (§2, §7, §8, header) | Strengthens provenance; consistent with the standing rules. |
| V6 C2 extended to Prop. 3.2, Lemma 3.3, Lemma 4.1 | **Accepted** | Same question, wider coverage. |
| V6 F5 literature comparison | **Accepted** | Context only, no priority claim, sources pinned. |
| The delta's header reference "Zheng audit" | **Not used** | Not identifiable from the materials here. Under the delta's own evidence rule (V5), it needs a pinned source before it can count. |

## 11. Open choice for the owner (default in bold)

- Points: **all 4 B36 points**, or only the 3 inside C₀.
- Whether to run C4 (the second verifier written by ChatGPT): **yes**.
