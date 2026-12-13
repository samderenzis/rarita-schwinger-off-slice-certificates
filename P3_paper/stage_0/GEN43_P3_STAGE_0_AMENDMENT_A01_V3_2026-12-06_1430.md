# GEN43 Paper 3, Stage 0: proposed Amendment A-0-1, version 3 (before the official run)

- **Recorded:** v1 2026-12-06, about 14:00 CT; v2 about 14:20 CT (adds parts E and F and corrects the counts in A);
  **v3 about 14:30 CT** (ChatGPT's review of v2: ACCEPT WITH CHANGES, R17 and R18 only; both applied, plus its 4 optional
  suggestions). v1 and v2 are kept unedited. By Claude (builder). Proposed to the pre-registration v4
  (GEN43_P3_STAGE_0_PREREGISTRATION_2026-12-06_1325.md), which was accepted by ChatGPT round 4 and authorised by the owner
  at 13:22 CT.
- **Status:** PROPOSED. It needs a ChatGPT check and the owner's ratification before the affected steps run (v4 §13).
- **What has run so far:** only development runs, to build the code.
  - No step of the official run has started.
  - Development used only a **non-frozen** parameter point (b₂ = 2/5, m² = 823/142944, μ = 3/20), plus the paper's
    witness slice for the known answers K1 and K9. Both K1 and K9 were reproduced exactly by route N.
  - These runs will be listed as D-0-2 in the results record.
- **Why:** while building, three points came up that v4 does not settle precisely. Rather than decide them silently, they
  are fixed here before the run.

## A. Scope of "stored typed points" (v4 §5 item 2, I8, G0-c)

**Finding.** The frozen records hold typed points in two formats.

| Format | Where | Count |
|---|---|---|
| (i) **rational τ, θ a root of a stated polynomial p with an isolating interval**, which is the format v4 §5 says N reads ("point, defining polynomial, isolating interval") | C26 grid (all 5 couplings are frozen S1 couplings) | 127 |
| | S1 rational candidates (36 grid couplings and the witness) | 82 |
| | S2 rational candidates at the 8 COMPLETE points | 32 |
| | b₂ = 1 pointwise roots | 32 |
| | B0 chain points | 4 |
| | **total** | **277** (the exact count and digest are fixed by the stored-point step; v1 said 267, having missed the 10 at the witness's own S1 job) |
| (ii) **m_Q ≥ 2 records**: τ is a root of an irreducible factor of degree 4 or 20, given by its coefficients and τ-intervals. θ is **not stored**; the frozen record says only "quadratic" or "repeated" over Q(τ). Their ranks were computed by the frozen L5 engine on E2's object over that tower | S1 and S2 | 59 records |

**Proposed.**
- I8 and G0-c apply to every format-(i) point (277).
- Format-(ii) records are listed, with their count and digest, but are **not re-ranked** in Stage 0. The reasons:
  - they lack the coordinates N is pre-registered to read;
  - E1 has no exact route at algebraic τ, so G0-c there would be NOT TESTABLE by construction;
  - re-running the frozen L5 tower for E2 would cost roughly a full S1/S2 job per point.
- The format-(ii) types stay as in the frozen records, and **AGREE does not cover them**. The results record says so in
  its scope statement and claims table.

**Alternative, if the reviewer prefers it.** N could compute its own rank sequences at the format-(ii) records:
- N derives θ itself over Q(i)(τ₀), from g_N and ∂_xQ̂_N at x = r;
- the result is compared with the stored E2 ranks, reported as I8-ext;
- E1 is not run there (NOT TESTABLE);
- this adds roughly an hour of build time.

## B. Where the mutants are evaluated (v4 §7)

v4 does not say at which frozen points the mutants' ray-mode invariants are computed.

**Proposed.**
- General-mode checks (I1 general, I2, I3, I3′, F, S9, K checks) are run for every mutant.
- Ray-mode invariants (I1 per point, I4, I5, I6) are run for the mutants **at the witness point only** (b₂ = 1/3,
  m² = 823/142944, w = 823/47648). This applies to Z1, Z2, Z3, Z5 and Z8.
- Z6 (the E2 shift) runs at the witness point.
- Z7 (the digest tamper) runs once.

The expected verdicts of §7 are unchanged. Each is a statement about the invariant, and it is tested where the invariant
is computed.

## C. How the characteristic polynomials are computed (disclosure; no change to any invariant)

v4 §3 says χ_full is computed "by fraction-free elimination". A direct 16×16 fraction-free elimination in (x, θ, τ) took
214 s at the development point, which would not fit the budget for N, N′ and E1 at 46 points. Both methods below give
the same polynomial exactly. Neither changes what is compared.

1. **Bipartite reduction.** Where the matrix's non-zero pattern is bipartite with equal parts (checked exactly at run
   time; true for N's representation), P = [[0, B], [C, 0]] after a symmetric permutation. Then
   det(x d₀ − d₀P) = det(y d₀² − (d₀C)(d₀B)) with y = x², an exact identity. The 8×8 determinant is then taken by
   fraction-free elimination. At the development point this gave the identical polynomial: 2673 terms, degrees (16, 64,
   32), in 28 s. Exact equality with the direct 16×16 elimination was checked: `EQUAL True`.
2. **Exact interpolation in θ.** Where the pattern is not bipartite (N′, and possibly E1's representation):
   - the determinant is computed by fraction-free elimination at the integer nodes θ = 0, 1, …, D;
   - D is a **rigorous** degree bound: the sum over rows of each row's maximum θ-degree;
   - the polynomial is reconstructed by exact Newton interpolation over Q(i)[x, τ].

   A degree bound plus D + 1 distinct nodes determines the polynomial uniquely. This is the same argument ChatGPT's R2
   required, here applied to one route's own polynomial, with that route's own bound.

**Polynomial-entry condition (R17).**
- **Coefficient ring.** For every route the matrix entries lie in Q(i)[x, θ, τ]:
  - N and N′: d₀P is built by exact polynomial operations, with every division exact and checked;
  - E1: `e1` raises "d0*P not polynomial" otherwise;
  - E2: the verifier divides exactly by δ.
- **No θ-dependent denominators.** The entries have none: the code's polynomial type has no denominators, and the
  interpolation routine refuses any other type.
- **Degree bound.** The row-sum degree bound D is computed from these polynomial entries.
- **Failure.** Failure to establish polynomiality is an **EXACT-ARITHMETIC FAILURE**, never a successful
  interpolation.

**Recorded for each polynomial (optional suggestions 2 and 3).**
- The method actually used.
- For the bipartite reduction, the index partition (parts A and B) that gives the block form.
- For interpolation, the bound D.

## E. K5 for N′ in a non-unitary basis (found in development)

**What happened.** v4 §5 says K5 (L L† = 3|ξ|²I₄) does not depend on the representation. That is true only for
**unitary** changes of representation. N′'s U is not unitary (det U = −6 + 17i), so in N′'s basis L L† ≠ 3|ξ|²I₄. In
development, N′ "failed" K5 for this reason alone, which under v4 would be a STOP.

**Proposed.** For N′, K5 is checked in its covariant form.
- With S = I₄ ⊗ U, N′'s L is L′ = U L S⁻¹, so L′ (S S†) L′† = U L L† U† = 3|ξ|² U U†.
- N′ checks L′ (S S†) L′† = 3|ξ|² U U† exactly, with ξ symbolic. This holds in development.
- For N and for the inequivalent representation, whose Γ matrices are related to the paper's by unitary maps, K5 stays
  as written.
- The rank statement I2 (rank L = 4) is basis-invariant and is unaffected.

## F. K8 is the paper's statement on the Pauli slice (found in development)

**What happened.** v4's K8 row reads "λ → −λ with q → −q: S, det S⁰, P, L unchanged (paper §2.2)". In development it was
first implemented with q **free**, as an independent variable, and it failed: S⁰ contains the combination
(⅓·m·√6λ − q)·b₁, which changes sign under that flip unless q = λ√(2/3)m. The paper's statement (§2.2, "under λ → −λ
the charge q changes sign with it") is made **on the Pauli slice**, where q is tied to λ.

**Proposed.** K8 is checked as the paper states it.
- Set q = λ√(2/3)m (in N's variables, q = lt·m/3).
- Then flip λ → −λ, so q follows.
- Check that S^ρ, det S⁰, P and L are unchanged, with m, λ, b₁, b₂, π′ and ξ symbolic. This holds in development.
- The off-slice flip with q free is not a statement of the paper and is not checked.

## D. Precedence (R18) and what is not changed

**A-0-1 v3 supersedes the following v4 provisions.**

| v4 provision | Superseded by |
|---|---|
| **§5 item 2 and §6 (I8), and G0-c in §4** | Part A: 277 format-(i) points; 59 format-(ii) records listed, not re-ranked, excluded from AGREE. This supersedes any broader reading of "every stored typed point" |
| **§7** | Part B: mutants' ray-mode invariants are evaluated at the witness point only, and reported as **witness-point tests**, not tests over all 46 points |
| **§3** ("by fraction-free elimination") | Part C: the permitted exact determinant methods and the polynomial-entry condition |
| **§5, K5** | Part E: the covariant form for N′ only |
| **§5, K8** | Part F: the statement on the Pauli slice |

**All other v4 provisions remain unchanged.** That includes the question, the invariants and their pass rules, K1–K4,
K6, K7 and K9, the mutant definitions and expected verdicts, the stop rules, the outcomes, the AGREE scope (apart from
part A) and the budget.

**For the results record (optional suggestions 1 and 4).**
- The 277-point list digest and the 59-record list digest are reported.
- Development results (D-0-2) are kept separate from the official run and are not official Stage 0 results.
- The claims table keeps the 59 excluded records visible, and does not imply that all 336 records received rank-sequence
  validation.
