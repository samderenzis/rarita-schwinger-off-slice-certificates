# GEN43 Paper 3, plan v5.2, Stage R (R0, R1, R2): pre-registration, version 1

- **Recorded:** 2026-12-03, about 07:57 CT, by Claude (builder). Draft for AI review (ChatGPT; Perplexity source check).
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
| F2 | det S⁰ is a closed form independent of τ | certificates B04 (README: "independent of τ", EXACT) |
| F3 | B14 rotation equivariance, **symbolic in t = tan(angle/2)** and in m, λ̃, ε, π′, ξ: (d₀P)(Rξ)·Ŝ = Ŝ·(d₀P)(ξ), L(Rξ)·Ŝ = S·L(ξ), for rotations in the (ξ₁,ξ₂) and (ξ₃,ξ₄) planes | certificates B14 |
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
  chart point. No change of chart half or domain is needed. d₀ is unchanged because it does not depend on τ (F2) and
  the parameters are not changed.
- **D4 (consistency, not proof).** D3 implies that det(x − A) is even in x, which F4 already states (Q̂ even), and it
  agrees with the F5 data. Neither F4 nor F5 is used as proof of D3.

### 3.2 What R0 must check, in order

| Step | Check | Pass condition |
|---|---|---|
| R0-1 | F1 holds for the reduced system whose ker L-restriction is A (not only for the original system), including after the d₀ elimination | The paper or certificate states it, or a written derivation from stated equations shows it |
| R0-2 | The constraint symbol whose kernel defines A is linear in ξ (no ξ-independent term in its principal part) | as R0-1 |
| R0-3 | F3 is symbolic in t (an identity in t, not a check at sampled t), so t = 1 is covered | B14 record states symbolic t |
| R0-4 | Composition: Ŝ for the composite rotation is invertible, and the kernel relation L(Rξ)Ŝ = S L(ξ) composes to Ŝ ker L(ξ) = ker L(Rξ) | written argument; invertibility from S_n(I + tΓⁱΓʲ) = (1+t²)I in F3 |
| R0-5 | **Parameter coverage of F3.** F3 lists m, λ̃, ε, π′, ξ, t as symbolic. Record whether b₁, b₂ are symbolic or fixed at (1, 1/3) | read from B14 |
| R0-6 | The chart edge τ = ±1 and the d₀ = 0 set are excluded exactly as before (unchanged by D3) | statement |
| R0-7 | D4 consistency: Q̂ even (F4); F5 data agree | read only |

### 3.3 Outcomes (fixed in advance, plan v5.2)

The plan's outcomes are stated for the covector domain. Because D3 works at the same covector, a partial result can
only come from **parameter coverage** (R0-5). The mapping is therefore fixed as follows:

| Outcome | Condition | What Stage 3/4 does |
|---|---|---|
| **PROVED (whole domain)** | R0-1 to R0-6 pass at a frozen point | −r type = +r type at every admissible point at that frozen point; −r entries are filled from the existing +r results, each marked "−r from +r by R0 (D3)" in the coverage table. No new −r classification there |
| **PROVED ON A SUB-DOMAIN** | R0-1 to R0-4 and R0-6 pass, but F3 does not cover some frozen points (R0-5) | the reflection is used only at the covered frozen points; at the others −r is classified directly, unless R0-C (§3.6) is authorised and passes |
| **NOT PROVED** | any of R0-1 to R0-4 fails, or a source discrepancy | the widened minimum scope of plan v5.2: re-certify the block structure and rank bound at −r, then classify −r directly at all 47 points |

Expected (HYP, not a result): PROVED at the 42 points with b₂ = 1/3 (witness, 37 S1, 4 S2 mass-axis points), and
"not covered by F3" at the 4 S2 points with b₂ ≠ 1/3 and at b₂ = 1, if B14 fixed b₂ = 1/3. This expectation does not
change the outcome rules.

**Sub-domain description.** A sub-domain is always described as an explicit list of frozen points (by their recorded
parameters), never by a numerical range. There is no covector boundary in the D3 route. If a covector restriction
ever arises (it should not), its points are described by exact inequalities in (τ, θ) and boundary points are
classified directly in Stage 3/4.

**Coverage-table mapping (plan v5.2 note).** Every −r entry in the coverage table carries a source column: "direct",
or "from +r by R0 (D3)". If any entry is instead obtained from +r at another covector, that covector is shown.

### 3.4 Side consequences (recorded, not claimed in the headline)

If R0-3 and R0-4 pass, D2 also covers two items that C26 listed as gaps or computed directly: the half-plane
ξ₄ = 0, ξ₃ < 0 (angle π), and the mirror points τ → −τ. Stage R records this as DERIVED, AI-reviewed only. The frozen
C26 record is not edited; the C26 mirror-point data stay data.

### 3.5 What R0 does not do

It does not compute anything; does not classify −r anywhere directly; does not touch b₂ = 1 on +r (Stage 2); does not
treat F5 as evidence for D3; does not use B15 ((μ, ε) → (−μ, −ε)) or charge conjugation (they change the parameter
point).

### 3.6 R0-C (only if needed; separately authorised)

If R0-5 shows that F3 fixes b₂ = 1/3, the cheapest way to extend PROVED to the other 5 frozen points is to re-certify
the B14 identities at b₂ ∈ {1/5, 1/4, 1/2, 2/3, 1} (symbolic t). That is a computation, so it is **not** part of
Stage R. If wanted, it gets its own short pre-registration (scope, engine, pass/fail, digest, owner re-run), AI review
and go-ahead. Until then those points are "direct" in Stage 3/4.

## 4. R1: Theorem 4.4 and the constrained-hyperbolicity literature

### 4.1 Sources (each read in full text where available)

| Source | Identifier |
|---|---|
| Abalos and Reula 2020, "On necessary and sufficient conditions for strong hyperbolicity in systems with constraints" | arXiv:1811.05558; CQG 37, 185012; doi:10.1088/1361-6382/ab954c |
| Abalos 2022, "On constraint preservation and strong hyperbolicity" | CQG 39, 215004; doi:10.1088/1361-6382/ac88af (arXiv id to be confirmed) |
| Abalos, Reula and Hilditch 2024, "Hyperbolic extensions of constrained PDEs" | arXiv:2410.18286 |
| Métivier 2014, "L² well-posed Cauchy problems and symmetrizability of first order systems" | J. Éc. polytech. Math. 1, 39–70; doi:10.5802/jep.3 |
| Abalos 2019 (singular-value condition; used in B6.4) | arXiv:1707.05011; J. Hyperbolic Differ. Equ. 16, 193–221 |
| Ivrii and Petkov 1974 (background only) | doi:10.1070/rm1974v029n05abeh001295 |
| Paper 1 §4.3, Appendix B, §6 | the project's own text |

If a full text cannot be accessed, R1 says so, and anything taken from an abstract is marked ABSTRACT ONLY and cannot
support a SUPPORTED row in the claim table.

### 4.2 Questions R1 must answer

| No. | Question |
|---|---|
| R1.1 | For each source: the setting (constant or variable coefficients; first order; how lower-order terms are treated), the hypotheses, and the main conclusion, with theorem/section numbers |
| R1.2 | How Theorem 4.4 differs: variable coefficients, restriction to ker L, no invariance assumption, the (C1) constraint estimate. Is it new relative to these sources, or a special case of a stated result? Answer with citations, or "not determined" |
| R1.3 | Abalos–Reula's condition is on the full pencil (Kronecker structure, Jordan blocks of the regular part, an angle/uniformity condition). How does it relate to a Jordan block of the restricted symbol A at a real eigenvalue? State exactly what follows in each direction, and what does not |
| R1.4 | What F6 (B1 Kronecker structure; "every candidate time covector fails Abalos's necessary condition", eliminated system only) already establishes in that framework, and at which points (exact at the witness; NUM off-slice) |
| R1.5 | Lower-order terms: Abalos–Reula 2020 works at the principal level and ignores lower-order terms. For Jordan blocks, lower-order terms can matter (Levi-type conditions). Record exactly what this means for any statement about well-posedness of our system; Levi conditions stay deferred (plan Stage 6) |
| R1.6 | Extensions (Abalos–Reula–Hilditch): do their sufficient conditions for strong hyperbolicity of an extension say anything about our system, positive or negative? Any statement that "no extension can fix it" is out of scope unless a source proves it |

## 5. R2: scope of the formulation claim

| No. | Question |
|---|---|
| R2.1 | Prove or refute in writing: if another evolution symbol on the same variables has the form P + B·L (B any matrix-valued function of the right type, including k-dependent or pseudo-differential symbols of order 0), it agrees with P on ker L, so its restriction to ker L has the same Jordan type whenever ker L is invariant for it |
| R2.2 | List which reductions are of that form: the π′ family of paper 1 (F7); others named in R1's sources |
| R2.3 | Enlarged systems (extensions): state what would be needed (an injective intertwining map carrying the constrained dynamics into the extension) and that Stage R does not establish it |
| R2.4 | Write the exact sentence Paper 3 may use about formulations, and the sentences it must not use (e.g. "all reductions", "all formulations", "ill-posed" without qualification) |

## 6. Claim table (the exit product)

Columns: **Claim | Status | Source (exact location) | Notes.** Status is one of: SUPPORTED (with an EXACT /
EXACT-GEN / DERIVED source), NEEDS PROOF, NEEDS COMPUTATION, MUST NOT APPEAR IN HEADLINE, OUT OF SCOPE.

Rows that must be present (status decided by Stage R, not here):

1. +r: every simple crossing is J₂⊕3J₁ on the whole admissible curve at each of the 46 COMPLETE points.
2. −r: same, by R0 (per frozen point).
3. b₂ = 1: status (INCONCLUSIVE until Stage 2).
4. The restricted symbol A is not diagonalisable at those crossings.
5. "Strong hyperbolicity fails" for: (a) the reduced system as stated; (b) every reduction of the form P + BL;
   (c) every formulation. Each part gets its own status.
6. "The system is not L²-well-posed" off the slice (Theorem 4.4 off the slice: currently HYP).
7. Theorem 4.4 is new relative to the literature (R1.2).
8. The C26 half-plane and mirror-point gaps are closed by D2 (§3.4).
9. Any statement about lower-order terms, Levi conditions, C∞ or Gevrey (expected: OUT OF SCOPE).
10. Any statement about extensions (R1.6, R2.3).
11. KMNS, Porrati–Rahman, Benakli–Ke–Le Floch comparisons (expected: OUT OF SCOPE for the minimum Paper 3).

**Exit condition.** Stage R is finished when: R0 has one of the three outcomes for every frozen point; R1.1–R1.6 and
R2.1–R2.4 each have an answer or an explicit "not determined" with the reason; and every row above has a status and a
source. Stage 1 may not start before this.

## 7. Process

1. ChatGPT reviews this pre-registration (and plan v5.2, sent with it) until ACCEPT. Perplexity checks the source
   identifiers in §4.1. The owner gives the go-ahead.
2. Claude carries out R0, R1, R2 and writes the Stage R results record with the claim table.
3. As in earlier stages, ChatGPT first reviews a **calibration copy** of the results record with three planted errors
   (one wrong derivation step, one mis-cited source, one overclaim in the claim table), then the real record. The copy
   and its answer key are kept private. Perplexity checks every literature statement against the sources.
4. The owner accepts or rejects the results record. There is no owner re-run, because Stage R runs no code.

## 8. Deviations and amendments

Any change to this document after the go-ahead is logged as D-R-n with time and reason. A change to an outcome rule
(§3.3) or to the claim-table rows (§6) needs owner ratification **before** the affected result is written; if that is
not possible, the change is disclosed as post-hoc.

## 9. Not claimed by Stage R

No new computation; no classification of any new point; nothing about b₂ = 1 on +r; no well-posedness, causality or
physical claim; no claim that any formulation, reduction or extension is ruled out beyond what R2 proves in writing;
no human verification.

## 10. Change log

- v1 (2026-12-03, about 07:57 CT): first draft.
