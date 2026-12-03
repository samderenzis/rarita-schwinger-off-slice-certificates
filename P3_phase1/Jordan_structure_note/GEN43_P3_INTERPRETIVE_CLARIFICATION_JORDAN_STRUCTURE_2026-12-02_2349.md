# GEN43 Paper 3: interpretive clarification of the Jordan structure (C26, S1, S2), version 6

- **Recorded:** all on 2026-12-02, by clock time (CT): v1 about 23:20; v2 about 23:31 (round 1 fixes); v3 about 23:35
  (round 2 fixes); v4 about 23:38 (round 3 bookkeeping fixes); v5 23:47 (one label correction); v6 23:49 (one
  lead-in wording fix). The file names of
  v2–v4 (stamped 2340, 2350 and 2026-12-03_0000) ran ahead of the clock; they only order the versions. v5's file name
  uses the clock time. Change logs at the end. By Claude (builder). Draft for AI review (ChatGPT and Perplexity). It is not to be published until both reviewers give an
  ACCEPT and the owner authorises publication.
- **Owner decision (2026-12-02, about 23:05 CT):** keep the accepted records C26, S1 and S2 unchanged, and add this
  separate, dated note. It will be published with S2. The C26, S1 and S2 folders in the repository will point to it.
  Those pointers are README links only; the frozen records themselves are not edited.
- **What this note does:** it explains *why* the Jordan types reported in C26, S1 and S2 occur. It also states
  exactly which part is a general algebraic consequence and which part is the model-specific finding.
- **What this note does not do:**
  - It changes no accepted result, label or scope.
  - It adds no new computation.
  - Everything below either restates the lemmas L3/L3b and the L5 logic (GEN43_P3_C26_L3_PROOF_2026-12-01_0914.md)
    or reads results that are already recorded.
- **Review:** AI only. No human expert has reviewed this work. AI agreement is not human review.

## 0. Notation (for readers new to the project)

The full definitions are in the C26 pre-registration (GEN43_P3_C26_PREREGISTRATION_2026-12-01_0734.md).
- **P** is the 16×16 principal symbol of the charged Rarita–Schwinger system in the stated background. **L** is the
  constraint map, and **ker L** is the constraint subspace (12-dimensional). P maps ker L into itself.
- **A** is the 12×12 matrix of P on ker L: the *restricted* principal symbol. Its entries are exact (in Q(i), after
  multiplying by d₀).
- **d₀ = det S⁰** is a polynomial denominator. Points with d₀ = 0 are excluded throughout.
- The covector is parametrised by **τ** (the ray chart, |τ| < 1) and by **ε**, the distance off the slice. The slice
  is ε = 0. Write **θ = μ·ε**.
- **μ** is the coupling (μ² = **w**). In S1, the "37 couplings" are 37 values of μ. In S2, w = 3m².
- **b₁, b₂** and **m²** are background parameters; S2 varies b₂ and m². b₂ = 1 is the equal-sphere case.
- **r > 0** is the positive light-cone root, the eigenvalue analysed here. A "crossing" is a point where an eigenvalue
  of the middle block meets r.
- **The crossing curve** at one parameter point (fixed w, b₂, m²) is the set g(θ, τ) = 0, where g = Q̂(r) (defined
  below). "The whole curve" always means this curve within the domain d₀ ≠ 0, |τ| < 1, at that one parameter point.
- **c (without subscript)** is the model's coupling coefficient. Every result here is at the paper's value
  c = −1/3. The inter-block coupling row in lemma L3 is called **u** in this note (see §1), to avoid a clash.

## 1. The general mechanism (an algebraic consequence)

**Hypotheses.** The following hold at every point of the crossing curve in the domain d₀ ≠ 0, |τ| < 1, not only at
the points where a Jordan type is reported:
- **(H1) block structure (B07):** A = [[A₀₀, 0, 0], [A₁₀, A₁₁, A₁₂], [0, 0, A₂₂]], with three 4×4 diagonal blocks
  I, II and III;
- **(H2) rank bound (B08):** rank(A₀₀ − r) ≤ 2 and rank(A₂₂ − r) ≤ 2 on the light cone;
- **(H3) factorisation (B09):** det(x − A) ∝ (x² − r²)⁴ · Q̂(x), with Q̂ ∝ det(x − A₁₁);
- **(H4)** d₀ ≠ 0 and r > 0 (so r and −r are distinct).

H1–H3 are exact polynomial identities in (θ, τ) at each parameter point, not conditions checked point by point. They
come from the certificates repository (B07–B09, identities in the chart, used for C26 and S1) and were re-certified
exactly at each S2 point ("structure SAME"). H4 holds throughout the domain: d₀ ≠ 0 by definition of the domain, and
r > 0 at every real τ (r = 1 + τ², S1 record §2). So Lemma 0 and L3 apply at every simple crossing on the curve, which
is what the whole-curve reading of L5 needs.

**Lemma 0.** Under H1–H4, r is an eigenvalue of A₀₀ and of A₂₂ with algebraic multiplicity exactly 2 in each, and it
is semisimple in each. So each outer block has two independent eigenvectors at r, and together the outer blocks
contribute four dimensions at r. **These four do not automatically give four independent eigenvectors of the full
matrix A.** Whether they do is decided by how the middle block couples to them, which is exactly what L3 and L3b
describe.

**Lemma L3 (simple crossing, m_Q = 1).** Here m_Q is the multiplicity of r as a root of Q̂. At a crossing,
Q̂(r) = 0, so r is also an eigenvalue of the middle block A₁₁. "Simple" means it is a simple eigenvalue there. Then r
has algebraic multiplicity 2 + 2 + 1 = 5 in A. Let:
- K₀ and K₂ be bases of ker(A₀₀ − r) and ker(A₂₂ − r);
- ℓ be the left null vector of A₁₁ − r;
- **u** = ℓ[A₁₀K₀ | A₁₂K₂], a 1×4 row. (In the proof file this row is called c. The AI reviewers called it u. This
  note uses u throughout, so that c means only the model coefficient.)

Then, with H1–H4 holding at the point:
- **u ≠ 0 ⟺ J₂⊕3J₁.** The geometric multiplicity is 4, so the eigenvalue is defective, with one 2×2 Jordan block.
- **u = 0 ⟺ 5J₁.** The eigenvalue is semisimple.
- Whether u ≠ 0 does not depend on the choice of bases (the L3 proof, step 6, "Invariance").

So, given the certified block structure, J₂⊕3J₁ at a simple crossing is exactly the statement "the coupling u between
the light-cone eigenspaces of the outer blocks and the crossing mode of the middle block is non-zero". That part is a
general algebraic consequence. It is **not** a theorem that every characteristic crossing, in every model, must be
defective: when u = 0 the crossing is semisimple.

**Lemma L3b (double crossing, m_Q = 2).** r is then a double eigenvalue of A₁₁. Write:
- N_D for the nilpotent part of A₁₁ − r on its r-primary subspace (N_D ≠ 0 means the middle block **itself** has a
  2×2 Jordan block at r);
- K for the coupling from the outer blocks' light-cone eigenspaces into that subspace.

The type follows from N_D, rank K and N_D K. The five cases are:

| Case | Type |
|---|---|
| N_D = 0, rank K = 0 | 6J₁ |
| N_D = 0, rank K = 1 | J₂⊕4J₁ |
| N_D = 0, rank K = 2 | **2J₂⊕2J₁** |
| N_D ≠ 0, N_D K = 0 | J₂⊕4J₁ |
| N_D ≠ 0, N_D K ≠ 0 | **J₃⊕3J₁** |

- 2J₂⊕2J₁ comes from coupling alone (rank K = 2, with no Jordan block inside the middle block).
- J₃⊕3J₁ needs **both** a Jordan block inside the middle block (N_D ≠ 0) **and** a coupling that reaches it
  (N_D K ≠ 0).
- **Why the fourth row (N_D ≠ 0, N_D K = 0) is always J₂⊕4J₁.** The r-primary subspace V of the middle block has
  dimension 2. A non-zero nilpotent map on a 2-dimensional space has rank 1, and its kernel equals its image:
  ker N_D = im N_D. N_D K = 0 means im K ⊆ ker N_D = im N_D. So im N_D + im K = im N_D, which has dimension 1, so
  rank N = 1. Also rank N² = rank(N_D K) = 0: the middle row of N² is
  N_D(K_U x₀ + K_W x₂) + N_D² x₁, and N_D² = 0 because N_D is nilpotent on a 2-dimensional space. That is one block of size 2 and four of size 1. No extra condition on
  the model is needed. (A case with im K outside im N_D would have N_D K ≠ 0, so it belongs to the fifth row.) The C26
  synthetic tests exercised all five rows with known answers: 15/15 on the five L3b rows (3 draws each, as
  in the L3 proof file), within the 21/21 synthetic Jordan tests of the C26 results record (the other 6 test m_Q = 1
  with u = 0 and u ≠ 0).
- **The reported multiple-crossing types do not rest on this table alone.** At every multiple crossing reported, the
  type was established by the exact rank sequence of (A − r)ʲ (for example [12, 8, 7, 6, 6] for J₃⊕3J₁ in C26). The
  L3b classification agreed with it, and NUM corroboration agreed too.

**Labels.** L3 and L3b are **DERIVED**, reviewed by AI only (a blind derivation and ChatGPT rounds 1–3 for C26; both
reviewers again in round 1 of this note). The code also checks them against direct rank computations at every point
(C26 X4, and the synthetic tests of all five L3b branches).

## 2. The model-specific finding (what the computations establish)

The model-specific content is that **these couplings did not vanish where we looked**. All of it is at the paper's
model coefficient c = −1/3, at +r only, and on the stated model.

**Simple crossings (L5).** At each point listed below, the L5 elimination shows that there is **no** simple crossing
with u = 0 anywhere on the real crossing curve (d₀ ≠ 0, |τ| < 1) at that parameter point. Equivalently, by L3, every
simple crossing on that curve is J₂⊕3J₁. Labels as currently stated in the records (for C26, as set by Addendum A):
- **C26:** at the witness coupling (μ² = 823/47648, b₂ = 1/3) only. Label **EXACT-GEN**: candidate completeness
  independently confirmed by two exact implementations using different methods, and settlement certificates
  independently verified (EXACT-X on the same stated mathematical model). This is the label set by C26 Addendum A
  (GEN43_P3_C26_ADDENDUM_A_2026-12-01_0949.md, ChatGPT verdict 2026-12-01 10:00 CT, owner re-run of runner 1.3.0),
  which added an independent SymPy candidate generation. The frozen results record v1.2 carries the earlier,
  qualified label; the addendum did not edit it. At C26's four other couplings, only the grid points were classified
  (they were later covered by S1).
- **S1:** at each of the 37 sampled couplings μ (all COMPLETE). Label **EXACT-GEN**, as defined in the S1 record.
- **S2:** at each of the 8 COMPLETE points (b₂, m²), with w = 3m². Label **EXACT-GEN**, as defined in the S2 record.

**Multiple crossings (m_Q ≥ 2).** Wherever they were found:
- the slice points (ε = 0) are 2J₂⊕2J₁, the N_D = 0, rank K = 2 case of L3b;
- the off-slice points are J₃⊕3J₁, the N_D ≠ 0, N_D K ≠ 0 case.
No other L3b case and no m_Q ≥ 3 point occurred at any multiple crossing found. Their existence varies: in S1 the
off-slice points are absent for μ ≤ 0.122 and the slice node exists only for 0.128 ≤ μ ≤ 0.162; in S2 the off-slice
points are absent at b₂ = 1/2 and 2/3.

**Not covered:**
- b₂ = 1 (INCONCLUSIVE in S2): there, J₂⊕3J₁ (so u ≠ 0) was seen only at the 32 pointwise roots, not on the whole
  curve;
- any point between grid points;
- any coupling, mass or background not computed;
- **the eigenvalue −r.** This note concerns +r only. C26 recorded (X9, data only) that the ranks at −r equal those at
  +r at its 127 grid points. S1, S2 and the L5 elimination did not analyse −r. No claim is made about −r;
- **other values of the model coefficient c.** S3 found that the divergence identity C26's method relies on does not
  exist in the frozen form at its 8 new grid values of c (NOT APPLICABLE there). S3's statement about all
  c ≠ −1/3 is an observation outside its registered claims. S3 did not show whether the Jordan structure changes at
  other c;
- the exact-arithmetic pipeline itself. The AI reviews of this note covered the reasoning, not the code's number-field
  rank and gcd computations, which rest on the exact pipeline, the independent SymPy checker and the owner re-runs.

**How to read the accepted records.** An accepted record may say that "every simple crossing is J₂⊕3J₁" at a point.
That statement is unchanged and stays correct. This note adds an equivalent reading of it: *at that parameter point,
at +r, with H1–H4 certified, the inter-block coupling u is non-zero at every simple crossing (m_Q = 1) on the whole
real crossing curve (d₀ ≠ 0, |τ| < 1); by L3 that is the same statement.* The equivalence holds only at simple
crossings. The results, labels and scope of those records are unchanged.

## 3. What follows, and what does not

- **What standard theory says.** Strong hyperbolicity of a first-order system requires its principal symbol to be
  diagonalisable, with uniformly bounded eigenvector bases, in every direction. A non-trivial Jordan block in that
  symbol therefore rules out strong hyperbolicity for the system whose symbol it is (see, for example, Sarbach and Tiglio, *Living Rev. Relativ.* 15, 9 (2012),
  arXiv:1203.6443).
- **What that means here, and what it does not.**
  - The Jordan blocks found are in the **restricted** principal symbol A = P on ker L, at +r. That is a statement
    about the constrained subspace, not about the unconstrained 16×16 system, and not about every formulation of the
    equations.
  - Whether non-diagonalisability of A implies failure of strong hyperbolicity (or of well-posedness) for the
    constrained evolution is the subject of the paper's Theorem 4.4 (a constrained necessity lemma with its own
    hypotheses), which the paper states on the slice. Its extension off the slice remains a **hypothesis (HYP)**,
    and no human has reviewed it.
  - **This note therefore makes no claim about strong hyperbolicity.** That matches the scope of C26, S1 and S2,
    which all state that they make no such claim.
  - The planned validation ladder (§4) includes controls that test the restriction step itself.
- **Does not follow, and is not claimed:**
  - well-posedness or ill-posedness of the full system;
  - any rate of growth (that depends on the eigenvector-norm behaviour near crossings and on the lower-order terms;
    neither has been computed);
  - signal speeds or causality (as in all project records: characteristic speeds are not treated as signal speeds,
    and no causality claim is made);
  - physical viability;
  - that this structure is general to spin-3/2 theories;
  - novelty. An AI literature check (Perplexity, recorded in GEN43_P3_C26_PERPLEXITY_ANSWER_2026-12-01_0723.md,
    item 4) found no independent published work on the Jordan structure of the charged massive Rarita–Schwinger
    symbol. Its verdict was NOT FOUND. That is "not found", not "does not exist", and it was not an exhaustive
    search.

## 4. Questions this opens (planned future stages; owner decision of 2026-12-02)

These are planned, not yet pre-registered. Each will be a separate, pre-registered stage, run only with the owner's
authorisation:
- **Validation ladder:** controls with known answers, including planted cases where the restriction to ker L removes
  or keeps a Jordan block.
- **Light-cone-side check:** on which side of r the crossing eigenvalue lies on either side of the curve. It will be
  reported as a characteristic fact only.
- **Porrati–Rahman comparison:** whether a model claimed to be well behaved has u = 0, or no such crossings.
- **Growth:** how strongly diagonalisability fails near a crossing.
- **The u = 0 search:** whether some parameters make u vanish along the whole curve, which would give semisimple
  crossings.

## 5. Where this note applies

It is to be linked from the C26, S1 and S2 folders of the certificates repository (P3_phase1/C26,
P3_phase1/S1_sweep and the S2 folder, whose name is fixed when S2 is published). Sources:
- GEN43_P3_C26_L3_PROOF_2026-12-01_0914.md (L3, L3b, the L5 logic);
- GEN43_P3_C26_ADDENDUM_A_2026-12-01_0949.md (C26's current L5 label);
- GEN43_P3_C26_PREREGISTRATION_2026-12-01_0734.md (notation);
- the C26, S1 and S2 results records (GEN43_P3_C26_RESULTS_RECORD_2026-12-01_0932.md,
  GEN43_P3_SWEEP_RESULTS_RECORD_2026-12-01_1355.md, GEN43_P3_S2_RESULTS_RECORD_2026-12-02_2244.md);
- S3's results record, GEN43_P3_S3_RESULTS_RECORD_2026-12-02_1828.md (the scope in c).

## Change log v1 → v2 (review round 1)

Round 1 verdicts: ChatGPT **ACCEPT WITH MINOR CLARIFICATIONS** (3 points, A–C); Perplexity **ACCEPT, with four small
wording fixes** (1–4). The builder's own check found further points (B-1 to B-5). No result, label or scope changed.

| # | Change | Raised by | Where |
|---|---|---|---|
| 1 | The L3 coupling row is renamed u (it was c), so that c means only the model coefficient; "couplings" for μ values is explained | Perplexity 1; builder B-1 | §0, §1, §2, §4 |
| 2 | Strong hyperbolicity: the Jordan blocks are in the restricted symbol on ker L; the link to the constrained evolution is Theorem 4.4 (HYP off the slice); the note makes no strong-hyperbolicity claim, matching C26/S1/S2; the validation ladder tests the restriction step | ChatGPT B; Perplexity 3; builder B-2 | §3 |
| 3 | "r always carries a 4-dimensional block of eigenvectors" replaced: the outer blocks contribute four dimensions, which need not all survive as eigenvectors of A | ChatGPT A | §1, Lemma 0 |
| 4 | The equivalence u ≠ 0 ⟺ J₂⊕3J₁ is restated as holding only at simple crossings with H1–H4 certified; "Corrected reading" renamed "How to read the accepted records", which says the records stay correct | Perplexity 2; builder B-3 | §1, §2 |
| 5 | The eigenvalue −r: stated as not analysed (C26 X9 data only at its grid points) | Perplexity 4 | §2 |
| 6 | S3 scope: "at its 8 new grid values", with the all-c statement marked as an observation, as in the S3 record | builder B-4 | §2 |
| 7 | Labels restored: C26 EXACT-GEN (qualified, full wording; corrected in v5, item 19); S1 and S2 EXACT-GEN; L3/L3b DERIVED (AI-reviewed) | builder B-5 | §1, §2 |
| 8 | L3b: J₃⊕3J₁ needs a Jordan block inside the middle block as well as coupling; the full five-case table is given | builder | §1 |
| 9 | Notation section added; "registered" in §4 changed to "planned, not yet pre-registered"; repository pointers described as README links only | builder | §0, §4, header |
| 10 | The reviews' scope stated: they covered the reasoning, not the exact-arithmetic pipeline | Perplexity (minor points) | §2 |
| — | Kept as is, at both reviewers' recommendation: the separation from C26/S1/S2, the limitations, the novelty wording | ChatGPT C; Perplexity | — |

## Change log v2 → v3 (review round 2)

Round 2 verdicts: Perplexity **ACCEPT** (all four round-1 fixes DONE; criteria 1–5 MET; three optional points).
ChatGPT **ACCEPT WITH FIXES** (A–C DONE; criteria 1–5 MET; §3 to be kept as written; one L3b point). No result,
label or scope changed.

| # | Change | Raised by | Where |
|---|---|---|---|
| 11 | L3b fourth row (N_D ≠ 0, N_D K = 0 ⟹ J₂⊕4J₁): the reason is now written out. ChatGPT's proposed counterexample has im K outside im N_D, which gives N_D K ≠ 0, so it falls in the fifth row (J₃⊕3J₁), not the fourth. For a non-zero nilpotent N_D on the 2-dimensional V, ker N_D = im N_D, so N_D K = 0 forces im K ⊆ im N_D and rank N = 1. Perplexity derived the same in round 1. The table is unchanged; no extra model condition is needed | ChatGPT (round 2, item 1) | §1, L3b |
| 12 | ChatGPT's items 2 and 3: the C26 synthetic tests exercised all five L3b rows (15/15, within 21/21; see item 17), and every reported multiple-crossing type was established by the exact rank sequence, with L3b agreeing | ChatGPT (round 2, items 2–3) | §1, L3b |
| 13 | H1–H3 are stated as exact polynomial identities at each parameter point, and H4 holds throughout the domain, so Lemma 0 and L3 apply along the whole curve, as the L5 reading needs | Perplexity (optional 1) | §1 |
| 14 | §3: "rules out strong hyperbolicity for the system whose symbol it is", removing the apparent tension with "no claim" | Perplexity (§3 tweak) | §3 |
| 15 | Literature check: now cites the record that exists in the archive (C26 Perplexity answer, item 4: NOT FOUND); the untraceable "three rounds, mostly abstracts, moderate confidence" wording is removed | Perplexity (optional 2) | §3 |
| 16 | "L3, step 6" now reads "the L3 proof, step 6, 'Invariance'" | Perplexity (nit) | §1 |

## Change log v3 → v4 (review round 3)

Round 3 verdicts: ChatGPT **ACCEPT** (it withdrew its round-2 counterexample: the example falls in the fifth L3b row,
not the fourth). Perplexity **ACCEPT**, with two bookkeeping points that it did not make conditions. No result, label
or scope changed.

| # | Change | Raised by | Where |
|---|---|---|---|
| 17 | Test counts reconciled: 15/15 on the five L3b rows (L3 proof file) is part of the 21/21 synthetic Jordan tests in the C26 results record (5 L3b rows plus m_Q = 1 with u = 0 and u ≠ 0, 3 draws each). Both figures were correct; the note now gives both | Perplexity (round 3) | §1, L3b; change log item 12 |
| 18 | The L3b fourth-row proof now says why rank N² = rank(N_D K): N_D² = 0 on the 2-dimensional V | Perplexity (round 3) | §1, L3b |
| — | Step label: the L3 proof file numbers its steps 1–6, and step 6 is "Invariance", so the item-16 reference stands | Perplexity (round 3, conditional) | — |

## Change log v4 → v5 (builder correction after acceptance)

Found by the builder on 2026-12-02 at about 23:45 CT while checking the GitHub repositories, after both reviewers had
accepted v4. No result, scope or other label changed.

| # | Change | Raised by | Where |
|---|---|---|---|
| 19 | C26's L5 label corrected. v2–v4 gave the qualified label from the frozen results record v1.2 ("single-engine resultant/gcd generation … spot-checked, not independently reproduced"). That label was superseded on 2026-12-01 by C26 Addendum A: a second, independent candidate generation (SymPy) made the label plain EXACT-GEN, the same wording as S1 and S2. The published certificates repository already shows EXACT-GEN (Addendum A). v4 therefore understated C26's label, which broke acceptance criterion 5 (labels preserved). v5 gives the current label and cites the addendum | builder | §2 |
| 20 | The "Recorded" line gives clock times; v2–v4's file-name stamps ran ahead of the clock | builder | header |

## Change log v5 → v6 (review round 5)

Round 5 verdicts: ChatGPT **ACCEPT** (item 19 correct and DONE). Perplexity **ACCEPT**, with one optional consistency
fix, applied here at the owner's instruction ("Apply", 2026-12-02 23:48 CT). No result, scope or label changed.

| # | Change | Raised by | Where |
|---|---|---|---|
| 21 | §2 lead-in: "Labels as in the accepted records" becomes "Labels as currently stated in the records (for C26, as set by Addendum A)", because C26's frozen record v1.2 still shows the earlier, qualified label | Perplexity (round 5) | §2 |

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
