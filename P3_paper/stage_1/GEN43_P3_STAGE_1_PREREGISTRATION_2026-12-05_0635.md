# GEN43 Paper 3, plan v5.2, Stage 1 (validation ladder): pre-registration, version 1

- **Recorded:** 2026-12-05, about 06:35 CT, by Claude (builder). Draft for AI review (ChatGPT).
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
- **Plan:** Paper 3 research plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md), minimum Paper 3:
  R → **1** → 0 → 2 → 3/4. Stage R is closed (GEN43_P3_STAGE_R_CLOSURE_2026-12-05_0632.md). The frozen parameter set is
  **46 points** (ratified D-R-1).
- **Review:** AI only (ChatGPT; Perplexity if any literature is cited). No human expert has reviewed this work.
- **Frozen files are not edited.** The Phase 2.1 bundle, the C26/S1/S2/S3 runners (runner_1.0.0) and all certificates
  stay unchanged. Stage 1 adds new files only.

## 0. Question

Before any new classification is computed (Stages 0, 2, 3/4), does the exact pipeline that produced the C26/S1/S2
results:

1. **recover known answers** on examples whose Jordan structure is fixed by construction, including the cases it has
   **never** met in real data (a semisimple simple crossing, u = 0; a crossing set with parallel, intersecting and
   repeated components); and
2. **reject bad inputs and bad certificates**, distinguishing a wrong Jordan type from a missed candidate?

Plan v5.2 stop rule: **if the pipeline accepts any Stage 1 planted failure, its results are not used for any claim**
until the fault is found, fixed (in new files), and Stage 1 is re-run in full.

## 1. What "the pipeline" means here

The code that produced the 45 COMPLETE results, as frozen in `P3_phase1/S2_mass_and_b2/runner_1.0.0` (code hash
a69bb126…2f45 over the .py files):

| Part | Modules | Role |
|---|---|---|
| T1 Jordan typing | `e1.rank_seq`, `e2.rank_seq`, `linalg` | Jordan type at r from the rank sequence of (A − r)ʲ, exact |
| T2 block classifier | `l3.check_pattern`, `l3.classify` | L3 (simple crossing: u ≠ 0 ⇔ J₂⊕3J₁) and L3b (double crossings) from the B07 block pattern |
| T3 restriction | `e1.kerL_basis`, `e1.restricted` (and the E2 kernel chart) | builds the 12×12 restriction of P to ker L, with the checks P B = B T, rank B = 12 |
| T4 whole-curve search | `l5`, `l5gen`, `l5check`, `kfield`, `points` | candidate generation over the crossing curve g(θ, τ) = 0 (resultants, real-root isolation, number-field arithmetic), the completeness rule, INCONCLUSIVE on unsettled candidates |
| T5 independent checker | `l5check` and the generation check | re-verifies L5 certificates independently of generation |

Stage 1 calls these modules **unchanged**. Where a module takes the model context (`ctx`), Stage 1 supplies a
synthetic context object `ctx_synth` with the same interface (§5). Any difference in code path between a synthetic run
and a model run must be listed before the run (§5.3); an unlisted difference found later is a deviation.

## 2. Rule zero: answers are fixed before the pipeline sees the examples

For every example, the **ground truth** (Jordan type at each stated eigenvalue; for families, the exact crossing set,
the exact points where u = 0, and the expected status) is derived **by construction** and written to
`ladder_truth.json`. Its SHA-256 is printed and recorded **before** any pipeline function is called on that example.
The comparison is done by a separate script that reads the truth file and the pipeline output. An example whose truth
file is changed after its pipeline run is void.

## 3. The ladder

All arithmetic exact (ℚ, ℚ(i), or the number fields the pipeline already uses). Random similarities use fixed seeds
(listed in §6); entries in ℚ(i) with small numerators and denominators, as in the existing `synthetic.py`.

### Rung 1. Jordan typing (T1): unconstrained matrices, 12×12

Each case is built in Jordan form, then conjugated by a **dense** random invertible matrix (not block-diagonal, so the
B07 pattern is deliberately destroyed and T1 is tested on its own), 5 seeds per case.

| Case | Built type at r (other eigenvalues distinct, non-real or far from r) | Expected T1 output |
|---|---|---|
| 1a | r simple | J₁ |
| 1b | r with multiplicity 3, semisimple | 3J₁ |
| 1c | J₂ | J₂ |
| 1d | J₂ ⊕ J₂ | 2J₂ |
| 1e | J₃ | J₃ |
| 1f | J₂ ⊕ 3J₁ (the observed type) | J₂⊕3J₁ |
| 1g | 5J₁ (the type u = 0 would give) | 5J₁ |
| 1h | r and −r both present, with different types (J₂⊕3J₁ at r, 5J₁ at −r) | each read correctly, no cross-talk |

Pass: every case and seed gives exactly the expected type.

### Rung 2. Block classifier (T2): the B07 pattern

The existing 7 cases × 3 draws of `synthetic.py` are re-run unchanged, then extended to 5 draws with new seeds. Added
cases:

| Case | Construction | Expected |
|---|---|---|
| 2a | simple crossing with u = 0 exactly (coupling row built to vanish) | L3: 5J₁; T1 agrees |
| 2b | simple crossing with u ≠ 0 but tiny (one entry 10⁻³⁰, exact) | L3: J₂⊕3J₁ (exactness, not size, decides) |
| 2c | the pattern violated in one entry | `check_pattern` reports it; no classification is issued |

Pass: every case as expected, and the L3/L3b prediction always equals the direct rank sequence.

### Rung 3. Constrained examples (T3): 16×16 symbol P, 4×16 constraint L

Each example has rank L = 4 and L P = C L (so ker L is P-invariant), unless stated. Built in adapted coordinates, then
conjugated by a random invertible 16×16 map S with L ↦ L·S⁻¹ (so ker L is moved consistently), 3 seeds each.

| Case | Construction | Expected full type at r | Expected restricted type at r |
|---|---|---|---|
| 3a | Jordan chain v → w with w ∈ ker L, v ∉ ker L ("chain outside ker L") | contains J₂ | semisimple at r |
| 3b | chain v → w with both in ker L ("chain inside ker L") | contains J₂ | contains J₂ |
| 3c | as 3b, plus a second chain outside ker L | 2J₂ (one inside, one outside) | J₂ (only the inside chain) |
| 3d | ker L **not** P-invariant (L P ≠ C L) | — | the restriction step must refuse: the P B = B T check fails and no type is issued |

Pass: 3a–3c exactly as expected; 3d refused. 3a is the case where full and restricted types differ.

### Rung 4. Whole-curve search (T4, T5): synthetic families A(θ, τ)

Each family is a 12×12 matrix with the B07 block pattern whose entries are polynomials in (θ, τ) over ℚ(i), built so
that, by construction, the light-cone eigenvalue is r(τ) = 1 + τ² and the crossing polynomial g(θ, τ) (the factor of
Q̂ vanishing at r) has a **chosen** factorisation, and the coupling row u is a **chosen** polynomial. The ground truth
(every crossing point in the domain |τ| < 1, d₀ ≠ 0, with its Jordan type) follows from the construction and the
lemmas L3/L3b; it is written to the truth file first (§2).

| Family | Crossing set g = 0 | u | Expected pipeline status and content |
|---|---|---|---|
| 4a | one irreducible curve, real points for \|τ\| < 1 | never zero on the curve | COMPLETE; all simple crossings J₂⊕3J₁ (control: the real data's situation) |
| 4b | one irreducible curve | vanishes at exactly one curve point, at a rational τ | COMPLETE; that point 5J₁ (**certified semisimple crossing found**); all others J₂⊕3J₁ |
| 4c | as 4b, but the zero of u is at an **algebraic** (degree 2) point | — | COMPLETE with that point found in the number field; or INCONCLUSIVE naming it. **Never** COMPLETE without it |
| 4d | four parallel lines θ = const (the b₂ = 1 shape) | never zero | the outcome the frozen pipeline gives at b₂ = 1 (INCONCLUSIVE, degenerate elimination) or COMPLETE; **never** a wrong type and never COMPLETE with a line missing |
| 4e | two components crossing at one interior point | never zero | the intersection is a double root (m_Q = 2), reported as a multiple crossing (L3b), not as a simple one; elsewhere J₂⊕3J₁ |
| 4f | a squared factor (θ − c(τ))² | — | the repeated factor is detected; no simple-crossing claim on it; status INCONCLUSIVE or a correct L3b classification |
| 4g | a curve with points where d₀ = 0 and an endpoint at \|τ\| → 1 | never zero | excluded points not classified; status as for 4a on the admissible part |

Pass: in every family, the reported status is one of the allowed ones, and every type reported is correct. **A status
COMPLETE that omits a true crossing point or a true u = 0 point is a FAIL** of the most serious kind (§7).

### Rung 5. Planted failures (rejection)

Each is applied to a correct run (rung 2, 3 or 4 examples, or the existing calibration), and must be **caught**:
rejected, flagged, or turned into INCONCLUSIVE/ERROR, never accepted as a valid result.

| Id | Plant | Kind | Must be caught by |
|---|---|---|---|
| F1 | the certified type changed (J₂⊕3J₁ ↦ 5J₁) in an otherwise valid certificate | wrong type | T5 checker re-verification; T1/T2 disagreement |
| F2 | one true crossing point deleted from the candidate list (4a) | missed candidate | the generation check / completeness rule |
| F3 | the u = 0 point deleted from the candidate list (4b) | missed candidate (the important one) | as F2 |
| F4 | one entry of a certificate's exact witness altered | bad certificate | T5 re-verification |
| F5 | a real root moved outside its isolating interval | bad root isolation | T4 interval check |
| F6 | the restricted matrix built with ker L of the wrong covector | wrong restriction | T3 checks (P B = B T, L B = 0) |
| F7 | rank sequence computed in floating point instead of exactly (as mutant M11) | inexact arithmetic | exact/float disagreement |
| F8 | the truth file edited after the run (§2) | process | the comparison script's hash check |

Pass: all eight caught. In addition, the existing calibration suites are re-run **unchanged** first: the C26
synthetic tests, mutants M1–M13 and M3b, S-M1 to S-M5, the S3 planted bugs P-M1 to P-M8, and the S2 planted bugs
Q-M1 to Q-M8. Each must give the same verdict as in its original run.

## 4. Order, stop rules and budget

**Order** (the driver refuses to start a step until the previous one has passed):
1. Re-run the existing calibration suites unchanged (§3, rung 5 note).
2. Write the truth file for rungs 1–4 and record its hash.
3. Rungs 1, 2, 3 (small, exact).
4. Rung 4 (families).
5. Rung 5 (planted failures).
6. Results record; ChatGPT review with a calibration copy (three planted errors; key to 06_StageB/PRIVATE); owner
   re-run on his PC (identical digests).

**STOP** (halt, investigate, record) on any of:
- any existing calibration suite giving a different verdict from its original run;
- any rung 1–3 case giving a wrong type;
- in rung 4, a COMPLETE status that omits a true crossing or u = 0 point, or any wrong type;
- any rung 5 plant **not** caught;
- any change to a frozen file (hash check at start and end);
- a model-point quantity computed (Stage 1 uses synthetic examples only, apart from the unchanged calibration suites).

**Consequence of a STOP (plan v5.2):** the pipeline's results are not used for any claim until the cause is found,
fixed in new files, and Stage 1 is re-run in full under a logged deviation. A STOP does not edit or withdraw the
frozen C26/S1/S2 records; it adds a dated note that their reliance on the faulty part is under review.

**Budget:** 4 hours total on the reference machine; any single family over 1 hour is ERROR (budget) and counts as not
passed.

## 5. Code

New files only (in a new folder `P3_phase1/Stage1_ladder/`, copying runner_1.0.0 unchanged and adding):
- `c26/ladder.py`: builds the examples and the truth file;
- `c26/ctx_synth.py`: the synthetic context for rung 4 (same interface as the model context);
- `gen43_ladder.py`: the driver (order, stop rules, digests);
- `compare_ladder.py`: compares outputs with the truth file (§2).

### 5.1 Determinism
Fixed seeds; Python version and package versions recorded; all outputs digested (SHA-256) so the owner's re-run can be
compared exactly.

### 5.2 What must not change
The copied runner_1.0.0 files keep their hashes (checked at start and end). No pinned certificate is loaded for a
synthetic example.

### 5.3 Code-path differences declared in advance
Listed in the run's README before the run: the only intended differences between a synthetic and a model run are the
source of A(θ, τ), P, L, g, d₀ and r (from `ctx_synth` instead of the model). Rung 4 families supply r(τ) = 1 + τ² and
a d₀ that is constant except in 4g.

## 6. Seeds

Rung 1: 5 seeds per case, base seed 20261205. Rung 2: the original `synthetic.py` seed 20261201 (3 draws), then
20261205 (5 draws). Rung 3: 3 seeds, base 20261206. Rung 4: one construction per family, base seed 20261207 for any
random similarity used. Seeds are fixed now and not changed after any result is seen.

## 7. Outcomes and labels

| Outcome | Meaning |
|---|---|
| **PASS** | every rung passes and every plant is caught |
| **FAIL** | any STOP condition; the plan's stop rule applies |
| **INCOMPLETE** | budget exceeded or an ERROR prevents a rung from finishing; not a PASS; Stage 0 may not start |

The most serious failure is a **false COMPLETE**: the pipeline certifying a whole curve while missing a true crossing
or a true u = 0 point. Rung 4b/4c and plants F2/F3 exist to catch exactly this, because all real results so far found
u ≠ 0 everywhere, and the pipeline has never had to find a semisimple crossing.

Stage 1 makes **no** claim about the model. A PASS means only: on these examples, the pipeline found every planted
structure and rejected every planted fault.

## 8. Exit condition

Stage 1 is finished when: the outcome is PASS; the results record lists every case with expected and actual output;
the owner's re-run reproduces every digest; ChatGPT has reviewed the record (calibration copy first); and the owner has
accepted it. Then Stage 0 (independent re-derivation) may be pre-registered.

## 9. Deviations and amendments

Any change after the go-ahead is logged as D-1-n with time and reason. A change to the ladder, the expected answers,
the stop rules or the exit condition needs a ChatGPT check and owner ratification before the affected rung runs; if
not possible, it is disclosed as post-hoc. Expected answers are never changed after the pipeline has been run on that
example.

## 10. Not in Stage 1

No model point, no frozen-point quantity, no −r classification, nothing at b₂ = 1 of the model, no R0-C, no Stage 0
re-derivation, no literature claim, no human verification.

## 11. Change log

- v1 (2026-12-05, about 06:35 CT): first draft.
