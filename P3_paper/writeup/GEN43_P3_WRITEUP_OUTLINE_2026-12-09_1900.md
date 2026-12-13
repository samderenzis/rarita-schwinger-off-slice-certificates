# GEN43 Paper 3: write-up outline, version 1 (for review)

- **Recorded:** 2026-12-09, about 19:00 CT, by Claude (builder).
- **Basis:** plan v5.2 (adopted 2026-12-03), FINISH LINE and MINIMUM PAPER 3. Stages R, 1, 0, 2 and 3/4 are all CLOSED, with the owner's acceptance.
- **Status:** an outline only. It needs ChatGPT review and the owner's approval before any drafting. Approving the outline is not approval of the paper.
- **Review so far:** AI only. No human expert has reviewed any of this work.

## 1. Headline (fixed by plan v5.2)

> Certified Jordan classification at sampled light-cone crossings in a fixed-background, Pauli-coupled charged Rarita–Schwinger model.

**Main result, in one sentence.** At each of the 46 frozen parameter points, on both branches (+r and −r), every admissible simple light-cone crossing on the ray chart (d₀ ≠ 0, −1 < τ < 1) has Jordan type J₂⊕3J₁ (u ≠ 0). No semisimple simple crossing occurs. This is certified exactly, with two independent methods where the plan requires them.

## 2. Claim table (each claim → status → source record)

| # | Claim | Status | Source (BHMAP, 12_Paper3 unless noted) |
|---|---|---|---|
| C1 | At the 46 frozen points, +r: every admissible simple crossing is J₂⊕3J₁ | **Certified** (EXACT-GEN; reuse gate G1–G4 under v8 + A1 v4) | Stage 3/4 run 2 record v2 (2026-12-09_1445) §4–§5; closure 2026-12-09_1840 |
| C2 | The same at −r | **Certified**: R0 at 41 points (Stage R); R0-C at 4 points (PROVED symbolically in all parameters); directly at b₂ = 1 (Step D) | Stage R closure 2026-12-05_0632; run 2 record §2, §2a |
| C3 | b₂ = 1 (equal spheres), +r: four lines θ = const; J₂⊕3J₁, m_Q = 1, no exceptional points; sphere exchange π = (1 3)(2 4), τ′ = (1 − τ)/(1 + τ) | **Certified**: two routes, Smith forms plus direct elimination | Stage 2 record v3 (2026-12-07_1500), closure 2026-12-07_1505 |
| C4 | R0-C: the reflection ξ → −ξ maps the restricted symbol at r to that at −r, for all b₂ (seven links) | **PROVED** (route N, symbolic); corroborated by E1 at 6 values; controls RC-P, RC-M1, RC-M2 all MATCH | run 2 record §2, §2a |
| C5 | Three independent derivations (E1, E2, N) agree on every pre-registered invariant at the frozen points | **Certified** (Stage 0 AGREE) | Stage 0 closure 2026-12-07_1210 |
| C6 | The pipeline recovers planted answers and rejects planted failures | **Validated** (Stage 1 ladder, rungs 1–5) | Stage 1 closure 2026-12-06_1230 |
| C7 | Formulation scope (R2): at non-semisimple covectors, every reduction P₀ + B(k)L(k) of the ψ₀-eliminated system is not strongly hyperbolic at the frozen base point | **DERIVED** (scoped exactly as in Stage R) | Stage R closure, rows 5(a), 5(b) |
| C8 | k-law k = max(0, m_g − m_F) | **Conjecture** (1023/1023 paths); may appear only as a remark, labelled a conjecture | Stage 1 closure §4 |
| C9 | Boundary τ = ±1: chart artifact (both charts degenerate); 5J₁ there is not claimed | **Not claimed**; explained | Stage 2 record (D-2-5) |
| C10 | m_Q ≥ 2 points (for example the witness slice nodes, 2J₂⊕2J₁ at τ = ±1/10) | **Reported as recorded**, not part of the simple-crossing claim | run 2 record §4 (A1-4); S1/S2 records |

**Must not appear in the paper:**
- "every formulation fails";
- "Theorem 4.4 is new" (only "not found in the sources read");
- any claim between the frozen points, at τ = ±1, for the c-family, for the PDE (L² ill-posedness off the slice is unproved), for Levi, C^∞ or Gevrey;
- any physical interpretation presented as established;
- "human-verified".

## 3. Paper structure

1. **Introduction.**
   - The question: the Jordan type at light-cone crossings, and why a semisimple crossing would matter as much as certified absence.
   - The model in one paragraph.
   - The main result (C1, C2).
   - What is not claimed.
2. **Model and setting.**
   - The fixed background R_t × S²(1) × S²(3), in 5D.
   - The Pauli-coupled charged Rarita–Schwinger operator, the constraint L, and the restricted symbol on ker L.
   - The ray chart ξ′(τ) = (2τ, 0, 1 − τ², 0); d₀; the admissible domain.
   - Connection to the literature (R1): Abalos–Reula 2020, Abalos 2022, Abalos–Reula–Hilditch 2024 and Métivier 2014. Their condition is constant-coefficient, and here lower-order terms can matter, so Levi conditions are deferred.
3. **The frozen parameter set.** The 46 points (37 S1 couplings including the witness, 8 S2 points and b₂ = 1), why they are frozen, and the "no new points" rule.
4. **Method.**
   - Crossing polynomial g; Q̂; multiplicity m_Q.
   - Rank sequences and Smith forms by localisation; direct elimination.
   - Exactness: no floating point in any decision.
   - The EXACT-GEN label: two distinct exact methods plus verified certificates.
5. **Validation (Stage 1)** and **independent re-derivation (Stage 0)**, briefly, with the planted-failure results.
6. **Equal spheres, b₂ = 1 (Stage 2):** the four lines, the sphere exchange, the classification, and the chart artifact at τ = ±1.
7. **The −r branch:**
   - R0 (Stage R) for b₂ = 1/3, and R0-C for all b₂: the seven links;
   - Step D at b₂ = 1 as a direct cross-check.
8. **Results:**
   - the 46 × 2 coverage table;
   - one readable exact witness per Jordan type that occurs (§4 below);
   - the m_Q ≥ 2 observations, clearly separated.
9. **Reproducibility and audit trail:**
   - pre-registration, amendments and deviations, honestly stated: Stage 3/4 run 1 was PARTLY COMPLETE, then Amendment A1, then run 2;
   - the owner's independent re-runs and digest agreement, including the Windows line-ending notes (D-0-4 and Stage 3/4);
   - the AI-only review.
10. **Scope and limitations**, and **outlook:** the full Paper 3 items (R3, R4, the flat-limit gate, Stage 5 comparisons); deferred items; the need for human expert review.
- **Appendices:**
  - (A) exact witnesses;
  - (B) the coverage table with record SHA-256 values;
  - (C) the calibration and mutant tables;
  - (D) the file index (BHMAP).

## 4. Exact witnesses (finish line: "one readable exact witness per Jordan type")

| Type | Where | Status |
|---|---|---|
| J₂⊕3J₁, simple crossing, m_Q = 1 | the witness coupling (μ² = 823/47648, b₂ = 1/3), an exact rational-τ crossing from its records; and one b₂ = 1 line point | to be extracted from the records and checked exactly, in drafting |
| 2J₂⊕2J₁, m_Q = 2 (not a simple crossing) | the witness, τ = ±1/10, θ = 0 | already exact (run 2 record §4) |
| other m_Q ≥ 2 types in the S1/S2 records (for example J₃-type points) | S2 records | listed as recorded, not re-certified |
| semisimple (5J₁) simple crossing | none found at any frozen point | reported as certified absence |

**No new computation.** Witnesses are taken from existing certified records and re-checked exactly by a small, disclosed script. If any extraction needs computation beyond re-reading, it gets its own short pre-registration first.

## 5. Process

1. ChatGPT reviews this outline. The owner then approves it.
2. Claude drafts the paper in sections and sends a full draft. A calibration copy with planted errors goes to ChatGPT first, then the real draft.
3. A Perplexity check of every citation (bibliography only, given as a single code block).
4. Owner acceptance.

## 6. Decisions for the owner

- **D1, format:**
  - (a) Markdown draft, then a PDF (recommended for now);
  - (b) LaTeX aimed at an arXiv-style preprint;
  - (c) both, with Markdown first.
- **D2, authorship and AI disclosure wording:** how the paper names you, Claude, ChatGPT and Perplexity, and the AI-only review statement.
- **D3, scope:** minimum Paper 3 only (recommended); the full-version items are listed as future work.
