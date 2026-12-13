# runner 1.1.0: changes from runner 1.0.0 (code hash a69bb126…2f45)

Made 2026-12-05 by Claude after the Stage 1 STOP (GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md, findings S1-1
and S1-2), on the owner's instruction "Refactor and run again fixed" (09:22 CT). The frozen runner 1.0.0 is unchanged
and stays in `P3_phase1/S2_mass_and_b2/runner_1.0.0`. Reviewed by AI only (pending).

## What changed

| File | Change |
|---|---|
| `c26/l5comp.py` (new) | the L5 search on the exceptional set E2, component by component (see its docstring) |
| `c26/l5.py` | two switch points in `run()` and two in `evidence()`: where 1.0.0 crashed (a row with no non-zero condition: `G` stayed `None`) or returned INCONCLUSIVE ("resultant vanished identically"), it now calls `l5comp`. Nothing else changed |
| `c26/l5check.py` (T5a) | `main()` dispatches evidence that has a `components` key to the new `main_components()` (SymPy only). The 1.0.0 checks are unchanged |
| `c26/l5gen.py` (T5b) | `run()` dispatches such evidence to the new `run_components()` (SymPy only; computes the components and the usable conditions itself). When a combination Φ is free of θ it uses the identity Res_θ(g_i, Φ) = Φ^deg_θ(g_i) instead of failing audit G1. The 1.0.0 path is unchanged |

## What it does on the E2 path

1. Factor g into irreducible components g_i. A component on which d₀ vanishes identically is excluded (outside the
   claim).
2. On each other component, a condition F_{j,k} divisible by g_i vanishes on the whole component, so it is not used.
   Using fewer necessary conditions can only enlarge the candidate set, so this is sound. A row with no usable
   condition is skipped (E2). If no row is usable, the result is INCONCLUSIVE.
3. Candidates are the real roots in (−1, 1) of gcd_k Res_θ(g_i, F_{j,k}) over the usable conditions.
4. Each candidate factor f is settled over K = Q[τ]/(f):
   - **eliminated:** some usable row has no common θ;
   - **excluded:** d₀ = 0, or m_Q ≥ 2 at the points (the m_Q ≥ 2 part handles those);
   - **classified (new):** the common θ of all rows is a single θ₀ in K. The exact rank sequence and L3 type at
     (θ₀, τ\*) are computed over K(i), are valid at every real root τ\*, and T5a re-verifies them independently;
   - **UNSETTLED:** anything else.
5. Rational candidates and the m_Q ≥ 2 part are treated exactly as in 1.0.0.

## Unchanged behaviour

On every input where 1.0.0 did not crash or stop with "resultant vanished identically", the 1.0.0 code path runs
unchanged, so its outputs (l5.json, evidence, checker and generation-check results) are byte-identical. The calibration
suites in the Stage 1 re-run test this: the S1 witness's frozen l5 and evidence digests must be reproduced. The frozen
S2 grid point b2 = 1 (INCONCLUSIVE in 1.0.0) would take the new path if re-run. It was not re-run, and nothing at a
model point is claimed.
