# GEN43 Paper 3, plan v5.2, Stage 0 (independent re-derivation): results record, revision 2

- **Recorded:** 2026-12-06 16:30 CT; revision 1 2026-12-07 about 12:05 CT; **revision 2** about 12:10 CT (R24 only: the AGREE evidence categories), by Claude (builder). AI review only; no human expert has reviewed this work.
  - Revision 1 applies ChatGPT's round-2 review: ACCEPT WITH CHANGES, R19–R23 (GEN43_P3_STAGE_0_RESULTS_REVIEW_R2_CHATGPT_2026-12-07_1154.md).
  - Round 1 (calibration): ChatGPT found 3 of 3 planted errors (GEN43_P3_STAGE_0_RESULTS_REVIEW_R1_CHATGPT_2026-12-07_1152.md).
  - No result changed. The additions are reporting only, taken from the same run's output files. §13 maps each change.
- **Pre-registration:** GEN43_P3_STAGE_0_PREREGISTRATION_2026-12-06_1325.md (v4), as amended by GEN43_P3_STAGE_0_AMENDMENT_A01_V3_2026-12-06_1430.md (A-0-1 v3).
  - v4: ChatGPT round 4 ACCEPT. The owner ratified D-0-1 and authorised the run at 13:22 CT.
  - A-0-1 v3: ChatGPT ACCEPT. The owner ratified it at 14:25 CT.
- **Run:** official run 1, started 14:25 CT, on the builder's machine (2 workers). Nothing was edited during the run.
- **Runner:** gen43-stage0 1.0.0 (2026-12-06; pre-registration v4 + Amendment A-0-1 v3); CPython 3.13.18; python-flint 0.9.0; SymPy 1.14.0 (E1 and the frozen code only; route N imports none).

## Outcome: **AGREE**

| Part | Result |
|---|---|
| G0 (E1 against E2 on the model, 46 points) | PASS |
| Route N against E1 and E2 | PASS. I1–I6 and F at the 46 frozen points (with the general-mode identities); I7a at the 4 B0 points; I7b per object and per point; I8 at the 277 stored format-(i) points; the 59 format-(ii) records excluded |
| Route N′, a basis-covariance check (same code, conjugated representation) | PASS |
| Must-detect mutants (Z3, Z4, Z5, Z6, Z7, Z8) as expected | yes |
| Stop conditions | none |
| Environment and input manifest, end equal to start | yes (478 frozen input files, 15 Stage 0 code files) |

**What AGREE means, and what it does not** (v4 §8, unchanged by A-0-1).

It means the following. Every item below is a **required component** of the AGREE outcome: the comparator's per-point
and overall pass conditions include all of them.

1. **Exact polynomial identities.**
   - In the general mode, symbolic in m, λ, q, b₁, b₂, π′ and ξ: S9 (the divergence identity on this background), F, I3,
     I3′ and K5/I2.
   - At each of the 46 frozen points, as polynomials in (x, θ, τ) at the point's μ:
     - G0-a (d₀), G0-b (χ_res), G0-d′ (E2's chart) and G0-e (quotient division, L P = C₁L) between E1 and E2;
     - I1 (d₀), I4 (χ_full), I5 (χ_res) and I6 (Q̂, g) between N and E1, E2 and ctx_free.
2. **Exact structural checks, per object and per frozen point (I7b).**
   - For E2's chart object: B07, B08 and B09.
   - For N's and N′'s T: the B09 exact division, the evenness of Q̂, and the generic eigenspace dimensions over
     Q(i)(θ, τ).
   - These are exact statements about each matrix, not comparisons between routes.
3. **Exact pointwise comparisons** (exact arithmetic in each point's number field, not polynomial identities):
   - G0-c and I8: rank sequences at ±r at the **277 stored format-(i) points**, N = E1 = E2, and equal to the frozen
     record where it holds ranks;
   - G0-d: E1's kernel checks and determinant check at those points and at 3 sample points per frozen point.
4. **Exact chain checks (I7a)** at the **4 B0 points**: H3 and H12 with N's (and N′'s) P and L.

AGREE holds because all four categories passed, for N and for N′, with every must-detect mutant as expected and no stop
condition.

It does **not** mean:
- that the two routes' restricted operators are similar at every covector;
- that any Jordan type is re-classified (rank sequences are compared only at the 277 stored points);
- that the 59 format-(ii) m_Q ≥ 2 records were checked (they were listed, not re-ranked: A-0-1 part A);
- that the physical model is right;
- that Proposition 3.2 is proved in general;
- that the ε ≠ 0 parameter map has a paper derivation;
- that anything holds between the frozen points;
- human verification.

## 1. Run digests (from the append-only run log)

- `STORED POINTS sha256 = 5c07ec26f9a8b0195ce873119981155a99dd29a528211d11711fffcf22ceb771  (coordinates-only copy for N: a5a3d18910f744ba451af298740f81fc6766bb8fb70a24181f0e0caf3e9df432)`
- `N INVARIANTS sha256 = fa0dc2b13d3dde55c42c134b5da38f19e9d76ac81f9f71073c4b14bf2dd459c3  (n_invariants.json: 46 points; written before any comparison; audit: no forbidden Python open event was observed)`
- `NPRIME INVARIANTS sha256 = edb10f2f3c6419932c0294d746d0fa819a8f3cd17a65f856a435580ca083f4a3  (nprime_invariants.json: 46 points; written before any comparison; audit: no forbidden Python open event was observed)`
- `COMPARISON sha256 = 13fc4fa7ca9cd286c0461eaa044b442af70abeb61433c61bd2247ac46edca28c`
- Run log: 51 lines, hash-chained. Final line SHA-256: `1c2d0ab99dce5d14acd501c7fbfbb8588a28f1bf3c07b112e368496650abdf1e`.
- Stored-point lists (A-0-1 optional suggestion 1):
  - 277 format-(i) points: `stored_points.json` SHA-256 `5c07ec26f9a8b0195ce873119981155a99dd29a528211d11711fffcf22ceb771`;
  - 59 format-(ii) records: `mq2_records.json` SHA-256 `08282c657aed41448d6f15dbf1f08821629b4972612dc3b407f4af175007550b`;
  - 46 frozen points: `frozen_points.json` SHA-256 `d0ca9f01849054378552a556e4b71e24f912542408f74ca95f13f47fa0ad76a8`.
- Stored points by source: {"B0 chain": 4, "C26 grid": 127, "S1 rational candidate": 82, "S2 rational candidate": 32, "b2=1 pointwise": 32}.

## 2. Gate G0: E1 against E2 on the model (v4 §4; R16)

Z6 calibration, run first (E2's d₀A + (d₀/7)I₁₂ at the witness): G0-b reported a DISCREPANCY, as required.

| Frozen point | G0-a d₀ | G0-b χ_res | G0-c ranks E1 = E2 (stored points) | G0-d E1 kernel + det (stored / samples) | G0-d′ LK = 0 / rank K / PK = KA | G0-e quotient / LP = C₁L | Pass |
|---|---|---|---|---|---|---|---|
| S1_k00 | yes | yes | yes (32) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k01 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k02 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k03 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k04 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k05 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k06 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k07 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k08 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k09 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k10 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k11 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k12 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k13 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k14 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k15 | yes | yes | yes (32) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k16 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k17 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k18 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k19 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k20 | yes | yes | yes (24) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k21 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k22 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k23 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k24 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k25 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k26 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k27 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k28 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k29 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k30 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k31 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k32 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k33 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k34 | yes | yes | yes (0) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_k35 | yes | yes | yes (16) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S1_wit | yes | yes | yes (45) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_5_m2=823_142944 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_4_m2=823_142944 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_2_m2=823_142944 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=2_3_m2=823_142944 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_3_m2=823_571776 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_3_m2=823_285888 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_3_m2=823_71472 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_3_m2=823_35736 | yes | yes | yes (4) | yes / yes | yes / yes / yes | yes / yes | PASS |
| S2_b2=1_m2=823_142944 | yes | yes | yes (32) | yes / yes | yes / yes / yes | yes / yes | PASS |

G0 establishes these invariants as polynomial identities in (x, θ, τ) at each point's μ. It does not establish similarity of the two restricted operators at every covector (v4 §4, R3).

## 3. Route N and N′: general-mode checks (v4 §2, S1–S15; §5, K1–K9)

| Check | N | N′ |
|---|---|---|
| S9: second- and first-derivative terms cancel; zeroth order constant (divergence identity on the background) | yes | yes |
| S9: S^ρ read off the identity equals formula (3) | yes | yes |
| S5: Lemma 3.1 (INT), general 2-form F | yes | n/a |
| S3: dA = F | yes | yes |
| S6: Ω_C = ¼ω_{AB}(e_C)Γ^AΓ^B and the covariant derivative D built from the derived ω, X and iqA | constructed; checked only indirectly, through S9 (whose derivative cancellation needs the correct Ω and ω terms) and Z5 | same |
| S7: R^ρ = Γ^{ρνσ}(D_νψ)_σ on jets (Γ^{ABC} computed by antisymmetrisation) | constructed; checked through S9, S10, S12, S13 (principal coefficients constant) and F | same |
| S11: ψ₀ = WΦ with W = −(S⁰)⁻¹S^k, using S9's S^ρ; d₀ = det S⁰ | constructed; d₀ checked by K1 and I1; W checked through F, whose displayed formula contains −Γ^{0ij}(S⁰)⁻¹S^k | same |
| K6: Einstein tensor (derived from the metric) | yes | yes |
| K7: connection ω (derived by Koszul) equals paper §2.1 | yes | yes |
| S10: ∂_t coefficient gives M = [Γ^{0ak}] | yes | yes |
| S10: det M ≠ 0 | yes | yes |
| S12: R⁰ has no ∂_t and no ψ₀ | yes | yes |
| F: derived P equals the paper's displayed formula | yes | yes |
| I3: L P = C₁L with the fixed C₁ (Γ and ξ only) | yes | yes |
| I3′: Prop. 3.5's C equals C₁ | yes | yes |
| I3′: L P = C L | yes | yes |
| K1: det S⁰ at the witness slice (paper Table 1) | yes | yes |
| K2: spectrum of P(ξ*) at π′ = ½ | yes | yes |
| K3: dim ker(P − r)^j = 4, 6, 6 | yes | yes |
| K4: rank L(ξ*) = 4 | yes | yes |
| K5 / I2: N: L L† = 3|ξ|²I₄. N′: L′(S S†)L′† = 3|ξ|² U U†, S = I₄ ⊗ U (A-0-1 E). Symbolic ξ | yes | yes |
| K8: q set to λ√(2/3)m (= lt·m/3), then λ → −λ with q following; S^ρ, det S⁰, P, L unchanged (A-0-1 F) | yes | yes |
| K9: char. polynomial at ξ*, symbolic π′ (Prop. 5.1(c)) | yes | yes |
| Clifford relations | yes | yes |
| Blind boundary (Python open events) | no forbidden Python open event was observed | no forbidden Python open event was observed |

K1 value from N: det S⁰ = 3063716808343140625/132101812606622109696 (paper: 3063716808343140625/132101812606622109696).

## 4. Invariants at the 46 frozen points (v4 §6)

| Frozen point | I1 d₀ = E1 = E2 | I4 χ_full = E1 | I5 χ_res: direct = quotient = E1 = E2 | I6 Q̂, g = ctx_free; Q̂ even | I7b N: B09, dim ker = 4 | I7b E2: checker; = handlers | I8 ranks (N = E1 = E2 = record) | N | N′ |
|---|---|---|---|---|---|---|---|---|---|
| S1_k00 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (32) | PASS | PASS |
| S1_k01 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k02 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k03 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k04 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k05 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k06 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k07 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k08 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k09 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k10 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k11 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k12 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k13 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k14 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k15 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (32) | PASS | PASS |
| S1_k16 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k17 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S1_k18 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k19 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k20 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (24) | PASS | PASS |
| S1_k21 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k22 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k23 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k24 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k25 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k26 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k27 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k28 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k29 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k30 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k31 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k32 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k33 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k34 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (0) | PASS | PASS |
| S1_k35 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (16) | PASS | PASS |
| S1_wit | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (45) | PASS | PASS |
| S2_b2=1_5_m2=823_142944 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_4_m2=823_142944 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_2_m2=823_142944 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=2_3_m2=823_142944 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_3_m2=823_571776 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_3_m2=823_285888 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_3_m2=823_71472 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_3_m2=823_35736 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (4) | PASS | PASS |
| S2_b2=1_m2=823_142944 | yes | yes | yes | yes; yes | yes, yes | yes; yes | yes (32) | PASS | PASS |

**I7b, structural hypotheses, reported per object (R20).** The checks are the same at all 46 points.

| Object | Check | Result |
|---|---|---|
| E2 chart (independent checker) | B07: block-zero pattern (rows 0–3 × cols 4–11, rows 8–11 × cols 0–7) | holds at 46/46 |
| E2 chart (independent checker) | B08: all 3×3 minors of d₀A₀₀ − r d₀ and d₀A₂₂ − r d₀ vanish; generic rank 2 | holds at 46/46 |
| E2 chart (independent checker) | B09: exact division by d₀¹¹(x² − r²)⁴; Q̂ even; Q̂ = det(x d₀ − d₀A₁₁)/d₀³ | holds at 46/46 |
| E2 chart | independent checker agrees with the frozen handlers (B07, B08, B09 all CERTIFIED) | 46/46 |
| N's T_N | B09: exact division of χ_res by d₀¹¹(x² − r²)⁴ | holds at 46/46 |
| N's T_N | Q̂_N even in x | holds at 46/46 |
| N's T_N | generic dim ker(T_N − r) over Q(i)(θ, τ) | 4 at 46/46 |
| N's T_N | generic dim ker(T_N + r) over Q(i)(θ, τ) | 4 at 46/46 |
| N′'s T | the same four checks | hold at 46/46 |

B07 and B08 are statements about E2's chart basis. They are not applied to N's matrix, which is in another basis.

**Sample points (G0-d).** At all 46 points the first three candidates, (1/7, 1/5), (−2/9, 1/3) and (3/11, −2/7), had d₀ ≠ 0. No candidate was rejected.

**Determinant methods actually used** (A-0-1 part C; partitions and bounds are in the output JSON):

- N χ_full: bipartite-schur at 46 points.
- N χ_res: bipartite-schur at 46 points.
- N′ χ_full: theta-interpolation at 46 points.
- N′ χ_res: theta-interpolation at 46 points.
- E1 χ_full: bipartite-schur at 46 points.
- E2 χ_res: bipartite-schur at 46 points.

## 5. I7a: the stage-B0 hypotheses H3 and H12 at the 4 B0 points (with N's P and L)

The stored chain v → w is given in the paper's representation. N maps it into its own representation with an intertwiner built from the paper's own text (§2.2), then checks it.

| Point | Route | H3 d₀ ≠ 0 | L v = 0 | L w = 0 | (P − r)v = 0 | (P − r)w = v | v ≠ 0 |
|---|---|---|---|---|---|---|---|
| P0273 | N | yes | yes | yes | yes | yes | yes |
| P0274 | N | yes | yes | yes | yes | yes | yes |
| P0275 | N | yes | yes | yes | yes | yes | yes |
| P0276 | N | yes | yes | yes | yes | yes | yes |
| P0273 | N′ | yes | yes | yes | yes | yes | yes |
| P0274 | N′ | yes | yes | yes | yes | yes | yes |
| P0275 | N′ | yes | yes | yes | yes | yes | yes |
| P0276 | N′ | yes | yes | yes | yes | yes | yes |

## 6. I8: rank sequences at the 277 stored format-(i) points

277 points; mismatches: 0. At each point N's ranks at +r and −r are compared with fresh E1 and E2 ranks and, where the frozen record holds them, with the stored ranks.

| Source | Points | Mismatches |
|---|---|---|
| B0 chain | 4 | 0 |
| C26 grid | 127 | 0 |
| S1 rational candidate | 82 | 0 |
| S2 rational candidate | 32 | 0 |
| b2=1 pointwise | 32 | 0 |

The 59 format-(ii) m_Q ≥ 2 records (algebraic τ, θ not stored) were **listed, not re-ranked** (A-0-1 part A). Their types stay as in the frozen records and are not covered by this stage.

## 7. Comparator calibration: mutants (v4 §7; A-0-1 B)

Ray-mode invariants are **witness-point tests** (b₂ = 1/3, m² = 823/142944, w = 823/47648), not tests over all 46 points. General-mode checks run for every mutant. The complete per-mutant outcomes are in mutant_Z*.json and in comparison.json, under "mutants".

| Mutant | Expected | Observed | As expected |
|---|---|---|---|
| Z3 (π′ term sign flipped) | AGREE I1, I2, I4, I5, I6; DISCREPANCY F, I3 | I1 yes, I2 yes, I4 yes, I5 yes, I6 yes; F holds **no**, I3 holds **no** | yes |
| Z4 (ω¹₂(e₂) sign) | K7 mismatch; downstream recorded, not predicted | K7 holds **no**. Downstream: K6 no, S9 no (S^ρ_div ≠ S^ρ_form), K1 no, K3 no, K8 no, K9 no; K5, F, I3 and I3′ still hold (they do not involve ω); the witness ray-mode run stopped with EXACT-ARITHMETIC FAILURE (2 odd-parity terms do not cancel), so I1 and I4–I8 have no values there | yes |
| Z5 (lower-order terms dropped, evolution path only) | AGREE in every invariant (I1–I8, F) | I1 yes, I2 (K5) yes, I3 yes, I3′ yes (C = C₁, L P = C L), I4 yes, I5 yes, I6 yes (Q̂ and g), I7a yes (all 4 chains identical to N's), I7b yes (B09, Q̂ even, generic dim ker 4/4), I8 yes (witness stored points), F yes; S9 and K1–K9 also unchanged | yes |
| Z6 (E2 shift) | DISCREPANCY in G0-b | detected yes | yes |
| Z7 (digest tamper, on a copy) | PROCESS FAILURE | the comparator refused the tampered copy: its SHA-256 did not equal the first logged N INVARIANTS digest, verdict PROCESS FAILURE | yes |
| Z8 (S⁰ → 2S⁰) | DISCREPANCY in I1 | I1 equal **no** | yes |
| Z1 probe (Pauli coefficient −¼ in X) | DISCREPANCY in I1 (finding) | I1 equal **no**; S9 holds **no** | finding |
| Z2 probe (b₂ → 1/b₂) | DISCREPANCY in I1 (finding) | I1 equal **no** | finding |

## 8. Finding: the inequivalent representation (Γ⁴ → −Γ⁴), at the witness only

- Orientation Γ⁰Γ¹Γ²Γ³Γ⁴ = 0 + 1i.
- Equal to N at the witness: I1 yes, I4 yes, I5 yes, g yes, I8 yes.
- K1 yes, K3 yes, F yes.
- This matches the paper's §5.4 statement. It is a finding, not a pass criterion.

## 9. Claims table (provenance categories of v4 §2)

| Claim | Status | Provenance |
|---|---|---|
| S^ρ follows from the field equations on this background (the divergence identity cancels all derivative terms) | checked exactly | derived (N), from the paper's definitions |
| d₀ = det S⁰, ker L invariance, χ_full, χ_res, Q̂ and g agree across N, E1, E2 at the 46 points | compared, equal | compared |
| E1 and E2 agree on d₀, χ_res and kernel invariance as polynomial identities | compared, equal | compared |
| Rank sequences at 277 stored points | equal | compared |
| 59 m_Q ≥ 2 records | not re-ranked; outside AGREE | listed only |
| Background geometry, couplings X, Ŷ, field equations, reduction | given | given (paper) |
| Parameter map ε ≠ 0 (λ = μ/(√6m), q = (1 + ε)μ/3) | given | given (frozen documentation); not a paper derivation |
| Proposition 3.2 in general | not re-proved | taken from the paper |

## 10. Deviations and disclosures

- **D-0-1** (ratified 13:22 CT): starting point is the paper's field equations; there is no action.
- **A-0-1 v3** (ratified 14:25 CT): stored-point scope (A); witness-point mutant tests (B); exact determinant methods (C); covariant K5 for N′ (E); K8 on the Pauli slice (F); precedence (D).
- **D-0-2 development runs**, before the official run: at non-frozen points only, (b₂, m², w) = (2/5, 823/142944, 9/400) and (3/7, 823/142944, 1/64); plus the paper's witness slice for K1 and K9. They are not official results. What they found and what was fixed:
  - a parity-reduction defect in N's specialisation (odd terms compared before collection);
  - JSON integer types;
  - mutant processes crashing instead of recording;
  - K8 first coded off-slice, and K5 for N′ in its non-covariant form. Both went to A-0-1 parts E and F before the run.
- **Shared arithmetic (disclosed).** E1's and E2's characteristic polynomials are computed by the same determinant routines as N's (n_ring / n_ray). Independence lies in the matrices, not in the determinant code. K9 and the development equality check (bipartite reduction against direct elimination) test those routines.
- **Author.** One AI builder (Claude) wrote N, the E1/E2 wrappers and the comparator.
- **D-0-4 (owner re-run, 2026-12-06 16:27–16:43 CT, 20 workers, Python 3.14.7; R19).**
  - Same runner: driver SHA-256 49968FC9…8BC8 matches. Same stored-point digest 5c07ec26…b771.
  - The owner's run also gave **AGREE**: every step PASSED, no stop conditions, manifest end equal to start.
  - **Reproduced byte for byte:** 15 of the 16 repro lines (every canonical result file: frozen and stored points, the 59-record list, gate, N, N′, the inequivalent representation, all mutants, the comparison). Every per-point result is therefore identical.
  - **Content-equivalent only:** the polynomial directory (816 files).
    - Builder's byte digest: `f97e30a2ee60e924ac35e49288eda90bbac042f04c1cce248ae7b693387b1565`.
    - Owner's byte digest: `3198b69940505391b585371be86591b676b2d208c4c20283e6ce3a3179107839`.
    - Cause: 494 of the 816 files are written with indentation, so they contain newlines. Python on Windows writes these as CRLF.
    - Converting the builder's files LF → CRLF reproduces the owner's polynomial digest **exactly** (checked by the builder). The same substitution in the combined digest gives the owner's `ALL` exactly: `6620135bc9838fc9c3665df59a2f64c40032a133744366152c0dda1b97e3e740` (builder, as written: `b5fedebe…facca`).
    - Content equivalence holds independently of line endings: the canonical n_invariants.json, nprime_invariants.json and gate.json, which reproduced exactly, contain the content digest of every polynomial.
  - This is a cross-platform byte difference, not a difference in any result. v4 §14 literally asks that "every digest" reproduce, so the owner is asked to accept this documented exception explicitly (§12). It is not presented as literal digest equality.
- **python-flint.** That it reads no data files at run time is an implementation assumption. The audit hook covers Python open events only. The binary digests are in the manifest.

## 11. Reproduction digests (owner re-run)

```
041ca64e79b7ab2c0b37125f6683d436462566538a395b23965d057d94affa5a  frozen_points.json (canonical, timings removed)
347a5a89fd4e59024c120ea4132afa350be8d62a66fcb1ef3782b824173e878e  stored_points.json (canonical, timings removed)
8215d1e31897ca17bb4697256cb76bdc80f5a4e638ea64a3d7555ea84342dc21  mq2_records.json (canonical, timings removed)
35bace4b4dd8595a16a36b3f2fd273f9d1efd2a3aaef6a94c233bfda55dce76b  gate.json (canonical, timings removed)
b3eed4635ab5e7e0ecedb80ceb31b58db7796a237ce560e061bd8bd65eaa12bf  n_invariants.json (canonical, timings removed)
95af0791a865fdb3949f6b4d768d649f26dcf7d948231fe98cdcd11dc783dd45  nprime_invariants.json (canonical, timings removed)
e48f17d01e7d5bcec8c9d5c302fdc9b5c4a3bff2abf35fbb8f8d767ea4bf6ddb  inequivalent.json (canonical, timings removed)
546c3ffd665bca99ce94cef32f42602e3e43b4ac815ddbde54c578a36eb516bc  mutant_Z1.json (canonical, timings removed)
9751cff376b00fbe4db17fb51711287e8ef765bfa3fb11f786ab9e819a068f96  mutant_Z2.json (canonical, timings removed)
c42481b722c8f5883a1ed6cf2e29a6613a9cf8c8204eeac23fd53aeaf1d598e2  mutant_Z3.json (canonical, timings removed)
aef6d097dc1fa2981522107ced85b5113b2defb8788d94f236d0964eeb5f3d15  mutant_Z4.json (canonical, timings removed)
a4d40bc164708ed19032a5480cdea16dcbee7c3b5121002b65421951bdf37d79  mutant_Z5.json (canonical, timings removed)
54507bc74fc18a6cc3ddc61d6cf642f126b26651a78589dc019cbb5376dea505  mutant_Z7.json (canonical, timings removed)
2955779c525962ddb5579cde428f70a6184bcaab55462a6da963786afeb365d1  mutant_Z8.json (canonical, timings removed)
1df9bef24df5a6c44f952ef684994ad99b13a0f6393810c938e45fa375a19880  comparison.json (canonical, timings removed)
f97e30a2ee60e924ac35e49288eda90bbac042f04c1cce248ae7b693387b1565  polys/ (816 polynomial files, each hashed as written)
b5fedebec5f5660a77d999207e79860f651d55670269984ba00014d7e8acfcca  ALL (combined)
```

## 12. Exit (v4 §14)

Done:
- ChatGPT round 1: calibration, 3 of 3 planted errors found.
- ChatGPT round 2: ACCEPT WITH CHANGES, applied in this revision.
- Owner re-run: AGREE, reproduced with the D-0-4 line-ending exception.

Remaining:
1. ChatGPT's final review of this revision.
2. The owner's acceptance of Stage 0, **including explicit acceptance of the D-0-4 exception**.

Then, on AGREE, Stage 2 (b₂ = 1) may be pre-registered.

## 13. Revision 1 change map

| Change | Where |
|---|---|
| R19: D-0-4, the polynomial-file byte exception and content equivalence | §10, §12 |
| R20: I7b reported per object and check | §4 |
| R21: S6, S7, S11 status | §3 |
| R22: complete Z5, Z4 downstream, Z7 explicit | §7 |
| R23: scoped AGREE wording | Outcome table, AGREE statement |
| Optional: covariant K5 equation, K8 substitution, sample points | §3, §4 |
| R24 (revision 2): AGREE evidence categories (polynomial identities, structural checks, pointwise and chain checks); I7b stated as a required component | AGREE statement |
