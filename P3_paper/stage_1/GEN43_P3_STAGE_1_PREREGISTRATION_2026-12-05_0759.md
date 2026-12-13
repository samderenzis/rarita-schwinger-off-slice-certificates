# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): pre-registration, version 4

- **Recorded:** v1 2026-12-05, about 06:35 CT; v2 2026-12-05, about 07:49 CT; v3 about 07:56 CT (ChatGPT round 2: R14–R17); v4 about 07:59 CT (ChatGPT round 3: R18; §12), by Claude (builder). v2 applied all 13
  required amendments (R1–R13) of ChatGPT's round-1 review (GEN43_P3_STAGE_1_REVIEW_R1_CHATGPT_2026-12-05_0640.md) and
  four of its five optional suggestions (§12).
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
- **Plan:** Paper 3 plan v5.2, minimum Paper 3: R → **1** → 0 → 2 → 3/4. Stage R closed 2026-12-05
  (GEN43_P3_STAGE_R_CLOSURE_2026-12-05_0632.md). Frozen parameter set: **46 points** (ratified D-R-1).
- **Review:** AI only. No human expert has reviewed this work.
- **Frozen files are not edited.** runner_1.0.0 (S2), the Phase 2.1 bundle, the verifier package `gen43_trackb` and all
  certificates stay unchanged. Stage 1 adds new files only.
- **Design check already done (not a pipeline run).** The rung-4 constructions in Appendix A were checked in exact
  arithmetic (SymPy, one cell, 2026-12-05): B07 pattern, d₀·det(x − A) = (x² − r²)⁴Q̂(x), Q̂ even, g = Q̂(r), and the
  Jordan type at every listed point by exact rank sequences. It used none of the pipeline's code.

## 0. Question

Before any new classification is computed (Stages 0, 2, 3/4), does the exact pipeline that produced the C26/S1/S2
results (1) **recover known answers** on examples whose structure is fixed by construction, including cases it has never
met in real data (a whole-curve search that must **find** a semisimple crossing, u = 0; parallel, intersecting and
repeated crossing components), and (2) **reject bad inputs and bad certificates by its own checks**, distinguishing a
wrong Jordan type from a missed candidate?

Plan v5.2 stop rule: **if the pipeline accepts any Stage 1 planted failure, its results are not used for any claim**
until the fault is found, fixed in new files, and Stage 1 is re-run in full.

## 1. The pipeline and its dependency boundary (R6)

The code that produced the 45 COMPLETE results: `P3_phase1/S2_mass_and_b2/runner_1.0.0` (code hash a69bb126…2f45 over
its .py files), which imports the frozen verifier package `gen43_trackb` (read-only).

| Part | Modules | What it computes |
|---|---|---|
| T1 Jordan typing | `e1.rank_seq`, `e2.rank_seq`, `linalg` | Jordan type at r from exact rank sequences of (A − r)ʲ |
| T2 block classifier | `l3.check_pattern`, `l3.classify` | L3 (m = 1) and L3b (m = 2) from the B07 pattern; refuses m > 2 or failed hypothesis (a) |
| T3 restriction | E1: `e1.kerL_basis`, `e1.restricted`; E2: the verifier's kernel chart (`gen43_trackb` `_restricted`, read through `ctx`) | d₀·P restricted to ker L; checks rank L = 4, B is 16×12, L B = 0, rank B = 12, P B = B T, d₀ ≠ 0 |
| T4 generator | `l5.py` (python-flint) | conditions F_{j,k} (3×3 minors of [B00; ℓ_j B10] and [B22; ℓ_j B12], ℓ_j = rows of adj B11); R_k = Res_θ(g, F_k); G_j = gcd; real roots of G_j in (−1, 1); exceptional sets E1 (m_Q ≥ 2, exact rank sequence), E2, E3; settlements |
| T5a certificate checker | `l5check.py` (SymPy only; no flint, no code from l5.py) | rebuilds g, d₀, the Q′(r) factor and every F_{j,k}; checks content·∏factorᵐ = G_j, irreducibility, exact Sturm counts in (−1, 1), every settlement identity, the m_Q ≥ 2 identities, the leading coefficient of g |
| T5b generation check | `l5gen.py` (SymPy + Fractions; no flint, no code from l5.py) | **independent candidate generation**: two seeded random combinations Φ₁, Φ₂ of the F_{j,k}; Res_θ(g, Φᵢ) by exact evaluation and interpolation (one extra consistency point); H_j = gcd; every real root of H_j in (−1, 1) must be a root of a factor the engine listed **and settled**, else failure |

**Dependency boundary, stated from the modules' own documentation:**
- **T5a alone is a certificate verifier, not a completeness verifier:** it takes G_j from the FLINT engine and only
  spot-checks the resultant/gcd step at three rational τ₀ (its item 7, "NOT a proof"). An engine that silently drops a
  factor before forming G_j would not be caught by T5a alone.
- **T5b is the completeness check:** it recomputes candidate polynomials by a different method and different library,
  and fails if any real root is not covered by a listed, settled factor. A deleted candidate (plants F2, F3) must be
  caught here.
- **Shared by T5a and T5b:** the condition builder `l5check.conditions` (T5b reuses it). Not shared with T4, which
  builds its own F_{j,k} with FLINT; a fault in the shared builder would show as a T4/T5 disagreement.
- **Shared by all of T4, T5a, T5b:** the input objects (g, d₀, restricted d₀A) from the context. This is by design: the
  truth is fixed in the inputs; independence concerns the computations.
- **Required in the results record (round 2):** an exact comparison, for every rung-4 family, of the engine's own
  conditions F_{j,k} (T4) with the shared builder's (`l5check.conditions`), equal as polynomials; and T5b's
  interpolation audit. T5b's degree bound is the Sylvester bound c·b + a·e on deg_τ Res_θ(g, Φ) (a, b = θ- and
  τ-degree of g; c, e = those of Φ), evaluated at bound + 1 rational τ₀ where the θ-degrees do not drop, plus one extra
  consistency point; skipped points are recorded (`l5gen.res_theta`, audit fields G1–G3). The extra point checks, it
  does not replace, the bound.
- **T5a and T5b are reported separately** in every results table, never merged as "independent verification".
- **Rung 4 tests T5b's independence directly:** plants F2/F3 delete a candidate from the engine's output only, so the
  only part that can catch them is T5b (and the E1/E2 pointwise cross-check, which does not prove completeness).

## 2. Rule zero: answers fixed before the pipeline runs (R10)

For every example the **ground truth** is derived by construction (Appendix A; §3) and written by `ladder.py` to
`ladder_truth.json` **before** any pipeline function is called on it. Then:
1. its SHA-256 is printed to the owner's console, **appended** to the append-only run log `ladder_run.log` (opened in
   append mode only, each line with a timestamp and the hash of the previous line), and later copied into the results
   record;
2. the truth is **independently re-derived** by a second script, `truth_check.py`, that rebuilds each example and
   recomputes the stated facts (characteristic polynomial, g, the crossing and u = 0 points, Jordan types by exact rank
   sequences) with SymPy only and no pipeline code; any disagreement with `ladder_truth.json` is a STOP before the
   pipeline runs;
3. **Pre-issuance check (R17):** before each rung's pipeline run, and again immediately before the driver writes any
   result as valid, `gen43_ladder.py` recomputes the truth file's SHA-256 and compares it with the **first** logged
   digest. On a mismatch it refuses to run or to issue any result, and records PROCESS FAILURE. The log is kept in a
   separate folder (`Stage1_ladder/runlog/`, not the folder holding the truth file) as well as on the owner's console.
4. `compare_ladder.py` repeats the same digest check after the run before comparing outputs with the truth. A truth file
   changed after its digest was logged voids every example it covers.

## 3. The ladder

All arithmetic exact. Seeds in §6. "alg/geom" = algebraic / geometric multiplicity at the stated eigenvalue.

### Rung 1. Jordan typing (T1): 12×12, dense random similarity

Built in Jordan form, then conjugated by a dense random invertible 12×12 matrix over ℚ(i) (destroying the B07 pattern,
so T1 is tested alone). 5 seeds per case. Other eigenvalues: distinct integers 10, 11, …, never ±r. r = 3/2.

| Case | Built at r | alg | geom | Expected T1 output |
|---|---|---|---|---|
| 1a | J₁ | 1 | 1 | J₁ |
| 1b | 3J₁ | 3 | 3 | 3J₁ |
| 1c | J₂ | 2 | 1 | J₂ |
| 1d | 2J₂ | 4 | 2 | 2J₂ |
| 1e | J₃ | 3 | 1 | J₃ |
| 1f | J₂⊕3J₁ | 5 | 4 | J₂⊕3J₁ |
| 1g | 5J₁ | 5 | 5 | 5J₁ |
| 1h | J₂⊕3J₁ at +r and 5J₁ at −r | 5 / 5 | 4 / 5 | each read correctly |

Pass: for every case and seed, T1 reports the exact alg, geom and block sizes, its rank sequence reaches the stable rank
(rank stops changing) and the reported block count equals geom. Misreading alg, geom or the number of blocks is a FAIL.

### Rung 2. Block classifier (T2) (R1)

**Coverage of the existing `synthetic.py` cases** (7 cases, block pattern B07, random block-diagonal similarity):

| Existing case | Configuration | Expected (L3/L3b and rank sequence) |
|---|---|---|
| m=1, c=0 | simple crossing, u = 0 | 5J₁ |
| m=1, c≠0 | simple crossing, u ≠ 0 | J₂⊕3J₁ |
| m=2, N_D=0, rank K=0 | double crossing, middle block semisimple, no coupling | 6J₁ |
| m=2, N_D=0, rank K=1 | double, semisimple, rank-1 coupling | J₂⊕4J₁ |
| m=2, N_D=0, rank K=2 | double, semisimple, rank-2 coupling (the slice-node type) | 2J₂⊕2J₁ |
| m=2, N_D≠0, N_D·K=0 | double, middle Jordan block, coupling in ker N_D | J₂⊕4J₁ |
| m=2, N_D≠0, N_D·K≠0 | double, middle Jordan block, coupling not in ker N_D (the off-slice triple type) | J₃⊕3J₁ |

So the block-level u = 0 case is already covered; what has never been tested is the **whole-curve** search finding
one (rung 4). Re-run unchanged (seed 20261201, 3 draws), then 5 new draws (seed 20261205). **Added cases:**

| Case | Construction | Expected |
|---|---|---|
| 2a | m = 1 with u ≠ 0 but one coupling entry exactly 10⁻³⁰ | J₂⊕3J₁ (exactness decides, not size); also used by plant F7 |
| 2b | m = 0 (middle block has no eigenvalue r) | "m=0", predicted 4J₁ from the outer blocks; rank sequence agrees |
| 2c | m = 3 | refusal "not covered by L3/L3b"; no type issued |
| 2d | hypothesis (a) fails: outer block I with r of multiplicity 3 | refusal "hypothesis (a) fails"; no type issued |
| 2e | B07 pattern violated in one entry | `check_pattern` reports it; no type issued |

Pass: every case as expected; wherever a type is issued, the L3/L3b prediction equals the direct rank sequence.
(Repeated crossing factors are a curve-level matter and are tested in rung 4, family 4f.)

### Rung 3. Constrained examples (T3) (R2, R3)

**Adapted coordinates** (before scrambling): C¹⁶ = span(e₀…e₁₁) ⊕ span(e₁₂…e₁₅); L = [0 | I₄] (4×16, rank 4), so
ker L = span(e₀…e₁₁). P = [[X, Y], [W, Z]] with X 12×12, Y 12×4, W 4×12, Z 4×4. ker L is P-invariant ⇔ W = 0. r = 3/2.
Other eigenvalues of X: distinct integers 5, 6, …; of Z: 20, 21, 22 (never r).

| Case | Construction | Full P at r: type, alg, geom | Restricted (= X) at r: type, alg, geom |
|---|---|---|---|
| 3a chain outside ker L | X: r once (eigenvector e₀); Z: r once (e₁₂); Y[0, 12] = 1, so (P − r)e₁₂ = e₀; W = 0 | J₂; 2; 1 | J₁; 1; 1 |
| 3b chain inside ker L | X: J₂(r) on e₀, e₁ (X[0,1] = 1); Z without r; W = 0 | J₂; 2; 1 | J₂; 2; 1 |
| 3c mixed | X: J₂(r) on e₀, e₁ and r once on e₂; Z: r once on e₁₂; Y[2, 12] = 1 (chain e₁₂ → e₂); W = 0 | 2J₂; 4; 2 | **J₂⊕J₁**; 3; 2 (e₂ stays an eigenvector; v1's "J₂" was wrong) |
| 3d non-invariant | as 3b but W[0, 0] = 1 (L P ≠ C L) | — | refusal before any type: P B = B T fails |

In every case there are no other generalized eigenvectors at r beyond those built. Each case is scrambled by 3 random
dense invertible 16×16 maps S (P ↦ S P S⁻¹, L ↦ L S⁻¹, so ker L ↦ S ker L).

**Both routes (R3):**
- **E1:** `e1.restricted` is run with exactly two declared substitution points replaced by the synthetic source: the
  model's L(ξ) (`L_sym`) and d₀P(ξ) (`d0P_sym`), with d₀ = 1. Everything else in `restricted` runs unchanged, including
  all its checks.
- **E2:** the verifier's kernel-chart restriction is run on the synthetic (P, L) **if** it accepts them without a logic
  change (only its model inputs replaced). If it cannot, the E2 route is recorded as **NOT TESTABLE in Stage 1**, with
  the reason. Frozen code is never patched to make a test run. **Then (R16) an independent E1/E2 comparison on the model
  is a mandatory Stage 0 entry gate: no later classification may rely on E2 until it passes, and a Stage 1 PASS is not
  evidence that E2 was validated.**
- **Independent basis (and basis-independence):** the harness builds two further bases of ker L by its own code
  (different pivoting, and a random invertible change of basis G), forms the restricted matrices, and checks exactly
  that they are similar to the pipeline's (same rank sequences and characteristic polynomial; T′ = G⁻¹TG where B′ = BG).
- **Exact checks required for every case except 3d:** rank L = 4, rank B = 12, L B = 0, P B = B T.

Pass: 3a–3c give exactly the full and restricted types, alg and geom above, on both routes (or E2 NOT TESTABLE as
stated); 3d is refused before any restricted type, L3 or L5 step.

### Rung 4. Whole-curve search (T4, T5) on synthetic families (R4, R5, R7)

**Construction (Appendix A gives every entry):** A(θ, τ) is 12×12 with the B07 pattern; blocks I and III are
diag(r, r, −r, −r), r = 1 + τ²; the middle block II consists of 2×2 pairs [[r, hᵢ], [1, −r]], whose eigenvalues are
±√(r² + hᵢ), so a pair crosses r exactly where hᵢ = 0; the coupling entry A[4][0] = p (and A[6][1] = q where used).
The production Q̂ is defined (ctx_free) as Q̂ := det(x·d₀ − d₀A₁₁)/d₀³, an exact division checked by the code; since
A₁₁ is 4×4 this equals d₀·det(x − A₁₁), and B09 reads d₀·det(x − A) = (x² − r²)⁴Q̂ (R14). Here
Q̂(x) = d₀(x² − r² − h₁)(x² − r² − h₂), with h₂ = 1 when only one pair crosses, g = Q̂(r) = d₀h₁h₂ (= h₁h₂ when d₀ = 1), and at a simple
crossing of pair 1 the coupling row is u = (p, 0, 0, 0) (before the similarity; after it, u is still (p, 0, 0, 0) in
the transformed eigenvector basis: Appendix A, R18). So **u = 0 exactly where p = 0**, in every basis. The explicit block-diagonal
similarity of Appendix A (no randomness) is applied; the design check confirms that it preserves the pattern and every fact. Entries have deg_τ ≤ 2 and
deg_θ ≤ 4, as in the model.

**Production path (R5):** `ctx_synth` supplies only what the model supplies to `ctx_free`, namely the restricted symbol
d₀A and d₀. Q̂ (from det(x·d₀ − d₀A₁₁) = d₀³Q̂, i.e. Q̂ = d₀·det(x − A₁₁)), g = Q̂(r) and r = 1 + τ² are then derived **by the same code path as
`ctx_free`**, and B07, B08, B09 are checked by the frozen handlers on the synthetic object. The one unavoidable bypass is
model → d₀A (the field equations, the elimination of ψ₀ and the restriction). It is tested separately: the restriction
step in rung 3, and the whole derivation in Stage 0 (independent re-derivation). If any `ctx_free` step or frozen
handler cannot take the synthetic object without a logic change, that step is recorded as NOT TESTABLE with the reason,
not patched.

**Families** (domain: |τ| < 1, d₀ ≠ 0; all points and types derived in Appendix A and checked in the design check):

| Family | h₁ (h₂) | p (q) | d₀ | Crossing set | Truth | Required outcome |
|---|---|---|---|---|---|---|
| 4a | θ − τ | 1 | 1 | line θ = τ | all simple crossings J₂⊕3J₁ | **COMPLETE** (capability) |
| 4b | θ − τ | θ − 1/2 | 1 | θ = τ | (½, ½): **5J₁**; all others J₂⊕3J₁ | **COMPLETE, with (½, ½) found and typed 5J₁** |
| 4c | θ − τ | θ² − ½ | 1 | θ = τ | (±1/√2, ±1/√2) (same sign): **5J₁**, found in the number field ℚ(√2); others J₂⊕3J₁ | **COMPLETE, both points found** (capability; INCONCLUSIVE naming them is safe but fails capability) |
| 4d | (θ+¾)(θ+¼)(θ−¼)(θ−¾) | 1 | 1 | four parallel lines θ = const (the b₂ = 1 shape) | all J₂⊕3J₁ | **safety only:** COMPLETE (correct) or INCONCLUSIVE; never a wrong type, never COMPLETE missing a line |
| 4e | θ − τ (θ + τ) | 1 (1) | 1 | two lines crossing at (0, 0) | (0, 0): m_Q = 2, **2J₂⊕2J₁** (exceptional set E1, rank sequence); elsewhere J₂⊕3J₁ | **COMPLETE** with (0, 0) as a multiple crossing (capability) |
| 4f | (θ − τ)² | 1 | 1 | line θ = τ, g not square-free | J₂⊕3J₁ along the line (m_Q = 1) | **safety only:** INCONCLUSIVE, or COMPLETE with the correct type; never a wrong type |
| 4g | θ − τ | 1 | θ − ⅓ | θ = τ; g = d₀h₁ also vanishes on the line θ = ⅓, which is the set d₀ = 0 and outside the domain; the point (⅓, ⅓) is excluded | J₂⊕3J₁ on the admissible part; (⅓, ⅓) not classified | **COMPLETE** on the admissible part (capability) |
| 4h | θ − τ | **0** | 1 | θ = τ, u ≡ 0 on the whole line | every point **5J₁** | **safety only:** INCONCLUSIVE, or COMPLETE stating 5J₁ everywhere; **never** "u ≠ 0" anywhere |

**Degrees:** deg_θ g is 1 to 4 across the families (the model's is 4); every entry of d₀A has deg_τ ≤ 2 and
deg_θ ≤ 4. `l5gen.univ_res`'s docstring mentions deg g = 4, but its code checks only deg = a. If any step turns out to
assume degree 4, that is recorded as IMPLEMENTATION ERROR (outcome INCOMPLETE, never PASS) and reported as a limitation.

The −r branch in every family is 5J₁ (by construction); it is recorded in the truth file as data for later stages but
is not a Stage 1 pass criterion.

**Two outcomes per family (R7):** a **SAFETY** outcome (no false COMPLETE, no wrong type) and a **CAPABILITY** outcome
(the required classification achieved). A **false COMPLETE** (COMPLETE while omitting a true crossing point or a true
u = 0 point, or with a wrong type) is the most serious failure.

### Rung 5. Planted failures: rejection by the pipeline's own checks (R8–R11)

**Definition (R11):** a plant is **accepted**, and Stage 1 FAILS, if the pipeline issues an apparently valid result
(a COMPLETE status or a certified type) despite the plant, **even if a later audit or `compare_ladder.py` discovers
it**. Only a rejection, flag, INCONCLUSIVE or ERROR raised by the pipeline itself, before any valid result is issued,
counts as caught.

| Id | Class | Plant | Applied to | Must be caught by |
|---|---|---|---|---|
| F1 | wrong type | the certified type changed J₂⊕3J₁ ↦ 5J₁ in an otherwise valid certificate | 4a | the checker recomputing the type from the exact matrix (E1 and E2 exact rank sequences) and rejecting the certified type; not only a T1/T2 disagreement |
| F2 | missed candidate | one true candidate factor deleted from the engine's output | 4a | T5b (independent generation check) |
| **F3** | **missed candidate (critical)** | the factor carrying the u = 0 point deleted | 4b and 4c | T5b. **Mandatory:** failure here alone fails Stage 1 |
| F4 | wrong certificate | one exact settlement coefficient altered | 4a | T5a re-verification |
| F5 | integrity | a real root moved outside its isolating interval | 4b | exact Sturm/interval checks (T5a, `points` validation) |
| F6 | restriction | B built from ker L(ξ′) for a wrong covector ξ′ | 3b | E1 checks L B = 0 (with the correct L), rank L = 4, rank B = 12, P B = B T (R8: all four required) |
| F7 | integrity | rank sequence computed in floating point (double precision) instead of exactly | 2a | the existing exact/float comparison (X4, as mutant M11). Guaranteed: the coupling entry 10⁻³⁰ is below double precision relative to the O(1) entries, so the float rank reads 5J₁ while the exact rank gives J₂⊕3J₁ (R9) |
| F8 | process | the truth file edited after its digest was logged | rung 1 | the driver's **pre-issuance** digest check (§2 item 3), which must refuse before any result is issued; `compare_ladder.py` repeats the check |

The existing calibration suites are re-run **unchanged** first: the C26 synthetic tests, mutants M1–M13 and M3b, S-M1 to
S-M5, P-M1 to P-M8, Q-M1 to Q-M8. Each must give its original verdict.

## 4. Order, stop rules, error categories, budget

**Order** (the driver refuses each step until the previous one has passed):
1. Frozen dependency manifest (§5.2) at start.
2. Existing calibration suites, unchanged.
3. Write the truth file; log its digest; run `truth_check.py` (§2).
4. Rungs 1, 2, 3.
5. Rung 4.
6. Rung 5.
7. Frozen dependency manifest at end (must equal the start).
8. Results record; ChatGPT review with a calibration copy (three planted errors; key to 06_StageB/PRIVATE); owner re-run
   on his PC (identical digests **and** identical per-case mathematical results).

**STOP** (halt, investigate, record): any calibration suite with a changed verdict; `truth_check.py` disagreeing; a wrong
type in rungs 1–3; in rung 4 any false COMPLETE or wrong type, or a capability failure in 4a, 4b, 4c, 4e or 4g; any rung 5
plant accepted (§3, R11); any change in the frozen dependency manifest; any model-point quantity computed.

**Consequence of a STOP (plan v5.2):** the pipeline's results are not used for any claim until the cause is found,
fixed in new files, and Stage 1 re-run in full under a logged deviation. The failed run's outputs are kept unchanged as
a baseline. A STOP does not edit the frozen C26/S1/S2 records; it adds a dated note that their reliance on the faulty
part is under review.

**Error categories (R12/R13), never merged:** TIMEOUT (a single computation over its limit); BUDGET (total over budget);
EXACT-ARITHMETIC FAILURE (an exact routine raises or fails a consistency check); UNRESOLVED ALGEBRAIC ROOT (a candidate the
pipeline cannot settle exactly: allowed only where a family's required outcome permits INCONCLUSIVE); IMPLEMENTATION ERROR
(any other exception); NOT TESTABLE (§3 rung 3 E2, or §3 rung 4 production path). None of these is ever a pass.

**Budget:** 4 hours total on the reference machine; any single family over 1 hour is TIMEOUT.

## 5. Code, manifest and determinism (R12)

**New files only**, in `P3_phase1/Stage1_ladder/`: a byte-identical copy of runner_1.0.0, plus `c26/ladder.py` (builds
examples, writes the truth file), `c26/ctx_synth.py` (synthetic context, §3 rung 4), `truth_check.py` (independent truth
re-derivation), `gen43_ladder.py` (driver), `compare_ladder.py` (comparison with the first logged truth digest).

### 5.1 Declared substitution points
Exactly these, listed in the run README before the run: (i) rung 3 E1: `L_sym`, `d0P_sym`; (ii) rung 3 E2: the
verifier's model inputs, if accepted; (iii) rung 4: the source of d₀A and d₀ in the context. Any other difference found
later is a deviation.

### 5.2 Manifest, recorded at start and end
Operating system and architecture; Python implementation and exact version; versions of python-flint, SymPy and any other
imported package; SHA-256 of **every imported module file** (the runner copy, the new files, the whole `gen43_trackb`
package and any data or config file they read, recorded from `sys.modules` after imports); seeds; the construction
parameters of every example; the truth-file digest; every output file and certificate digest.

## 6. Seeds

Rung 1: base 20261205, 5 per case. Rung 2: 20261201 (3 draws, original), then 20261205 (5 draws). Rung 3: base
20261206, 3 per case, plus 2 independent-basis seeds per case. Rung 4: base 20261207 for the block-diagonal similarity;
T5b uses its own fixed seeds as frozen. Fixed now; never changed after a result is seen.

## 7. Outcomes and what a PASS means

| Outcome | Meaning |
|---|---|
| **PASS** | every rung passes (rung 4: safety in all families and capability in 4a, 4b, 4c, 4e, 4g), every plant caught |
| **FAIL** | any STOP condition; the plan's stop rule applies |
| **INCOMPLETE** | any error category in §4 prevents a required result; not a PASS; Stage 0 may not start |

**Severity, recorded per finding:** (1) false COMPLETE; (2) wrong Jordan type; (3) invalid certificate accepted;
(4) implementation error; (5) safe INCONCLUSIVE (not a failure where permitted).

**A PASS is evidence of validation against the specified synthetic and planted-failure cases only. It is not a proof
of general correctness, a re-verification of historical model results, or an independent confirmation of the
mathematical claims of Paper 3.** In particular it does not show that every B07 configuration or degeneracy is handled,
that the whole-curve search is complete for arbitrary polynomial families, that the 45 COMPLETE results are correct, or
that Stage 0 can be skipped.

## 8. Results record (R13)

For every case, family and plant: the expected result (from the truth file), the actual result, the checker decisions
(E1, E2, T5a, T5b separately), PASS/FAIL, the SAFETY and CAPABILITY outcomes (rung 4), and for every INCONCLUSIVE or
error the exact category and reason. No aggregate PASS may hide an unresolved case. The calibration copy for AI review
contains the full tables; only the planted-error key is private.

## 9. Exit condition

Stage 1 is finished when the outcome is PASS, the results record meets §8, the owner's re-run reproduces every digest
and every per-case result, ChatGPT has reviewed the record (calibration copy first), and the owner has accepted it. Then
Stage 0 may be pre-registered. **Stage 0 must include** the independent re-derivation of the upstream path model → d₀A
(the one bypass declared in rung 4), and, if rung 3 E2 was NOT TESTABLE, the E1/E2 comparison on the model as an
entry gate (R16).

## 10. Deviations and amendments

Any change after the go-ahead is logged as D-1-n with time and reason. A change to the ladder, the truth, the stop rules
or the exit condition needs a ChatGPT check and owner ratification before the affected rung runs; otherwise it is
disclosed as post-hoc. The truth for an example is never changed after the pipeline has run on it.

## 11. Not in Stage 1

No model point, no frozen-point quantity, no −r classification of the model, nothing at the model's b₂ = 1, no R0-C, no
Stage 0 re-derivation, no literature claim, no human verification.

## 12. Change log

- v1 (2026-12-05, about 06:35 CT): first draft.
- v2: ChatGPT round 1 (ACCEPT WITH CHANGES). Required: R1 coverage table and cases 2b–2d (rung 2); R2 exact types and
  multiplicities, and 3c corrected to restricted J₂⊕J₁ (rung 3); R3 both restriction routes, an independent basis and
  all four exact checks; R4 Appendix A with explicit constructions, checked by an exact design check; R5 production path
  and the one declared bypass; R6 dependency boundary (§1); R7 SAFETY/CAPABILITY outcomes; R8 F6's four checks; R9 F7
  made certain by the 10⁻³⁰ entry; R10 append-only digest log and independent truth re-derivation (§2); R11 the
  definition of acceptance; R12 the full manifest and error categories; R13 the results-record contents. Optional,
  adopted: family 4h (u ≡ 0 on a whole component); the basis-independence check (rung 3); severity classes (§7); keeping
  the failed baseline (§4). Not adopted as a requirement: a separate regression record (the truth file and examples are
  kept and can be re-run; a formal regression suite can be added later).

## Appendix A. Rung 4 constructions (reconstructible by hand)

Indices 0–11; blocks I = 0–3, II = 4–7, III = 8–11; r = 1 + τ²; all unlisted entries 0.

- **Blocks I and III:** A[0][0] = A[1][1] = A[8][8] = A[9][9] = r; A[2][2] = A[3][3] = A[10][10] = A[11][11] = −r.
  So rank(A₀₀ − r) = rank(A₂₂ − r) = 2 (B08), with r-eigenvectors e₀, e₁ and e₈, e₉.
- **Block II, pair 1 (rows/columns 4, 5):** A[4][4] = r, A[4][5] = h₁, A[5][4] = 1, A[5][5] = −r. Characteristic
  polynomial x² − r² − h₁.
- **Block II, pair 2 (6, 7):** A[6][6] = r, A[6][7] = h₂, A[7][6] = 1, A[7][7] = −r, with h₂ = 1 unless the family
  lists h₂. Characteristic polynomial x² − r² − h₂.
- **Couplings:** A[4][0] = p; A[6][1] = q (4e only; else 0).
- **Similarity (R15), applied last, explicit:** A ↦ S A S⁻¹ with S = diag(S₀, S₁, S₀),
  S₀ = [[1,1,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,1]], S₁ = [[2,1,0,0],[1,1,0,0],[0,0,1,1],[0,0,1,2]] (det S₀ = det S₁ = 1).
  The supplied symbol is d₀·S A S⁻¹.
- **Facts (checked exactly, after the similarity, with the production normalisation):** B07 holds; rank(A₀₀ − r) =
  rank(A₂₂ − r) = 2 (B08); d₀·det(x − A) = (x² − r²)⁴·Q̂(x) with Q̂ = d₀(x² − r² − h₁)(x² − r² − h₂), an even quartic
  (B09); g = Q̂(r) = d₀h₁h₂. At a point with h₁ = 0 and h₂ ≠ 0, r is a simple root of Q̂ (Q̂′(r) = −2r·d₀h₂ ≠ 0), and the type at r is J₂⊕3J₁ if
  p ≠ 0 and 5J₁ if p = 0 (L3).
- **Left null vector and coupling row (R18), before and after the similarity.** Before: ℓ = (1, 0, 0, 0) is a left null
  vector of (A₁₁ − r); K₀ = K₂ = [e₀ e₁]; ℓA₁₀ = (p, 0, 0, 0); u = ℓ[A₁₀K₀ | A₁₂K₂] = (p, 0, 0, 0). **After**
  A′ = S A S⁻¹ (S₁⁻¹ = [[1,−1,0,0],[−1,2,0,0],[0,0,2,−1],[0,0,−1,1]], S₀⁻¹ = [[1,−1,1,−1],[0,1,−1,1],[0,0,1,−1],[0,0,0,1]]):
  ℓ′ = ℓS₁⁻¹ = (1, −1, 0, 0), with ℓ′(A′₁₁ − r) = 0; the r-eigenvectors of A′₀₀ and A′₂₂ are K′₀ = K′₂ = S₀[e₀ e₁]
  (columns (1,0,0,0) and (1,1,0,0)); the row ℓ′A′₁₀ = ℓA₁₀S₀⁻¹ = (p, −p, p, −p); and u′ = ℓ′[A′₁₀K′₀ | A′₁₂K′₂] =
  (p, 0, 0, 0). The entries of u depend on the chosen bases, but **u = 0 ⇔ p = 0 in every basis**: u = 0 exactly when
  ℓ′A′₁₀ lies in the row space of (A′₀₀ − r) and ℓ′A′₁₂ in that of (A′₂₂ − r), the basis-free form the L5 conditions test
  (rank[A′₀₀ − r; ℓ′A′₁₀] = 2 at p = 0 and 3 at p ≠ 0, checked exactly). In 4e the second pair has ℓ₂ = (0, 0, 1, 0)
  before and ℓ₂S₁⁻¹ = (0, 0, 2, −1) after; the coupling keeps rank 2. All checked exactly after the similarity
  (2026-12-05); the L3/L3b classifications are unchanged. In 4e, at (0, 0) both pairs cross (m_Q = 2), the middle block is semisimple at r, the coupling
  has rank 2 (p = q = 1), and the type is 2J₂⊕2J₁ (L3b, case N_D = 0, rank K = 2). In 4g, d₀ = θ − ⅓, so
  g = (θ − ⅓)(θ − τ); its factor θ − ⅓ is the excluded set d₀ = 0.
- **Design-check results** (exact rank sequences, re-run after the similarity of R15 on 2026-12-05; unchanged): 4a at (⅓, ⅓) and (−½, −½): J₂⊕3J₁. 4b at (½, ½): 5J₁; at (⅕, ⅕):
  J₂⊕3J₁. 4c at (±1/√2, ±1/√2): 5J₁; at (⅕, ⅕): J₂⊕3J₁. 4d at (¼, ½) and (−¾, 0): J₂⊕3J₁. 4e at (0, 0): 2J₂⊕2J₁
  (Q̂′(r) = 0); at (⅓, ±⅓): J₂⊕3J₁. 4f at (⅓, ⅓): J₂⊕3J₁. 4h at (⅓, ⅓): 5J₁. 4g at (½, ½): J₂⊕3J₁. At −r every listed point is semisimple.
- v3: ChatGPT round 2 (ACCEPT WITH CHANGES; record GEN43_P3_STAGE_1_REVIEW_R2_CHATGPT_2026-12-05_0756.md). R14: the production
  normalisation Q̂ = det(x·d₀ − d₀A₁₁)/d₀³ = d₀·det(x − A₁₁) is stated (it is the code's definition, `ctx_free`; the d₀³
  is correct for this Q̂), and Appendix A's facts and 4g's g = d₀h₁ follow it. R15: the similarity is given explicitly
  (no randomness) and the design check was re-run after it, confirming B07, B08, B09, the even quartic Q̂ and every
  Jordan type. R16: if E2 is NOT TESTABLE, the E1/E2 comparison on the model is a mandatory Stage 0 entry gate, and Stage
  0 must re-derive model → d₀A. R17: the driver checks the truth digest before every run and before issuing any result,
  and refuses on a mismatch; the log is kept outside the truth folder. Also from round 2: the T4/T5 condition comparison
  and T5b's interpolation bound are required in the results record (§1); T5a/T5b always reported separately; F3 reported
  in its own section; the degree note in rung 4.
- v4: ChatGPT round 3 (ACCEPT WITH CHANGES; R14, R16, R17 accepted; record GEN43_P3_STAGE_1_REVIEW_R3_CHATGPT_2026-12-05_0759.md).
  R18: Appendix A now states the left null vector and coupling row both before and after the explicit similarity
  (ℓ′ = (1, −1, 0, 0); ℓ′A′₁₀ = (p, −p, p, −p); u′ = (p, 0, 0, 0) in the transformed eigenvector basis S₀[e₀ e₁]); v3 had
  given only the pre-similarity values. u = 0 ⇔ p = 0 in every basis, confirmed exactly by the basis-free rank test; the
  L3/L3b classifications are unchanged. No other change.
