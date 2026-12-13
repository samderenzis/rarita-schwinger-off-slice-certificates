# GEN43 Paper 3, plan v5.2, Stage R (R0, R1, R2): pre-registration, version 4.1 (bibliography only)

- **Recorded:** v1 2026-12-03, about 07:57 CT; v2 about 23:09 CT (ChatGPT round 1: 9 required changes and 3
  optional suggestions, all applied); v3 about 23:16 CT (ChatGPT round 2: one required change and one wording point,
  both applied); v4 about 23:19 CT (ChatGPT round 3: one wording fix in R0-6; ChatGPT round 4: ACCEPT); v4.1 about 23:24 CT (Perplexity source check: bibliographic corrections to §4.1 only). See the change log, §10. By Claude (builder). Draft for AI review (ChatGPT; Perplexity source check).
- **Status:** NOT AUTHORISED. Nothing in this document may be executed until ChatGPT gives an ACCEPT and the owner
  (Sam DeRenzis) gives the go-ahead. Approval of plan v5.2 is not authorisation to run Stage R.
- **Plan:** Paper 3 research plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md), adopted by the owner on 2026-12-03 as
  planning only. Stage R is the first stage of the minimum Paper 3 (R0, R1, R2 -> 1 -> 0 -> 2 -> 3/4). R3 and R4 are
  full-version items and are **not** part of this stage.
- **Kind of stage:** reading and derivation only. **No computation is run in Stage R.** If any step turns out to need
  a new computation, that step is recorded as NEEDS COMPUTATION and becomes a separate, pre-registered step (R0-C)
  with its own review and go-ahead (see §3.6).
- **Review:** AI only. No human expert has reviewed this work. AI agreement is not human review.
- **Frozen records are not edited.** Stage R may record that an earlier gap is closed or an earlier statement needs
  care; it does so in its own results record only.

## 1. Purpose

Stage R produces three things that the later stages depend on:

1. **R0:** whether the Jordan structure at −r can be obtained from the existing +r results by a proved symmetry, and
   on which frozen points. This fixes the size of the −r work in Stage 3/4 and the −r coverage at b₂ = 1.
2. **R1:** how paper 1's Theorem 4.4 relates to the literature on strong hyperbolicity of constrained systems
   (Abalos–Reula and related), and what our restricted-symbol results do and do not imply in that framework.
3. **R2:** the exact scope of the "formulation" claim: which other evolution systems our Jordan results carry over to,
   and which they do not.

All three feed one output: the **claim table** (§6), which decides what may appear in the Paper 3 headline.

## 2. Fixed inputs

**Model and chart (from paper 1 §2 and the C26 pre-registration §1).**
- Fixed background R_t × S²(1/b₁) × S²(1/b₂) with parallel F = b₁e¹∧e² + b₂e³∧e⁴; massive charged
  Rarita–Schwinger field with Pauli coupling, coefficient c = −1/3.
- Coordinates: μ = √6·λ·m, q = (1+ε)·√6·λ·m/3, θ = μ·ε, w = μ². ε is the charge offset from the Pauli slice; it is a
  parameter, not a covector component.
- Ray chart: ξ′(τ) = (2τ, 0, 1−τ², 0), |τ| < 1, r = |ξ′| = 1 + τ².
- A = the 12×12 matrix of P(ξ′) on ker L; d₀ = det S⁰.

**Frozen parameter set (plan v5.2).** 47 points: the witness (μ² = 823/47648, b₂ = 1/3); the 37 S1 couplings
(μ ∈ [0.100, 0.170], b₂ = 1/3); the 8 COMPLETE S2 points (b₂ ∈ {1/5, 1/4, 1/2, 2/3} at m² = m₀², and
m²/m₀² ∈ {1/4, 1/2, 2, 4} at b₂ = 1/3; each with w = 3m², λ² = 1/2, b₁ = 1, c = −1/3); and b₂ = 1 (S2 couplings).
Stage R does not add, remove or re-run any point. The full numeric list is copied into the results record from the S1
and S2 records, with their digests.

**Existing certified facts used (read from the records, not recomputed).**

| Id | Fact | Source |
|---|---|---|
| F1 | The symbols are linear in the covector: P(y, k) = Σ k_j A_j(y), L(y, k) = Σ k_j L_j(y); Theorem 4.4 is applied with K = K′, R = R₀ | paper 1 §4.3 |
| F2 | S⁰ and det S⁰ depend only on (μ, ε) (certificate field `claimed_dependence`), certified in ray mode at b₁ = 1, b₂ = 1/3, m² = 823/142944 | certificate G5-B04-detS0-factorization (EXACT). **Off the ray and at other b₂ or m², F2 is not certified;** see R0-4b |
| F3 | B14 rotation equivariance, mode `general_t`: **symbolic in t = tan(angle/2)** and in m, λ̃ (`lt`), ε, π′ and a general covector (ξ₁, …, ξ₄): (d₀P)(Rξ)·Ŝ = Ŝ·(d₀P)(ξ), L(Rξ)·Ŝ = S·L(ξ), for rotations in the (ξ₁,ξ₂) and (ξ₃,ξ₄) planes. **Fixed: b₁ = 1, b₂ = 1/3** (certificate field `model`) | certificate G5-B14-rotation-equivariance (read 2026-12-03 for this version) |
| F4 | d₀·det(x − A) = (x² − \|ξ′\|²)⁴·Q̂(x), with Q̂ even in x | certificates B09 |
| F5 | At 127 C26 grid points, the rank sequences at −r equal those at +r (data only, not a claim) | C26 results record, X9 |
| F6 | Kronecker structure of the constrained pencil at the witness: left minimal indices (1,1,1,1), no right indices or infinite eigenvalues, regular part 2J₂⊕2J₁; every candidate time covector fails Abalos's necessary condition (eliminated system only) | certificates B1, C13 (EXACT); off-slice NUM (C14) |
| F7 | Paper 1: the chain v → w lies in ker L and is the same for every π′ in the one-parameter family of constraint additions; ker L is invariant for the present system | paper 1 §6 (part (a), (b)) |

Before use, each fact is re-read in its source and quoted with its exact location in the results record. Any fact
whose source does not say what is stated above is reported as a **source discrepancy**, and every step that uses it
becomes NOT PROVED.

## 3. R0: the reflection check

### 3.1 Hypothesis to be examined (HYP, stated in advance)

At each frozen point covered by F3, the Jordan type of A at −r equals the Jordan type of A at +r, **at the same
covector**. Expected route:

- **D1 (sign).** By F1, P(−ξ) = −P(ξ) and L(−ξ) = −L(ξ), so ker L(−ξ) = ker L(ξ). Hence, on that common kernel,
  A(−ξ) + r = −(A(ξ) − r), and the rank sequences of (A(−ξ) + r)^j and (A(ξ) − r)^j agree for every j. So
  **type of −r at −ξ = type of +r at ξ.** r = |ξ| is even in ξ.
- **D2 (rotation by π).** −ξ = R^{(12)}_π R^{(34)}_π ξ. Each rotation by π is the square of the rotation by π/2, which
  has finite t = 1. F3 is an identity symbolic in t, so it holds at t = 1, and similarities compose. Hence A(−ξ) is
  similar to A(ξ) at the same r. So **type of −r at −ξ = type of −r at ξ.**
- **D3 (combine).** From D1 and D2: **type of −r at ξ = type of +r at ξ**, at the same (μ, ε, b, m) and the same
  chart point. No change of chart half is needed for this conclusion.
- **Hypotheses D1–D3 rely on (ChatGPT round 1).** (i) The identities in F1 and F3 hold for the **reduced** symbol
  whose ker L-restriction is A, including the d₀ normalisation and the ψ₀ elimination, not only for the original
  system. (ii) The rotation maps Ŝ, S are invertible and carry ker L(ξ) onto ker L(Rξ), so they induce a similarity of
  the restricted matrix A, not only of P. (iii) d₀ ≠ 0 at every covector the argument passes through: ξ, −ξ and the
  two intermediate quarter-turn covectors. This must be **established**, not inferred from F2 alone, because F2 is
  certified on the ray only. Each of (i)–(iii) is a separate check in §3.2.
- **D4 (consistency, not proof).** D3 implies that det(x − A) is even in x, which F4 already states (Q̂ even), and it
  agrees with the F5 data. Neither F4 nor F5 is used as proof of D3.

### 3.2 What R0 must check, in order

| Step | Check | Pass condition |
|---|---|---|
| R0-1 | F1 holds for the reduced system whose ker L-restriction is A (not only for the original system), including after the d₀ elimination | The paper or certificate states it, or a written derivation from stated equations shows it |
| R0-2 | The constraint symbol whose kernel defines A is linear in ξ (no ξ-independent term in its principal part) | as R0-1 |
| R0-3 | F3 is symbolic in t (an identity in t, not a check at sampled t), so t = 1 is covered | B14 record states symbolic t |
| R0-4a | Composition and the reduced matrix: the kernel relation L(Rξ)Ŝ = S L(ξ) composes over the two quarter-turns, and gives Ŝ ker L(ξ) = ker L(Rξ); therefore (with the d₀ factor cancelling, since it is the same scalar on both sides) the induced map is a similarity of the restricted matrix A in the kernel chart | written argument establishing, for each quarter-turn and for the composite: (1) **S is invertible** (from S_n(I + tΓⁱΓʲ) = (1+t²)I in F3); (2) **Ŝ = R ⊗ S is invertible** (R orthogonal and S invertible); (3) hence Ŝ maps ker L(ξ) **onto** ker L(Rξ), not only into it. Alternatively to the "onto" step via (1), equality of the kernel dimensions (rank L = 4 at both covectors) may be established from a certified source. If neither can be shown, the step fails |
| R0-4b | d₀ ≠ 0 along the argument: show that S⁰ (hence d₀) contains no covector, so d₀ takes the same value at ξ, −ξ and the intermediate covectors. Acceptable sources: the definition of S⁰ in paper 1 §3 (algebraic elimination of ψ₀) together with a certificate or written derivation showing no ξ-dependence for a **general** covector; or the form of F3 itself if its record shows d₀ is ξ-free | if this cannot be shown from the records, the step is NEEDS COMPUTATION (R0-C) and R0 is not PROVED at the affected points until R0-C passes |
| R0-5 | **Parameter coverage.** F3 and F2 fix b₁ = 1, b₂ = 1/3 (confirmed from the certificates when writing v2; R0 re-confirms and quotes the fields). F2 also fixes m² at the witness value. Record, for each of the 47 frozen points, which certified identities cover it. Expected: F3 covers the 42 points with b₂ = 1/3 (m and λ̃ are symbolic in F3); the 4 S2 points with b₂ ≠ 1/3 and b₂ = 1 are **not** covered | read from the certificates; per frozen point |
| R0-6 | Exclusions: the chart edge τ = ±1 (ξ₃ = ξ₄ = 0) and the set d₀ = 0 stay outside the claimed domain. Show that the argument respects them: the claimed covector is ξ′(τ) with \|τ\| < 1 (an interior chart point), and D3 is stated only there. The rotation argument passes through covectors outside the chart (−ξ and the two quarter-turn covectors); these are not claimed points, and R0-4a and R0-4b check them (similarity at each step; d₀ ≠ 0 at each of them) | written statement |
| R0-7 | D4 consistency: Q̂ even (F4); F5 data agree. Context only, not proof | read only |

### 3.3 Outcomes (fixed in advance, plan v5.2)

**Reading of the plan's word "domain" (consistent with plan v5.2, not an amendment).** The domain is the set of pairs
(frozen point, admissible covector), with admissible meaning d₀ ≠ 0 and |τ| < 1. A sub-domain can therefore be
restricted in two ways: by **frozen point** (parameter coverage, R0-5) or by **covector** (a check that holds only on
part of the chart). Both are handled by the same outcome. **The outcome is recorded separately for each frozen point.**

| Outcome (per frozen point) | Condition | What Stage 3/4 does there |
|---|---|---|
| **PROVED (whole domain)** | R0-1 to R0-6 pass at that frozen point for every admissible covector | −r type = +r type at every admissible covector; −r entries are filled from the existing +r results, each marked "−r from +r by R0 (D3)" in the coverage table. No new −r classification |
| **PROVED ON A SUB-DOMAIN** | R0-1 to R0-6 pass at that frozen point only on an exactly described subset of admissible covectors | the reflection is used on that subset; −r is classified directly on the rest, **including the subset's boundary points** |
| **NOT PROVED** | at that frozen point, any of R0-1 to R0-6 fails or is not covered (including non-coverage by F3 under R0-5), or a source discrepancy affects it | −r is classified directly at that frozen point, after re-certifying the block structure and rank bound at −r there (the H1–H4 analogue). If R0-C (§3.6) is later authorised and passes, the point is re-assessed under these same rules, and the change is logged |

If the outcome is NOT PROVED at **every** frozen point, the widened minimum scope of plan v5.2 applies in full.

Expected (HYP, not a result): PROVED (whole domain) at the 42 points with b₂ = 1/3 (witness, 37 S1, 4 S2 mass-axis
points), provided R0-4b succeeds; NOT PROVED (not covered by F3) at the 4 S2 points with b₂ ≠ 1/3 and at b₂ = 1. This
expectation does not change the rules.

**Sub-domain description.** A frozen-point restriction is described by the explicit list of frozen points and their
recorded parameters. A covector restriction is described by exact inequalities or exact algebraic conditions in
(τ, θ) at that frozen point, never by a numerical range; its boundary points are classified directly in Stage 3/4.
No covector restriction is expected on the D3 route, but the rule is fixed in case one arises.

**Coverage-table mapping (plan v5.2 note).** Every −r entry in the coverage table carries a source column: "direct",
or "from +r by R0 (D3)". If any entry is instead obtained from +r at another covector, that covector is shown.

### 3.4 Side consequences (recorded, not claimed in the headline)

Stage R records **whether** D2, if R0-3 and R0-4a/b pass, also covers two items that C26 listed as gaps or computed directly: the half-plane
ξ₄ = 0, ξ₃ < 0 (angle π), and the mirror points τ → −τ. Stage R records this as DERIVED, AI-reviewed only. The frozen
C26 record is not edited; the C26 mirror-point data stay data.

### 3.5 What R0 does not do

It does not compute anything; does not classify −r anywhere directly; does not touch b₂ = 1 on +r (Stage 2); does not
treat F5 as evidence for D3; does not use B15 ((μ, ε) → (−μ, −ε)) or charge conjugation (they change the parameter
point).

### 3.6 R0-C (only if needed; separately authorised)

F3 fixes b₂ = 1/3 (confirmed from the certificate when writing v2). The cheapest way to extend PROVED to the other 5
frozen points is to re-certify the B14 identities at b₂ ∈ {1/5, 1/4, 1/2, 2/3, 1} (symbolic t), together with
whatever R0-4b needs (ξ-independence of d₀ for a general covector, at each b₂ and mass used). That is a computation,
so it is **not** part of Stage R. If wanted, it gets its own short pre-registration (scope, engine, pass/fail, digest, owner re-run), AI review
and go-ahead. Until then those points are "direct" in Stage 3/4.

## 4. R1: Theorem 4.4 and the constrained-hyperbolicity literature

### 4.1 Sources (each read in full text where available)

| Source | Identifier |
|---|---|
| Abalos and Reula 2020. Published title (as cited in paper 1): "On necessary and sufficient conditions for strong hyperbolicity in systems with constraints". arXiv listing title: "On necessary and sufficient conditions for strong hyperbolicity". R1 records both and confirms the published title from the journal page | arXiv:1811.05558 (v2, 2019-12-30); CQG 37, 185012; doi:10.1088/1361-6382/ab954c |
| Abalos 2022, "On constraint preservation and strong hyperbolicity" | arXiv:2111.06295; CQG 39, 215004; doi:10.1088/1361-6382/ac88af |
| Abalos, Reula and Hilditch, "Hyperbolic extensions of constrained PDEs" (preprint 2024; published 17 February 2025 in the 2024 volume) | arXiv:2410.18286; Front. Phys. 12, 1517192; doi:10.3389/fphy.2024.1517192 |
| Métivier 2014, "L² well-posed Cauchy problems and symmetrizability of first order systems" | J. Éc. polytech. Math. 1, 39–70; doi:10.5802/jep.3; arXiv:1310.4760 |
| Abalos 2019. Published title: "A necessary condition ensuring the strong hyperbolicity of first-order systems"; arXiv title: "A necessary condition for strong hyperbolicity of general first order systems" (singular-value condition; used in B6.4) | arXiv:1707.05011; J. Hyperbolic Differ. Equ. 16(1), 193–221; doi:10.1142/S0219891619500073 |
| Ivrii and Petkov 1974, "Necessary conditions for the Cauchy problem for non-strictly hyperbolic equations to be well-posed" (English translation in Russian Math. Surveys; background only) | Russian Math. Surveys 29(5), 1–70; doi:10.1070/RM1974v029n05ABEH001295 |
| Paper 1 §4.3, Appendix B, §6 | the project's own text |

If a full text cannot be accessed, R1 says so, and anything taken from an abstract is marked ABSTRACT ONLY and cannot
support a SUPPORTED row in the claim table.

**Citation rule (ChatGPT round 1).** Earlier literature checks in this project (including the review rounds that
shaped plan v5.2) were browsing passes, and they do **not** count as the R1 literature review. Every answer to
R1.1–R1.6 and R2.1–R2.4 in the results record cites the exact theorem, proposition, section or equation number in the
full text it relies on. If no full text is available for a point, that point is left unresolved or marked ABSTRACT
ONLY, with the consequence for the claim table stated.

### 4.2 Questions R1 must answer

| No. | Question |
|---|---|
| R1.1 | For each source: the setting (constant or variable coefficients; first order; how lower-order terms are treated), the hypotheses, and the main conclusion, with theorem/section numbers |
| R1.2 | How Theorem 4.4 differs: variable coefficients, restriction to ker L, no invariance assumption, the (C1) constraint estimate. Is it new relative to these sources, or a special case of a stated result? Answer with citations, or "not determined" |
| R1.3 | Abalos–Reula's condition is on the full pencil (Kronecker structure, Jordan blocks of the regular part, an angle/uniformity condition). How does it relate to a Jordan block of the restricted symbol A at a real eigenvalue? State exactly what follows in each direction, and what does not |
| R1.4 | What F6 (B1 Kronecker structure; "every candidate time covector fails Abalos's necessary condition", eliminated system only) already establishes in that framework, and at which points (exact at the witness; NUM off-slice) |
| R1.5 | Lower-order terms and the reach of a Jordan block. (a) Give a qualified account, with a precise source for every Levi-type statement, of what lower-order terms can and cannot change when the principal symbol has a Jordan block at a real eigenvalue (which well-posedness notions they can affect, e.g. C∞ or Gevrey, and which they cannot, e.g. the L² principal-level obstruction, if a source says so). (b) Separate three claims: a defective restricted principal symbol; failure of strong hyperbolicity under a stated theorem's hypotheses; failure of L² well-posedness of the full system. A Jordan block may support the second under the theorem's hypotheses; it does not by itself settle the third. (c) Keep every off-slice well-posedness statement explicitly conditional on Theorem 4.4's hypotheses being verified there (currently HYP). Levi conditions stay deferred (plan Stage 6) |
| R1.6 | Extensions (Abalos–Reula–Hilditch): do their sufficient conditions for strong hyperbolicity of an extension say anything about our system, positive or negative? Any statement that "no extension can fix it" is out of scope unless a source proves it |

## 5. R2: scope of the formulation claim

| No. | Question |
|---|---|
| R2.1 | Prove or refute in writing, with all premises stated: let P′(k) = P(k) + B(k)L(k) be another principal symbol (i) of the same order as P, (ii) acting on the same constrained variables (C¹⁶ spatial components), (iii) with ker L(k) and its invariance under P′(k) defined **at the same covector k**. Then P′(k) = P(k) on ker L(k), so if ker L(k) is invariant under both, the restrictions coincide and have the same Jordan type at k. Treat separately: (a) the **pointwise principal-symbol** statement for k-dependent B (including the principal symbol of an order-0 pseudo-differential B), and (b) any **operator-level** statement about the corresponding evolution systems, which needs more than (a) and is not claimed unless proved |
| R2.2 | List which reductions are of that form: the π′ family of paper 1 (F7); others named in R1's sources |
| R2.3 | Enlarged systems (extensions): state what would be needed (an injective intertwining map carrying the constrained dynamics into the extension) and that Stage R does not establish it |
| R2.4 | Write the exact sentence Paper 3 may use about formulations, and the sentences it must not use (e.g. "all reductions", "all formulations", "ill-posed" without qualification) |

## 6. Claim table (the exit product)

Columns: **Claim | Status | Source (exact location) | Notes.** Status is one of: SUPPORTED (with an EXACT /
EXACT-GEN / DERIVED source), NEEDS PROOF, NEEDS COMPUTATION, MUST NOT APPEAR IN HEADLINE, OUT OF SCOPE.

Rows that must be present. Each row is a **proposition to evaluate**; its truth and status are left open here and
decided by Stage R from its sources.

1. Proposition: at each of the 46 COMPLETE points, every simple +r crossing on the whole admissible curve is J₂⊕3J₁.
   (Evaluate against the existing C26/S1/S2 records and their labels.)
2. Proposition: at frozen point X, the −r Jordan types equal the +r types. (One entry per frozen point; the source
   may be R0, a direct classification, or none yet.)
3. b₂ = 1: not classified by Stage R; Stage 2 pending (+r) and Stage 3/4 pending (−r). Distinct from an
   INCONCLUSIVE certificate.
4. Proposition: the restricted symbol A is not diagonalisable at the crossings covered by rows 1–2.
5. Proposition: strong hyperbolicity fails, evaluated separately for (a) the reduced system as stated; (b) every
   reduction of the form P + BL in the sense of R2.1; (c) every formulation.
6. Proposition: the system is not L²-well-posed off the slice (conditional on Theorem 4.4's hypotheses there;
   currently HYP).
7. Proposition: Theorem 4.4 is new relative to the literature read in R1.
8. Proposition: D2 closes the C26 half-plane gap (ξ₄ = 0, ξ₃ < 0) and makes the mirror points τ → −τ derivable.
9. Any statement about lower-order terms, Levi conditions, C∞ or Gevrey.
10. Any statement about extensions (R1.6, R2.3).
11. KMNS, Porrati–Rahman, Benakli–Ke–Le Floch comparisons. Expected status for the minimum Paper 3: OUT OF SCOPE,
    **without** excluding the conditional Stage 5 comparisons of the full version.

**Exit condition.** Stage R is finished only when all of the following hold:
- every one of the 47 frozen points has a recorded R0 outcome (PROVED, PROVED ON A SUB-DOMAIN or NOT PROVED, the last
  included) and an explicit coverage mapping (which −r source applies, and on which covectors);
- R1.1–R1.6 and R2.1–R2.4 each have an answer, or "not determined" **with a specific reason and its consequence for
  the claim table** ("not determined" without both is not allowed);
- every row of the claim table has a status and an exact source (or the reason no source exists).
Stage 1 may not start before this.

## 7. Process

1. ChatGPT reviews this pre-registration (and plan v5.2, sent with it) until ACCEPT. Perplexity checks the source
   identifiers in §4.1. The owner gives the go-ahead.
2. Claude carries out R0, R1, R2 and writes the Stage R results record with the claim table.
3. As in earlier stages, ChatGPT first reviews a **calibration copy** of the results record with three planted errors
   (one wrong derivation step, one mis-cited source, one overclaim in the claim table), then the real record. The copy
   and its answer key are kept private. Perplexity checks every literature statement against the sources.
4. The owner accepts or rejects the results record. There is no owner re-run, because Stage R runs no code.

## 8. Deviations and amendments

Any change to this document after the go-ahead is logged as D-R-n with time and reason. A change that affects **any
Stage R question, hypothesis, fixed fact (F1–F7), check (R0-1 to R0-7), outcome rule (§3.3), claim-table row (§6) or
the exit condition** needs, before the affected result is written: the D-R-n entry, a ChatGPT check of the change, and
owner ratification. If that order is not possible, the change is disclosed as post-hoc in the results record, and the
affected result carries that disclosure. Results already written are not silently revised; a revision is a new
dated entry.

## 9. Not claimed by Stage R

No new computation; no classification of any new point; nothing about b₂ = 1 on +r; no well-posedness, causality or
physical claim; no claim that any formulation, reduction or extension is ruled out beyond what R2 proves in writing;
no human verification.

## 10. Change log

- v1 (2026-12-03, about 07:57 CT): first draft.
- v2 (2026-12-03, about 23:09 CT): ChatGPT round 1 (ACCEPT WITH CHANGES; record
  GEN43_P3_STAGE_R_REVIEW_R1_CHATGPT_2026-12-03_2309.md). Required changes:
  1. §3.3: the plan's "domain" read as (frozen point, covector) pairs; covector sub-domain rule added alongside the
     parameter one; outcomes recorded per frozen point; NOT PROVED now applies per point, the full widened scope only
     if every point is NOT PROVED. Consistent with plan v5.2; no plan amendment.
  2. §3.1: hypotheses (i)–(iii) behind D1–D3 stated; R0-4 split into R0-4a (similarity of the restricted A, d₀
     cancelling) and R0-4b (d₀ ≠ 0 at ξ, −ξ and the intermediate covectors, not inferred from F2 alone).
  3. F2, F3 and R0-5: B14 and B04 certificates read; B14 is `general_t` with symbolic m, λ̃, ε, π′, ξ₁–ξ₄, t and
     fixed b₁ = 1, b₂ = 1/3; B04 gives S⁰, det S⁰ depending on (μ, ε) only, in ray mode at the witness m². Expected
     coverage 42 points stated per frozen point.
  4. §6: rows rewritten as neutral propositions (rows 1, 2, 4, 8 in particular).
  5. §4.1: Abalos 2022 arXiv:2111.06295 added (checked on arXiv); Abalos–Reula 2020 published and arXiv titles both
     recorded.
  6. §4.1: citation rule; earlier browsing passes do not count as the R1 review.
  7. R1.5 rewritten: lower-order terms with precise sources; three claims separated; off-slice kept conditional.
  8. R2.1: premises (same order, same variables, kernel and invariance at the same covector) and the pointwise vs
     operator-level distinction added.
  9. §6 exit condition and §8 change control tightened.
  Optional suggestions, all applied: R0-6 states the exclusions and how the argument respects them; row 3 reworded
  ("not classified by Stage R; Stage 2 pending"); row 11 keeps the conditional Stage 5 comparisons open.
- v3 (2026-12-03, about 23:16 CT): ChatGPT round 2 (ACCEPT WITH CHANGES; record
  GEN43_P3_STAGE_R_REVIEW_R2_CHATGPT_2026-12-03_2316.md). Required: R0-4a's pass condition now requires invertibility
  of **both** S and Ŝ (and hence "onto" for the kernel map), or equal kernel dimensions from a certified source.
  Wording: R0-6 now says the claimed chart covector stays within |τ| < 1, while the intermediate covectors outside
  the chart are checked by R0-4a and R0-4b.
- v4 (2026-12-03, about 23:19 CT): ChatGPT round 3 (ACCEPT WITH CHANGES; record
  GEN43_P3_STAGE_R_REVIEW_R3_CHATGPT_2026-12-03_2319.md). R0-4a confirmed. R0-6 wording replaced with ChatGPT's
  suggested form: the claimed covector is ξ′(τ) with |τ| < 1 (an interior chart point); the intermediate covectors
  outside the chart are checked by R0-4a and R0-4b. Nothing else changed.
- v4.1 (2026-12-03, about 23:24 CT): Perplexity source check of §4.1 (record
  GEN43_P3_STAGE_R_SOURCE_CHECK_PERPLEXITY_2026-12-03_2324.md), before the owner's go-ahead. Items 1, 2, 4, 6
  CORRECT; items 3 and 5 CORRECTED. Changes, all in the §4.1 table and bibliographic only: Abalos–Reula–Hilditch
  publication details (Front. Phys. 12, 1517192, doi:10.3389/fphy.2024.1517192, published 17 Feb 2025); Métivier
  arXiv:1310.4760 added; Abalos 2019 published and arXiv titles and doi:10.1142/S0219891619500073 added; Ivrii–Petkov
  full title and issue added. Claude re-checked items 3 and 5 and the Métivier arXiv record directly. No question,
  hypothesis, check, outcome rule, claim-table row or exit condition changed, so the ChatGPT ACCEPT of v4 stands for
  everything outside §4.1. Perplexity also confirmed that all six full texts are openly available.
