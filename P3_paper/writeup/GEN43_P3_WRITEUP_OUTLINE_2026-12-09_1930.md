# GEN43 Paper 3: write-up outline, version 3 (for final sign-off)

- **Recorded:** 2026-12-09, about 19:30 CT, by Claude (builder).
- **Version 3** makes the four corrections from ChatGPT's round-2 review of v2 (ACCEPT WITH CHANGES; 12 of 14 MADE, 2 PARTLY MADE). §0a lists them. Nothing else changed from v2.
- **Version 2** made ChatGPT's 14 required changes from the round-1 review of v1. §0 maps each change to where it is made.
- **Basis:** plan v5.2, FINISH LINE and MINIMUM PAPER 3. Stages R, 1, 0, 2 and 3/4 are CLOSED, with the owner's acceptance.
- **Status:** an outline only. Drafting starts only after ChatGPT's final review and the owner's approval. This outline authorises no computation, no change to a closed stage and no new point.
- **Review:** AI only. No human expert has reviewed any of this work.

## 0. Round-1 changes and where they are made

| # | Required change | Where |
|---|---|---|
| 1 | Exact scope of the main result | §1, the main result; repeated in the abstract, introduction and conclusion (§3) |
| 2 | Original R0 vs the later R0-C | §2 C2, C4; §3 section 7 (chronology) |
| 3 | Stage 2 claims verified against the record | §2a, done: every C3 item is matched to Stage 2 record v3 |
| 4 | Stage 0/1 claims verified; validation is not proof | §2a, done; §2 C5, C6 wording; §3 section 5 |
| 5 | Formulation result with exact hypotheses and quantifiers | §2 C7; §3 section 7a |
| 6 | τ = ±1 excluded, in the required wording | §2 C9; §5 |
| 7 | Higher-multiplicity observations separated, with their evidence status | §2 C10; §4b; §3 section 8b |
| 8 | Witness scope = types in the certified simple-crossing classification | §4 |
| 9 | No new discovery computation; permitted / not permitted lists | §4c |
| 10 | Full Stage 3/4 chronology | §3 section 9 |
| 11 | AI-only review disclosed; not human verification | §3 section 9; §5; §6 D2 |
| 12 | The must-not-appear list expanded | §5 |
| 13 | Markdown first, then PDF | §6 D1 |
| 14 | Minimum v5.2 scope only | §6 D3; §3 section 10 |

## 0a. Round-2 corrections (v3)

| # | Correction | Where | What the records say |
|---|---|---|---|
| 1 | Run-1 accounting (25/45 against 21 failures) | §3 section 9 | Run-1 gate.json: **24 of 45 pass, 21 fail**. The 46 × 2 table: **25 u-NONZERO + 21 INCONCLUSIVE = 46** per branch (the 25 = the 24 gated points plus b₂ = 1 from Stage 2, which is not gated). The same slip, "25 of 45 PASS", is in three closed records: the run-1 record v2 (2026-12-08_1830, outcome table), the run-2 record v2 (2026-12-09_1445, line 24) and the Stage 3/4 closure (2026-12-09_1840, run-1 row). It is a **typo**, carried from the run-1 record; its own §6 lists the 21 failures and its table counts are right. The record is closed and is not edited; the paper states the correct count and notes the erratum |
| 2 | C7: the admissible B(k) class and the exact Stage R hypotheses | §2b, rewritten | Taken word for word in substance from the Stage R results record v5 (2026-12-05_0631) §4 R2.1, R2.2, R2.4 and rows 5(a), 5(b), and the Stage R closure. Nothing broadened |
| 3 | C7: which covectors and which points | §2b, items (Q1)–(Q3) | +r: the 45 COMPLETE points; −r: in addition the 41 R0-covered points (Stage R); the R0-C extension to the other 5 is a later Stage 3/4 result and is **not** part of rows 5(a)/5(b) |
| 4 | Define u at first use | §1 | Stage 1 pre-registration (2026-12-05_0759): u = ℓ[A₁₀K₀ \| A₁₂K₂], the coupling row; u = 0 ⇔ 5J₁, u ≠ 0 ⇔ J₂⊕3J₁ |

## 1. Headline and main result

**Headline (plan v5.2):**

> Certified Jordan classification at sampled light-cone crossings in a fixed-background, Pauli-coupled charged Rarita–Schwinger model.

**Main result, with its full scope.** For the fixed-background (R_t × S²(1) × S²(3), 5D) Pauli-coupled charged Rarita–Schwinger model, the result holds:
- at each of the 46 frozen parameter points;
- on both branches, +r and −r;
- on the ray chart ξ′(τ) = (2τ, 0, 1 − τ², 0) in the admissible domain d₀ ≠ 0, −1 < τ < 1.

Within that scope, **every admissible simple crossing has certified Jordan type J₂⊕3J₁** (u ≠ 0). **No semisimple simple crossing occurs within the certified domain.**

**Definition of u (to be given at first use).** At a simple crossing (two eigenvalues of the restricted symbol meet, multiplicity m = 1 in the crossing factor), let ℓ be the left null vector of the crossing block. u = ℓ[A₁₀K₀ | A₁₂K₂] is the row that couples the crossing to the rest of the restricted symbol (Stage 1 pre-registration, 2026-12-05_0759). Then u = 0 exactly when the crossing is semisimple (5J₁), and u ≠ 0 exactly when it is J₂⊕3J₁. The paper writes out the block notation A₁₀, A₁₂, K₀, K₂ where it first uses it.

This certified absence of a semisimple simple crossing is a result in its own right. The plan treated a semisimple crossing as an equally valid possible outcome. The abstract, the introduction and the conclusion each state the result in this form.

**Two layers of evidence, kept distinct:**
- **(i) Inside each classification (EXACT-GEN).** At least two distinct exact methods (Smith forms by localisation, and direct elimination) together with verified certificates.
- **(ii) Around the pipeline.** Validation of the pipeline on planted examples (Stage 1) and independent re-derivation of the model (Stage 0). These support confidence in the tools. They are not themselves proofs of the classification.

## 2. Claim table

| # | Claim (exact form for the paper) | Status | Source (BHMAP, 12_Paper3 unless noted) |
|---|---|---|---|
| C1 | At the 46 frozen points, +r, admissible ray-chart domain: every admissible simple crossing has type J₂⊕3J₁ | **Certified** (EXACT-GEN sources; reuse gate G1–G4 under v8 + A1 v4: 45/45; b₂ = 1 from Stage 2) | Stage 3/4 run 2 record v2 (2026-12-09_1445) §4–§5; Stage 3/4 closure (2026-12-09_1840) |
| C2 | The same on −r | **Certified, in three parts:** (1) R0 (Stage R) at the 41 points with b₂ = 1/3; (2) R0-C (Stage 3/4) at the 4 S2 b₂-axis points; (3) direct Step D at b₂ = 1, agreeing with R0-C | Stage R closure (2026-12-05_0632); run 2 record §2, §2a |
| C3 | b₂ = 1, +r: the real crossing set in −1 < τ < 1 is exactly four lines θ = θ_k (exact quadratics), with d₀ ≠ 0 on them; every admissible point is J₂⊕3J₁, m_Q = 1, no exceptional points; sphere exchange π = (1 3)(2 4), τ′ = (1 − τ)/(1 + τ) PROVED (not used in place of any classification) | **Certified** (two routes, E2 and N; Smith = direct) | Stage 2 record v3 (2026-12-07_1500) §2, §4, §7; Stage 2 closure |
| C4 | R0-C: the reflection ξ → −ξ (R = diag(1, −1, −1, −1, −1), S_π = Γ¹Γ²Γ³Γ⁴) maps the restricted symbol at r to that at −r, for all parameters | **PROVED** (route N, symbolic in all parameters; seven links). Corroborated by E1 at 6 values. Controls RC-P, RC-M1 and RC-M2 MATCH. Established in Stage 3/4 (2026-12-08), **not** part of Stage R | run 2 record §2, §2a |
| C5 | Three derivations (E1, E2 and route N, new code from the field equations) agree on every pre-registered invariant: polynomial identities at the 46 frozen points, structural checks (I7b), and rank sequences at the 277 stored format-(i) points | **Certified agreement of invariants** (Stage 0 AGREE). It does not re-classify Jordan types, does not show the routes' operators similar at every covector, and excludes the 59 format-(ii) records | Stage 0 record rev. 2 (2026-12-07_1210) §Outcome, §2, §4; Stage 0 closure |
| C6 | The pipeline recovered the planted answers (rungs 1–4) and caught every planted failure by its required check (rung 5: 9/9, including F2 by T5b and F4 by T5a under Amendment A-1) | **Validated** (Stage 1 run 10); evidence about the tools, not a proof of the model's classification | Stage 1 run-10 record (2026-12-06_1200), outcome and §1F; Stage 1 closure |
| C7 | See §2b for the exact statement (two parts, C7(a) and C7(b)) | **DERIVED** (Stage R), scoped exactly | Stage R results record v5 (2026-12-05_0631) §4 and rows 5(a), 5(b); Stage R closure |
| C8 | k = max(0, m_g − m_F) at simple crossings along a specified path | **Conjecture** (1023/1023 paths, 11 cells, synthetic Stage 1 families). At most a short, clearly labelled remark, or omitted. Never used to support a classification | Stage 1 closure §4 |
| C9 | τ = ±1 | **Not claimed.** See §5 for the wording | Stage 2 record v3 §9 (D-2-5); Stage 3/4 closure |
| C10 | Higher-multiplicity (m_Q ≥ 2) points | **Outside the main result.** Reported with their evidence status (§4b) | run 2 record §4; S1/S2 records; Stage 0 record (59 format-(ii) records, listed only) |

### 2a. Verification of C3, C5 and C6 against the records (change 3 and change 4: done)

| Statement | Record, section | Found |
|---|---|---|
| Four lines θ = θ_k exactly, in −1 < τ < 1; routes equal; d₀ ≠ 0 on the lines | Stage 2 v3, outcome table (L-1) and §2 | yes: "L-1 crossing set … d₀ ≠ 0 on the lines: PASS"; "exactly four lines" |
| Each line classified, J₂⊕3J₁, m_Q = 1, both routes, Smith = direct | Stage 2 v3, L-2 and §4 | yes: "4/4 lines CLASSIFIED" |
| Exceptional points: none in the admissible domain | Stage 2 v3, §4 | yes: E_k ∩ [−1, 1] = {−1, +1}, both of them boundary points |
| d₀ = 0 | Stage 2 v3, L-1 | d₀ ≠ 0 on all four lines, so no admissible point has d₀ = 0 |
| Sphere exchange PROVED; not used in place of computation | Stage 2 v3, §7 | yes: checks (a)–(d), the induced relation, the E2 invariant; "all four lines were classified directly" |
| τ = ±1 | Stage 2 v3, §9 and D-2-5 | the registered endpoint rows are a chart artifact; two chart-free diagnostics give J₂⊕3J₁, but these are **post-run diagnostics**, so no boundary classification is claimed |
| Stage 0: AGREE and its exact scope | Stage 0 rev. 2, outcome and "What AGREE means" | yes: G0; N against E1 and E2 (I1–I6, F at 46 points; I7a at the 4 B0 points; I7b; I8 at 277 points); 59 format-(ii) excluded; must-detect mutants Z3–Z8 as expected; "does not … re-classify any Jordan type" |
| Stage 1: rungs and plants | Stage 1 run 10, outcome; steps 4–6 | yes: rungs 1–3 (40/40; 56/56 + 25/25; 12/12); rung 4 PASS (8 families); rung 5 9/9 plants caught by the required part |

There are no discrepancies, so no stage is reopened.

### 2b. C7, the formulation result, with its hypotheses and quantifiers (changes 5; round-2 items 2 and 3)

Source: Stage R results record v5 (2026-12-05_0631) §4, R2.1, R2.2 and R2.4, and claim rows 5(a) and 5(b), and the Stage R closure (2026-12-05_0632). The paper states C7 in two parts, kept separate as the record keeps them, and does not broaden either.

**Setting.**
- K′ is the system after ψ₀ is eliminated (paper 1 Lemma 3.3).
- P(k) is the 16 × 16 principal symbol of K′ at a real covector k ≠ 0, and L(k) is the 4 × 16 constraint symbol.
- A(k) is the restriction of P(k) to ker L(k). This is the **restricted symbol**, and ker L(k) is P(k)-invariant (paper 1 Prop. 5.1(b); certificate B03).
- Strong hyperbolicity is used in the sense of Abalos–Reula 2020, Def. 2 (uniform diagonalisability with real eigenvalues), as verified by Perplexity.

**Admissible class of reductions (R2.1, R2.2).** Reductions of the **eliminated** system K′ with principal symbol P′(k) = P(k) + B(k)L(k), where:
- B(k) is any 16 × 4 matrix. It may depend on k. For an order-0 pseudo-differential B, B(k) means its principal symbol at k.
- P′ has the same order as P and acts on the same 16 spatial components.
- ker L(k) and the invariance are taken at the same k.

The class includes:
- the paper's π′ family, P₀ + π′M⁻¹T L (paper 1 Prop. 5.1(a)). Every π′ is covered.
- DERIVED sketch: any reduction H₁R_sp + H₂R₀ with H₁ invertible, constant or of degree 0 in k. Its principal symbol is P₀ + BL.

**Not covered** (NEEDS PROOF; not claimed):
- reductions that keep ψ₀ as an unknown, or eliminate it differently;
- field redefinitions;
- enlarged systems and extensions.

**Quantifiers.**
- (Q1) **Points, +r:** the 45 COMPLETE frozen points of Stage R's coverage.
- (Q2) **Points, −r:** in addition, the 41 R0-covered points (b₂ = 1/3). The other 5 points (the 4 S2 b₂-axis points and b₂ = 1) still carry the +r obstruction. Their −r side was open at Stage R. The later Stage 3/4 results (R0-C, Step D) classify those −r crossings, but rows 5(a) and 5(b) were not restated for them. **The paper does not extend C7 to them.**
- (Q3) **Covectors:** every covector on the stated branch at which the restricted symbol A(k) is non-semisimple. These are the J₂⊕3J₁ crossing covectors, or any non-semisimple type.
- (Q4) **Base point:** at the frozen base point. The result is a pointwise statement about principal symbols.

**C7(a), row 5(a).** Under (Q1)–(Q4), the reduced system K′ as stated, for any π′, is not strongly hyperbolic.

**C7(b), row 5(b).** Under (Q1)–(Q4), no reduction in the admissible class is strongly hyperbolic.
- *Proof (R2.1):* P′ = P on ker L(k), so ker L(k) is P′-invariant with the same restriction A(k). If P′ were diagonalisable, its restriction to an invariant subspace would be too. A(k) is not, so P′(k) is not, and Def. 2 fails.

**Sentence the paper may use (R2.4):**

> "At each frozen point covered, and at every covector where a +r crossing is J₂⊕3J₁, the principal symbol of every reduction of the eliminated system of the form P₀ + B(k)L(k), including the paper's π′ family, is not diagonalisable; none of these reductions is strongly hyperbolic at the frozen base point."

The paper keeps four things distinct:
- (a) non-semisimplicity of the restricted symbol. This is certified.
- (b) the Jordan structure of the full pencil. This is **not established**: the step "restricted Jordan block ⇒ pencil Jordan block" needs proof, and at the witness it is data only (F6).
- (c) failure of strong hyperbolicity for the admissible class. This is DERIVED, as above.
- (d) well-posedness of the full PDE, or any statement about the evolution operators. This is **not addressed**: Theorem 4.4's hypotheses are unverified off the slice, and Levi, C^∞ and Gevrey are out of scope.

## 3. Paper structure

**Abstract.** The main result in its full-scope form (§1). The certified absence of a semisimple simple crossing. A short limitations sentence: frozen points; the admissible domain; the fixed background; simple crossings only; no PDE well-posedness conclusion; no physical validation; AI-only review.

1. **Introduction.**
   - The question.
   - Why a semisimple crossing would matter as much as certified absence.
   - The main result (§1).
   - A paragraph summarising the limitations.
2. **Model and setting.**
   - The background, the operator and the constraint L.
   - The restricted symbol.
   - The ray chart and the admissible domain.
   - Literature (R1): Abalos–Reula 2020 (constant-coefficient, ignores lower-order terms), Abalos 2022, Abalos–Reula–Hilditch 2024, Métivier 2014. Why Levi conditions are deferred.
3. **The frozen parameter set:** the 46 points (37 S1 couplings including the witness, 8 S2 points, b₂ = 1), D-R-1, and the "no new points" rule.
4. **Method.**
   - g, Q̂, m_Q; rank sequences; Smith forms by localisation; direct elimination.
   - No floating point in any decision.
   - The EXACT-GEN label: layer (i) of §1.
5. **Validation and independent re-derivation:** layer (ii) of §1, Stage 1 (C6) and Stage 0 (C5), with their exact scope. Stated as evidence about the tools, not as proof of the classification.
6. **Equal spheres, b₂ = 1 (Stage 2):** C3, as verified in §2a; the θ → −θ pairing as a finding only; the τ = ±1 edge in §5's wording.
7. **The −r branch, in chronological order (change 2):**
   - (1) Stage R proved R0 at the 41 points with b₂ = 1/3, and not at the 4 S2 b₂-axis points or at b₂ = 1.
   - (2) Those 5 cases needed further work.
   - (3) In Stage 3/4, R0-C proved the reflection symbolically in all parameters: the seven links and the controls.
   - (4) b₂ = 1 was also classified directly (Step D), and it agrees.
   - R0-C is never presented as part of Stage R.
   
   **7a.** The formulation result C7, exactly as in §2b.
8. **Results.**
   - (a) The 46 × 2 coverage table, with method per entry (REUSED, R0, R0-C, DIRECT) and its labels.
   - The main-result witnesses (§4a).
   - The certified absence of a semisimple simple crossing.
   
   **(b) Higher-multiplicity observations (outside the simple-crossing classification).** Each item carries its evidence status (§4b).
9. **Reproducibility and audit trail.**
   - Pre-registrations, amendments and deviations, stated honestly.
   - Stage 3/4 in full (change 10):
     - run 1 PARTLY COMPLETE: the reuse gate passed **24 of 45** gated points and failed 21 (k00, k15, k18–k35 and the witness), every failure a gate-text/record-format mismatch, with no disagreement found. The 46 × 2 table therefore had 25 u-NONZERO (the 24, plus b₂ = 1 from Stage 2, which is not gated) and 21 INCONCLUSIVE on each branch. **Erratum:** the run-1 record, the run-2 record and the Stage 3/4 closure say "25 of 45"; the correct gate count is 24 of 45 (gate.json; the record's own §6 lists the 21 failures). The closed record is not edited;
     - Amendment A1, three review rounds, ratified;
     - run 2 COMPLETE;
     - the owner's reproduction: **264 of 265 files identical**. The one difference (`table.json`) holds raw-byte hashes of two other files, and those hashes differ only because Windows writes CRLF and Linux LF. The difference is reconstructed exactly. It is not a mathematical disagreement, and the paper does not say the whole file set was byte-identical.
   - The same kind of note for Stage 0 (D-0-4).
   - **AI-only review (change 11):** what it was (ChatGPT adversarial review with planted-error calibration; Perplexity for literature and citations) and what it is not: not human peer review, and catching planted errors does not show that every error is gone.
10. **Scope, limitations and outlook.** The limitations, repeated. Future work (not in this paper): R3, R4, the flat-space limit gate, Stage 5 comparisons, the c-family, Levi, C^∞/Gevrey, full PDE growth, extensions. The need for human expert review before any physical claim. The physical meaning of a Jordan block is discussed only as motivation, with no jump to "instability".

**Appendices:**
- (A) exact witnesses (§4a);
- (B) higher-multiplicity examples with evidence status (§4b);
- (C) the coverage table with record SHA-256 values;
- (D) the calibration and mutant tables;
- (E) the BHMAP file index.

## 4. Witnesses

### 4a. Main result (change 8)

The plan's requirement, "one readable exact witness per Jordan type", is read as **each Jordan type occurring in the certified simple-crossing classification** (interpretation A).
- The only such type is **J₂⊕3J₁**.
- Planned witnesses:
  - (1) one exact rational-τ simple crossing at the witness coupling (μ² = 823/47648, b₂ = 1/3), from its S1 record;
  - (2) one point on a b₂ = 1 line, from Stage 2.
- **Semisimple (5J₁) simple crossing:** reported as a **certified absence**, not as a witness.

### 4b. Higher-multiplicity examples (Appendix B; outside the main result)

| Item | Evidence status |
|---|---|
| Witness, τ = ±1/10, θ = 0: 2J₂⊕2J₁, m_Q = 2 | **exactly certified** and **independently re-checked** by route N (run 2, A1-4) |
| Other m_Q ≥ 2 points in the S1/S2 records (for example J₃-type points) | **recorded in existing results** (the frozen records' mQ_ge2 settlements); **not re-certified** in Paper 3 (Stage 0 listed the 59 format-(ii) records only) |
| S2 observation: J₃ points absent at b₂ = 1/2 and 2/3 | **observation only** (plan v5.2 §6) |
| τ = ±1 rows (5J₁ registered; J₂⊕3J₁ chart-free) | **not a classification**: chart artifact, and diagnostics only (§5) |

### 4c. Computation rule (change 9)

- **Permitted:**
  - reading existing certificates and records;
  - extracting exact rational values;
  - reconstructing a displayed witness from an existing result;
  - running a short, disclosed, deterministic script that checks a displayed witness against its existing certificate;
  - checking that displayed equations reproduce the recorded result;
  - formatting for publication.
- **Not permitted without a separate pre-registration and the owner's authorisation:**
  - searching for further crossings;
  - adding points;
  - looking for new Jordan types;
  - changing a classification algorithm;
  - replacing a certificate;
  - adding numerical evidence to strengthen a weak result.
- If a witness needs genuinely new mathematics, drafting stops and a pre-registration is written.
- **Traceability:** every displayed witness names its source record, the file and its SHA-256, so a reader can go from the page to the certificate.

## 5. Must not appear (expanded, change 12)

| Prohibited claim | Reason |
|---|---|
| All or every formulation fails | broader than R2 (C7 holds only for the stated reductions) |
| The full PDE is ill-posed (in L² or otherwise) | hypotheses not established off the slice |
| The result holds between the frozen points, or on a continuous parameter region | no continuous classification |
| The result holds at τ = ±1, or the boundary is classified | outside the certified domain |
| Any result for the c-family | deferred |
| Levi conditions, or C^∞ or Gevrey well-posedness, established | deferred |
| Arbitrary extensions fail | not proved |
| Every Jordan type in the paper was independently re-certified | not true of the m_Q ≥ 2 observations |
| The physical model is physically or experimentally validated | not established |
| The results have human mathematical verification, or "peer review" | the review was AI only |
| A general theorem about charged Rarita–Schwinger systems | the result concerns one fixed-background, Pauli-coupled model at a frozen parameter set |
| "Theorem 4.4 is new" | only "not found in the sources read" (unchecked lead: Hilditch–Richter 2016) |
| A Jordan block implies a physical instability | intermediate results not established |
| The k-law is a theorem | a conjecture (C8) |
| The formulation result (C7) holds at the 5 points covered only by R0-C or Step D on −r, or for reductions outside P₀ + B(k)L(k) | rows 5(a)/5(b) cover −r only at the 41 R0 points; other reductions NEED PROOF |

**Required wording for τ = ±1 (change 6):** "The points τ = ±1 lie outside the admissible ray-chart domain used for the certified classification. The chart degeneracy prevents the present certificates from establishing a boundary classification. No Jordan classification at these boundary points is claimed."

## 6. Decisions

- **D1, format (change 13):** Markdown draft first, then a PDF. Any LaTeX conversion comes only after the text is stable. This is ChatGPT's recommendation and mine.
- **D2, authorship and AI disclosure. The owner decides; this is a proposal:**

  | Who | Role |
  |---|---|
  | Sam DeRenzis | Author and project owner: research direction, stage decisions and acceptance |
  | Claude | Computational implementation, research execution and drafting |
  | ChatGPT | Adversarial review and calibration |
  | Perplexity | Literature and citation checks |

  - AI tools are credited in an AI-use disclosure or the acknowledgements, not as authors, subject to any venue's policy.
  - Scientific responsibility stays with the human author.
  - The disclosure says plainly that no human expert has reviewed the work.
- **D3, scope (change 14):** the minimum Paper 3 only. The full-version items are future work.

## 7. Process

1. ChatGPT's final review of this outline. The owner then approves it and chooses D2.
2. Claude drafts the paper in sections. The full draft goes to ChatGPT, calibration copy first.
3. Perplexity checks every citation (bibliography only, given as a single code block).
4. Owner acceptance, then the PDF.
