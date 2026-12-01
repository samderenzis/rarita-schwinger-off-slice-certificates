# GEN43 Paper 3, Phase 1: C26 pre-registration, version 3 (Jordan structure where the constraint cone meets the light cone)

- **Recorded:** 2026-12-01 07:34 CT, by Claude (builder). Still written before any C26 computation. No rank, kernel or
  Jordan-type computation has been run for C26 at any new point. The facts quoted in §1 come from existing certificates.
- **Replaces** `GEN43_P3_C26_PREREGISTRATION_2026-12-01_0728.md` (v2), which replaced the 0640 v1.
  - v2 → v3 is a small change answering the round-2 review (NO-GO, one blocker); see §9.
  - v1 → v2 is in §8. It answered three inputs:
  - the ChatGPT review (verdict: GO WITH LISTED FIXES, 9 required changes);
  - the blind derivation (a fresh ChatGPT session, which agreed with L3);
  - the two Perplexity source checks.
- **Owner instruction (2026-11-30 23:33 CT, verbatim):** *"Start Phase 1"*.
- **Status of this document:** a PROPOSAL until ChatGPT confirms the round-2 fix and Sam accepts it. No C26 code
  is run before that.
- **Review:** AI only (ChatGPT, Perplexity). No human expert has reviewed this work. AI agreement is not human review.
  Passing tests are not mathematical correctness.
- **Rules unchanged:**
  - Phase 2.1 is frozen.
  - Nothing is committed or pushed by Claude.
  - Labels are EXACT, EXACT-GEN, EXACT-X, DERIVED, NUM, HYP and CERTIFIED.
  - Characteristic speeds are not signal speeds, so no causality claim is made.
  - The Main Theorem (Theorem 4.4) off the slice stays a hypothesis.

## 0. The question

Paper 2 (rxiVerse 2612.0001, §5 and table) leaves C26 open: *when a root of det S (a constraint-cone root) meets a
light-cone root, is the merged eigenvalue a Jordan block inside ker L (as at the witness ξ\*), or is it semisimple?*

C26 answers this **at the points actually checked**, and, if the method succeeds, along the whole crossing curve at
the witness coupling. It does not address strong hyperbolicity in general, the Main Theorem off the slice, signal
speeds or causality.

**What C26 is about, and what it is not (review E).** C26 classifies the Jordan structure of the **restricted
operator** (P on ker L, the 12×12 matrix A) at the **positive** light-cone root +r. It does not cover:
- the Jordan structure of the full 16×16 operator P;
- strong hyperbolicity of the system;
- the negative root −r. A Jordan classification at +r is not, without a separate symmetry argument, a classification
  at −r. The rank sequence at −r is computed and reported separately, as data, with no L3 claim (§3, §4 X9).

## 1. What is already certified (inputs, not new results)

All these facts are in `samderenzis/rarita-schwinger-off-slice-certificates` (@ 0dce145) and were checked by the
shipped verifier `gen43_trackb.mv`. The model is G-5, with m² = 823/142944, b₁ = 1, b₂ = 1/3. The ray-mode
coordinates are μ = √6·λ·m, q = (1+ε)·√6·λ·m/3, ξ′(τ) = (2τ, 0, 1−τ², 0) and r = |ξ′| = 1+τ².

| Fact | Certificate | Used for |
|---|---|---|
| A(μ,ε,τ) = the 12×12 matrix of P(ξ′(τ)) on ker L in the exact kernel chart. Entries are in Q(i)[μ,ε,τ] after multiplying by d₀ = det S⁰. ker L is P-invariant | B06, B07, B03 | the restricted operator |
| Zero blocks: rows 0–3 of A are supported in columns 0–3, and rows 8–11 in columns 8–11 | B07 (`zero_blocks`), B07z | Lemma C26-L3 |
| On the light cone, the 4×4 diagonal blocks 0–3 and 8–11 of A − r have rank ≤ 2 identically, so rank(A − r) ≤ 8 wherever d₀ ≠ 0 | B08 | Lemma C26-L3 |
| det(x − A) = (x² − r²)⁴ · Q̂(x)/const. Q̂ is even of degree 4 in x and is the characteristic polynomial of the middle block (rows and columns 4–7), up to a constant | B09 | multiplicities |
| The crossing polynomial g := Q̂(r) ∈ Q[μ,ε,τ] (45 terms, total degree 16) | B20 | where the crossings are |
| Witness (ε = 0, μ² = 823/47648, τ = 1/10): rank sequence of (A − r)^j for j = 0..3 is [12, 8, 6, 6], so the type is J₂⊕J₂⊕2J₁ | B22 | anchor |
| Four off-slice points (μ = μ_w; τ = 11/100, 9/100, 1/20, 1/10; ε an exact algebraic root): ranks [12, 8, 7, 7], so the type is J₂⊕3J₁ | B36 (×4) | anchors |
| Rotations in the (ξ₁,ξ₂) and (ξ₃,ξ₄) planes act by similarity: P(Rξ) = Ŝ P(ξ) Ŝ⁻¹ with Ŝ = R ⊗ S invertible, Ŝ ker L(ξ) = ker L(Rξ), and \|Rξ\| = \|ξ\|. So A(Rξ) is similar to A(ξ) at the same r | B14 | coverage of all directions (L4); rotation controls |
| (μ, ε) → (−μ, −ε) symmetry of d₀P and d₀A | B15 | not used for τ → −τ (see L4) |

C26 therefore already has answers at **five** points (the witness and the four B36 points). What is open is
everything else: other points on the crossing set, the whole witness curve, other couplings, and *why*.

## 2. Lemma-sized steps (each one separately checkable)

**C26-L1 (rank sequence gives Jordan type)** — DERIVED, standard linear algebra.
Let ρⱼ = rank (A − r)^j with ρ₀ = 12. The number of Jordan blocks at r of size ≥ j is ρⱼ₋₁ − ρⱼ. The sequence is
followed until ρⱼ = ρⱼ₊₁. The algebraic multiplicity equals 12 − ρ_stable. This must agree with C26-L2.

**C26-L2 (algebraic multiplicity)** — DERIVED from B09, checked exactly at each point.
At a point with d₀ ≠ 0 and r = 1+τ² > 0, the algebraic multiplicity of r for A is 4 + m_Q, where m_Q is the
multiplicity of x = r as a root of Q̂(·; μ, ε, τ). m_Q is computed exactly at every point (successive x-derivatives).
It is never assumed to be 1.

**C26-L3 (coupling rule; the candidate geometric rule)** — **DERIVED** (builder proof). **Independently reviewed
(AI):**
- the blind derivation reached the same condition in a different form;
- the ChatGPT review checked the proof (A1 OK) and the invariance (A3 OK).

This is AI review, not human review.

Write A in blocks I = 0–3, II = 4–7, III = 8–11. By the B07 zero pattern, the I and III row blocks are
A_I = [A₀₀, 0, 0] and A_III = [0, 0, A₂₂], while A_II = [A₁₀, A₁₁, A₁₂] couples to everything.

*Hypotheses of L3* (sufficient for the statement; review A2: they are **not** claimed to be necessary). At a point
with d₀ ≠ 0:
  (a) dim ker(A₀₀ − r) = dim ker(A₂₂ − r) = 2, and r has algebraic multiplicity exactly 2 in each of A₀₀ and A₂₂
      (so r is semisimple in both);
  (b) m_Q = 1, that is, r is a simple eigenvalue of A₁₁.

Note (from the blind derivation): (a) follows from B08 together with B09. The rank bound gives geometric
multiplicity ≥ 2 in each outer block, and the factorization gives a total algebraic multiplicity of 4 across the two.
B08 gives rank ≤ 2, not = 2, so (a) is **still checked exactly at every point**, never assumed (review A2).

*Definitions.*
- K₀ and K₂ are bases (4×2 each) of ker(A₀₀ − r) and ker(A₂₂ − r).
- ℓ is a nonzero **row vector** (1×4) with ℓ(A₁₁ − r) = 0. Plain matrix products are used throughout. **No complex
  conjugation** appears anywhere, and the conjugate transpose is never used (review A3/B4).
- The **coupling row** is
    c := ℓ [ A₁₀K₀ | A₁₂K₂ ]  ∈ C^{1×4}.

Then dim ker(A − r) = 1 + 4 − rank c. So the merged eigenvalue (algebraic multiplicity 5) is
  - **defective, of type J₂⊕3J₁, iff c ≠ 0**, and
  - **semisimple (5J₁) iff c = 0.**

*Invariance* (review A3): if K₀′ = K₀R₀, K₂′ = K₂R₂ and ℓ′ = aℓ, with R₀, R₂ invertible and a ≠ 0, then
c′ = a·c·diag(R₀, R₂). So c′ = 0 ⟺ c = 0.

*Proof.* (A − r)x = 0 with x = (x₀, x₁, x₂) gives x₀ ∈ ker(A₀₀ − r), x₂ ∈ ker(A₂₂ − r) and
(A₁₁ − r)x₁ = −(A₁₀x₀ + A₁₂x₂). The last equation is solvable iff ℓ(A₁₀x₀ + A₁₂x₂) = 0. The solution of x₁ is
unique up to ker(A₁₁ − r), which has dimension 1. Count dimensions.

**C26-L3b (double roots; from the blind derivation, part c)** — DERIVED (blind derivation; checked by Claude).
Suppose m_Q = 2 and (a) holds. Let V be the r-primary subspace of A₁₁ (dimension 2), with spectral projection P_D,
and write N_D = (A₁₁ − r)|_V. Let K = P_D[A₁₀|_U  A₁₂|_W] : U ⊕ W → V, where U = ker(A₀₀ − r) and
W = ker(A₂₂ − r).
- If N_D = 0, then rank K ∈ {0, 1, 2} gives the types 6J₁, J₂⊕4J₁ and J₂⊕J₂⊕2J₁ respectively.
- If N_D ≠ 0, then N_D K = 0 gives J₂⊕4J₁, and N_D K ≠ 0 gives J₃⊕3J₁.

(The blind answer's first table shows "(2,1,1,1)" for rank K = 1. That is a typo for (2,1,1,1,1); its own formula
gives the right type.)

*Consequence for the witness (a consistency check, not a prediction):* the certified ranks [12,8,6,6] (J₂⊕J₂⊕2J₁)
are possible only with N_D = 0 and rank K = 2.
*Sanity check already done (NUM-free, exact, synthetic only):* 6 random exact 12×12 matrices with this block
pattern over Q(i) (3 with c ≠ 0, 3 built with c = 0). In all 6, dim ker(A − r) matched the rule (4 and 5
respectively). These are not GEN43 data, and the check says nothing about GEN43 points.
*Reading (HYP, not a theorem):* the constraint-cone mode lives in block II. The merger is a Jordan block exactly
when that mode is coupled, through A₁₀ and A₁₂, to the light-cone modes of blocks I and III. Semisimplicity needs
four scalar conditions (c = 0) on top of g = 0. So, *if the c-entries are independent functions*, semisimple
simple-root mergers are non-generic. Whether they are independent is a HYP to be tested, not assumed.

**C26-L4 (coverage of directions)** — DERIVED from B14 (corrected in v2: v1 also cited B15 here, which is wrong).

B14 certifies that A(Rξ) = Ŝ A(ξ) Ŝ⁻¹, a **similarity**, at the **same** eigenvalue r = |ξ|, for every rotation R
in the (ξ₁,ξ₂) or (ξ₃,ξ₄) plane with t = tan(angle/2) real (angle ≠ π). With finite t, every real ξ ≠ 0 can be
rotated to the form (a, 0, b, 0) with b > 0, except when (ξ₃, ξ₄) = (−c, 0) with c > 0, which needs angle π. Up to
positive scale, (a, 0, b, 0) with b > 0 is ξ′(τ) for a unique τ ∈ (−1, 1).

So the ray family covers all directions except two gaps, both stated as gaps:
- the chart edge τ → ±1 (ξ₃ = ξ₄ = 0);
- the half-plane ξ₄ = 0, ξ₃ < 0 (angle π). This one is not needed if the rotation by π is added separately; that is
  not done in C26.

Negative scaling ξ → −ξ maps +r to −r, so it is not used. The direct rotated-point checks (§3, R1–R2) guard against
a misuse of B14.

τ → −τ is the rotation by π in the (ξ₁,ξ₂) plane. It is **not** covered by a finite t in B14, so the "mirror
points" at τ = −1/5 (§3) are **computed directly**, not derived. B15 is a (μ, ε) → (−μ, −ε) symmetry and is not used
in C26.

**C26-L5 (whole witness curve)** — EXACT-GEN if it succeeds.
At μ = μ_w, the curve {g = 0} ⊂ (ε, τ) is analysed. On the curve, the semisimple simple-root points lie inside
{g = 0, c₁ = … = c₄ = 0}. Here the cⱼ are made polynomial by taking ℓ from a nonzero row of adj(A₁₁ − r) and K₀, K₂
from polynomial kernel vectors. The method: compute resultants Res_ε(g, cⱼ) in τ, isolate their real roots in
|τ| < 1 with rational intervals, and settle every candidate point exactly. Degenerate polynomial choices (an
adjugate row or kernel vector vanishing at a point) are handled by alternative rows/vectors and listed. The
points with m_Q ≥ 2 (the node at τ = ±1/10, ε = 0, and the triple crossings near ε ≈ ±10.13 and ±10.40 from
paper 2) are treated separately by the full rank sequence.

**Completeness rule (review C-X7, D):**
- If a resultant vanishes identically, or a polynomial choice (an adjugate row, a kernel vector) vanishes along a
  component of the curve, the method **must switch** to another representation for that component. It may not
  report "no candidates".
- The label **EXACT-GEN** is used only if every real component of {g = 0, d₀ ≠ 0, |τ| < 1} at μ = μ_w is accounted
  for, with every exceptional case treated. Otherwise the result is INCONCLUSIVE, with the untreated components
  listed.
- Points where d₀ = 0 are outside the claim. No statement is made about them by continuity.

**C26-L6 (other reductions)** — DERIVED; already in paper 2 (Lemma, C9–C11).
A chain in ker L carries over to every reduction h in the stated class. C26 only cites this; it adds nothing to it.

## 3. The points (fixed now; no selection afterwards)

Each point P is (w = μ², τ, θ), where θ = μ·ε is a real algebraic number given by an irreducible p ∈ Q[θ] and a
rational isolating interval, the same representation as B36.

| Set | Definition | Size |
|---|---|---|
| **Anchors** | the witness (B22) and the four B36 points | 5 |
| **Grid** | w ∈ {1/100, 169/10000, 823/47648, 49/2500, 289/10000} (μ ≈ 0.100, 0.130, 0.131 witness, 0.140, 0.170) × τ ∈ {1/20, 1/10, 1/5, 3/10, 1/2, 7/10, 9/10}. In each of the 35 cells: **every** real root θ of g(w, θ, τ) with d₀ ≠ 0. g is factored over Q, and all real roots of all factors are taken | not known in advance; every one is reported |
| **Mirror points** (v1 called these the "parity control") | w = 823/47648, τ = −1/5: every real root. Computed directly; not derived from B14 or B15 (see L4) | as found |
| **Rotation controls R1, R2** | the B36 points at τ = 1/20 and τ = 11/100, with ξ rotated by the rational rotation (cos, sin) = (3/5, 4/5), i.e. t = tan(angle/2) = 1/2, in the (ξ₁,ξ₂) plane (R1) and in the (ξ₃,ξ₄) plane (R2). Computed with the full 16×16 P (engine E1), not the ray chart | 2 |
| **Negative controls N** | one per grid cell; deterministic rule below | 35 |

**Ordering (fixed now).** Within a cell, roots are ordered by increasing real value, compared exactly using
refined isolating intervals. Cells are ordered by w, then τ, as listed.

**Negative-control rule (review B8; deterministic).** In each cell, let θ* be the smallest real crossing root with
d₀ ≠ 0.
1. Set θ_N = ⌊1000·θ*⌋/1000 − k/1000 for k = 0, 1, 2, …, and take the first k for which **both** g(w, θ_N, τ) ≠ 0
   and d₀(w, θ_N) ≠ 0 hold exactly.
2. If the cell has no real crossing root, use θ_N = 1/10 + k/1000 with the same test.

θ_N is rational. Since g ≠ 0 there, r is not a root of Q̂, so m_Q = 0.

**Termination (review round 2).** Before the search starts, the runner checks exactly whether g(w, ·, τ) or
d₀(w, ·) is the **zero polynomial** in θ for that cell.
- If either one is, no valid control exists in that cell. The cell's negative control is reported as **UNAVAILABLE**,
  with the reason, and no search is run.
- Otherwise each polynomial has finitely many roots, so the search must stop. As a guard against implementation
  errors, the search is also capped at k ≤ 10 000. Reaching the cap is reported as INCONCLUSIVE (a runner fault),
  never silently skipped.

Negative controls use their **own validation path** (§6, path N), not the crossing-point path.

**Three tiers of evidence (review X3).** Each point gets one tier:
- **Reproduction:** grid points that coincide exactly with an anchor (same w and τ, same minimal polynomial,
  overlapping intervals). These are the witness and the B36 points at τ = 1/20 and 1/10, which lie in grid cells.
- **Exact confirmation of earlier NUM:** all other points at w = 823/47648. Paper 2 sampled this curve numerically.
- **New prediction:** points at the four other values of w. Only these count as tests of a prediction.

Points where d₀ = 0 exactly are excluded from C (as in paper 2) and are reported as excluded. Points with m_Q ≥ 2
are classified by the rank sequence, and no prediction is made for them (§4). At every point, the rank sequence at
−r is also computed and reported separately (X9).

## 4. Pre-registered expectations

| ID | Expectation | Basis | If it fails |
|---|---|---|---|
| X1 | Anchors are reproduced: witness [12,8,6,6]; the four B36 points [12,8,7,7] | certificates | STOP. A C26 engine is wrong. Nothing is reported until the cause is found |
| X2 | Negative controls: m_Q = 0; ranks [12,8,8], so r is semisimple of multiplicity 4 | B08, B09 | STOP (engine or L2 wrong) |
| X3 | At every grid and mirror point with m_Q = 1: hypotheses (a) and (b) of L3 hold, c ≠ 0, and the ranks are [12,8,7,7] (J₂⊕3J₁). Reported **by tier** (§3): reproductions, exact confirmations of earlier NUM, and new predictions are counted and stated separately | paper 2 NUM along the witness curve; L3 | Any m_Q = 1 point with c = 0 or rank 7 is a **finding**: it is confirmed by a second engine and reported prominently, never dropped. A point where (a) fails is reported as "L3 not applicable" with its full rank sequence |
| X4 | L3 consistency: at every m_Q = 1 point, (c ≠ 0) ⟺ (ρ₁ = 8) | L3 | L3 is wrong or mis-implemented. STOP L3 claims |
| X5 | m_Q ≥ 2 points: **no prediction** beyond geometric multiplicity ≥ 4 (B08). The possible types for multiplicity 6 are J₃⊕3J₁, J₂⊕J₂⊕2J₁, J₂⊕4J₁ and 6J₁ | — | reported as found |
| X6 | **R1, R2** (review X6). The transformation is the similarity A(Rξ) = Ŝ A(ξ) Ŝ⁻¹ of B14, with Ŝ = R ⊗ S and S = I − t ΓⁱΓʲ, t = 1/2, at the **same** eigenvalue +r (\|Rξ\| = \|ξ\|). Three checks:<br>(i) E1 verifies B14's identities (1) and (2) exactly at the point with t = 1/2 (in B14's scaled form, using R_n = (1+t²)R, S_n and Ŝ_n = R_n ⊗ S_n);<br>(ii) the rank sequences at +r are identical;<br>(iii) the restricted characteristic polynomials are identical.<br>**Mirror points** (τ = −1/5): **no prediction**. They are reported as data, because τ → −τ is not covered by a certified symmetry in C26 | B14 | (i) fails: B14 misused or E1 wrong. STOP. (ii) or (iii) fails while (i) holds: an engine is wrong. STOP |
| X7 | L5 (whole witness curve): no semisimple simple-root point on the curve within d₀ ≠ 0, |τ| < 1 | paper 2 NUM (C4–C6) | each exceptional point is reported with its exact data. If the resultants are too large for the budget (§6), the result is INCONCLUSIVE (method limit), and the paper-2 NUM result stands unchanged |

| X8 | L3b consistency at every m_Q = 2 point where (a) holds: the block-level classification (N_D = 0 or not; rank K; whether N_D K = 0) gives the same type as the rank sequence. At the witness, this must give N_D = 0 and rank K = 2 | L3b | L3b is wrong or mis-implemented. STOP L3b claims |
| X9 | Negative root −r: the rank sequence of (A + r)^j is computed and reported at every point. **No prediction and no L3 claim.** B08 bounds rank(A − r) at +r only | — | reported as found |

Expectations are not results. X3 (new-prediction tier) and X7 are predictions; they could be false.

## 5. Deep-review protocol for C26 (as agreed in the Paper 3 plan)

1. **Lemma-sized steps.** L1–L6 above. Each is reviewed and labelled separately.
2. **Claude proof plus machine checks.** L3 gets a full written proof; L1, L2 and L4 get short ones. Every
   hypothesis is machine-checked at every point where it is used.
3. **Blind re-derivation.** A *fresh* ChatGPT session receives only the definitions: the block pattern, B08 and B09
   in words, and the question. It does not receive L3, §4 or any rank data
   (`GEN43_P3_C26_BLIND_DERIVATION_PROMPT`). Its answer is compared with L3. A disagreement is resolved by
   argument, not by majority.
4. **Adversarial attack checklist** (in `GEN43_P3_C26_REVIEW_PROMPT`). It covers: invariance of ker L and the
   basis; transpose and row/column mix-ups (ranks are invariant under transpose, so only the explicit PB = BT check
   catches them); a root of the wrong factor of g; complex vs real arithmetic (the entries are in Q(i)); the chart
   edge; d₀ → 0; parity sign; whether "c ≠ 0" depends on the choices made. Round 1 (ChatGPT, 2026-12-01): GO WITH
   LISTED FIXES. All 9 fixes are in this v2 (§8).
5. **Perplexity source checks** (`GEN43_P3_C26_PERPLEXITY_SOURCES`). The standard results used (Jordan type from
   rank sequences; eigenvalue crossings in matrix families; Abalos 2017) are checked for existence and correct
   citation. Literature is context, not verification. Done 2026-12-01 in two rounds. The outcomes used in C26
   write-ups:
   - Jordan type from rank sequences: Horn & Johnson, *Matrix Analysis* 2nd ed. (2013), §3.1 (Weyr
     characteristic; exact item not confirmed), plus N. Higham, "What is the Jordan canonical form?" (2022).
   - Coincidence types and codimension: V. I. Arnold, Russian Math. Surveys 26(2), 29–43 (1971),
     doi 10.1070/RM1971v026n02ABEH003827; codimension formulas in §3.5 and §5.5.
   - Strong vs weak interaction (Jordan block vs semisimple): Seyranian & Mailybaev, J. Sound Vib. 267, 1047–1064
     (2003); Seyranian, Kirillov & Mailybaev, J. Phys. A 38, 1723–1740 (2005). Their book (World Scientific 2003,
     doi 10.1142/5305) is cited only for bibliographic completeness, since its chapter content was not checked.
   - "Checked" here means bibliographic and textual checking by Perplexity (and ChatGPT round 2). It is not an
     independent validation of how any of these results applies to GEN43.
   - Moro–Burke–Overton (SIAM J. Matrix Anal. Appl. 18, 793–817, 1997) is about eigenvalue splitting, not
     codimension. It is cited only for splitting, if at all.
   - Abalos (J. Hyperbolic Differ. Equ. 16, 193–221, 2019; arXiv:1707.05011): Theorems 6–7 are present in the text. There is
     no matrix named "L₇" in the paper; that was paper 2's shorthand for the operator L^j_i of Theorem 7. Paper 3
     writes "the operator of Abalos's Theorem 7". Paper 2 is frozen and is not edited.
   - Arnold-type genericity is for unconstrained families. In GEN43 the eigenvalue r is forced by the structure,
     so those counts are **context only**. The relevant count is L3's four conditions on top of g = 0, which stays
     HYP.
   - No prior work on the Jordan structure of the charged massive spin-3/2 symbol was found, other than our own
     repositories. That absence is not evidence of novelty.
6. **Planted-bug calibration.**
   - (i) **Machine:** every engine must catch these mutants before any real result is read:
     - M1: r → r + 1/1000;
     - M2: a root of a non-crossing factor or a nearby rational instead of θ;
     - M3: one entry of A₁₀ changed by +1;
     - M4: P replaced by Pᵀ (must be caught by the PB = BT check, not by ranks);
     - M5: the ker L basis replaced by a basis of ker Lᵀ;
     - M6: the slice S⁰ used at an off-slice point;
     - M7: a rank-11 basis instead of a full ker L basis (caught by rank B = 12);
     - M8: one entry of B perturbed while the claimed T is kept (caught by PB = BT);
     - M9: a conjugate transpose used where the plain product is meant (caught by exact comparison of c with the
       plain-product value);
     - M10: A evaluated at the wrong isolated real root of the same polynomial (caught by the point-validation
       checklist, §6);
     - M11: a floating-point zero test (|c| < 10⁻¹²) instead of exact field arithmetic (caught at a planted
       synthetic point where c is exactly nonzero but about 10⁻³⁰ in size);
     - M12: +r used where −r is intended in the X9 computation (caught by the sign/root validation);
     - M13: a point's kind is swapped, so that a negative control goes through path C or a crossing point through
       path N (caught by C2 or N2 respectively).
     Required: 13/13 caught by every engine for which the mutant applies.
   - (i-b) **Synthetic Jordan tests** (review B9). Exact 12×12 matrices with the B07 block pattern and known answers
     must all be classified correctly by the L3/L3b code before any real point is read:
     - m_Q = 1 with c = 0, and with c ≠ 0;
     - m_Q = 2 with N_D = 0 and rank K = 0, 1, 2;
     - m_Q = 2 with N_D ≠ 0 and N_D K = 0, and with N_D K ≠ 0.
     That is 7 cases, at 3 random draws each.
   - (ii) **Reviewer:** when the C26 result write-up goes to review, a calibration copy with 3 planted errors goes
     with it. The key is stored only in 06_StageB/PRIVATE and is never uploaded. If a reviewer misses planted
     errors, that is reported and lowers the weight of its GO.
7. **Honest labels** (definitions fixed now; review D).
   - **EXACT:** one exact implementation, all validation checks passing, at the stated point.
   - **EXACT-X:** two independent exact *computational* implementations (E1, E2) agree on the **same stated
     mathematical model**. It does **not** mean two independent verifications of the model (see §6, shared-model
     limitation).
   - **EXACT-GEN:** an exact classification over the **entire explicitly stated parameter locus**, with exhaustive
     treatment of all algebraic branches and exceptional cases. A collection of exact points is not EXACT-GEN. A
     resultant computation is not EXACT-GEN unless completeness is shown (L5 completeness rule).
   - **DERIVED:** a mathematical consequence with a written proof (builder proof). A separate status,
     **independently reviewed (AI)**, is added after the blind comparison and the adversarial review. L3 now has
     both. L3b is DERIVED from the blind derivation and checked by Claude.
   - **NUM:** numerical corroboration (E3).
   - **HYP:** interpretations and unproved expectations, including genericity.
   - **CERTIFIED** is withheld. Nothing in C26 is CERTIFIED unless the shipped verifier gets a new, separately
     reviewed claim type, which is not part of this step.

## 6. Engines, budget and stop rules

- **E1 (ChatGPT's formulation, an independent code path).** Uses the SymPy model `bhmap_defs` (as in C23b). The
  dimensions are declared and asserted: P is 16×16, L is 4×16, B is 16×12, T is 12×12.
  1. Build P(ξ) and L(ξ). Check **rank L = 4** exactly.
  2. Build an exact basis B of ker L. Check **LB = 0** and **rank B = 12** exactly (review B1).
  3. Solve PB = BT for T and **verify PB = BT exactly**.
  4. Compute the rank sequence of (T − rI)^j and (T + rI)^j, and the characteristic polynomial of T.

  Arithmetic is exact over Q(i, θ, √w). E1 runs on a fixed set: all anchors, R1–R2, the mirror points, and the
  smallest root (by the §3 ordering) in each grid cell with w = 823/47648. Beyond that, E1 continues through the
  remaining grid points in the fixed §3 order until its budget ends. Every completed point is reported, and the
  stopping position is stated. Nothing is chosen by convenience.
- **E2 (the verifier chart).** Uses A from `gen43_trackb.mv` (read-only, its own arithmetic) over Q(i)[θ]/(p). Used
  on all points, and for L3 (blocks, c), L3b and L5.
- **Three different operations, kept apart (review B4):**
  1. Field arithmetic in Q(i)[θ]/(p). Every element is stored as a pair (real part, imaginary part), each a
     polynomial in θ reduced mod p.
  2. Exact zero tests: an element is zero iff **both** parts reduce to 0 mod p. For c this means Re cⱼ = 0 and
     Im cⱼ = 0 for every j.
  3. Real-root isolation (AEval) is applied only to real polynomials in θ (g, d₀ and p) whose coefficients are
     verified to be rational. It never applies to complex expressions. No imaginary part is ever dropped.
- **Point validation (review B3; split into two paths after review round 2).** Each point carries a kind,
  CROSSING or CONTROL, fixed when the point is generated from §3 and never changed later. The kind decides which
  path runs before any rank is computed.

  *Path C: crossing points* (anchors, grid, mirror points, R1–R2):
  - C1. p is irreducible over Q and p(θ) = 0 for the isolated root, which is the only root of p in its interval
    (Sturm count = 1).
  - C2. g(w, θ, τ) ≡ 0 mod p, using the **certified B20 polynomial**, identified by its hash.
  - C3. d₀(w, θ) ≢ 0 mod p.
  - C4. The (w, τ, p, interval) passed to the matrix construction is the same object, compared by its hash, as the
    validated one.
  - C5. For E1, the substituted (m, λ, q, ξ) reproduce (w, θ, τ) exactly. For R1–R2, the rotated ξ is the
    rotation of the validated ξ′(τ), checked exactly.

  *Path N: negative controls:*
  - N1. θ_N is rational, represented by p(x) = x − θ_N. Its "interval" is the single point [θ_N, θ_N].
  - N2. g(w, θ_N, τ) ≠ 0 exactly, using the same certified B20 polynomial (by its hash). A control with g = 0 is a
    runner fault: STOP.
  - N3. d₀(w, θ_N) ≠ 0 exactly.
  - N4. As C4. N5. As C5 (E1 runs on controls only if they are in its fixed set; they are not, so in practice N5
    does not arise).

  A point that fails its own path is never computed. It is reported with the failed check. A CROSSING point run
  through path N, or a CONTROL point run through path C, is a runner fault. Mutant M13 plants this mix-up.
- **Shared-model limitation (review B10).** E1 and E2 are computationally independent: different code, arithmetic
  and kernel bases. They are **not** model-independent. Both rest on the same mathematical definition of P and L
  (the paper's reduced symbol), the same coordinate ordering and the same sign conventions. PB = BT shows internal
  consistency; it cannot show that P was transcribed correctly from the physics. The paper-1/paper-2 audit trail
  (B03, C23c and the frozen RESTRICTED_SYMBOL_PROOF) is the only model-level check, and it is cited, not redone.
  Every EXACT-X claim carries the sentence: "two independent exact computational implementations agree on the
  same stated mathematical model".
- **E3 (NUM, mpmath 60 digits).** The six smallest singular values of T − (r + δ)I at
  δ = 10⁻¹⁰, 10⁻¹⁵, 10⁻²⁰, with the scaling read as in paper 2 C7 (δ² for a J₂ block, δ for a J₁ block). Corroboration only.
- **Agreement.** E1 and E2 must agree exactly on every point both run. A disagreement means STOP and investigate. It
  is never resolved by preference.
- **Budget.** The pilot run is by Claude in the sandbox. Sam then re-runs everything on the 9900X. Per-point
  timeout: 30 min for E1 and 10 min for E2. Timed-out points are reported as INCONCLUSIVE (time), with their count.
  L5 gets at most 6 h of wall time on the 9900X; past that it is INCONCLUSIVE.
- **Order of work after GO:**
  1. Write the C26 runner (E1, E2, E3 and the mutants).
  2. Mutants 13/13 and the synthetic Jordan tests.
  3. Anchors and controls.
  4. Grid.
  5. L5.
  6. The results record.
  7. Review with the planted-bug copy.

  The C26 runner becomes the "crossing sweep" mode of gen43_sweep.py, so the code is not duplicated.
- **Reporting.** Jordan types are reported only at the points checked, with their exact data (w, τ, p, interval).
  No statement is extrapolated beyond L5's curve and the grid without the label HYP.
- **Not in scope:** other values of m, b₁ or b₂; the quotient roots ±π′|ξ| (outside ker L); the chart edge
  |τ| = 1 and the half-plane ξ₄ = 0, ξ₃ < 0 (L4); a Jordan classification at −r (X9 gives data only); the full 16×16
  operator; points with d₀ = 0; anything analytic (H6–H10). The old Run.py bracketing ideas may be used to speed up NUM screening in
  gen43_sweep.py. They are never evidence.

## 7. Deliverables of the C26 step (after GO)

| File | Content |
|---|---|
| `GEN43_P3_C26_RUNNER_<stamp>.zip` | code, mutant tests, SHA256SUMS, run logs |
| `GEN43_P3_C26_RESULTS_RECORD_<stamp>.md` | every point, its exact data, ranks, type, c, the engines used, labels |
| `GEN43_P3_C26_L3_PROOF_<stamp>.md` | the coupling lemma, line by line |
| review kit | blind-derivation comparison, attack-checklist answers, calibration copy (key PRIVATE) |

## 8. Changes from v1 (0640) to v2

| Review item | Change in v2 | Where |
|---|---|---|
| 1. LB = 0, rank B = 12, PB = BT | all three checked exactly, plus rank L = 4 and asserted dimensions | §6 E1 |
| 2. L3 hypotheses sufficient, not necessary | stated as "hypotheses of L3 (sufficient)"; (a) still checked at every point although it follows from B08 + B09 | §2 L3 |
| 3. Classification only at +r | scope paragraph; −r computed as data only (X9); M12 | §0, §4, §5 |
| 4. Deterministic negative controls | exact rule with floor, step and fallback; fixed root and cell ordering | §3 |
| 5. M7–M12 and synthetic Jordan tests | added; 12/12 required; 7 synthetic cases × 3 draws | §5 |
| 6. Shared-model limitation of E1/E2 | stated; the EXACT-X wording is fixed | §5 labels, §6 |
| 7. Reproduction vs prediction | three evidence tiers; X3 reported by tier | §3, §4 |
| 8. X6 transformation | the explicit B14 similarity at the same +r, verified exactly; mirror points no longer claimed as symmetry | §1, §2 L4, §4 X6 |
| 9. EXACT-GEN definition and resultant completeness | definition fixed; completeness rule for identically vanishing resultants and degenerate choices | §2 L5, §5 labels |
| A3/B4 conjugation | ℓ defined as a row vector; plain products only; Re and Im zero tests; real-root isolation kept separate | §2 L3, §6 |

Also changed:
- **From the blind derivation:**
  - L3 hypothesis (a) follows from B08 + B09, and is still checked.
  - The double-root rule is added as L3b, with consistency check X8; at the witness it must give N_D = 0 and
    rank K = 2.
- **From the Perplexity checks:**
  - corrected and confirmed citations;
  - "L₇" replaced by "the operator of Abalos's Theorem 7";
  - the Arnold genericity counts marked as context only.
- **Found by Claude while making fix 8:**
  - B15 is a (μ, ε) sign symmetry and does not cover τ → −τ, so v1's "parity control" claim was wrong. τ = −1/5
    points are now computed directly, with no symmetry claim.
  - L4 now states a second gap (ξ₄ = 0, ξ₃ < 0).

Unchanged on purpose (review F): L3's formulation, the coupling row c, the fixed grid, every-real-root, full rank
sequences, separate treatment of multiple roots, exact arithmetic, the stop rules, and the scope exclusions.

## 9. Changes from v2 (0728) to v3

Round-2 review (ChatGPT, 2026-12-01). Items 1–3 and 5–9 are DONE; a, b and c are DONE. Verdict: NO-GO, with one
operational blocker.

| Review point | Change in v3 | Where |
|---|---|---|
| The negative controls (g ≠ 0 by design) could not pass the checklist item "g ≡ 0 mod p at every point" | Validation is split into **path C** (crossing points, unchanged checks) and **path N** (controls: rational θ_N, p = x − θ_N, g ≠ 0 and d₀ ≠ 0 exactly, no g ≡ 0 requirement). Each point carries a fixed kind; using the wrong path is a runner fault; mutant **M13** plants the swap | §6, §5 |
| The negative-control search might not terminate if g or d₀ is identically zero in θ for a cell | An exact zero-polynomial check runs first: if either is identically zero, the cell's control is **UNAVAILABLE** and no search runs. A cap of k ≤ 10 000 guards against runner faults (INCONCLUSIVE if reached) | §3 |
| Caution: "confirmed" literature | Reworded to "present in the text", with a sentence saying "checked" means bibliographic/textual only | §5 item 5 |

Nothing else changed. The mutant count is now 13/13.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
