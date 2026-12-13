# GEN43 Paper 3, Stage 1: deviation log (D-1-n)

All entries below were recorded before the official run (2026-12-05) unless marked otherwise. None changes the ladder,
the truth of any example, the stop rules or the exit condition. Each is a disclosure for review.

- **D-1-1 (file location).** The pre-registration names `c26/ladder.py` and `c26/ctx_synth.py`. Adding files to the
  runner copy's `c26/` folder would change its code hash (the hash covers every `c26/*.py`), so the copy could no longer
  show `a69bb126…2f45`. The two modules are in `Stage1_ladder/ladder_lib/` instead. The runner copy is byte-identical.
- **D-1-2 (wording of the −r branch, found by `truth_check.py` during development).** Section 3 rung 4 says "the −r
  branch in every family is 5J₁". At the double crossing (0, 0) of family 4e both middle pairs meet −r too, so the type
  there is 6J₁. It is still semisimple, as Appendix A says ("at −r every listed point is semisimple"). The truth file
  says "semisimple at every listed point: 5J₁ at simple crossings, 6J₁ at (0, 0) of 4e". The −r branch is not a pass
  criterion.
- **D-1-3 (development runs).** The harness was debugged on development data only: rungs 1–3 with every seed shifted by
  +900, and rung 4 on a non-ladder family "4z" (h₁ = θ − τ/2, p = 1, d₀ = 1). No pipeline function was called on a
  ladder example before the official truth file was written. The development run showed that the L5 engine raises
  `AttributeError: 'NoneType' object has no attribute 'factor'` when every condition of an adjugate row is
  identically zero (rows 2 and 3 for 4z), which the code reading had predicted. Nothing in the ladder, the truth, the
  stop rules or the evaluation code (`compare_ladder.py`, written before the development rung-4 run) was changed
  because of it. The development outputs are kept (`dev_baseline/`).
- **D-1-4 (rung 4 production path).** Three steps of the S1/S2 job are bound to the model and are not run on the
  synthetic families: the read-back of w and of the model point, the NUM cross-check (`l5num`, which evaluates the E1
  SymPy model) and the E1 intertwiner subset. They are recorded as NOT TESTABLE (section 3 rung 4). Because the job
  function `gen43_sweep._job` cannot be called without them, its status logic (and `gen43_s2.t_point`'s stop rules for
  the checker and the generation check) is replicated in `gen43_ladder.task_family`, line for line, with the source
  named in a comment. The frozen engine functions themselves (`l5.run`, `sweep_mq2.run`, `l5.evidence`,
  `l5check.main`, `l5gen.run`, `points`, `e2.run_point`) are called unchanged.
- **D-1-5 (details the pre-registration left open).** Rung 2 added cases 2a–2e: 5 draws each from their own
  `Random(20261205)` stream. Rung 3: Z = diag(20, 21, 22, 23) when Z has no eigenvalue r. Rung 1: T1 runs through the
  production fields (E1: `FlintField` Q(i)[θ]/(θ); E2: AEVAL with θ the root of θ in (−1, 1)). The existing rung-2 cases
  are checked against the pre-registration's coverage table. Plant F8 is run on a copy of the truth file with its own
  log, so the real truth file and run log stay untouched.

## Re-run with runner 1.1.0 (2026-12-05, owner instruction 09:22 CT "Refactor and run again fixed")

Recorded before the re-run. The ladder, the truth file (same builder, same digest expected), the stop rules and the
exit condition are unchanged.

- **D-1-7 (the fix).** Per the plan's stop rule, the fault was fixed in new files: runner 1.1.0 (`runner_1.1.0/`,
  `CHANGES_1.1.0.md`). Runner 1.0.0 is frozen and untouched. Stage 1 is re-run in full (calibration suites, truth,
  rungs 1–5, manifests) with runner 1.1.0 in a new output folder. The failed 1.0.0 run is kept as the baseline. The fix
  has not yet been reviewed by ChatGPT; the owner instructed the re-run before that review.
- **D-1-8 (new capability).** On the E2 path, the engine now types an algebraic candidate whose common θ is a single
  θ₀ in K ("classified (algebraic)"), instead of leaving it UNSETTLED. T5a re-verifies the rank sequence independently.
  `compare_ladder.py` reads these typed points and checks them against the truth exactly (SymPy). The criteria for 4c
  ("COMPLETE, both points found") are unchanged.
- **D-1-9 (issuance checks).** Plants F1 and F5 name "the checker recomputing the type (E1 and E2)" and "points
  validation". Before a family's result is issued, the driver now re-validates every typed point with rational τ by path
  C and recomputes its type by E2 and E1. Every unplanted family must pass them too.
- **D-1-10 (rung 5, F1–F5 implemented).** F1: one pointwise type J₂⊕3J₁ → 5J₁. F2/F3: a candidate factor deleted from
  the engine's output only (from every G_j and factor list, the settlements and l5.json), so the evidence stays
  consistent for T5a. F4: one settlement coefficient +1. F5: an L5 rational candidate's interval moved off its root.
  Factors are matched up to a constant (FLINT writes 2τ − 1 for τ − ½).
- **D-1-11 (NOT TESTABLE plants).** A plant that cannot be built on its pre-registered host (for example, F2 or F4 on
  4a if 4a has no candidate factor with a real root in (−1, 1)) is recorded as NOT TESTABLE. That makes the outcome
  INCOMPLETE, not "accepted". The host is not changed without a ChatGPT check and owner ratification.
- **D-1-12 (development runs for 1.1.0).** Debugged on non-ladder families with the same shapes (h₁ = θ − τ/2 and so
  on; u = 0 at (¼, ½), at (±√2/4, ±√2/2), and similar), before the re-run's truth file was written. They showed two harness
  defects, both fixed before the official re-run: (i) T5b failed audit G1 when every usable condition is free of θ
  (fixed by the identity above); (ii) the plant targets did not match FLINT's integer-coefficient factors. Outputs
  kept in `dev_baseline_r2/`.
- **D-1-13 (post-hoc: evaluation defect; the first re-run attempt is void).** The first official re-run (09:34–10:06 CT,
  kept as `out_stage1_r2_attempt1/`) stopped at rung 4 on 4c as a "false COMPLETE". The engine's output was correct:
  factor 2τ² − 1, θ₀ = τ, type 5J₁ at both real roots, and the exact truth check found no wrong type. The stop came from
  `compare_ladder.py`, which required the factor's coefficients as the string list ["-1/2", "0", "1"], whereas FLINT
  writes 2τ² − 1. The check now compares factors up to a constant factor (the same fix as the plant matcher, D-1-10). The
  criterion is unchanged. Because this change was made after a result was seen, it is disclosed as post-hoc, and
  Stage 1 was run again in full from a fresh output folder (`out_stage1_r2/`); all other steps of the void attempt
  (calibration 52/52 unchanged, truth digest 74be95e5…, rungs 1–3 PASS, rung 4 outcomes) are kept for comparison.

## Re-run with runner 1.2.0 (owner instruction 10:40 CT: "Enhance the system logic so it obtains even sharper detail and rerun")

Recorded before the run. The truth file is unchanged (same builder, same digest expected).

- **D-1-14 (ladder change: plant hosts; owner-ratified, ChatGPT check pending).** F2 is moved from 4a to 4e (delete
  the candidate τ, the double crossing) and F4 from 4a to 4c (alter one coefficient of the settlement certificate for
  2τ² − 1). The reason: 4a has no candidate factor, so in the 1.1.0 re-run both plants were NOT TESTABLE. The owner
  ratified this at 10:40 CT. The pre-registration requires a ChatGPT check before the affected rung runs; that check
  has not been made, so the change is disclosed as made without it. The truth file's plant table still lists the
  original hosts (left unchanged so its digest stays fixed); this entry supersedes it.
- **D-1-15 (runner 1.2.0, engine).** Whole-component typing, a statement per component, and −r types for rational
  and algebraic candidate points (`CHANGES_1.2.0.md`). With 4h now able to finish COMPLETE, `compare_ladder.py`
  accepts it only if every non-excluded component states 5J₁ for the whole component. That is the pre-registered
  criterion "COMPLETE stating 5J₁ everywhere".
- **D-1-16 (fuller certificates; issuance stricter).** Every typed point with rational τ carries the E1 and E2 rank
  sequences and block sizes at ±r, and issuance requires E1 = E2 at both shifts.
- **D-1-17 (−r check).** Every certified −r type is compared with the construction (semisimple: 6J₁ at 4e's (0, 0),
  5J₁ elsewhere; D-1-2). Mismatches are reported as findings, not STOP conditions, because the −r branch is not a
  pass criterion in the pre-registration.
- **D-1-18 (development runs for 1.2.0).** Run on the same non-ladder families as D-1-12 before the official run. No
  harness defect was found. Outputs kept in `dev_baseline_r3/`.

## Run 4 with runner 1.3.0 (owner instruction 12:14 CT: research similar data, sharpen, "rerun and refactor")

Recorded before the run. `ladder_truth.json`, the ladder, the stop rules and the exit condition are unchanged.

- **D-1-19 (sharper measurements).** Runner 1.3.0 adds the projector pole order k and the certified curve topology
  (`CHANGES_1.3.0.md`). Both are additional outputs, not pre-registered criteria. Their truth is a SUPPLEMENT file
  (`truth/ladder_truth_supplement.json`, SymPy only), written after `ladder_truth.json` and before any pipeline call on
  an example. Its digest is logged ("SUPPLEMENT DIGEST") and re-checked with the truth digest before every result is
  written. Its by-construction check (k = 0 exactly at semisimple points; P² = P) must hold, or the truth step fails.
  Mismatches between pipeline and supplement are reported as findings, not STOP conditions.
- **D-1-20 (pictures).** Overview and per-family PNGs drawn from the issued results after rung 4 (digests logged). They
  decide nothing. The curves are sampled numerically for drawing only; the topology the picture relies on is the
  certified one in the results.
- **D-1-21 (development runs for 1.3.0).** Run on the same non-ladder families as D-1-12. One harness defect was found
  and fixed before the official run: the derivative call in `sharp.topology` used a variable object where FLINT needs
  the index. Kept in `dev_baseline_r4/`.

## Run 5 with runner 1.3.1

- **D-1-22 (post hoc: a precision defect in the new topology output, found in run 4).** In run 4 (kept as
  `out_stage1_r4/`), every check passed and all 109 pole orders matched. One supplementary comparison failed: 4g's
  critical τ = ⅓ was reported as the isolating interval [0, ½] of 3τ − 1 instead of its exact value. The output was
  correct but imprecise, and the exact comparison flagged it. Runner 1.3.1 reports exact roots for linear critical
  factors. The comparison is unchanged and still requires exact equality. Because the fix was made after a result was
  seen, it is disclosed as post-hoc, and Stage 1 is re-run in full as run 5.

## Run 6 with runner 1.4.0 (owner instruction: "continue deep diving … Refactor it based on what you find and then rerun")

Recorded before the official run. `ladder_truth.json`, supplement 1, the ladder, the stop rules and the exit condition
are unchanged.

- **D-1-23 (any-path measurements and the k law).** Runner 1.4.0 adds:
  - the projector pole order along a second direction (τ moves) and on the −r branch;
  - the rank of the leading Laurent coefficient;
  - the orders m_g and m_F, and the predicted k = max(0, m_g − m_F).

  Details are in `CHANGES_1.4.0.md`. These are additional outputs, not pre-registered criteria. Their truth is
  SUPPLEMENT 2 (`truth/ladder_truth_supplement2.json`, SymPy only). It is written after supplement 1 and before any
  pipeline call on an example, its digest is logged ("SUPPLEMENT2 DIGEST"), and it is re-checked with the other digests
  before every result is written. P² = P must hold on every path, or the truth step fails. Mismatches are reported as
  findings, not STOP conditions.
- **D-1-24 (scope of the law, fixed before the official run).** The first development check (on the run-5 ladder
  supplement, 2026-12-05, before any run-6 pipeline output existed) showed that the law fails at 4e's node (0, 0). At
  that point every adjugate row l_j vanishes (rank B11 < 3, so it is not a simple crossing), and the predicted k is 0
  while the measured k is 1. The law was always meant for simple crossings only. Both the pipeline and the supplement
  therefore report `law_applicable = False` there and predict nothing. This change was made after seeing a truth-side
  value, so it is disclosed.
- **D-1-25 (development runs for 1.4.0).** Run on the same non-ladder families as D-1-12, kept in `dev_baseline_r6/`.
  Results: 237/237 path measurements matched supplement 2; the law held 142/142 where applicable; direction
  independence held 55/55; the leading-rank rule held 124/124; k = 0 on all 79 −r paths. No harness defect was found.
  The dev families give a rung-4 STOP, as in every earlier dev run, because the evaluator compares them with the
  ladder's own expectations.
- **D-1-26 (void first attempt of run 6; a process error by Claude).** The first official attempt (started 14:34 CT,
  kept as `out_stage1_r6_attempt1/`) stopped at the end-of-run manifest check. The reason was that Claude edited
  `DEVIATIONS_STAGE1.md` (adding D-1-23 to D-1-25) and `README_RUN_STAGE1.md` while the run was in progress, so those
  two project files differed from the start manifest. The check worked as designed.
  - No code or truth file changed, and every step before the manifest had passed: calibration 52/52; truth and
    supplement 1 identical to run 5; supplement 2 digest 19f49ecf…51d1; rungs 1–5 PASSED; 327/327 path measurements
    matched; law 180/180 where applicable.
  - The attempt is void under the STOP rule. Run 6 is re-run in full from a clean output folder, with no file edited
    during the run.

## Run 7 with runner 1.5.0 (owner instruction 15:41 CT: "examine our weakest data … upgrade … Refactor after you do this")

Recorded before the official run. `ladder_truth.json`, supplements 1 and 2, the ladder, the stop rules and the exit
condition are unchanged.

- **D-1-27 (whole-component k, algebraic points, diagonal path).** Runner 1.5.0 adds (U1) to (U3) (`CHANGES_1.5.0.md`).
  These are additional outputs, not pre-registered criteria. Their truth is SUPPLEMENT 3
  (`truth/ladder_truth_supplement3.json`, SymPy only). It is written after supplements 1 and 2 and before any pipeline
  call on an example, its digest is logged ("SUPPLEMENT3 DIGEST"), and it is re-checked before every result. P² = P
  must hold for every supplement-3 projector, or the truth step fails. Mismatches are findings, not STOP conditions.
- **D-1-28 (the direction rule, chosen after a truth-side check).** The first form of the 3-path check required
  m_g = 1. A run of supplement 3 on the ladder truth, before any run-7 pipeline output existed, showed that this form
  checks nothing on 4f, where every direction has m_g = 2. The rule was changed, on both sides, to "the paths with
  the least m_g". This is disclosed because it was chosen after seeing a truth-side value. The run-6 two-path check
  (m_g = 1) is still reported unchanged.
- **D-1-29 (development runs for 1.5.0).** Run on the D-1-12 non-ladder families, kept in `dev_baseline_r7/`. Two u = 0
  points at (±√2/4, ±√2/2) were added to the dev truth for 4c so that (U2) is exercised. Results: 22/22 component
  measurements matched supplement 3; the generic law held 10/10; the algebraic points matched 2/2 (law 2/2); the
  diagonal path matched 79/79; direction independence held 79/79; and 78/79 samples equalled their component's k. The
  one exception was the dev u = 0 point, explained by the pointwise law. No harness defect was found. The dev rung-4
  STOP is the usual one (dev families are compared with the ladder's expectations).

## Run 8 with runner 1.6.0 (owner instruction 19:34 CT: "examine the weaker areas … possible expansions … upgrade and rerun")

Recorded before the official run. `ladder_truth.json`, supplements 1–3, the ladder, its stop rules and its exit
condition are unchanged.

- **D-1-30 (extension families X1–X5 and step `rung4x`).** These are curved crossing curves, an irreducible conic, a
  cusp, a touching coupling and a tacnode, none of which the all-lines ladder contains (`CHANGES_1.6.0.md`). They
  are not pre-registered:
  - Their truth (`truth/extension_truth.json`) is written in the truth step before any pipeline call, digest-logged
    (EXT TRUTH DIGEST), re-checked by SymPy rank sequences, and re-checked before every result.
  - `rung4x` runs after rung 5. Its results are findings only: it cannot change the Stage 1 outcome, which rungs 1–5
    decide.
- **D-1-31 (runner 1.6.0 measurements).** The new measurements are the tangent cone at every rational sampled point,
  the projector along each tangent line, and k at irrational sampled points. Their truth is:
  - SUPPLEMENT 4 (`ladder_truth_supplement4.json`) for the ladder;
  - the extension supplement (`extension_supplement.json`, supplements 1–4 built for X1–X5).

  Both are SymPy only, written before any pipeline call and digest-logged. These are findings, not STOP conditions.
- **D-1-32 (an evaluator fix found in development).** On a dev circle, the topology comparison could not match an
  irrational critical τ. The pipeline reports it as a factor with an isolating interval, and the evaluator compared
  only rational values. The evaluator now checks that the factor vanishes at the truth value and that the value lies
  in the interval. This is an evaluator change only; the ladder's critical τ are all rational, so its results are
  unaffected.
- **D-1-33 (a truth-design correction found in development; disclosed).** The first extension truth listed X3's cusp
  as a multiple crossing (m_Q = 2). In the dev run on a dev cusp, the engine reported m_Q = 1 there, and this is
  correct. m_Q is the multiplicity of the eigenvalue root of Qhat. At a cusp of h1 only one block crosses, so m_Q = 1,
  although the point is singular on the curve. X3's truth now records the cusp as a curve singular point, not a
  multiple crossing. X5's tacnode (h1 = h2 = 0) correctly stays m_Q = 2. The correction was made before any run-8
  pipeline call on the official X3.
- **D-1-34 (development runs for 1.6.0).** Run on the D-1-12 non-ladder families plus five dev variants of X1–X5 with
  shifted shapes (θ = τ²/2; θ² + τ² = 3/5; θ² = 2τ³; a tangent coupling at (4/25, 2/5); θ = ±τ²/2), kept in
  `dev_baseline_r8/`. With D-1-32 and D-1-33 applied:
  - types 106/106 correct, special points 2/2 found, 0 mismatches with the dev extension supplement;
  - tangent paths 41/41 matched, with the k law 40/40 where applicable;
  - irrational sampled points 28/28 matched;
  - ladder-dev tangent cones 79/79 matched.

  The dev rung-4 STOP is the usual one (dev families are compared with the ladder's expectations).

## Run 9 with runner 1.7.0 (owner instruction 20:31 CT: "determine where the data can be expanded and where it can be refined, then upgrade and rerun")

Recorded before the official run. `ladder_truth.json`, supplements 1–4, the ladder, its stop rules and its exit
condition are unchanged.

- **D-1-35 (extension families X6–X9).** These families target the k-law cells where the gap and the coupling
  vanish together, which runs 6–8 barely reached (`CHANGES_1.7.0.md`). They are not pre-registered and are findings
  only, under D-1-30's rules. The extension truth is extended to nine families; its digest changes (it is a new
  file for this run), and every listed type is re-derived by SymPy.
- **D-1-36 (the direction sweep, the law by cell, the branch rule).** These are new outputs. Their truth is
  SUPPLEMENT 5 and the extension supplement's part s5 (SymPy only, digest-logged before any pipeline call).
  Mismatches are findings, not STOP conditions. The branch rule at non-simple points is an observation: few such
  points exist (4e's node, X5's tacnode), so it is not a law.
- **D-1-37 (development runs for 1.7.0).** Run on the D-1-12 non-ladder families plus dev variants of X1–X9 (D-1-34's
  five, plus p = θ − 1/9 and (θ − 1/9)² on θ = τ², and p = τ and τ² on θ² = 2τ³), kept in `dev_baseline_r9/`.
  Results:
  - types 190/190 correct and special points 8/8, with 0 mismatches with the dev extension supplement;
  - sweep paths 482/482 (ladder dev) and 459/459 (extension dev) matched;
  - the k law held 856/856 over 11 cells, and the branch rule 6/6.

  No harness or engine defect was found. The dev rung-4 STOP is the usual one.
- The README now gives `E:\Education\Theories\certs_now` as the repository for the owner's re-run. The older copy
  under C26_work lacks `P3_phase1` (found in the owner's run-7 re-run).

## Run 10: the run-9 review and Amendment A-1 (2026-12-06)

- **D-1-38 (ChatGPT's run-9 review).** Verdict: ACCEPT WITH CHANGES, with 9 required changes. It found all 3
  planted calibration errors.
  - Changes 1, 2 and 4–9 are documentation: corrected record totals; the runner description; qualifications of
    k = 0 and semisimplicity, the k-law status, the leading-rank rule and the topology claim; findings-only status;
    the synthetic/model distinction. They are made in the run-10 record generator and as dated qualifications
    appended to CHANGES_1.3.0, 1.4.0 and 1.6.0. No engine code changes.
  - Change 3 (D-1-14) is resolved prospectively by Amendment A-1.
- **D-1-39 (Amendment A-1, `AMENDMENT_A1.md`).** Plant F2 is hosted on 4e (deleting the candidate factor τ of the
  double crossing at (0, 0)) and F4 on 4c (altering one settlement-certificate coefficient for 2τ² − 1). The
  required catchers (T5b, T5a) and the pass rule are unchanged.
  - Checked by ChatGPT on 2026-12-06: ACCEPT WITH CLARIFICATIONS, then ACCEPT after the two clarifications.
    Ratified by the owner on 2026-12-06 at 11:03 CT, prospectively, for run 10 onward.
  - A-1 takes precedence over the original host entries in the unchanged truth file. The hosts used are the
    driver's `RUNG5_SUB` table, which the run-10 record quotes with the file's manifest SHA-256.
  - Runs 3–9 remain a protocol deviation for these plants (D-1-14) and are not counted as compliant.
- **D-1-40 (run 10).** A full run with runner 1.7.0 and no engine or driver code change: the runner code hash
  (5e00712c…dc52f) and `gen43_ladder.py` are byte-identical to run 9. The only changes are documentation
  (A-1, these entries, the CHANGES qualifications, the README).
