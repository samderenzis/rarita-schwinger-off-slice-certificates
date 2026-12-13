# GEN43 Paper 3, plan v5.2, Stage 2 (equal spheres, b₂ = 1, +r branch): results record, version 3

- **Recorded:** v1 2026-12-07, about 14:30 CT; v2 about 14:45 CT; **v3 about 15:00 CT**, by Claude (builder).
  - v3 answers ChatGPT results round 2 (ACCEPT WITH CHANGES, R6–R9;
    GEN43_P3_STAGE_2_RESULTS_REVIEW_R2_CHATGPT_2026-12-07_1453.md); §16 maps each change. v1 and v2 are kept unedited.
  - v2 answers ChatGPT results round 1 (GEN43_P3_STAGE_2_RESULTS_REVIEW_R1_CHATGPT_2026-12-07_1427.md); §15 maps each
    point.
  - v2 adds the owner's re-run (§13) and two further post-run diagnostics (§9, §4a).
  - v1 is kept unedited.
- **Status:** not human-verified. **Review is AI only; no human expert has reviewed this
  work.**
- **Pre-registration:** GEN43_P3_STAGE_2_PREREGISTRATION_2026-12-07_1310.md (v4), SHA-256
  `d7fd6addab7e2e8676fc00e7f2f2262ea521a30e1f1e8ece210a8e5da76de2ca`.
  - ChatGPT round 4 gave ACCEPT.
  - The owner ratified v4 and authorised the run at 12:51 CT.
- **Run:** official run 1, on the builder's machine with 2 workers.
  - Started 13:54:53 CT; finished 14:07:23 CT; 750 s of wall-clock time.
  - Nothing was edited during the run: the code's SHA-256 list was taken before the start and was identical after the
    end.
- **Runner:** gen43-stage2 1.0.0. Environment: CPython 3.13.18, python-flint 0.9.0, SymPy 1.14.0 (SymPy is used by the
  frozen E2 code only).
  - The Stage 0 code is included unchanged. All 15 files are SHA-256-pinned to the Stage 0 run manifest, and the
    driver refuses to start if any differs.
- **Point:** the frozen b₂ = 1 point only: b₁ = b₂ = 1, m² = 823/142944, w = μ² = 823/47648, π′ = ½.

## Outcome: **CLASSIFIED** (all four lines)

**The answer to the Stage 2 question.** At b₂ = 1 on the +r branch, the real crossing set in the admissible domain
−1 < τ < 1 is exactly four lines θ = θ_k. On every line, at **every** admissible point:
- m_Q = 1, so every admissible point is a **simple crossing**;
- the rank sequence of (A − r)^j, j = 0..12, is 12, 8, 7, 7, …, 7, so the Jordan type is **J₂⊕3J₁**.

There are **no exceptional points** in the open domain. Both routes agree on every registered quantity.

| Part | Result |
|---|---|
| L-1 crossing set: routes equal (λ = 1), shape, A1, A2, L3b, d₀ ≠ 0 on the lines | PASS |
| Calibration C1–C7 | all seven as expected |
| L-2 line classification, E2 and N, Smith form = direct elimination | 4/4 lines CLASSIFIED |
| Mutants Z-A, Z-B | both detected |
| Owner re-run (20 workers, Python 3.14.7) | all 29 reproduction digests identical |
| L-3 stored points (A3) | 32/32 on the lines; line type = stored type = direct type, both routes |
| L-4 sphere exchange | PROVED; L-4c symmetric (vacuously: no exceptional point in (0, 1)) |
| L-5 θ → −θ pairing | finding only (§8) |
| Stop conditions | none |
| Environment and input manifest, end against start | equal (478 frozen input files, 15 Stage 0 files, 10 Stage 2 files) |

**Boundary τ = ±1: the registered endpoint classification is invalid as a classification of the symbol (§9).**
- The registered computation reports 5J₁ at τ = ±1, but both routes' kernel charts degenerate exactly there. So those
  rows describe the charts, not the restricted symbol.
- Two chart-free post-run diagnostics, by route N and by E1, both give J₂⊕3J₁ there. They are diagnostics, not a
  registered classification.
- The boundary is outside the admissible domain, so the outcome is unaffected.

**Owner re-run:** reproduced, with ALL digest identical (§13).

**What CLASSIFIED means, and what it does not** (pre-registration v4 §6). It means that, at the single frozen b₂ = 1
point, every admissible point of the real crossing set on +r has an exact Jordan type, and that two validated routes
agree on it. It does **not** cover:
- −r at b₂ = 1 (Stage 3/4);
- other values of b₂ or of the couplings;
- anything about the PDE (well-posedness);
- the boundary τ = ±1: no registered classification of the symbol is established there (§9);
- human verification.

## 1. Run digests (from the append-only run log)

| Item | SHA-256 |
|---|---|
| ROUTE E2 (route_E2.json) | `db6cf3d46505cf14555362fe55fa9ccf73eca54132baf870e36ba159555e5886` |
| ROUTE N (route_N.json) | `34d3f7cc6ddc024ff798bd20db08a1f16342ee8283d2ab1647bd080b0148a43c` |
| LINE E2_1 / N_1 | `250bc870…a236e1` / `cb047a49…eb72b7` |
| LINE E2_2 / N_2 | `6a3f871c…57d0b4` / `cf7f4027…ff1a2` |
| LINE E2_3 / N_3 | `a32d6a72…1fb1539` / `42344df8…7389697` |
| LINE E2_4 / N_4 | `1de56fb1…57fa58` / `fa9edfbf…fd5f1` |
| COMPARISON | `981a88de549035d5cd8d8e53b2786198079ee05a1d80b4b10b7dc66347448dd1` |
| manifest_env_start.json | `23dd8a16cb1acd3b32b5b83acc43098dbf4aa173b5604a7f88e32c28b647fbb2` |
| manifest_output.json (50 files) | `501e6fbc1d9977979bed574420f3f17e8c32b4a97f3617c55f09df54126ab399` |
| Run log | 72 lines, hash-chained; final line SHA-256 `f783708eb0cfd471203753f7b2d532be7eeee70803ead6878c1c4fa61f407719` |

- Each line file was hashed and logged when its job finished, before any comparison.
- The comparator re-hashed all eight line files against the **first** logged digest. All matched.
- **Reproduction digest** (`tools/repro_digest2.py`: canonical JSON, timings removed, independent of line endings):
  ALL = `20ef3fbb329179ebd33899e4c519a2bca9d67ccf9318238c58f97dfaef96d916`. The per-file list is in §13.

## 2. L-1: the crossing set (§3, §4 A1, A2)

| Check | Result |
|---|---|
| g = Q̂(r) by both routes; g_N = λ·g_E2 exactly | yes, λ = 1 |
| g real, x-free | yes |
| Factorisation of g over Q | (1/718347204) · (2978θ² − 4467θ − 1778) · (2978θ² + 4467θ − 1778) · (τ² + 1)⁴ |
| Expected shape; **A1** | yes; **match** |
| Quadratics irreducible, square-free, coprime | yes, yes, yes |
| **L3b** | satisfied vacuously: the only repeated factor (τ² + 1)⁴ has no real point (Sturm count 0) |
| d₀ τ-free, equal in both routes | yes, yes |
| **A2**: d₀ = 13873849163072640625/132101812606622109696 − (763140625/25860499344)θ² | **match** |
| gcd(d₀, each quadratic) = 1 in Q[θ] | yes, yes |

Lines are numbered by increasing θ (D-2-2). Each θ_k is fixed by its quadratic and an exact isolating interval:

| Line | θ_k ≈ | Minimal polynomial | Isolating interval |
|---|---|---|---|
| 1 | −1.8269 | 2978θ² + 4467θ − 1778 | [−59865/32768, −14965/8192] |
| 2 | −0.3268 | 2978θ² − 4467θ − 1778 | [−5355/16384, −10705/32768] |
| 3 | 0.3268 | 2978θ² + 4467θ − 1778 | [10705/32768, 5355/16384] |
| 4 | 1.8269 | 2978θ² − 4467θ − 1778 | [14965/8192, 59865/32768] |

## 3. Calibration (§5): all as expected

All families were run over F = Q(√3): with √3 ∈ [1, 2] for C1–C6, and √3 ∈ [−2, −1] for C7 (D-2-3). The checks were:
- χ_A against the product of the blocks' characteristic polynomials: exact equality for all seven;
- Smith-form ranks against direct elimination at every point: equal everywhere.

| Id | Generic (m) | E ∩ (−1, 1): point, type, m | Endpoints τ = −1 / 1 | Extraneous norm roots rejected | As expected |
|---|---|---|---|---|---|
| C1 | J₂⊕3J₁ (5) | 1/3, 5J₁, 5 | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes |
| C2 | J₂⊕3J₁ (5) | −2/5, **J₃⊕3J₁, 6** | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes |
| C3 | J₂⊕3J₁ (5) | none | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes |
| C4 | J₂⊕3J₁ (5) | (√3 − 1)/2 (root of x² + x − ½ in [383805/1048576, 191903/524288]), 5J₁, 5 | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes |
| C5 | J₂⊕3J₁ (5) | none | J₂⊕3J₁ / J₂⊕3J₁ | 0 | yes |
| C6 | J₂⊕3J₁ (5) | none; τ = 1 is boundary data, 5J₁ | J₂⊕3J₁ / **5J₁** | 0 | yes |
| C7 | J₂⊕3J₁ (5) | none | J₂⊕3J₁ / J₂⊕3J₁ | **1**: the root ≈ 0.366 of x² + x − ½, rejected by the exact-field confirmation | yes |

## 4. L-2: the four lines (§2, §6)

The classification is the same on all four lines and by both routes:

| Line | Generic m_Q | Generic rank sequence (j = 0..12) | Generic type | E ∩ (−1, 1) | Simple crossings | Smith = direct (E2 / N) | Routes agree | Status |
|---|---|---|---|---|---|---|---|---|
| 1 (θ ≈ −1.8269) | 1 | 12, 8, 7, 7, …, 7 | J₂⊕3J₁ | ∅ | every admissible point | yes / yes | yes | CLASSIFIED |
| 2 (θ ≈ −0.3268) | 1 | 12, 8, 7, 7, …, 7 | J₂⊕3J₁ | ∅ | every admissible point | yes / yes | yes | CLASSIFIED |
| 3 (θ ≈ 0.3268) | 1 | 12, 8, 7, 7, …, 7 | J₂⊕3J₁ | ∅ | every admissible point | yes / yes | yes | CLASSIFIED |
| 4 (θ ≈ 1.8269) | 1 | 12, 8, 7, 7, …, 7 | J₂⊕3J₁ | ∅ | every admissible point | yes / yes | yes | CLASSIFIED |

**Smith forms (all 12 powers, both routes, all lines identical).** Each invariant factor below is a power of a
polynomial in τ, given with its multiplicity. M_j = (A − r)^j.

**Scope (R7).**
- **Certified:** the generic ranks, the candidate primes, and every residue-field rank at real candidates (§4a). From
  these the classification claim — no rank drop and no m_Q jump anywhere in −1 < τ < 1 — follows on its own.
- **Reported computational output:** the full invariant factors below. Their exponents above the first at a prime come
  from the local elimination over K[τ]/(π^e), which was not independently re-certified. They are reported as computed
  and are not part of the classification claim.

The table below is that reported output.

| Power | Non-zero invariant factors | Generic rank |
|---|---|---|
| M₁ | 1 (×7), τ² − 1 | 8 |
| M₂ | 1 (×4), (τ² + 1) (×2), (τ² + 1)² | 7 |
| M₃ | 1 (×2), (τ² + 1), (τ² + 1)² (×2), (τ² + 1)³ (×2) | 7 |
| M_j, j ≥ 3 | the same pattern, with the exponents growing linearly in j | 7 |
| M₁₂ | (τ² + 1)⁸, (τ² + 1)¹⁰ (×2), (τ² + 1)¹¹ (×2), (τ² + 1)¹² (×2) | 7 |

- The only **real** zeros of any non-zero invariant factor are τ = ±1, from M₁'s τ² − 1.
- The m_Q polynomial ∂ₓQ̂(r) has degree 6 in τ. Its Q-norm (degree 24) has 0 real roots in [−1, 1] by a Sturm count
  on every line and route (post-run diagnostic mq_sturm_diag.py `514186e7…`, D-2-7 d). The registered run reached the
  same conclusion through its norm-factor isolation.
- So E_k ∩ [−1, 1] = {−1, +1}, both of which are boundary points.
- The factors at τ = ±i are where r = 1 + τ² = 0, so +r and −r meet. These are non-real points, outside the domain.
- No extraneous norm root occurred on the real data.

**Generic-rank certificates.** At every power, line and route, the generic rank was certified exactly:
- **Lower bound:** the rank at τ = 1/7 over K_k.
- **Upper bound:** n − ρ kernel vectors over K_k[τ], each checked to satisfy M v = 0 identically (R6).
  - They are independent by construction. For each free column f, the vector v_f has entry D₀ in coordinate f and 0 in
    every other free coordinate, and its pivot coordinates are Cramer numerators.
  - So the (n − ρ) × (n − ρ) submatrix of [v_f] on the free coordinates is D₀ · I, with determinant D₀^{n−ρ}.
  - That determinant is non-zero, because D₀ is non-zero: the code checks this exactly and moves to the next point
    otherwise.
  - So the vectors are linearly independent over K_k(τ), and dim ker ≥ n − ρ.
  - Code: `kfield.generic_rank_and_minor` (the vector is built with `v[f] = D0`, then `M v = 0` is checked).
  - The certificate fields are in every line file, under `smith_certificates[j]`: `kernel_vectors_checked`
    (= n − ρ in all 96 cases), `minor_degree`, `eval_point`, `rows` and `cols`.

## 4a. Smith-form certificate audit (post-run diagnostic, not registered; answers R4)

**The claim E ∩ (−1, 1) = ∅ does not rest on the local valuation arithmetic.** It rests only on the following, all
exact:
1. ρ_j is certified at every power (lower bound from a point, upper bound from kernel vectors).
2. d_ρ divides both certified ρ-minors D₀ and D₁, which are both non-zero (checked exactly), and the norm-factor
   procedure takes every Q-irreducible factor of gcd(N(D₀), N(D₁)). So every prime that divides any non-zero invariant factor divides
   gcd(N(D₀), N(D₁)), and the candidate set is complete.
3. At **every** candidate prime with a real root in [−1, 1], the rank of M_j at that root is computed by direct
   elimination in the residue field F[τ]/(h)(i).

The audit recomputed the candidates for every route, line and power. Script: smith_cert_diag.py `b14f932c…`, run after
the run.

| Real candidate root in [−1, 1] | Where it occurs | Residue-field rank of M_j there | Meaning |
|---|---|---|---|
| τ = 0 | every route, line and j | = ρ_j (8 for j = 1, 7 for j ≥ 2) | not exceptional: no invariant factor vanishes; a spurious common factor of the two minors |
| τ = +1, −1 | every route and line at j = 1 (and lines 1 and 3 at j ≥ 2) | j = 1: 7 = ρ − 1; j ≥ 2: 7 = ρ | j = 1: exactly one invariant factor vanishes (τ² − 1), at the chart edge (§9); j ≥ 2: spurious |

There is no other real candidate. The local valuations were also checked:
- they agree with the residue-field ranks at every real candidate;
- they satisfy Σ valuations ≤ min(v(D₀), v(D₁)) at every candidate prime;
- the exponents e and valuations at each prime are in the line files (`smith_certificates.local`) and in the audit file.

Exact valuations above the first are certified only through the local elimination itself (exact unimodular
operations over K[τ]/(π^e)). This affects only the non-real primes τ = ±i and the edge τ = ±1, neither of which is
admissible.

## 5. Mutants (§5): both detected

Both mutants were run on line 1, generic data only. The registered comparison is the generic rank sequence.

| Mutant | Real | Mutant | Detected |
|---|---|---|---|
| Z-A: E2's d₀A + (d₀τ/7)I₁₂ | 12, 8, 7, 7, … | 12, 12, 12, … | yes |
| Z-B: N's T_N + I | 12, 8, 7, 7, … | 12, 12, 12, … | yes |

A generic rank of 12 is consistent with the pre-registered bound ≥ 10: in each mutant, r is not an eigenvalue at all
generically.

## 6. L-3: stored points (A3)

The 32 stored b₂ = 1 pointwise roots (format (i)) were read by Stage 0's unchanged `stored_points` module.
- All 32 lie on the four lines: 8 τ values per line, each matched by its quadratic and its isolating interval.
- At all 32 points, three things agree:
  - the line classification: generic, since no point lies in E_k;
  - direct elimination at the point, by both routes;
  - the stored type, J₂⊕3J₁.

There were no discrepancies.

## 7. L-4: the sphere exchange (§3): PROVED

The exchange is π = (1 3)(2 4) on the frame indices, with τ′ = (1 − τ)/(1 + τ) and c(τ) = 2/(1 + τ)².

| Check | Result |
|---|---|
| V with VΓ^A = Γ^{π(A)}V (Stage 0's exact intertwiner solver) | found; verified |
| (a) V S^ρ = S^{π(ρ)} V for all ρ, with b₁ = b₂ and the rest symbolic | yes |
| (b) 𝒮 d₀P(ξ) = d₀P(πξ) 𝒮 and L(πξ) 𝒮 = V L(ξ), as identities in symbolic ξ | yes, yes |
| (c) (1 + τ)² ξ′(τ′) = 2 πξ′(τ); (1 + τ)² r(τ′) = 2 r(τ) | yes, yes |
| (d) d₀P and L homogeneous of degree 1 in ξ | yes, yes |
| Induced relation on N's matrices at the frozen point (R6): L(τ′)𝒮B(τ) = 0; (1 + τ)² d₀T_N(τ′)X = 2X d₀T_N(τ); det X ≢ 0; d₀ τ-free | all yes |
| E2 invariant: (1 + τ)²⁴ χ_res(x; τ′) = Σ_a c_a x^a 2^{12−a}(1 + τ)^{2a} | yes |
| Fixed point τ* = √2 − 1: x² + 2x − 1 is invariant, with a unique root in (0, 1) | yes |
| **L-4c**: each route's classification on (0, 1) symmetric under τ ↔ τ′ | yes; **vacuously**, since there is no exceptional point in (0, 1) |

The exchange was not used in place of any computation: all four lines were classified directly.

## 8. L-5: the θ → −θ pairing (finding only)

- g and d₀ are both even in θ.
- The pairing θ → −θ maps line 1 ↔ line 4 and line 2 ↔ line 3, and the paired lines' classifications are identical.
- No exact map explaining the pairing was derived.

This is a finding only. Nothing depends on it.

## 9. The boundary τ = ±1: the registered rows are a chart artifact (post-run diagnostic, not registered)

**Registered output.** As pre-registered (§2 item 4), τ = ±1 were classified with each route's matrix. Both routes
report m_Q = 1 and the rank sequence 12, 7, 7, …, i.e. 5J₁, on every line. This comes from M₁'s invariant factor
τ² − 1.

**Diagnostics.** These were run after the run by the builder. They are not registered computations; the scripts are
listed in §11. They found the following:
- **Both charts degenerate exactly at τ = ±1.**
  - Route N's kernel chart determinant on the ray at b₂ = 1 is detLP = (1 − τ²)⁴ = ξ₃⁴.
  - E2's chart scalar is δ = (1 − τ²)² = ξ₃².
  - So at τ = ±1 (ξ₃ = 0, the edge of the half-plane chart ξ₃ > 0) the chart matrices do not represent the restricted
    symbol.
  - On the open domain |τ| < 1 both are non-zero, so every admissible result above is unaffected.
- **The chart-free restriction gives J₂⊕3J₁ at τ = ±1.** It uses N's full 16 × 16 P and 4 × 16 L at the point, exactly:
  - rank L = 4;
  - ρ_j = 12 − dim(ker L ∩ ker(P − r)^j) = 8, 7, 7, 7 for j = 1..4;
  - this holds on all four lines.
  - At τ = 0 and τ = 1/3 the same method gives 8, 7, 7, 7, agreeing with the registered result.
- **A second chart-free route agrees (added in v2).** It uses E1, the frozen model route (`bhmap_defs` Psym and Lsym at
  the symbolic ray, via Stage 0's unchanged `gate_g0.e1_symbolic`), with its own full 16 × 16 d₀P and 4 × 16 L:
  - rank L = 4;
  - ρ_j = 8, 7, 7, 7 at τ = −1, 0, 1/3, 1 on all four lines.
  - Since ρ₂ = ρ₃, the sequence is constant from j = 2 on.
- **This is what the exchange predicts.** τ′ maps the interior point τ = 0 to the boundary point τ = 1, and the
  restricted operators there are similar.

**Status of the boundary (R3, R5).**
- The registered endpoint computation (pre-registration §2 item 4) is **invalid as a classification of the symbol**,
  because both charts degenerate there.
- Two independent chart-free diagnostics, N and E1, agree on J₂⊕3J₁ at τ = ±1.
- They are post-run diagnostics, not a registered classification. **No registered boundary classification of the
  symbol is established.**
- This is disclosed as D-2-5. It does not change CLASSIFIED, which concerns |τ| < 1 only.

## 10. Budget and timings (§7)

| Step | Wall-clock time |
|---|---|
| L-1 (both routes) | 2 s |
| Calibration (7 jobs) | 3 s |
| Lines (8 jobs, 2 workers, 101–127 s each) | 473 s |
| Mutants (2 jobs) | 263 s |
| Stored points, exchange, pairing, comparison | 10 s |
| **Total** | **750 s** |

The budget was 8 hours, with 90 minutes per job. There was no TIMEOUT.

## 11. Deviations and disclosures

| Id | What | Effect |
|---|---|---|
| D-2-1 | **How the Smith form is computed.** It is the localisation method: the Smith form over the PID K_k[τ] is the product of the local Smith forms at every prime that can divide d_ρ. (1) ρ and a non-zero ρ-minor D₀ are certified exactly: interpolated minors, kernel vectors checked M v = 0. (2) A second ρ-minor D₁ is computed (reversed row and column order). (3) The candidate primes are the Q-irreducible factors of gcd(N(D₀), N(D₁)), split over F and over K by Trager's algorithm. (4) The local Smith form at each prime is computed over K[τ]/(π^e), with e doubled until exactly ρ valuations fall below e. Checks: divisibility chain; product divides D₀ and D₁. The direct-elimination second method is unchanged. A plain Euclidean Smith form was tried first in development; it was abandoned because of coefficient blow-up. | none on the registered object; implementation detail |
| D-2-2 | Lines are numbered by increasing θ, so line 1 is θ ≈ −1.8269. The pre-registration did not fix the numbering, and the mutants use "line 1". | none |
| D-2-3 | The calibration field for the rational families C1, C2, C3, C5 and C6 is F = Q(√3) with √3 ∈ [1, 2]; the pre-registration fixed only C4 and C7. These families do not depend on √3. | none |
| D-2-4 | For the mutants, the multiplicity reported is that of r in the mutated χ_res, since Q̂'s exact division does not apply to a mutant. The registered comparison, the generic rank sequence, is as pre-registered. | none |
| D-2-5 | Boundary τ = ±1: the registered endpoint computation is invalid as a classification of the symbol (both charts degenerate there; §9). Two chart-free diagnostics (N and E1) give J₂⊕3J₁. They are post-run diagnostics, not a registered classification, and no boundary classification of the symbol is claimed. | the outcome is unchanged; boundary not classified |
| D-2-6 | **Development runs**, disclosed: all at the non-frozen point b₂ = 1, m² = 1/100, w = 3/100. (a) Unit tests of the toolkit, the line classifier and the exchange. (b) A full rehearsal of the driver on a copy patched to that point, with A1 and A2 replaced by that point's values (outcome CLASSIFIED). The official code was never patched. No development run used the frozen point. | none |
| D-2-7 | **Post-run builder checks** (not registered): (a) Stage 0's own `rank_sequence` at τ ∈ {0, 1/3, −7/10, ±1} on every line, both routes; it agrees with the registered results (at τ = ±1 it reproduces the chart artifact, as expected). (b) The §9 diagnostics: N (boundary_diag.py `97d4e44b…`, boundary_diag_34.py `600c56fc…`) and, in v2, E1 (boundary_diag_E1.py `1c8161d8…`). (c) In v2, the Smith certificate audit (§4a; smith_cert_diag.py `b14f932c…`). spot_check.py `01d35145…`. | none |
| D-2-7 d | v3: explicit Sturm counts for the m_Q polynomial (mq_sturm_diag.py `514186e7…`): 0 real roots in [−1, 1] on all 8 line × route pairs. Post-run, not registered. | none |
| D-2-8 | **The C7 wording in the pre-registration (R2).** "√3 is the root of θ² − 3 in [−2, −1], so the zero is at τ₀ = (−√3 − 1)/2 ≈ −1.366" uses "√3" in two senses. The approximation is right only if √3 means +1.732 and the chosen root is θ = −√3. Exactly: the C7 matrix entry is τ − (θ − 1)/2 with θ the root of θ² − 3 in [−2, −1]. Its zero in this embedding is (θ − 1)/2 ≈ −1.366, outside. The other norm root, (θ′ − 1)/2 = (√3 − 1)/2 ≈ +0.366 with θ′ = +√3, is extraneous and was rejected. The code follows this exact form (`calibration.build`: entry `tau - (th - one) * 1/2`, with th the root in [−2, −1]), and the calibration result is unaffected. The exact θ-based expression is the canonical description of C7. The ratified pre-registration is not edited; this note fixes the reading. | none |

## 12. Claims table

| Claim | Status |
|---|---|
| At b₂ = 1 on +r, the real crossing set in the admissible domain −1 < τ < 1 is exactly the four lines θ = θ_k (exact quadratics and isolating intervals, §2) | **established** (§2, L-1: both routes, g_N = g_E2, A1, L3b) |
| On each line, every admissible point has m_Q = 1 (a simple crossing) and Jordan type J₂⊕3J₁ | **established** (L-2 and §4a: certified generic ranks, complete candidate primes, residue-field ranks at every real candidate; m_Q by Sturm count; both routes agree) |
| The full Smith invariant factors listed in §4 (all exponents) | **reported computational output**; not independently certified beyond §4a; not needed for the classification |
| There are no exceptional points in the open domain | **established** (registered; the §4a audit confirms it independently of the local valuation arithmetic) |
| The run is reproducible | **established** (owner re-run: all 29 reproduction digests identical, §13) |
| The 32 stored b₂ = 1 points are J₂⊕3J₁ | **re-confirmed** (L-3) |
| Sphere exchange at b₁ = b₂: the exact intertwining relation T(θ, τ′) − r(τ′) = c(τ) 𝒮_res (T(θ, τ) − r(τ)) 𝒮_res⁻¹, with τ′ = (1 − τ)/(1 + τ) and c = 2/(1 + τ)², holds as a rational identity (L-4 (a)–(d), induced relation) | **proved**, wherever 𝒮_res is invertible and both points lie in the chart |
| Chart self-map: τ ↦ τ′ maps (0, 1) onto itself; points with τ in (−1, 0] map outside the open chart (τ = 0 ↦ 1) | **proved**; the L-4c consequence (symmetric classification on (0, 1)) holds vacuously. The exchange was not used in place of any computation |
| Any Jordan type at τ = ±1 (5J₁ or J₂⊕3J₁) | **not claimed.** The registered rows are a chart artifact. Two chart-free diagnostics give J₂⊕3J₁ (§9). Not admissible points, and not a registered classification |
| Anything about −r, other b₂, couplings or the PDE | **not claimed** |
| The θ → −θ pairing is a symmetry | **not claimed** (finding only) |
| Human verification | **none** |

## 13. Reproduction

- **Owner re-run:** run the runner zip as in the handoff instructions, then `tools/repro_digest2.py` on the output
  folder. The ALL digest must equal the builder's.
- The digest re-serialises every JSON canonically, so Windows line endings do not matter (D-0-4 carried forward).
- **Owner re-run, 2026-12-07 14:13–14:20 CT:**
  - machine: Windows, Python 3.14.7, 20 workers, `--repo certs_now`;
  - outcome CLASSIFIED; no stop condition;
  - all 29 reproduction digests identical to the builder's, including ALL =
    `20ef3fbb329179ebd33899e4c519a2bca9d67ccf9318238c58f97dfaef96d916`;
  - its raw file hashes differ (for example COMPARISON `878940d5…`), as expected: timings and machine data.
- **Builder digests** (2 workers; the worker count does not affect any result):

```
0d2d488edaf99371232f72d45d5d89e17057e946678862509bfa5873879de3ed  route_E2.json
652e2b5f1e0125975839c1983411c975bf211ac8a5fed38f7ba3e4cdeed964ee  route_N.json
154ff2467e9c80d78ca5b643436e28b6fa5c947fa19d422be0149d8a3ad75cc4  l1.json
798cc3d6a16ffb62a186f323438d0ae1ec841b1f2e24372724943b7e9c54ef11  lines.json
b6aaae38c34f20536932512d09bfd118875c11ac87315dd23e08d5163df6574d  calibration.json
d52398484ce40bb766cb0845ac6cd9c59c70fb5843c61cb79c7c1ca7b3f71cf9  calib_C1.json
de12d7a4a63cd62b1731ec4f8eb88559dbece037b1ba3eb9fcb308c49eeed42f  calib_C2.json
79acedcf34d1fd956fa9ea71f7c216a6e1a517e775b638e2936cf91b594b6430  calib_C3.json
6b8e5d0b745fcc0dce262c4c44577e889062cb341ff260397947a7e41424bf56  calib_C4.json
12b337ce61f1407d7c7f4298d45d2fa2884394eaa30d570df1595fa2387041ab  calib_C5.json
5ac1cc7c578360ba43701275b908ee15c8365d85acb4486ee320fdf82f6b8889  calib_C6.json
a9e3d2067318d4ce972f7bf3094e38a0920713ea85597a25a877bc0da2bae95c  calib_C7.json
210d5d54ffdb56719c7d81fccdb2a2b0aad424ec6b04b8a15ae921743796db8a  line_E2_1.json
71b9e3835645a78bba79c610bd90af6ad128c553a666f8610274906cfc2a9018  line_N_1.json
1aa1238d8e532bd4730a84eee4bb9170b10d1fbd275340e132ad6fe1581ba3fb  line_E2_2.json
e6f42efb7a151990efc56a2ddc80c3e4badd2861cf60dd5860e2340c2ed45676  line_N_2.json
51fa5c65f104e0f8c45066b95714b4b24ef9387a626e86b67c907753d99ef316  line_E2_3.json
fc8bde8205b04b908274f71b84bbde089fa672f7d5a4e441e5c1833b16f30174  line_N_3.json
cfdedc629d588fd61476b819bf8edfaa0d0da42e1542e0003365139380c241b2  line_E2_4.json
7ad4a90f2e3005ac530a2c230cf2360b6208663c5b19bcbd83c9d077690f2256  line_N_4.json
e34d1ceec5c8cae1bae57243890620263ecf6acfd2ada12d2f4154466dd869c1  lines_status.json
2647f99610b752613df62019a7ab13ae122de3f5dc920555e8fa9a308aec7d16  mutant_ZA.json
c5c88de1efd4991b3cffdd61c8bcd9eb46f1d83c60cdbe1b8a51bbd3c88e6c07  mutant_ZB.json
27e58041db13eac1f936e4ecd73e167745571731f3040543e89e7a52f17ae062  mutants.json
e21134c370b4f99ab65ef48c315f559f3fbad520720ff4847f087d6eab5f21ba  stored_check.json
5bd7e2ea40fd196e64b8ef2f8327eb0c10364f18e3b540bf952f9a15edc7a4dd  exchange.json
3c8fcc78264a786ff09cd049cfa994c9afd0b59f49adbcd329192e8effe9d53c  pairing.json
386cc0aa8f96787ae20f0452081446328e2fc68ece8ae96fb5ed5686b2faa5e1  comparison.json
20ef3fbb329179ebd33899e4c519a2bca9d67ccf9318238c58f97dfaef96d916  ALL (combined)
```

## 14. Files

| File | What it is |
|---|---|
| GEN43_P3_STAGE_2_RUNNER_2026-12-07_1430.zip | Stage2_b2eq1/: the driver, worker, toolkit, checks and comparator; stage0/ (unchanged, pinned); tools/repro_digest2.py |
| GEN43_P3_STAGE_2_RUN1_OUTPUTS_2026-12-07_1430.zip | the run's output folder, including the run log and manifests |
| GEN43_P3_STAGE_2_DIAGNOSTICS_2026-12-07_1430.zip | the post-run builder scripts (D-2-7 a, b) and their output (v1) |
| GEN43_P3_STAGE_2_DIAGNOSTICS_V3_2026-12-07_1500.zip | v3 addition: the m_Q Sturm-count diagnostic and its output |
| GEN43_P3_STAGE_2_DIAGNOSTICS_V2_2026-12-07_1445.zip | v2 additions: the E1 boundary diagnostic and the Smith certificate audit, with outputs |
| this record; the calibration copy; the review prompt | review |

## 15. Changes v1 → v2 (ChatGPT results round 1, on the calibration copy)

**Calibration.** ChatGPT found 2 of the 3 planted errors (C2 and the §12 boundary claim). It did not find the line-3
polynomial in §2. Its "error 2" (C7) is not a planted error; it is a real ambiguity in the pre-registration's wording,
handled as D-2-8.

| Item | Disposition |
|---|---|
| R1 (C2, STOP) | Planted in the calibration copy only. The real record and run give C2 = J₃⊕3J₁ with m 6, as expected (calib_C2.json; the run log; the owner's run log). No STOP occurred. |
| R2 (C7 expression) | Accepted as a wording issue; D-2-8 states the exact reading. The pre-registration is not edited. |
| R3 (boundary claim) | Planted in the copy. In v2 the claims table claims no type at τ = ±1. |
| R4 (Smith certificates) | §4a: the open-domain claim is certified by residue-field ranks at every real candidate prime; valuations and e are reported. |
| R5 (endpoint status) | §9 and D-2-5: the registered endpoint computation is invalid as a classification of the symbol; a second chart-free route (E1) was added as a diagnostic; no boundary classification is claimed. |

## 16. Changes v2 → v3 (ChatGPT results round 2: ACCEPT WITH CHANGES)

| Item | Disposition |
|---|---|
| R6 (independence of the kernel vectors) | §4: independent by construction, since the submatrix on the free coordinates is D₀·I with D₀ ≠ 0 checked exactly; the code location and the certificate fields are cited |
| R7 (scope of the Smith claims) | §4 scope note and §12: the classification rests on §4a; the full invariant-factor exponents are reported output |
| R8 (malformed claims row) | §12, first row, rewritten. The cause was the absolute-value bars, which broke the markdown table |
| R9 (exchange scope) | §12 splits the exchange into the intertwining relation and the chart self-map on (0, 1), with L-4c vacuous |
| R2 and R5 (PARTLY and as-disclosure) | unchanged in substance: the ratified pre-registration stays unedited; D-2-8 now cites the code expression; D-2-5 stands |
| Optional suggestions | adopted: D₀ and D₁ non-zero (§4a item 2 and R6), the m_Q Sturm counts (D-2-7 d), the θ-based C7 expression, and the boundary kept as a diagnostic |
