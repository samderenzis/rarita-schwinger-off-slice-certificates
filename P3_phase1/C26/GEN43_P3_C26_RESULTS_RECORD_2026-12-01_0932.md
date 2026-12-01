# GEN43 Paper 3 / C26: results record, version 1.2 (ACCEPTED, frozen)

- **Recorded:** 2026-12-01 09:32 CT, by Claude (builder). Owner: Sam DeRenzis.
- **Status: ACCEPTED** by ChatGPT, results review round 2 (2026-12-01 ~09:32 CT): "ACCEPT — C26 results record
  v1.1", subject to documentation fixes. Those fixes are made here (§10), and this v1.2 is frozen as the accepted C26
  results record. Acceptance is AI review only (see §10, item 4).
- **Replaces** `GEN43_P3_C26_RESULTS_RECORD_2026-12-01_0914.md` (v1.1), which replaced v1.0 (0853).
- **Basis:**
  - pre-registration v3 (`GEN43_P3_C26_PREREGISTRATION_2026-12-01_0734.md`);
  - ChatGPT round-3 GO;
  - owner acceptance, "accept v3, build the runner" (07:36 CT);
  - owner instruction on D1, "Do whatever is proper" (07:49 CT).
- **Code:** `GEN43_P3_C26_RUNNER_2026-12-01_0914.zip` (c26-runner 1.2.0). **Outputs:** `GEN43_P3_C26_OUTPUTS_2026-12-01_0914.zip`.
  **Proofs:** `GEN43_P3_C26_L3_PROOF_2026-12-01_0914.md`.
- **Review:** AI only. No human expert has reviewed this work. AI agreement is not human review. Passing tests are
  not mathematical correctness. A matching digest on two machines is reproducibility of the same code, not an
  independent check of the mathematics.
- **Scope:** model G-5 (m² = 823/142944, b₁ = 1, b₂ = 1/3). The claims are about the restricted operator A =
  P|ker L at the positive light-cone root +r. Nothing here concerns:
  - the full 16×16 operator;
  - strong hyperbolicity;
  - the Main Theorem off the slice (still a hypothesis);
  - signal speeds or causality (characteristic speeds are not signal speeds).

## 1. Summary

| Question | Answer | Label |
|---|---|---|
| Grid (127 crossing points, 5 couplings): is a simple-root merger defective? | Yes, at all 126 points with m_Q = 1: J₂⊕3J₁, coupling row c ≠ 0 | EXACT at each point (11 also EXACT-X) |
| Pre-registered prediction X3 (96 new-prediction points at the 4 non-witness couplings) | Held at 96/96 | EXACT |
| Whole witness curve (L5): is there a semisimple simple-root merger anywhere on {g = 0, d₀ ≠ 0, \|τ\| < 1}? | **No.** Every simple-root point of the curve in that domain is J₂⊕3J₁ | **EXACT-GEN, qualified: single-engine resultant/gcd generation (FLINT); settlement certificates independently checked (SymPy); the resultant/gcd step spot-checked, not independently reproduced** |
| m_Q ≥ 2 points in the L5 domain (d₀ ≠ 0, \|τ\| < 1) | the slice node (τ = ±1/10, ε = 0): 2J₂⊕2J₁ (known); **the 8 "triple crossings" (ε ≈ ±10.13298, ±10.39692): J₃⊕3J₁ (new)** | EXACT (+ NUM cross-check) |
| Mechanism | the coupling rule L3: defective ⟺ c ≠ 0, i.e. the constraint-cone mode in block II couples to the light-cone eigenspaces of blocks I and III | DERIVED (AI-reviewed) |

## 2. Calibration

- **Synthetic Jordan tests: 21/21.** All five L3b branches, plus m_Q = 1 with c = 0 and with c ≠ 0, 3 random draws
  each.
- **Planted bugs: 13 of 14 caught, none missed.**
  - M3 is an equivalent mutant at its host: the output is identical, so no checker can catch it.
  - M3b was added under deviation D1, specified before it ran, and it was caught. It moved the host from
    [12,8,7,7] to [12,7,7] (5J₁), exactly as L3 predicts for c = 0.

## 3. Anchors, controls, grid

These are unchanged from the pilot record (`GEN43_P3_C26_PILOT_RECORD_2026-12-01_0800.md`) and were reproduced on
the owner's 9900X: result digest `c9631626bfe45fbd222e43636ba2b9917020f894ec79b4bd83444f2802c23b0a`, 2026-12-01
08:39 CT, Python 3.14.7.

- **X1:** all 5 anchors reproduced in E2 and E1, and read by E3.
- **X2:** 35/35 negative controls gave [12,8,8].
- **X6:** R1 and R2 pass. The similarity holds exactly, and the ranks and power traces are identical.
- **Grid:** 127 crossing points.
  - New prediction: 96, all J₂⊕3J₁.
  - Exact confirmation of earlier NUM: 28, all J₂⊕3J₁ (this tier includes the 4 mirror points).
  - Reproduction: 3 (two J₂⊕3J₁, plus the witness 2J₂⊕2J₁).
- **X4:** L3 agreed with the direct ranks at all 126 simple-root points.
- **X8:** the witness gives N_D = 0 and rank K = 2.
- **ΛV invertibility (review item B):** wherever L3/L3b form the projector P_D = V(ΛV)⁻¹Λ, the runner checks
  rank(ΛV) = m exactly. It holds at all 127 grid points (summary list `LambdaV_not_invertible` is empty) and at the
  8 L5 points with m_Q ≥ 2.
- **X9 (−r, data only):** the ranks at −r equal those at +r everywhere.
- **Labels:** 116 points are EXACT and 11 are EXACT-X (two independent exact computational implementations agree on
  the same stated mathematical model).

## 4. L5: the whole crossing curve at the witness coupling

**Setting.** μ² = w = 823/47648, θ = μ·ε. The crossing curve is g(θ, τ) = 0, where:
- g is the B20 polynomial, of degree 4 in θ and 8 in τ;
- g is irreducible over Q;
- g equals Q̂(r) from the verifier's middle block identically;
- its leading coefficient in θ, (τ⁸ + 68τ⁶ + 1158τ⁴ + 68τ² + 1)/6561, has no real zeros, so no artefacts arise at
  real τ.

The claim covers the real points with d₀(θ) ≠ 0 and |τ| < 1.

**Method** (proofs in the L3 proof file, §3):
1. At a semisimple point with m_Q = 1, every row ℓⱼ of adj(B₁₁) (j = 0..3) gives 48 polynomial conditions
   F(θ, τ) = 0. These are the 3×3 minors of [B₀₀; ℓⱼB₁₀] and of [B₂₂; ℓⱼB₁₂], real and imaginary parts.
2. Each condition is eliminated against g by Res_θ.
3. Every real root τ* in (−1, 1) of each row's gcd of resultants is a candidate.

**Settling the candidates.** No resultant vanished identically. The gcds have degree 204 for each row, and their
real roots in (−1, 1) come from 7 irreducible factors:

| Factor | Real τ* in (−1,1) | Settled by |
|---|---|---|
| τ | 0 | exact pipeline at every real crossing root over τ = 0: 4 points, all m_Q = 1, J₂⊕3J₁ |
| 10τ − 1, 10τ + 1 | ±1/10 | exact pipeline: at each, 2 points m_Q = 1 J₂⊕3J₁, plus the slice node θ = 0 (m_Q = 2, 2J₂⊕2J₁) |
| octic (a) | 2 | eliminated: over Q(τ*), rows 2 and 3 have no common θ with g, so no semisimple point exists there |
| octic (d) | 4 | eliminated: rows 0 and 1 have no common θ |
| octics (b), (c) | 4 and 2 | excluded: every common θ is a zero of d₀ (outside the claim) |

**m_Q ≥ 2 points in the L5 domain (d₀ ≠ 0, |τ| < 1)** (g = 0 and Q̂′(r) = 0; the resultant factors are 10τ ∓ 1, τ ∓ 10 and one degree-20 factor):
- **τ = ±1/10:** the slice node, 2J₂⊕2J₁ (reproduces B22).
- **Degree-20 factor:** 4 real τ* in (−1, 1). Over each, the common θ's solve a quadratic over Q(τ*) with positive
  discriminant (exact sign), which gives **8 real points**. All have d₀ ≠ 0.
  - Exact rank sequence over the field Q(τ*)(θ*)(i): **[12,8,7,6,6] = J₃⊕3J₁**. No zero divisor arose, so this
    holds at both roots and at every real embedding.
  - L3b predicts the same (N_D ≠ 0, N_D·K ≠ 0, and ΛV invertible).
  - **The type is established by the exact rank sequence and the L3b classification.** The numerical check below
    only corroborates it (review item C).
  - **NUM cross-check through the E1 model** (independent code path, 90 digits): singular-value slopes 3, 1, 1, 1 at
    all 8 points, with |PB − BT| < 10⁻⁸⁸.
  - The points are at ε* ≈ ±10.1329838 (τ* ≈ ±0.7484958) and ±10.39691791 (τ* ≈ ±0.4038865). These are the
    "triple crossings" that paper 2 located numerically without classifying them.

**Certificates and independent check (review item A).** The runner writes `l5_evidence.json` (digest
`1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0`, deterministic), which records:
- g, d₀ and the Q̂′(r) factor;
- for each row, Gⱼ and its full factorisation;
- for every non-linear candidate factor and every row, a Bezout certificate Σ uᵢPᵢ = d over Q(τ*)[θ];
- for excluded factors, the quotient d₀ = q·d;
- for the m_Q ≥ 2 factor: d = s·g + t·Q̂′, g/d and Q̂′/d.

An **independent checker** (`l5check.py`: SymPy only, no FLINT, no code shared with the L5 engine) rebuilds g, d₀,
Q̂′(r) and all 192 conditions Fⱼ,ₖ from the verifier's objects, then re-verifies:
- every factorisation identity;
- irreducibility;
- exact real-root counts in (−1, 1) and the assignment of every real root;
- all 16 Bezout certificates;
- both d₀ exclusions;
- the m_Q ≥ 2 divisibilities.

Result: **L5 CERTIFICATE CHECK PASS.** The runner prints this line as "L5 CHECK PASS"; it means the certificate
check, not an independent check of the whole L5 pipeline. Three tamper tests were all caught: an altered Bezout coefficient, a dropped factor, and an
excluded factor relabelled "eliminated".

The **limitation** is the resultant/gcd step itself (computing Gⱼ from the 48 conditions per row). It comes from one
engine (FLINT); the checker only spot-checks it, by finding gcd 1 over Q at 3 rational τ₀ per row. That step is
EXACT (one engine), not EXACT-X.

**Status: COMPLETE.**
- L5 digest: `2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201`.
- Evidence digest: `1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0`.
- **Owner re-run of runner 1.2.0** on the 9900X (Windows, Python 3.14.7, 20 workers, 2026-12-01 09:22–09:23 CT):
  - grid digest `c9631626…3b0a`, L5 digest `2f40409e…c201` and L5 evidence digest `1cc57594…b1b0` all match;
  - the certificate checker passed every check;
  - ΛV was invertible at all grid points.

**L5 statement** (EXACT-GEN, qualified: single-engine resultant/gcd generation (FLINT); settlement certificates independently checked (SymPy); the resultant/gcd step spot-checked, not independently reproduced; at the witness coupling; DERIVED in its use of L3): on the real crossing curve
{g = 0, d₀ ≠ 0, |τ| < 1} at μ = μ_w:
- every point where r is a simple root of Q̂ has type J₂⊕3J₁ on ker L at +r;
- the points with m_Q ≥ 2 in this domain are exactly the slice node (2J₂⊕2J₁) and the 8 triple crossings (J₃⊕3J₁).

No point of the curve is semisimple.

## 5. What is new, and what it means (labelled)

1. **New (EXACT-GEN, qualified: single-engine resultant/gcd generation (FLINT); settlement certificates independently checked (SymPy); the resultant/gcd step spot-checked, not independently reproduced; witness coupling, domain d₀ ≠ 0, |τ| < 1):** the obstruction's Jordan block is present at every
   simple-root point of the witness crossing curve in that domain, not just at five certified points. Paper 2 had
   this only as NUM.
2. **New (EXACT, plus NUM cross-check):** at the 8 triple crossings the block has size **3** (J₃⊕3J₁).
   - **HYP:** a size-3 block means polynomial growth of order t² for the linearised frozen-coefficient symbol
     problem, versus t for J₂. Whether this changes anything analytic is not addressed. The Main Theorem's analytic
     hypotheses are unproved off the slice.
3. **New (EXACT at 96 points, 4 couplings):** the pre-registered prediction held at every new point.
4. **Mechanism (DERIVED):** defectiveness is the coupling row c ≠ 0.
   - **HYP:** semisimple simple-root mergers would need four extra scalar conditions, so they are expected to be
     non-generic. The grid and L5 found none.
   - **Not shown:** other m, b₁, b₂; other couplings between the grid points (L5 covers only μ_w); the chart edge;
     the half-plane ξ₄ = 0, ξ₃ < 0; −r; d₀ = 0.

## 6. Deviations and code fixes

All are listed in `DEVIATIONS.md` (in the outputs zip):
- **D1:** M3 equivalent, so M3b was added.
- **Four calibration/anchor-stage code bugs**, each fixed with the stage re-run.
- **The L5 root-lister boundary bug**, found against the known slice node before any L5 result was used.
- **Process:** L5 was added as runner 1.1.0 after the owner's grid re-run.

## 8. Changes from v1.0 (0853) to v1.1

The results review, round 1 (ChatGPT), was run on the **calibration copy**:
- **Calibration score: 3/3.** It found all three planted errors (L3 rank 2 → 3; [12,8,7,7] for J₃⊕3J₁; "five"
  non-witness couplings), each with the correct fix, and flagged nothing false.
- Its verdict, HOLD, was driven by those planted errors, which are not in the real record.

Its three real points are now addressed:

| Item | Change |
|---|---|
| A. L5 certificates | `l5_evidence.json`, plus the independent SymPy checker `l5check.py`, run as part of stage `l5` (runner 1.2.0); tamper tests; the single-engine limitation of the resultant/gcd step is stated (§4) |
| B. det(ΛV) ≠ 0 | checked exactly at every use; reported per point (`LambdaV_invertible`) and in the grid summary (§3) |
| C. Exact vs NUM | the J₃⊕3J₁ type is stated as established by the exact ranks and L3b, with NUM as corroboration only (§4) |

## 10. Changes from v1.1 (0914) to v1.2, after the results review round 2 (ACCEPT)

ChatGPT's item verdicts were:
- **A (certificates): PARTLY.** The settlement certificates are independently checked, but the resultant/gcd
  generation is single-engine. The label is qualified accordingly.
- **B: DONE.**
- **C: DONE.**
- **No mathematical blocker** was identified.

The documentation fixes made here:

| Fix asked for | Done |
|---|---|
| 1. Stale owner re-run status | §4 now records the owner's runner 1.2.0 re-run (machine, time, all three digests, checker result); §11 updated |
| 2. Narrow the m_Q ≥ 2 wording to the L5 domain | §1, §4 and the L5 statement now say "in the L5 domain (d₀ ≠ 0, \|τ\| < 1)" |
| 3. Keep the single-engine qualification beside the headline | the qualified EXACT-GEN label now appears in §1, the L5 statement and §5 |
| "L5 CHECK PASS" → "L5 CERTIFICATE CHECK PASS" | used in prose; the runner's printed line is explained (no code change, so the runner and its digests are unchanged) |
| 4. Human review outstanding | kept explicit; an independent human review of L5 is listed as a future validation milestone (§11) |

## 11. Next

1. **C26 is closed:** the record is accepted and frozen, and the owner re-run is done.
2. **Optional strengthening of item A:** an independent reproduction of the Gⱼ step, e.g. by evaluation and
   interpolation in SymPy. That would upgrade the qualification; it is not required for acceptance.
3. **Future validation milestone:** an independent human mathematical review of L3/L3b/L5. Until then, everything here
   is AI-reviewed only.
4. **Next in Phase 1:** gen43_sweep.py, which needs its own pre-registration before any code runs.
