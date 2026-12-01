# GEN43 Paper 3, Phase 1 (part 2): gen43_sweep.py pre-registration, version 3

- **Recorded:** 2026-12-01 10:09 CT, by Claude (builder). Still written before any sweep computation. No L5 or rank
  computation has been run at any coupling other than the five C26 couplings.
- **Owner instructions:** "Start Phase 1" (2026-11-30 23:33 CT), and "go optional first" (2026-12-01 09:40 CT;
  Addendum A first, then this pre-registration).
- **Status:** a PROPOSAL until Sam accepts it. Approving this plan does not authorise running it: no sweep code runs
  before Sam's explicit acceptance.
- **Review:** AI only (ChatGPT, Perplexity). No human expert has reviewed this work. Passing tests are not
  mathematical correctness.
- **History:** v1 (09:52 CT); ChatGPT round 1 (10:02 CT) said GO WITH FIXES; v2 (10:03 CT); round 2 (10:08 CT) said NO-GO on one item; v3 fixes it;
  the change logs are at the end.
- **Builds on:** the accepted C26 results record v1.2 (`GEN43_P3_C26_RESULTS_RECORD_2026-12-01_0932.md`), Addendum A
  (`GEN43_P3_C26_ADDENDUM_A_2026-12-01_0949.md`), and c26-runner 1.3.0. ChatGPT marked Addendum A item A DONE
  (2026-12-01 10:00 CT), on the condition that the owner re-run matched. The owner re-run of 1.3.0 (09:55–09:57 CT,
  9900X) reproduced all three digests and printed L5 GENERATION CHECK PASS.
- **Rules unchanged:**
  - the frozen Phase 2.1 bundle stays as it is;
  - no commit or push by Claude;
  - the evidence labels;
  - characteristic speeds are not signal speeds (no causality claims);
  - the Main Theorem off the slice stays a hypothesis.

## 0. What gen43_sweep.py is, and what this version covers

The Paper 3 plan calls gen43_sweep.py the data engine. It is meant to be:
- resumable;
- run on all 24 threads of the 9900X;
- pre-registered;
- NUM screening first, then EXACT certification.

Its planned modes are a crossing sweep, cure scans, a phase map and simulations. They do not all have the same footing:

| Stage | What | Footing | In this pre-registration? |
|---|---|---|---|
| **S1: crossing sweep across couplings** | C26-L5 (the whole crossing curve, exact) at a pre-fixed grid of couplings, with tracking of the m_Q ≥ 2 points (the J₃ "triple crossings") | uses only machinery already accepted in C26 (L3, L3b, L5, certificates, independent checks) | **yes** |
| S2: background sweep | other b₁, b₂ and m². The verifier model takes them as parameters, but B20 and B09 are certified only at the paper's values. | needs re-derivation and validation of g and the block pattern at the new values | no (separate pre-registration) |
| S3: linear-in-F cure family | DPW's linear family, i.e. the structure coefficient c in X_A ⊃ λc₁(F̸Γ_A + cΓ_AF̸). Both engines hard-code c = −1/3. | needs a parametrised model, validated to reproduce both engines exactly at c = −1/3 | no (separate pre-registration) |
| S4: Porrati–Rahman and supergravity (KMNS) | PR's causal model needs an all-orders G(F), T(F) completion. That **cannot be represented within the current GEN43 model as presently formulated** (linear in F); a model extension would be needed. The KMNS comparison needs the squared-operator derivation, still marked NOT DONE. | a written mapping derivation must come first and be reviewed; no scan before that | no (derivation first) |
| S5: simulations and the "danger meter" | frozen-coefficient growth (J₂: ∝ t; J₃: ∝ t²) with a convergence study | illustration (NUM), not evidence for the PDE | no (separate pre-registration) |

Only S1 is pre-registered here. The rest is the roadmap. Each later stage gets its own pre-registration, review and
owner acceptance.

## 1. S1: the question

C26-L5 established two facts, at the witness coupling only:
- every simple-root crossing in the domain {g = 0, d₀ ≠ 0, |τ| < 1} is J₂⊕3J₁;
- the m_Q ≥ 2 points there are the slice node (2J₂⊕2J₁) and 8 triple crossings (J₃⊕3J₁).

S1 asks: **do these facts hold at the other sampled couplings, and at which sampled couplings does the structure
change?**

## 2. The coupling grid (fixed now; no selection afterwards)

**Notation.** The computation is parametrised by w = μ², which is rational at every grid point.

- **Grid points:** μ_k = (100 + 2k)/1000 for k = 0, 1, …, 35, i.e. μ = 0.100, 0.102, …, 0.170. These give 36 rational
  values w_k = μ_k².
- **Witness:** w_w = 823/47648 (rational). Its μ_w = √(823/47648) ≈ 0.1314 is irrational.
- **Total: 37 couplings.**
- **C26 couplings:** the four non-witness ones are on the grid: μ = 0.100 (k = 0), 0.130 (k = 15), 0.140 (k = 20) and
  0.170 (k = 35). This allows the regression check Y2.
- **Jobs:** ordered by μ, with the witness between k = 15 and k = 16. Each coupling is one independent, resumable job.

**What the grid can and cannot show.** It samples the couplings and does not cover the interval between them. Two
changes between adjacent grid points could cancel and go unseen. The grid is therefore not claimed to locate every
exceptional coupling (see §6).

## 3. What runs at each coupling

The C26-L5 procedure, unchanged, with w as a parameter. Nothing is carried over from the witness: every fact is
re-established at each w.

1. **Curve facts at this w:**
   - g(θ, τ) at this w, from the certified B20 polynomial;
   - **irreducibility over Q, checked at this w**;
   - the leading coefficient in θ and its real zeros;
   - d₀(θ).
2. **Elimination:**
   - the necessary conditions for each adjugate row;
   - the gcds Gⱼ of the resultants;
   - the real candidates τ in (−1, 1);
   - their settlement. Rational τ go through the exact pipeline at every real crossing root. Algebraic τ go through
     number-field gcds, which either eliminate them or exclude them at d₀ = 0.

   The completeness rule of C26 v3 applies. An identically vanishing resultant, or any unsettled candidate, makes
   that coupling **INCONCLUSIVE**. It is reported, never dropped.
3. **m_Q ≥ 2 points:**
   - Res_θ(g, 2a₂r² + a₁), and its real τ* in (−1, 1);
   - the common θ by number-field gcd;
   - realness by exact sign, and d₀ ≠ 0;
   - the exact rank sequence and L3b classification over the extension field (with the zero-divisor argument).

   If the common-θ degree is not 2, a general factor-by-factor treatment is used. If that is not possible, the
   coupling is INCONCLUSIVE for that part.
4. **Certificates and independent checks:**
   - l5_evidence(w);
   - the SymPy certificate checker, which rebuilds g, d₀ and the conditions itself **from the job's expected w**;
   - the independent candidate-generation check (Addendum A method, seed fixed per coupling). It must show that
     every real candidate root in (−1, 1) it generates is accounted for by a settled factor (0 left over). A
     consistent summary alone is not enough.

     For each row j and each of the two random combinations Φ = Σ cᵢPᵢ, these requirements are **checked at every
     coupling, from that coupling's own polynomials**. Nothing is carried over from the witness.
     - **(G1) Non-degenerate combination.** Φ is not identically zero and has θ-degree ≥ 1.
     - **(G2) Proven degree bound.** Let a = deg_θ g, b = deg_τ g, c = deg_θ Φ and e = deg_τ Φ, read from the
       polynomials at this w. Then deg_τ Res_θ(g, Φ) ≤ c·b + a·e. Proof: the resultant is the determinant of the
       (a + c)×(a + c) Sylvester matrix. It has c rows of g-coefficients (each of τ-degree ≤ b) and a rows of
       Φ-coefficients (each of τ-degree ≤ e), and each term of the determinant takes one entry per row. The bound
       holds whatever the true degree is, so degree drops below it are harmless.
     - **(G3) Exact specialisation.** Sample points τ₀ are rational and distinct. A τ₀ is used only if neither
       leading θ-coefficient (of g or of Φ) vanishes there, which is checked exactly. At such points,
       Res_θ(g, Φ)(τ₀) = Res_θ(g(τ₀), Φ(τ₀)) exactly. Bound + 1 such points therefore determine the resultant
       uniquely. One further point is a consistency check only.
     - **(G4) Non-degenerate resultants.** Each reconstructed resultant is not identically zero, and neither is the
       gcd Hⱼ of the two.

     If any of G1–G4 fails, or cannot be established, the generation check for that coupling is **not passed**. The
     coupling is then **INCONCLUSIVE (generation check)**: it is reported, never treated as independently checked,
     and its L5 does not get the EXACT-GEN label of §6. There is no re-draw with new seeds.
5. **NUM corroboration** of every real m_Q ≥ 2 point through the E1 model (singular-value slopes, 90 digits). This is
   **secondary**: the classification rests on the exact rank sequence and L3b, not on the slopes.

**Per-coupling record:**
- the **w actually used**, read back from the computed objects (see S-M1);
- status: COMPLETE, INCONCLUSIVE (with the reason), or ERROR;
- the number of real candidate τ, and how each was settled;
- the m_Q ≥ 2 points: count, (τ*, ε*) to 10 digits, exact rank sequence, L3b branch, NUM slopes;
- digests of the L5 record and the evidence.

## 4. Calibration (before any new coupling is read)

1. **C26 calibration rerun:**
   - 21/21 synthetic tests.
   - Planted bugs: 14 mutants are defined (M1–M13 plus M3b). M3 is an *equivalent* mutant: its output is identical
     to the unmutated run, so no test can catch it (documented as D1 in C26). That leaves **13 applicable,
     non-equivalent mutants, and all 13 must be caught**. The runner prints this as "13/14 … equivalent: ['M3'] …
     MISSED: []".
   - Calibration passes only if MISSED is empty and the only equivalent mutant is M3. Any new equivalent mutant
     must be explained before going on.
2. **Witness regression:** S1 at w_w must reproduce the C26 L5 digest `2f40409e…c201` and the evidence digest
   `1cc57594…b1b0`.
3. **Sweep-layer planted bugs.** All must be caught before the grid is read.
   - **S-M1:** the job for one coupling silently computes with another w. The job's expected w is not trusted on its
     own; two checks catch this mutant:
     - *Read-back:* each job records the w it actually used. That w is read from the computed objects themselves
       (the coefficients of g recovered from the job's evidence and matched against B20 evaluated at the expected
       w). It must equal the expected w.
     - *Independent rebuild:* the SymPy checker rebuilds g and d₀ from the **expected** w and must match the job's
       evidence. A job that used another w fails here.

     The cache key binds the expected w, the read-back w, the code hash and the result hash together.
   - **S-M2:** a cached result is tampered with. Caught by the cache hash check.
   - **S-M3:** a coupling is skipped. Caught by the grid-completeness check: 37/37 jobs must report.
   - **S-M4:** a settled candidate is dropped from one coupling's settlement list. Caught by the independent
     generation check, because a candidate root is then left unaccounted for.
   - **S-M5:** INCONCLUSIVE or ERROR is reported as COMPLETE. Caught by the summary consistency check against the
     per-coupling statuses.

## 5. Pre-registered expectations

| ID | Expectation | Kind | If it fails |
|---|---|---|---|
| Y1 | Witness regression: both digests reproduced | **known regression check** (C26), not a prediction | STOP (code drift) |
| Y2 | At μ = 0.100, 0.130, 0.140 and 0.170, every C26 grid point at that coupling is consistent with L5(w). That is: each simple-root point is J₂⊕3J₁; none lies on an excluded or eliminated set; none is an unreported m_Q ≥ 2 point. | **known regression check** (C26 grid), not a prediction | STOP (one of the two is wrong) |
| Y3 | At every grid coupling, L5 is COMPLETE and there is no semisimple simple-root point in the domain | **prediction** (basis: L3's four-condition count, HYP; C26) | Any semisimple point is a **finding**. It is confirmed by both independent checks and reported prominently. |
| Y4 | At every coupling where real m_Q ≥ 2 points other than a slice node exist in the domain, they are J₃⊕3J₁ | **prediction, weaker** (basis: the witness result; L3b generic branch, HYP) | Any other type is a **finding**: J₂⊕4J₁, 2J₂⊕2J₁ off the slice, 6J₁, or m_Q ≥ 3. |
| Y5 | The number of real m_Q ≥ 2 points at each sampled coupling, and the adjacent grid pairs between which that number changes | **no prediction** | reported as found |
| Y6 | At ε = 0 (the Pauli slice), whether the slice node exists at each sampled coupling, and its type | **no prediction** | reported as found |

Expectations are not results. Y3 and Y4 are predictions and could be false.

## 6. Labels

- **Per coupling:** L5 gets the label settled for C26-L5 in the Addendum A review: **EXACT-GEN; candidate
  completeness independently confirmed by two exact implementations using different methods, and settlement
  certificates independently verified (EXACT-X on the same stated mathematical model).**
- **Across the grid:** statements cover only the 37 sampled couplings. Nothing is claimed between grid couplings
  without the label HYP.
- **Y5 and Y6:** counts are EXACT at each sampled coupling.
- **Brackets:** a change in a count between adjacent grid couplings is reported as a bracket (μ_k, μ_{k+1}). These
  brackets cover **observed** changes only. They do not show that every change has been found: changes can be missed
  between grid points, and two changes inside one bracket can cancel. Exact location of any transition would be a
  later, separately pre-registered step.
- **NUM slopes:** NUM corroboration only, never the basis for a classification.

## 7. Engine, budget and stop rules

- **gen43_sweep.py** is a new top-level runner. It imports the reviewed c26 package unchanged, plus a thin sweep
  layer: grid generation, the job hash and read-back, the cache, parallel workers, the completeness check, the
  summary and the digest.
- **Arithmetic:** exact as in C26. mpmath is used only for NUM corroboration.
- **Modes:** `--mode crossing` (S1) only. The other modes are disabled until their own pre-registrations are accepted.
- **Budget:**
  - Pilot in Claude's sandbox (2 cores; the full grid is expected to take about 1–2 h).
  - Then the owner's re-run on the 9900X (expected a few minutes on 24 workers).
  - Per-coupling timeout: 30 min. A timeout means INCONCLUSIVE (time).
- **Summary:** separate counts and lists for COMPLETE, INCONCLUSIVE (with reasons) and ERROR. Only COMPLETE couplings
  support Y3, Y4, Y5 or Y6 statements.
- **Stop rules:**
  - STOP and investigate on any of these: a calibration failure; Y1 or Y2 failing; an independent check failing at
    any coupling; a read-back w mismatch; an engine error.
  - INCONCLUSIVE at a coupling is not a stop; it is reported.
- **Order after Sam's acceptance:**
  1. Write the sweep layer.
  2. Calibration (C26 rerun, witness regression, S-M1 to S-M5).
  3. The Y2 couplings.
  4. The full grid.
  5. The results record.
  6. Review with a planted-error calibration copy (3 planted errors; the key goes to 06_StageB/PRIVATE).

## 8. Out of scope here

- Stages S2–S5 (see §0).
- Other m, b₁ and b₂.
- The coupling structure c.
- Any analytic statement.
- Statements between grid couplings.
- Signal speeds and causality.
- The full 16×16 operator.
- −r beyond data.

## Change log v1 → v2 (ChatGPT round 1, GO WITH FIXES)

1. 13/14 accounting (§4.1): stated explicitly that there are 14 mutants, M3 is equivalent, and all 13 applicable
   mutants are caught. Added a pass criterion.
2. S-M1 (§4.3): the job hash is no longer trusted. The w actually used is read back from the computed objects, the
   checker rebuilds from the expected w, and the cache binds both. The stop rule now covers a read-back mismatch.
3. Brackets (§6, Y5): brackets cover observed changes only. Added the limits of the grid (§2).
4. §6 label: replaced with the settled Addendum A wording.
5. Notation (§2): w = μ², rational w_w versus irrational μ_w. Y1 and Y2 are marked as known regression checks (§5).
6. Also from the review:
   - irreducibility is checked at each w (§3.1);
   - NUM is explicitly secondary (§3.5, §6);
   - the summary separates COMPLETE, INCONCLUSIVE and ERROR (§7);
   - the generation check must account for every candidate (§3.4);
   - Porrati–Rahman wording: "within the current GEN43 model as presently formulated" (§0).

## Change log v2 → v3 (ChatGPT round 2: NO-GO on one item)

1. §3.4, the generation check at each coupling:
   - G1: the combination must be non-degenerate.
   - G2: a degree bound proven from the Sylvester matrix, using that coupling's own degrees.
   - G3: exact specialisation (sample points avoid the zeros of the leading coefficients).
   - G4: neither resultant nor their gcd may be identically zero.
   - If any of these fails or cannot be established, the coupling is INCONCLUSIVE (generation check), without the
     EXACT-GEN label.

   No other changes.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
