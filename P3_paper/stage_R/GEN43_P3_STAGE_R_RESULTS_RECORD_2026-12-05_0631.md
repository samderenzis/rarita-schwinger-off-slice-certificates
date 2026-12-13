# GEN43 Paper 3, plan v5.2, Stage R (R0, R1, R2): results record, version 5

- **Authorisation:** the owner, 2026-12-03, 23:37 CT: "Go ahead with Stage R per pre-registration v4.1"
  (GEN43_P3_STAGE_R_PREREGISTRATION_2026-12-03_2324.md). Before that: ChatGPT ACCEPT of v4 (round 4, 23:20 CT);
  Perplexity source check of §4.1 (23:22 CT, applied as v4.1); ChatGPT confirmed the v4.1 bibliography changes and that
  its ACCEPT still applies (owner relay, about 23:26 CT; not archived verbatim, recorded here).
- **Recorded:** v1 2026-12-03, about 23:45 CT; v2 2026-12-03, about 23:59 CT (ChatGPT review changes applied; §9); v3 2026-12-04, about 00:03 CT (ChatGPT round 3: three changes; §9); v4 2026-12-04, about 00:08 CT (Perplexity literature check: six corrections; §9); v5 2026-12-05, about 06:31 CT (ChatGPT round 4: row 9 wording; §9). By Claude (builder). For AI review: ChatGPT (calibration copy first, then
  this record) and Perplexity (every literature statement). **AI review only; no human expert has reviewed this work.**
- **Kind:** reading and derivation only. No code was run, no point was computed or re-computed, and no frozen record
  was edited. There is no owner re-run.
- **How the sources were read (disclosed as D-R-2, §7).** The certificates and project records were read directly
  (files in the BHMAP archive and the certificates snapshot `..._github_2026-12-03_0022.zip`). The literature was
  read through a web-fetch tool that opens the full text and returns a summary keyed to theorem, section and equation
  numbers; Claude did not see every page verbatim. Two texts were cut off by the tool (§4.0). Every theorem number
  cited below therefore needs Perplexity's check against the full text before it supports a SUPPORTED row.

## 0. Headline of Stage R (for the owner)

1. **R0: PROVED at 41 of the 46 frozen points; NOT PROVED at 5.** At every frozen point with b₂ = 1/3, the Jordan
   type at −r equals the type at +r at every admissible covector (d₀ ≠ 0, |τ| < 1; chart edge and d₀ = 0 excluded), by a derivation from certified identities. The 5 points with
   b₂ ≠ 1/3 (four S2 points and b₂ = 1) are not covered by the rotation certificate, so −r there needs a direct
   classification in Stage 3/4 or the optional re-certification R0-C.
2. **Count correction (D-R-1).** Plan v5.2 and the pre-registration counted "the witness + 37 S1 couplings + 8 S2
   points = 46, plus b₂ = 1 = 47". The S1 records say the 37 S1 couplings **include** the witness (36 grid values
   μ = 0.100, 0.102, …, 0.170 plus the witness). The frozen set is unchanged; its correct size is **45 COMPLETE points
   + b₂ = 1 = 46**. Needs the owner's ratification (§7).
3. **New, DERIVED (R2.1):** at every covector where a +r crossing is J₂⊕3J₁, the full 16×16 symbol of **every**
   reduction of the form P₀ + B(k)L(k) (which includes the paper's whole π′ family) is not diagonalisable. So none of
   those reductions is strongly hyperbolic at the frozen points, at the frozen base point. This does not reach all
   formulations or extensions.
4. **Literature:** among the sources read, none states a constrained, variable-coefficient L² necessity lemma like
   Theorem 4.4; but that is "not found in the sources read", not "new". The Abalos–Reula–Hilditch extension
   construction does not apply to a system whose pencil has Jordan blocks, and no source read proves that no
   extension can work.

## 1. The frozen parameter set (corrected count)

| Group | Points | b₂ | Source and digest |
|---|---|---|---|
| S1 grid | μ_k = (100 + 2k)/1000, k = 0, …, 35 (36 points; λ, m as in S1) | 1/3 | S1 pre-registration §2 (lines 56–61); S1 results record v1.4: 37/37 COMPLETE, EXACT-GEN; GRID DIGEST `0ee5305c…2a54` |
| Witness | w = μ² = 823/47648 (counted among the 37 S1 couplings) | 1/3 | C26 (Addendum A, EXACT-GEN) and S1 |
| S2, b₂ axis | (b₂, m²/m₀²) = (1/5, 1), (1/4, 1), (1/2, 1), (2/3, 1); w = 3m², λ² = 1/2, b₁ = 1, c = −1/3, π′ = 1/2 | ≠ 1/3 | S2 results record v1.4 §3 table: COMPLETE, EXACT-GEN; S2 GRID DIGEST `f905bb49…35e8` |
| S2, mass axis | (1/3, 1/4), (1/3, 1/2), (1/3, 2), (1/3, 4) | 1/3 | same |
| Equal spheres | (1, 1) | 1 | S2: INCONCLUSIVE (+r); 32 pointwise roots J₂⊕3J₁ |

Total: 37 + 4 + 4 + 1 = **46 frozen points**; 45 COMPLETE for +r. No point was added, removed or re-run. The
(1/3, 1) row of the S2 table is the witness (regression row, not a separate point).

## 2. R0: the reflection check

### 2.1 Facts as found in the sources

| Id | Found | Exact location | Matches pre-registration? |
|---|---|---|---|
| F1 | P(ξ) = M⁻¹[Σⱼ ξⱼ(Γ^{ijk} − Γ^{0ij}(S⁰)⁻¹S^k + π′Γ⁰Γ^iΓ^{0jk})]_{ik}, L(ξ) = [Σⱼ ξⱼΓ^{0jk}]_k, with M = [Γ^{0ik}] and S^ρ "constant frame matrices of the divergence identity"; Theorem 4.4 uses P(y,k) = Σ k_j A_j(y), L(y,k) = Σ k_j L_j(y), applied with K = K′, R = R₀ | paper 1 §5.1 (symbol formulas); §3.3 (K′ defined after eliminating ψ₀ with W = −(S⁰)⁻¹S^k, "a constant 4 × 16 frame matrix"); §4.3 (Theorem 4.4 setting and "Application to our system") | yes |
| F2 | certificate G5-B04: `claimed_dependence` S0: [eps, mu], detS0: [eps, mu]; mode `ray`; model b₁ = 1, b₂ = 1/3, m² = 823/142944 | `reference_outputs/deterministic/certificates/G5-B04-detS0-factorization.json` | yes |
| F3 | certificate G5-B14: mode `general_t`; variables m, lt, eps, pip, xi1–xi4, t (all symbolic); model b₁ = 1, b₂ = 1/3 (fixed); planes (0,1) and (2,3); spinor sign "−". Identities (README_STAGE_B): (d₀P)(Rξ)·Ŝ = Ŝ·(d₀P)(ξ), L(Rξ)·Ŝ = S·L(ξ), S_n(I + tΓⁱΓʲ) = (1+t²)I, R_nR_nᵀ = (1+t²)²I | `.../certificates/G5-B14-rotation-equivariance.json`; README_STAGE_B, B14 row | yes |
| F4 | "d₀·det(x − A) = (x² − \|ξ′\|²)⁴·Q̂(x) exactly, with Q̂ even in x" (CERTIFIED on the ray) | certificates README_STAGE_B, B09 row (U17) | yes |
| F5 | "X9 (−r, data only): the ranks at −r equal those at +r everywhere" (127 grid points) | C26 results record, line 62 | yes |
| F6 | "Kronecker structure of the constrained pencil at the witness: left minimal indices (1,1,1,1), no right indices or infinite eigenvalues, regular part 2J₂ ⊕ 2J₁; every candidate time covector fails Abalos's necessary condition (eliminated system only)" — EXACT (C13); off-slice Jordan types NUM (C14) | certificates README, B1 row | yes |
| F7 | Proposition 5.1 (Structure of the symbol): (a) P_π′(ξ) − P_π″(ξ) = (π′ − π″)M⁻¹T L(ξ) for all ξ, so the restriction to ker L(ξ) does not depend on π′; (b) L(ξ)P_π′(ξ) = C₁(ξ)L(ξ) for all ξ, hence P_π′(ξ) ker L(ξ) ⊆ ker L(ξ). The text after it: the chain v → w lies in ker L and "by part (a)" is the same for every π′ | paper 1 §5.1, Proposition 5.1 (a), (b) | yes; the location is §5.1, not §6 as the pre-registration said (wording only) |
| extra | LL† = 3\|ξ\|²I₄ for a **general** real covector (certificate G5-B01-LLdag-general, mode `general`, ξ₁–ξ₄ symbolic); rank L = 4 for every real ξ ≠ 0, basis-independently (certificate G5-B12-general-charts: L_k² = (\|ξ\|² − ξ_k²)I₄, charts K_k with span K_k = ker L, symbolic ξ, m, λ̃, ε, π′). L depends only on the Γ-matrices and ξ, not on any parameter (Stage B report: "L(ξ): ξ only (linear) … No parameters, no π′", B01/B02) | `reference_outputs/deterministic/certificates/G5-B01-LLdag-general.json`, `G5-B12-general-charts.json`; README_STAGE_B / B2 addendum (B12 row); Stage B report (rank L = 4 row, B01, B02). v1 cited only paper 1's validator `witness_min.py`; replaced in v2 | used in R0-4a |
| extra | Homogeneity: d₀P, L and C₁ are of degree 1 in ξ (certificate G5-B18-homogeneity, mode `general_t`, symbolic m, λ̃, ε, π′, ξ₁–ξ₄, t; b₁ = 1, b₂ = 1/3) | `.../certificates/G5-B18-homogeneity.json`; Stage B report, R4 ("Homogeneity (B18)") | used in R0-1, R0-2 (added in v2) |
| extra | ker L is P-invariant: LP = C₁L CERTIFIED (B03) | certificates README_STAGE_B (U5) | used in R2.1 |

No source discrepancy affecting a check was found. The F7 section number is a wording correction only.

### 2.2 The checks

| Check | Result | Reasoning (sources as in §2.1) |
|---|---|---|
| **R0-1** P linear in ξ for the reduced system | **PASS** | B18 (certified): d₀P is homogeneous of degree 1 in ξ, and d₀ is ξ-free, so P(−ξ) = −P(ξ). The same follows from F1: every term of P(ξ) is Σⱼ ξⱼ × (a matrix built from Γ's, the constant S^ρ and π′); M⁻¹ and (S⁰)⁻¹ are ξ-free. So P(−ξ) = −P(ξ). This is the symbol of K′, the system after ψ₀ is eliminated, whose restriction to ker L is A |
| **R0-2** L linear in ξ | **PASS** | B18 (certified): L is homogeneous of degree 1 in ξ; F1: L(ξ) = [Σⱼ ξⱼΓ^{0jk}]; no ξ-independent principal term. So ker L(−ξ) = ker L(ξ) |
| **R0-3** F3 symbolic in t | **PASS** | B14 mode `general_t`, t in the variable list. t = 1 (quarter-turn) is covered |
| **R0-4a** similarity of A | **PASS** | (1) S invertible: S_n(I + tΓⁱΓʲ) = (1+t²)I with 1 + t² = 2 ≠ 0 at t = 1. (2) Ŝ = R ⊗ S invertible: R_nR_nᵀ = (1+t²)²I and S invertible. (3) Onto: L(Rξ)Ŝa = S L(ξ)a = 0 for a ∈ ker L(ξ), so Ŝ ker L(ξ) ⊆ ker L(Rξ); Ŝ is injective, and both kernels have dimension 16 − 4 = 12 because rank L = 4 for every real ξ ≠ 0 (certificates B01: LL† = 3\|ξ\|²I₄ for general ξ; B12: rank L = 4 basis-independently). So Ŝ maps ker L(ξ) **onto** ker L(Rξ). (Equivalently, without dimensions: the same identity for the inverse rotation, which F3 also covers since it is symbolic in t, gives Ŝ⁻¹ ker L(Rξ) ⊆ ker L(ξ).) (4) Ambient map vs induced map: Ŝ acts on C¹⁶ (the ambient space); restricted to ker L(ξ) it induces a linear bijection onto ker L(Rξ), which in the kernel-chart bases is a 12×12 matrix G. With K(ξ) a 16×12 basis of ker L(ξ) and P(ξ)K(ξ) = K(ξ)A(ξ): ŜK(ξ) = K(Rξ)G with G invertible, and P(Rξ)K(Rξ)G = ŜP(ξ)K(ξ) = K(Rξ)GA(ξ), so A(Rξ) = G A(ξ) G⁻¹ (d₀ is the same scalar on both sides of F3 and cancels; G is invertible because the induced map is a bijection and K(Rξ) has full column rank). The similarity of the restricted 12×12 matrices is this G, not Ŝ itself. (5) Compose: two quarter-turns in the (ξ₁,ξ₂) plane and two in the (ξ₃,ξ₄) plane give −ξ; each step is a similarity at the same r = \|ξ\| |
| **R0-4b** d₀ ≠ 0 along the argument | **PASS** | F1: S⁰ is a constant frame matrix (no ξ in it), so d₀ = det S⁰ has the same value at ξ, at −ξ and at the three intermediate covectors (after one, two and three quarter-turns). F2 is consistent with this on the ray (dependence on μ, ε only). Not inferred from F2 alone |
| **R0-5** parameter coverage | **41 covered, 5 not** | F3 fixes b₁ = 1, b₂ = 1/3, with m, λ̃ (lt), ε, π′ symbolic. Covered: the 37 S1 couplings (witness included) and the 4 S2 mass-axis points. Not covered: the 4 S2 b₂-axis points and b₂ = 1. (F1 itself holds at every b₂, since its form does not depend on b₂; only the rotation step D2 lacks a certificate there.) |
| **R0-6** exclusions | **PASS** | The claimed covector is ξ′(τ) with \|τ\| < 1 (interior chart point); D3 is stated only there. The intermediate covectors (after one, two and three quarter-turns) and −ξ are outside the chart; R0-4a and R0-4b check them. (The pre-registration's wording "the two quarter-turn covectors" undercounts them: the route uses four quarter-turns, two in each plane, hence three intermediate covectors. Wording only; the check covers all of them.) The chart edge τ = ±1 and the set d₀ = 0 stay excluded; d₀ is unchanged along the argument |
| **R0-7** consistency (context only) | consistent | D3 implies det(x − A) even in x: F4 states Q̂ even. F5: −r ranks = +r ranks at 127 grid points. C26's 4 mirror points (τ = −1/5) were all J₂⊕3J₁ (C26 results record line 55), as D2 predicts |

**Derivation D1–D3, as established.** D1: by R0-1, R0-2, on the common kernel A(−ξ) is similar to −A(ξ), so the rank
sequences of (A(−ξ) + r)ʲ and (A(ξ) − r)ʲ agree for all j: type of −r at −ξ = type of +r at ξ. D2: by R0-3, R0-4a,
R0-4b, A(−ξ) is similar to A(ξ): type of −r at −ξ = type of −r at ξ. D3: type of −r at ξ = type of +r at ξ.

### 2.3 Outcomes per frozen point (rule of pre-registration §3.3)

| Frozen points | Outcome | −r source in the Stage 3/4 coverage table |
|---|---|---|
| 37 S1 couplings (μ_k, k = 0..35, and the witness) | **PROVED (whole domain)** | "−r from +r by R0 (D3)" at every admissible covector; no new −r classification |
| S2 mass axis: (1/3, 1/4), (1/3, 1/2), (1/3, 2), (1/3, 4) | **PROVED (whole domain)** | same |
| S2 b₂ axis: (1/5, 1), (1/4, 1), (1/2, 1), (2/3, 1) | **NOT PROVED** (not covered by F3) | "direct", after re-certifying the block structure and rank bound at −r; or re-assessed if R0-C is authorised and passes |
| b₂ = 1 | **NOT PROVED** (not covered by F3) | "direct" (Stage 3/4); +r itself is pending in Stage 2 |

No covector sub-domain arose. The widened scope of plan v5.2 does **not** apply in full (R0 is PROVED at 41 points).

### 2.4 Side consequence (claim-table row 8)

At b₂ = 1/3, D2 covers the two gaps C26 listed (C26 pre-registration L4): the half-plane ξ₄ = 0, ξ₃ < 0, and the mirror
points τ → −τ (the rotation by π in the (ξ₁,ξ₂) plane is two quarter-turns at t = 1). DERIVED, AI-reviewed only. The
frozen C26 record is not edited; its mirror-point data stay data (and agree, R0-7).

### 2.5 Note for a possible R0-C (hypothesis, not a result)

The composite rotation by π in both planes is −I on the spatial covector, and its spinor factor is the product of the
two half-turn rotors, proportional to Γ¹Γ²Γ³Γ⁴. If R0-C is wanted for the 5 uncovered points, either re-certifying the
B14 identities at each uncovered b₂ (symbolic t), or one exact check per b₂ that the composite map Ŝ_π = (−I) ⊗ S_π
satisfies P(−ξ)Ŝ_π = Ŝ_πP(ξ) and L(−ξ)Ŝ_π = S_πL(ξ), would settle them. This is only a design idea for a separately
pre-registered step; nothing here relies on it.

## 3. R1: Theorem 4.4 and the literature

### 3.0 What was read

| Source | Read | Notes |
|---|---|---|
| Abalos–Reula 2020, arXiv:1811.05558 v2 | full text, first 100 000 of 121 116 characters (Appendices B–E not seen) | Definitions 1–3, Theorems 1–2, Lemmas 1–3, §§II–V |
| Abalos 2022, arXiv:2111.06295 | full text, first 100 000 of 184 181 characters (cut in §5.1.6; §5.2, §6 details, §7 and appendices not seen) | Conditions 1, 3, 5; Lemmas 4, 6, 7; Theorems 8, 11, 12 |
| Abalos–Reula–Hilditch, arXiv:2410.18286 (Front. Phys. 12, 1517192, 2025) | full text | no numbered theorems; Conditions 1–3, §§3–6, eqs. (3)–(28) |
| Métivier 2014, arXiv:1310.4760 | full text | Lemma 1.1, Prop. 1.3, Thms 1.4–1.6, 1.9, Prop. 3.7–3.8, Def. 4.1, Prop. 4.2, Prop. 5.1 |
| Abalos 2019, arXiv:1707.05011 | full text | Theorems 1, 2, 5, 6, 7 |
| Ivrii–Petkov 1974 | **not read at theorem level** (background only, as pre-registered); cited only through Métivier's statement that Lemma 1.1 recovers the Ivrii–Petkov necessary condition | ABSTRACT/SECONDARY ONLY |

### 3.1 Answers

**R1.1 (each source).**
- *Abalos–Reula 2020:* first-order, **constant coefficients**, constrained systems with more equations than unknowns;
  "we set any lower order term to zero" (§II). Reductions may depend on k and may be pseudo-differential of degree 0
  (Introduction). Def. 2: strong hyperbolicity ⇔ uniform diagonalisability with real eigenvalues (equivalently a Kreiss
  resolvent bound, a bounded family of Hermitian forms, or uniformly bounded e^{itA(k)}). Theorem 1 (§II, App. A):
  a reduced system is strongly hyperbolic iff it is hyperbolic and the angles between left and right eigen-subspaces
  are uniformly below π/2. Lemma 2 (§III C): assuming hyperbolicity, a degree-0 reduction making A(k) diagonalisable
  exists ⇔ all Jordan blocks of the Kronecker decomposition of the pencil have size 1 ⇔ the perturbed singular values
  are O(ε⁰) or O(ε¹). Jordan blocks of size ≥ 2 make the system "intrinsically weakly hyperbolic" (§III C). Theorem 2
  (§II, proof completed §III E): a hyperbolizer exists ⇔ hyperbolicity plus the uniform angle condition (eq. 10).
  Examples §IV: Klein–Gordon; ADM (§IV.B.1: size-1 blocks for b ≠ 0, a J₂(0) block for b = 0, no hyperbolizer); BSSN
  (same pattern).
- *Abalos 2022:* quasi-linear, variable coefficients (§2); for strong hyperbolicity it passes to constant
  coefficients and drops lower-order terms because "the SH is not affected by them" (§4). Theorem 8 (§3): the
  subsidiary (constraint-propagation) system exists under Conditions 1, 3 (and 5 when extra Geroch fields M exist)
  and the integrability identities (25)–(26).
  Theorem 11 (§4, from Abalos–Reula 2020): strong hyperbolicity ⇔ hyperbolicity + uniform angle bound. Theorem 12
  (§5): sufficient conditions for a strongly hyperbolic subsidiary system. Relevant to R3 (S3), which is not part of
  this stage.
- *Abalos–Reula–Hilditch:* quasi-linear, variable coefficients, frozen-coefficient principal-symbol analysis (§3);
  lower-order source J, damping omitted. An extension adds variables Z (eq. 9; covariant choice eq. 11). Section 3:
  under Condition 1 (generalised Kreiss: the pencil's singular values grow linearly away from finitely many real
  roots) and Condition 2 (Geroch), a reduction with diagonal principal symbol exists; §4.1: a sufficiency sketch for
  the extension (similarity "easy to check", not written out); the authors say a complete proof is to come. No
  obstruction result; no intertwining map (§4 uses uniqueness: Z = 0 stays 0).
- *Métivier 2014:* first-order square systems with variable coefficients (Thm 1.4: W^{1,∞} coefficients with a symmetrizer C^∞ in ξ; Thm 1.5 and Prop. 2.4: W^{2,∞}).
  Lemma 1.1 / Prop. 1.3: an L² estimate γ‖u‖ ≤ C‖(L + γA₀)u‖ forces the symbolic estimate
  |γ||u| ≤ C|(L₁ + iγA₀)u| and a bounded microlocal symmetrizer (recovers Ivrii–Petkov). Prop. 5.1 (App. A §5.1;
  **not verified**: beyond the checker's cut-off): equivalent forms; not relied on below. Thm 1.5: a Lipschitz
  symmetrizer is sufficient (W^{2,∞} coefficients); Prop. 3.7 (a = 1): a bounded symmetrizer is not sufficient (L²
  and C^∞ ill-posed); Prop. 3.8 (a = |x|^α, 0 < α < 1): a Hölder C^α symmetrizer is not sufficient, so Lipschitz is
  sharp. Def. 4.1(ii): strong hyperbolicity means L + B is hyperbolic for every matrix B; Prop. 4.2 characterises it. No constrained systems (§§1–5).
- *Abalos 2019:* pointwise algebraic analysis of the principal symbol (the source J is carried along), constraints
  allowed (more equations than unknowns). Theorem 1 (square): strong hyperbolicity ⇔ hyperbolicity + perturbed singular values O(ε⁰) or O(ε¹).
  Theorem 2 (rectangular): those conditions remain necessary. Theorem 5 (square operators T = K − zB with B
  invertible only): a singular value of order ε^l occurs exactly when B⁻¹K has an l-Jordan block. Theorem 6: if T has a singular value of order ε^l, l ≥ 2, then every reduction h·T (h independent of z) has
  one of order ≥ ε^l, so no hyperbolizer. Theorem 7: a checkable test from left/right kernel bases.

**R1.2 (is Theorem 4.4 new?).** Theorem 4.4 (paper 1 §4.3) is a **variable-coefficient**, **constrained** L² necessity
lemma: it tests the estimate only on constrained solutions, concludes a resolvent bound only on ker L, and does not
assume ker L is invariant. Métivier's Lemma 1.1/Prop. 1.3 is the unconstrained variable-coefficient analogue;
Abalos–Reula 2020 and Abalos 2019 are constant-coefficient (or pointwise) **algebraic** criteria for reductions, not
L² necessity lemmas. Among the sources read, none states Theorem 4.4's result. **Not determined** whether it is new in
the wider literature: only six sources were read (two partly), and Ivrii–Petkov only secondarily. Consequence: row 7
cannot be SUPPORTED; "new" must not appear in the headline.

**R1.3 (pencil vs restricted symbol).**
- *Pencil Jordan block ⇒ no strongly hyperbolic reduction* (constant coefficients, frozen point): Abalos–Reula Lemma 2
  and Theorem 2; Abalos 2019 Theorem 6 (for reductions independent of z). This direction is in the literature.
  (Abalos 2019 Theorem 5 is proved for square operators only and is not used for the rectangular pencil.)
- *Restricted-symbol Jordan block ⇒ pencil Jordan block of size ≥ 2:* **not stated in any source read, and not proved
  here** (NEEDS PROOF). The witness is consistent with it (F6: pencil regular part 2J₂⊕2J₁; restricted type at the
  witness 2J₂⊕2J₁), which is data, not proof.
- What Stage R can show without the pencil is R2.1 below: for the class of reductions P₀ + B(k)L(k), non-diagonalisable
  at the crossing covectors.
- The two frameworks differ in what they quantify over: Abalos–Reula consider all degree-0 reductions of the full
  constrained system; R2.1 covers only reductions of the eliminated system of the form P₀ + BL (R2.2).

**R1.4 (what F6 already shows).** At the witness only, EXACT (certificate C13, on the eliminated system): the pencil's
regular part has Jordan blocks of size 2 and every candidate time covector fails Abalos's necessary condition. By
Abalos 2019 Theorem 6 (reductions independent of z) and Abalos–Reula Lemma 2, that means no degree-0 reduction **of the eliminated system** is
strongly hyperbolic there. Off the slice, C14 is NUM only. This is consistent with paper 1 and adds nothing at the
other frozen points.

**R1.5 (lower-order terms; what a Jordan block reaches).**
- (a) *Principal level, L²:* Métivier's Lemma 1.1 derives the symbolic estimate with the lower-order part present and
  concludes about the principal symbol only; Def. 4.1/Prop. 4.2 define strong hyperbolicity for L + B for every B; Abalos
  –Reula 2020 §II states that strongly hyperbolic systems "are stable under lower order terms additions" (verified).
  (Abalos 2022 §4 says the same, but that passage was not verified and is not relied on.) Paper 1's Theorem 4.4 allows any
  B ∈ L^∞ in its hypotheses (Reg_s). So lower-order terms cannot remove the **L² principal-level** obstruction, under
  these theorems' hypotheses. *C^∞ or Gevrey:* lower-order (Levi-type) conditions are what decide those for weakly
  hyperbolic systems; no source read states a Levi condition at theorem level (Ivrii–Petkov was not read). Consequence:
  OUT OF SCOPE (row 9).
- (b) Three separate claims: (i) the restricted symbol A is defective at the crossings (SUPPORTED, rows 1, 4);
  (ii) failure of strong hyperbolicity for the stated reduction and the class P₀ + BL, at the frozen base point
  (SUPPORTED-DERIVED, row 5(a), 5(b)); (iii) failure of L² well-posedness of the full system (only via Theorem 4.4, and
  only where its hypotheses are verified).
- (c) Off the slice, (iii) stays conditional: Theorem 4.4's hypotheses (Pos), (Reg_s), (C1), (BT), (H_X) are verified in
  paper 1 at the witness; at other points they are not verified (row 6: NEEDS PROOF).

**R1.6 (extensions).** Abalos–Reula–Hilditch's construction needs Condition 1 (linearly growing singular values).
By Abalos–Reula 2020 Lemma 2 ((ii) ⇔ (iii)), a pencil Jordan block of size ≥ 2 means some perturbed singular value is
not O(ε⁰) or O(ε¹), i.e. it vanishes faster than linearly; so where the pencil has such a block, Condition 1
(σ ≥ cᵢ|λ − λᵢ|) fails and their sufficiency route does not apply. They give no obstruction result, so
whether **some other** extension could be strongly hyperbolic is **not determined** (no source read proves either
way). Consequence: row 10 OUT OF SCOPE.

## 4. R2: scope of the formulation claim

**R2.1 (written proof).** Fix a frozen point and a covector k ≠ 0 (real). Let P(k) be the 16×16 symbol of K′ and
P′(k) = P(k) + B(k)L(k), where B(k) is any 16×4 matrix (it may depend on k; for an order-0 pseudo-differential B,
take its principal symbol at k). Premises: P′ has the same order as P, acts on the same 16 spatial components, and
ker L(k) and invariance are taken at the same k.
1. For a ∈ ker L(k): P′(k)a = P(k)a. So P′ = P on ker L(k).
2. ker L(k) is P(k)-invariant (paper 1 Proposition 5.1(b), for all ξ; certificate B03). Then for a ∈ ker L, P′a = Pa ∈ ker L, so ker L(k) is
   **automatically** P′(k)-invariant too, and the two restrictions are the same matrix A(k). Same Jordan type.
3. If A(k) is not diagonalisable, neither is P′(k): the restriction of a diagonalisable matrix to an invariant
   subspace is diagonalisable (its minimal polynomial divides a square-free one).
4. Hence at every covector where the restricted type at +r is J₂⊕3J₁ (or any non-semisimple type), every such P′(k) is
   non-diagonalisable, so the corresponding reduced system is not strongly hyperbolic in the sense of Abalos–Reula
   Def. 2 (verified; it requires uniform diagonalisability at every k), at the frozen base point.
- *Pointwise vs operator level:* 1–4 are pointwise statements about principal symbols. Any statement about the
  evolution operators themselves (solutions, estimates) needs more and is **not claimed**.

**R2.2 (which reductions have this form).**
- The paper's π′ family: P(k) = P₀(k) + π′M⁻¹T L(k), with T the block map of §3.3. This is exactly paper 1's
  Proposition 5.1(a) (F7), and it agrees with the F1 formula (the π′ term is π′M⁻¹Γ⁰Γ^iΓ^{0jk}ξⱼ = π′M⁻¹T·L(ξ)). So
  every π′ is covered.
- More generally (DERIVED sketch): after ψ₀ is eliminated by Lemma 3.3, any reduction that takes H₁R_sp + H₂R₀ with
  H₁ invertible (constant or degree-0 in k) has ∂t-coefficient H₁M and principal symbol
  (H₁M)⁻¹H₁MP₀ + (H₁M)⁻¹H₂L = P₀ + B L. Covered.
- **Not covered:** reductions that keep ψ₀ as an unknown or eliminate it differently; field redefinitions; enlarged
  systems. Whether these reduce to the same form is NEEDS PROOF.

**R2.3 (extensions).** An extension adds variables. To carry our result over, one would need an injective map
intertwining the original constrained dynamics with the extension's, and a statement about how the extension's symbol
acts on the image. Stage R does not establish either (see R1.6).

**R2.4 (sentences for Paper 3).**
- *May use:* "At each frozen point covered, and at every covector where a +r crossing is J₂⊕3J₁, the principal symbol
  of every reduction of the eliminated system of the form P₀ + B(k)L(k), including the paper's π′ family, is not
  diagonalisable; none of these reductions is strongly hyperbolic at the frozen base point."
- *Must not use:* "all reductions", "all formulations", "every hyperbolic extension fails", "the system is ill-posed"
  (without the formulation, point and theorem stated), "Theorem 4.4 is new".

## 5. Claim table (exit product)

| # | Claim (proposition) | Status | Source | Notes |
|---|---|---|---|---|
| 1 | At each of the 45 COMPLETE points, every simple +r crossing on the whole admissible curve is J₂⊕3J₁ | **SUPPORTED** (EXACT-GEN, AI-reviewed only) | C26 Addendum A; S1 results record v1.4 §3; S2 results record v1.4 §3 | count corrected from 46 (D-R-1) |
| 2 | At frozen point X, −r types = +r types | **SUPPORTED (DERIVED)** at the 41 points with b₂ = 1/3; **NOT ESTABLISHED** at the 4 S2 b₂-axis points and b₂ = 1 | §2 (R0) | the 5 go to Stage 3/4 "direct", or R0-C |
| 3 | b₂ = 1 | not classified by Stage R; Stage 2 pending (+r), Stage 3/4 pending (−r) | — | not an INCONCLUSIVE certificate |
| 4 | A is not diagonalisable at the crossings of rows 1–2 | **SUPPORTED** (follows from the J₂⊕3J₁ type) | rows 1–2 | only at those crossings |
| 5(a) | Strong hyperbolicity fails for the reduced (ψ₀-eliminated) system K′ as stated (any π′) | **SUPPORTED (DERIVED)** (definition: Abalos–Reula Def. 2, verified by Perplexity; Métivier Prop. 5.1 dropped as unverified). Coverage: **+r** at all **45 COMPLETE** points, at every covector where a +r crossing is non-semisimple (row 1); **−r** in addition at the **41** R0-covered points (row 2). At the frozen base point | R2.1, R2.2; ker L invariance: B03 and paper 1 Prop. 5.1(b) at b₂ = 1/3, and B07 (PK = KA) re-certified at every S2 point | principal-symbol statement only. The 5 R0-uncovered points still carry the +r obstruction; only their −r side is open |
| 5(b) | … for every reduction of the eliminated system of the form P₀ + B(k)L(k) | **SUPPORTED (DERIVED)** for reductions of the eliminated system of the form P₀ + B(k)L(k) (the class in R2.2), with the same coverage as 5(a): **+r** at all 45 COMPLETE points, **−r** in addition at the 41 R0-covered points, at every covector where the restricted symbol is non-semisimple, at the frozen base point; **NEEDS PROOF** for any reduction outside that class | R2.1, R2.2 | — |
| 5(c) | … for every formulation | **MUST NOT APPEAR IN HEADLINE** | R2.2 (not covered), R1.6 | — |
| 6 | The system is not L²-well-posed off the slice | **NEEDS PROOF** (Theorem 4.4's hypotheses not verified off the slice; currently HYP) | paper 1 §4.3; R1.5(c) | — |
| 7 | Theorem 4.4 is new relative to the literature | **MUST NOT APPEAR IN HEADLINE**; "not found in the six sources read" is the most that can be said | R1.2 | — |
| 8 | D2 closes the C26 half-plane gap and makes the mirror points derivable | **SUPPORTED (DERIVED)** at b₂ = 1/3 | §2.4 | frozen records unchanged |
| 9 | Statements about lower-order terms, Levi conditions, C^∞ or Gevrey | L²/principal level: **SUPPORTED under the cited theorems' hypotheses.** Métivier Lemma 1.1 and Prop. 1.3 establish principal-symbol necessity in the **square, unconstrained** setting, with lower-order terms present; paper 1 Theorem 4.4 supplies the **constrained-system** necessity result (its (Reg_s) allows any bounded lower-order term B), so the constrained conclusion rests on Theorem 4.4 and on verifying its hypotheses, not on Métivier alone. Métivier Def. 4.1(ii) and Abalos–Reula §II are used only as the definition/characterisation of strong hyperbolicity and its stability under lower-order additions, not as an independent perturbation theorem. This does not establish C^∞ or Gevrey (in)stability. Abalos 2022 §4 and Métivier Prop. 5.1 are unverified and not relied on. Levi conditions, C^∞, Gevrey: **OUT OF SCOPE** | R1.5(a); Perplexity check (§9) | — |
| 10 | Statements about extensions | **OUT OF SCOPE** (not determined either way) | R1.6, R2.3 | — |
| 11 | KMNS, Porrati–Rahman, Benakli–Ke–Le Floch comparisons | **OUT OF SCOPE for the minimum Paper 3**; Stage 5 (full version, conditional) stays open | plan v5.2 | — |

Status words follow pre-registration §6. "SUPPORTED (DERIVED)" means a written derivation from certified identities,
reviewed by AI only.

## 6. Exit condition (pre-registration §6)

- Every frozen point has an R0 outcome and a coverage mapping: **yes mathematically**, under the corrected count of 46 points (§2.3). **Formally not yet:** the correction from the pre-registration's 47 is a post-hoc amendment (D-R-1) and is settled only when the owner ratifies it.
- R1.1–R1.6 and R2.1–R2.4 answered, each "not determined" with reason and consequence: **yes** (R1.2, R1.6, R2.2).
- Every claim-table row has a status and source: **yes**.
- Open before Stage 1 may start: the owner's ratification of D-R-1 and acceptance of D-R-2 and D-R-3; Perplexity's theorem-level check (done for v4, see §9); ChatGPT's confirmation of v4; the owner's acceptance of the record. **Stage R is not formally closed until all of these are recorded.**

## 7. Deviations

- **D-R-1 (count, post-hoc disclosure).** The plan and pre-registration counted the witness twice (as its own point
  and among the 37 S1 couplings). Found while copying the frozen list from the S1 records, as §2 of the
  pre-registration requires. Membership is unchanged; only the count changes (46 frozen points, 45 COMPLETE; R0 covers
  41, not 42). No outcome rule, check or claim row changed. Needs the owner's ratification and a ChatGPT check (§8).
- **D-R-2 (reading method, disclosure).** The literature was read through a fetch tool that returns summaries keyed to
  theorem numbers (§0); Abalos–Reula 2020 and Abalos 2022 were cut off by the tool (§3.0). The pre-registration's
  citation rule is otherwise met. Perplexity's check of every cited theorem number is required before the SUPPORTED
  rows that rely on literature (5(a) for the definition, 9) are final.
- **D-R-3 (review process, disclosure).** The first ChatGPT results review was compromised: the owner attached both
  the calibration copy and this record (and not the pre-registration) in one message, so the reviewer could compare
  them. That reply is archived (GEN43_P3_STAGE_R_RESULTS_REVIEW_RA_CHATGPT_COMPROMISED_2026-12-03_2359.md) and its changes are applied in v2, but it does not
  count as the calibration. The calibration was redone in a new ChatGPT chat with only the calibration copy and the
  pre-registration (§9).
- No other deviation.

## 8. Not shown by Stage R

No new computation or classification; nothing at b₂ = 1 (+r); no −r result at the 5 uncovered points; no
well-posedness, causality or physical claim; no claim about reductions outside R2.2, other formulations or
extensions; nothing about whether Theorem 4.4 is new beyond the sources read; no human verification.

## 9. Review record and v2 changes

**Calibration (ChatGPT, new chat, calibration copy + pre-registration only):** found **1 of 3** planted errors: the
overclaim in row 5(b). Missed: a wrong justification in R0-4a (invertibility of S attributed to the rotation-matrix
identity) and a wrong theorem number in R1.4 (the answer key is private). Its R0-4a comment found a genuine source
gap instead (below). Weaker than earlier stages (S3: 2 of 3), so the Perplexity theorem-number check carries more
weight here.

**Results review (ChatGPT, same chat, this record v1):** ACCEPT WITH CHANGES. **Compromised first round (D-R-3):**
ACCEPT WITH CHANGES.

**Changes in v2** (all three ChatGPT replies; wording and sourcing only, no result changed):
1. R0-4a: the rank-L source is now certificates B01 (LL† = 3|ξ|²I₄, general covector) and B12 (rank L = 4,
   basis-independent), replacing paper 1's validator script; the inverse-rotation alternative is noted.
2. R0-1, R0-2: certificate B18 (degree-1 homogeneity of d₀P and L in ξ) added as a source.
3. R0-4a: the ambient 16-dimensional map and the induced 12×12 similarity G are distinguished explicitly.
4. §0 headline 1: "at every admissible covector (d₀ ≠ 0, |τ| < 1; chart edge and d₀ = 0 excluded)".
5. Rows 5(a), 5(b): limited to the covered frozen points, the covectors where the restricted symbol is
   non-semisimple, the frozen base point, and (5(b)) reductions **of the eliminated system** of the form
   P₀ + B(k)L(k); NEEDS PROOF outside that class.
6. D-R-3 added.

**Still open before Stage R is closed (unchanged by v2):**
- the owner's ratification of D-R-1 (46 frozen points, 45 COMPLETE, 41 R0-covered) and acceptance of D-R-2, D-R-3;
- Perplexity's theorem-level check of every literature citation in §3 (until then, rows 5(a) — for the definition —
  and 9 are provisional);
- ChatGPT's check of v2;
- the owner's acceptance of the record. Stage 1 may not start before these.

**ChatGPT round 3 (v2, new non-temporary chat with a written briefing, because the owner's earlier chat was
temporary):** ACCEPT WITH CHANGES. It accepted all six v2 changes, R0-1 to R0-7, D1–D3, the 41/5 outcomes, R2.1 and the
D-R-3 disclosure, and found no new overclaim. **Changes in v3:**
1. §6: mathematical completion under the corrected 46-point count is separated from formal acceptance of D-R-1;
   Stage R is stated as not formally closed until the open items are recorded.
2. Rows 5(a), 5(b): coverage made explicit: +r at all 45 COMPLETE points (row 1), −r in addition at the 41 R0-covered
   points (row 2); the 5 R0-uncovered points keep the +r obstruction. Invariance sources named per group (B03 and
   paper 1 Prop. 5.1(b) at b₂ = 1/3; B07, PK = KA, re-certified at every S2 point).
3. Rows 5(a), 9: marked PROVISIONAL in the table itself until Perplexity's check, which must cover at least Abalos 2019
   Theorem 6, Abalos–Reula Lemma 2 and Theorem 2, Métivier Lemma 1.1, Prop. 1.3 and Prop. 5.1, and Abalos 2022 §4.

**Perplexity literature check (v3, received about 00:08 CT; record GEN43_P3_STAGE_R_SOURCE_CHECK_RESULTS_PERPLEXITY_2026-12-04_0008.md):
CORRECTIONS NEEDED.** Verified CORRECT: Abalos–Reula 2020 §II quote, Def. 2, Theorem 1, Lemma 2, Theorem 2 and eq. (10),
k-dependent / degree-0 pseudo-differential reductions; Abalos 2022 Theorem 8, Lemmas 4, 6, 7, Conditions 1, 3, 5;
Abalos–Reula–Hilditch (all items, arXiv v1); Métivier Lemma 1.1, Prop. 1.3, Def. 4.1/Prop. 4.2; Abalos 2019 Theorems
1, 2, 5, 6, 7. **Could not check** (beyond the cut-off of every fetch): Abalos–Reula 2020 §IV.B.1 (ADM); Abalos 2022 §4
and Theorems 11, 12 (with a numbering warning: v1's appendix refers to a "Theorem 5" that does not exist in v1's
numbering, so the published version should be pinned before citing 11, 12); Métivier Prop. 5.1. Item 6: no
constrained, variable-coefficient L² necessity lemma found; one unchecked lead, Hilditch–Richter (2016), cited by Abalos
2022 as treating "a similar problem… with a different approach". Versions read: arXiv v2 (Abalos–Reula 2020), v1
(Abalos 2022, Abalos–Reula–Hilditch); the published Frontiers version of Abalos–Reula–Hilditch was not read.
Several of Perplexity's source links pointed to a different paper than the claim they followed (for example an
Abalos 2022 link for Abalos–Reula 2020 claims); its verdicts are taken as given, which is AI review only.

**Changes in v4** (all six corrections; no R0 or R2 result changed):
1. Métivier Thm 1.5 needs W^{2,∞} coefficients (W^{1,∞} is Thm 1.4 with a C^∞-in-ξ symmetrizer).
2. Métivier Prop. 3.7 = bounded symmetrizer not sufficient; Prop. 3.8 = Hölder C^α not sufficient (Lipschitz sharp).
3. R1.3, R1.6: Abalos 2019 Theorem 5 (square operators only) is no longer used for the rectangular pencil; R1.6 now
   uses Abalos–Reula Lemma 2 ((ii) ⇔ (iii)); Theorem 6 is cited with its "h independent of z" hypothesis.
4. Abalos 2022 Theorem 8: Condition 5 listed as conditional (only when M fields exist).
5. Row 5(a): no longer PROVISIONAL (its definition, Abalos–Reula Def. 2, is verified; Métivier Prop. 5.1 dropped).
   Row 9: no longer PROVISIONAL, now resting only on verified sources (Métivier Lemma 1.1, Prop. 1.3, Def. 4.1(ii);
   Abalos–Reula §II) and paper 1's Theorem 4.4; Abalos 2022 §4 and Métivier Prop. 5.1 are not relied on.
6. Abalos 2019: "principal-symbol analysis (J carried along)" replaces "lower-order term irrelevant".
Unverified descriptive items left in §3 (ADM example; Abalos 2022 Theorems 11, 12; Métivier Prop. 5.1) support no
claim-table row. Row 7 stays "not found in the sources read"; Hilditch–Richter (2016) is recorded as an unchecked lead.

**Remaining open items for closing Stage R:** the owner's ratification of D-R-1 and acceptance of D-R-2, D-R-3;
ChatGPT's confirmation of v4; the owner's acceptance of the record.

**ChatGPT round 4 (v4, received 2026-12-05 about 06:31 CT; record GEN43_P3_STAGE_R_RESULTS_REVIEW_R4_CHATGPT_2026-12-05_0631.md):
ACCEPT WITH CHANGES, one wording refinement.** It confirmed the six v4 corrections, that removing PROVISIONAL from
rows 5(a) and 9 is justified, and no regression in R0, the 41/5 split or R2.1–R2.2. **Change in v5:** row 9 now names
Métivier's results as square-system principal-symbol support, paper 1 Theorem 4.4 as the constrained-system bridge
(conditional on its hypotheses), and Def. 4.1(ii) / Abalos–Reula §II as definition and characterisation only. No other
change. ChatGPT stated it would not reopen the mathematics, the literature review or the counts; "the substantive
review has passed".

**Remaining for closing Stage R (administrative only):** the owner's ratification of D-R-1 and acceptance of D-R-2,
D-R-3 and of this record (v5).
