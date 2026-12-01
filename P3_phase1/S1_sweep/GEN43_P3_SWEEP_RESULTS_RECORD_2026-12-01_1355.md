# GEN43 Paper 3, Phase 1 (part 2): gen43_sweep S1 results record, version 4

- **Recorded:** v1 2026-12-01 13:10 CT; v2 13:26; v3 13:30; v4 13:55 CT, by Claude (builder).
- **Plan:** `GEN43_P3_SWEEP_PREREGISTRATION_2026-12-01_1009.md` (v3). ChatGPT round 3 gave GO (10:13 CT). Sam
  accepted it ("Go ahead", 10:25 CT).
- **History:**
  - v1 (13:10 CT) went to ChatGPT as a calibration copy with 3 planted errors. ChatGPT's verdict (13:25 CT) was NOT
    YET.
  - v2 (13:26 CT) made its fixes. Round 2 (13:29 CT) was NOT YET on two wording and reconciliation points.
  - v3 (13:30 CT) made those fixes. Round 3 (13:36 CT) accepted the mathematics and was NOT YET only pending the
    owner re-run, plus one editorial point.
  - v4 adds the owner re-run, which matches, and the editorial fix. See the change logs at the end.
- **Review:** AI only. No human expert has reviewed any of this. Passing tests are not mathematical correctness.
- **Runs:** gen43-sweep 1.0.0, code hash `e6673cd9…4c72`, in Claude's sandbox (2 cores, Python 3.13.18) on
  2026-12-01:
  - calibration 11:07–11:15 CT;
  - Y2 and the grid 11:15–13:07 CT.

  **Owner re-run on the 9900X:** 2026-12-01, 13:28:54–13:48:36 CT, Python 3.14.7, 20 workers, the same code hash
  `e6673cd9…4c72`. Its full log is archived as `GEN43_P3_SWEEP_OWNER_RUN_1.0.0_2026-12-01_1328.txt`. It reproduced
  everything:
  - calibration: C26 21/21 and 13/13 applicable bugs caught; Y1 with both witness digests identical; S-M1 to S-M5 all
    caught;
  - Y2 PASS (28 / 28 / 24 / 16);
  - 37/37 COMPLETE, with the same per-coupling counts and types and the same three brackets;
  - **GRID DIGEST `0ee5305c…2a54`, identical.**
- **Digests:**
  - GRID DIGEST `0ee5305c131a53ec67316616d95dfb9463c43070ea7b35aa94e89e8fa52d2a54` (37 couplings; timings excluded);
  - witness L5 digest `2f40409e…c201` and evidence digest `1cc57594…b1b0`. Both are identical to C26.
- **Rules unchanged:**
  - characteristic speeds are not signal speeds (no causality claims);
  - the Main Theorem off the slice stays a hypothesis;
  - the Phase 2.1 bundle stays frozen.

## 1. Calibration and regression checks (all before any grid coupling was read)

| Check | Result |
|---|---|
| C26 calibration rerun | 21/21 synthetic tests. 14 planted bugs are defined; M3 is equivalent, so 13 apply, and all 13 were caught (MISSED empty). **PASS** |
| Y1: witness regression | L5 digest `2f40409e…c201` and evidence digest `1cc57594…b1b0` reproduced. Witness COMPLETE, EXACT-GEN. **PASS** |
| S-M1: wrong w used | The job for μ = 0.130 was made to compute at the witness w. Read-back gave 823/47648 against the expected 169/10000, and the independent checker (rebuilt from the expected w) FAILED. **CAUGHT** |
| S-M2: cached result tampered | Cache hash check rejected it; the untampered file was accepted. **CAUGHT** |
| S-M3: coupling skipped | Completeness check: 36/37, missing k07. **CAUGHT** |
| S-M4: settled candidate dropped | Generation check FAIL (leftover candidate roots). **CAUGHT** |
| S-M5: INCONCLUSIVE reported as COMPLETE | Summary consistency check (independent recount). **CAUGHT** |
| Y2: the four C26 couplings | The C26 grid points were recomputed at μ = 0.100, 0.130, 0.140 and 0.170: 28 / 28 / 24 / 16 points, matching C26.
  Source: C26 `grid.json` (SHA-256 `cc27cc84…9e67`, runner 1.3.0). It holds 28 / 28 / 24 / 16 points at w = 1/100,
  169/10000, 49/2500 and 289/10000. At w = 49/2500 (μ = 0.140) the cell τ = 1/20 has no crossing point, so the count
  is 6 × 4 = 24. **The real record has said 24 since v1.** The "28" at μ = 0.140 appeared only in the v1 calibration
  copy, as planted error P2. All are J₂⊕3J₁, m_Q = 1, valid, and consistent with L5(w) at that coupling. **PASS** |

## 2. Deviations (details in DEVIATIONS.md, inside the runner zip)

Five small changes to the reviewed c26 package, D-S1 to D-S5. Each keeps the witness result unchanged, and Y1
confirms that. Two of them come from cases first met while debugging at the **off-grid** couplings μ = 0.101 and
0.151. Those results are not used anywhere.

- **D-S1 and D-S2:** the checker and the generation check take the expected w. The generation check records the
  G1–G4 audit.
- **D-S3:** a repeated common θ, or a zero divisor, is marked UNSETTLED instead of crashing. The general m_Q ≥ 2
  treatment (`sweep_mq2.py`) then settles it.
  - **How the status is decided.** A coupling's m_Q ≥ 2 status is COMPLETE only if `sweep_mq2.py` marks **every**
    m_Q ≥ 2 factor SETTLED. The engine's UNSETTLED mark is never used for the status.
  - **Disclosure.** At the 18 couplings with an algebraic slice node, the engine's own `l5.json` status reads
    INCONCLUSIVE. The only reason is its quadratic-only m_Q ≥ 2 branch: there the slice node's common θ is the
    repeated root θ = 0 (disc = 0 in K). The general treatment settles it over K(i) as 2J₂⊕2J₁, and NUM gives
    slopes [2, 2, 1, 1]. This engine status is part of the L5 digest at those couplings.
  - The sweep's L5 status is taken separately from the L5 candidates (all settled at all 37 couplings), as §3 of the
    pre-registration specifies.
- **D-S4 (flagged for review): a new settlement "excluded (E1)" for algebraic candidate τ.**
  - Why it is needed: away from the witness, the slice node sits at algebraic τ, so its τ appears among the L5
    candidates as an irreducible factor of degree 4.
  - What it shows: every common θ there is a root of d₀·Q′(r), so the point has d₀ = 0 or m_Q ≥ 2. Either way it
    is not a simple-root point. This is the C26 exceptional set E1, which C26 met only at rational τ.
  - Where it is used: at the 18 couplings with an algebraic slice node.
  - The argument, step by step. Notation: f(τ) is the irreducible candidate factor, K = Q[τ]/(f), and
    P₀ = g, P₁ … P₄₈ are the row-0 conditions F₀,ₖ, as polynomials in θ over K.
    1. **d is defined by a Bezout chain.** d = gcd(P₀, …, P₄₈) in K[θ] is computed by the chain of extended gcds. The
       evidence file stores d and cofactors u₀ … u₄₈ in K[θ] with **Σ uᵢ Pᵢ = d**.
    2. **Every common root is a root of d.** Take any root τ* of f and any θ* at which all Pᵢ(θ*, τ*) vanish. Then
       d(θ*, τ*) = Σ uᵢ(θ*, τ*) Pᵢ(θ*, τ*) = 0. (Substituting τ = τ* is a ring homomorphism from K, so identities in
       K[θ] hold at every root of f.)
    3. **Every root of d has d₀·Q′(r) = 0.** The evidence stores q with **d₀·(2a₂r² + a₁) = q·d** in K[θ]. Since
       Q′(x) = 2x(2a₂x² + a₁) and r = 1 + τ² ≠ 0, a root of d has d₀ = 0 or Q′(r) = 0.
    4. **Conclusion.** Every θ* with g = 0 and Q′(r) = 0 has m_Q ≥ 2, because g = Q̂(r) identically (B09/B20,
       re-checked). So every point over τ* that satisfies the row-0 conditions has d₀ = 0 (outside the domain) or
       m_Q ≥ 2 (not a simple-root point; classified in the m_Q ≥ 2 part).
    5. **Why row 0 is enough.** A semisimple simple-root point satisfies the row-0 conditions: c = 0 makes every
       row-j minor vanish, including when adjugate row 0 is identically zero. So there is none over τ*.
  - **How the checker verifies it.** The independent SymPy checker rebuilds g, d₀, a₁, a₂ and the 48 row-0 conditions
    from the certified inputs at the expected w. It then verifies two identities exactly, reducing modulo f in
    Q[τ][θ]:
    - Σ uᵢ Pᵢ − d ≡ 0 (check (4), "sum u_i P_i = d");
    - q·d − d₀·Q′-factor ≡ 0 (check (4), "excluded (E1)").

    Both passed at all 18 couplings. The independent generation check then confirmed that no real candidate root
    outside the settled factors remains.
  - **Post-hoc audit (v3, added at ChatGPT's suggestion; not part of the pre-registered run).** A separate script,
    `GEN43_P3_SWEEP_AUDIT_DDIV_2026-12-01_1330.py`, checks that d really is a common divisor. For each of the 18 E1 settlements,
    it takes d from the job's evidence file and verifies exactly that d divides g and all 48 row-0 conditions in
    K[θ]. Result: **18/18 PASS** (f of degree 4, d of degree 1 in every case).
    - Limit: this audit reuses the engine's own field arithmetic, so it is not independent.
    - It is not needed for the exclusion, which uses only the Bezout direction (common roots ⊂ roots of d). It
      confirms that d is the gcd.
- **D-S5:** a rational candidate τ with no real crossing root is recorded as such. The checker re-verifies that
  g(θ, τ) has no real root with d₀ ≠ 0.

## 3. Results at the 37 sampled couplings

**Summary:**
- All 37 couplings are **COMPLETE**: none INCONCLUSIVE, none ERROR.
- Every coupling earned the label **EXACT-GEN**: candidate completeness independently confirmed by two exact
  implementations using different methods, and settlement certificates independently verified (EXACT-X on the same
  stated mathematical model).
- At every coupling:
  - the read-back w equalled the expected w;
  - G1–G4 held;
  - g was irreducible over Q;
  - the leading θ-coefficient of g had no real zeros.

**How to read the table.**
- *Off-slice* means real m_Q ≥ 2 points in the domain {d₀ ≠ 0, |τ| < 1} with ε ≠ 0.
- *Slice* means points with ε = 0 (θ = 0 exactly).
- Positions are NUM (from the corroboration step, 10 digits), given to 3–4 digits here.

| μ | Off-slice m_Q ≥ 2 points | Their type | Slice points | Type | Slice τ* | Off-slice \|τ*\| | Off-slice \|ε*\| |
|---|---|---|---|---|---|---|---|
| 0.100 … 0.122 (12 couplings) | 0 | — | 0 | — | — | — | — |
| 0.124 | 8 | J₃⊕3J₁ | 0 | — | — | 0.590, 0.735 | 10.69, 10.74 |
| 0.126 | 8 | J₃⊕3J₁ | 0 | — | — | 0.508, 0.754 | 10.53, 10.65 |
| 0.128 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.0347 | 0.459, 0.756 | 10.38, 10.55 |
| 0.130 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.0784 | 0.424, 0.752 | 10.23, 10.46 |
| μ_w ≈ 0.1314 (witness) | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±1/10 (exact) | 0.404, 0.748 | 10.13, 10.40 |
| 0.132 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.108 | 0.397, 0.747 | 10.09, 10.37 |
| 0.140 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.204 | 0.334, 0.716 | 9.57, 10.04 |
| 0.150 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.339 | 0.301, 0.671 | 9.00, 9.67 |
| 0.160 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.597 | 0.290, 0.623 | 8.51, 9.33 |
| 0.162 | 8 | J₃⊕3J₁ | 2 | 2J₂⊕2J₁ | ±0.721 | 0.290, 0.612 | 8.41, 9.27 |
| 0.164 … 0.170 (4 couplings) | 8 | J₃⊕3J₁ | 0 | — | — | 0.290 … 0.291, 0.601 … 0.566 | 8.32 … 8.07, 9.21 … 9.03 |

- **Rows left out:** the 11 grid couplings 0.134–0.138, 0.142–0.148 and 0.152–0.158. Each has 8 off-slice J₃⊕3J₁
  points and 2 slice 2J₂⊕2J₁ points, like the rows shown around them. Their positions are in `sweep_summary.json`
  and the job files. Count: 12 + 9 shown + witness + 4 + 11 = 37.
- **NUM corroboration** (secondary; it never decides a type) agreed at every point. Every J₃⊕3J₁ point gave slopes
  [3, 1, 1, 1] and every slice point gave [2, 2, 1, 1]. No point gave any other pattern.

## 4. The pre-registered expectations

| ID | Kind | Outcome |
|---|---|---|
| Y1 | regression | **PASS** |
| Y2 | regression | **PASS** |
| Y3 | prediction | **Held at all 37 sampled couplings.** The sweep-level L5 candidate-completeness and settlement checks are COMPLETE at all 37 sampled couplings, and no simple-root point is semisimple: every classified simple-root candidate point is J₂⊕3J₁. At 18 couplings the engine's legacy quadratic-only `l5.json` status reads INCONCLUSIVE. Those are the multiple-root (slice-node) cases, and `sweep_mq2.py` settles them separately (§2, D-S3). |
| Y4 | prediction | **Held.** Wherever off-slice m_Q ≥ 2 points exist (25 couplings: the 24 grid couplings 0.124–0.170 and the witness), they are J₃⊕3J₁. No other type and no m_Q ≥ 3 point was found. |
| Y5 | no prediction | Off-slice count: **0 at μ ≤ 0.122, 8 at μ ≥ 0.124.** One observed change, bracketed in (0.122, 0.124). |
| Y6 | no prediction | Slice node (2J₂⊕2J₁, 2 points at ±τ*): **present for 0.128 ≤ μ ≤ 0.162, absent otherwise.** Two observed changes, bracketed in (0.126, 0.128) and (0.162, 0.164). Inside that range \|τ*\| grows steadily, from 0.035 to 0.721. |

The brackets cover **observed** changes only. Further changes could occur between grid points and go unseen, and
two changes inside one bracket could cancel. The mechanism of each change (for example a point leaving |τ| < 1,
meeting d₀ = 0, or the slice-node τ* passing through 0) was **not** computed. Locating it exactly would be a
separate pre-registered step.

## 5. What this does and does not show

- **Shown, at the 37 sampled couplings and only there** (EXACT-GEN on the stated model, AI-reviewed only):
  - the crossing structure found at the witness in C26 holds: every simple-root crossing is J₂⊕3J₁ (never
    semisimple), and every off-slice m_Q ≥ 2 point is J₃⊕3J₁;
  - the slice node is 2J₂⊕2J₁ wherever it exists.
- **Not shown:**
  - anything between grid couplings (HYP at most);
  - exact transition locations;
  - other m, b₁ or b₂, or other coupling structures c (stages S2 and S3);
  - Porrati–Rahman or KMNS (S4);
  - growth simulations (S5);
  - strong hyperbolicity or the Main Theorem;
  - signal speeds or causality;
  - the full 16×16 operator.
- **D-S4** (the E1 exclusion for algebraic τ) was reviewed in ChatGPT results-review round 3 and accepted on the
  supplied argument and certificate description. That is AI review only; no human expert has checked it.

## 6. Files

- **Runner:** `GEN43_P3_SWEEP_RUNNER_2026-12-01_1310.zip`. It contains gen43_sweep.py, the c26 package with D-S1–D-S5,
  README_RUN.md and DEVIATIONS.md.
- **Outputs:** `GEN43_P3_SWEEP_OUTPUTS_2026-12-01_1310.zip`. It contains the sweep log, console, calibration, Y2, the summary,
  and the per-coupling result and G-audit files. The per-coupling evidence files (about 3 MB each) are left out to
  keep the archive lean. Their SHA-256 values are in each result.json, and the owner re-run regenerates them.

## Change log v1 → v2 (ChatGPT calibration review, 13:25 CT)

1. §3: the description of the rows left out contradicted the table, which shows 0.140 and 0.150. This was a genuine
   error in v1, not a planted one. The left-out ranges are now listed exactly.
2. §2 D-S4: the argument and the checker's verification are written out (d defined, common roots ⊂ roots of d,
   exact identities in Q[τ]/(f)[θ]).
3. §2 D-S3: states that COMPLETE needs the general treatment to settle every m_Q ≥ 2 factor, and discloses that the
   engine's own l5.json status is INCONCLUSIVE at the 18 couplings, and why.

No computation changed. All digests are as in v1.

## Change log v2 → v3 (ChatGPT round 2, 13:29 CT)

1. §1, Y2: reconciled the μ = 0.140 count. It is 24 in C26 `grid.json` and in every real record (v1, v2, v3). The 28
   was planted error P2 in the calibration copy.
2. §4, Y3: separates the sweep-level COMPLETE status from the engine's legacy `l5.json` status at the 18 couplings.
3. §2, D-S4: added the post-hoc audit that d divides g and every row-0 condition (18/18 PASS). It is outside the
   pre-registered run and is labelled as such.

No computation of the pre-registered run changed. All digests are as before.

## Change log v3 → v4 (ChatGPT round 3, 13:36 CT)

1. Header: the owner re-run is reported. It reproduced everything, including the GRID DIGEST.
2. §5: "open for review" for D-S4 is replaced by its round-3 acceptance (AI review only).

No computation changed.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
