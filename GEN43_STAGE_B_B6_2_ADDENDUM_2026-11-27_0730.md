# GEN43 Track B — Stage B, revision B6.2 (verifier hardening and test enhancement)

> **B6.2 (superseded by B6.3, which contains all B6.2 changes).**

- **Written:** 2026-11-27, by Claude. **Not human-verified.** AI agreement is not human review. Passing tests is not mathematical correctness.
- **Owner instruction (2026-11-27 06:46 CT, verbatim):** *"Analyze all data and enhance python by smartening areas of needed or adding missing tests that can help us, i will rerun entire suite later when done"*.
- **Scope:**
  - Verifier robustness, test coverage and tests of the tests.
  - **No certificate, claim handler result or mathematical claim changed.** All 328 certificates verify exactly as in B6/B6.1; the diff of the deterministic outputs shows only version strings and the new negative controls.
  - Phase 2.1 is untouched; nothing was committed or pushed.

## 1. Analysis: line coverage of the verifier

- **Method:** `coverage.py` was run over the full suite (all unit tests, the Stage A self-test and the Stage B pipeline) on the B6.1 code. The generator and model transcription were excluded (they are SymPy, generator side).
- **Result:** 91 % of the verifier's 4,622 statements ran. The 401 lines that did not run fall into four groups:

| Kind | Lines | Meaning |
|---|---|---|
| Refusal branches (`REFUTED`) | 55 | A check that rejects; **no test had ever triggered it** |
| `INCONCLUSIVE` branches | 16 | Mostly degenerate points (det S⁰ = 0) and size limits |
| Error paths (`ERROR` / raise) | 123 | Malformed input |
| Other | 154 | Helper fallbacks (e.g. a rational θ in AEVAL), exception handlers |

- **Triage of the 55 refusal branches:**
  - Most guard the verifier's *own* construction: Clifford relations, L·K = 0, chart identities. They can fire only if the verifier's model is broken, and the planted model bugs (B1 "T …" mutants) already cover that fault class.
  - **Seven reject wrong *certificate data*, and had no negative control at all.** If one of them had been broken, a certificate with false claimed data would have been accepted. They are listed in §2.
  - One Stage A check (downstream inequalities) had the same gap.

## 2. New negative controls (8; total 98), expectations fixed before running

| Control | Certificate | Corruption | Expected | Observed |
|---|---|---|---|---|
| b07-wrong-flip-invariance-claim | B07 | claimed (μ, ε) → (−μ, −ε) invariance of d0·A set to false | REFUTED | REFUTED, by exactly that check |
| b09-wrong-Qhat-dependence-claim | B09 | claimed dependence of Q̂ without τ | REFUTED | REFUTED |
| b13-delta2-one-factor-only | B13 | δ₂ claimed as one factor 1 + τ² (it is (1 + τ²)²) | REFUTED | REFUTED |
| b21-wrong-mu0-constant | B21 | constant of d0 at μ = 0 doubled | REFUTED | REFUTED |
| b22-zero-chain-vector | B22 | Jordan-chain vector v1 = 0 | REFUTED | REFUTED |
| b22-zero-chain-vector-isolated | B22 | v1 = 0 and v2 = the eigenvector, so every other chain equation holds | REFUTED | REFUTED (only the v1 ≠ 0 check can fire) |
| b28-wrong-even-mu-claim | B28 | "Q̂ even in μ" set to false | REFUTED | REFUTED |
| b40-sq-wrong-c | B40 (square-split leaf) | claimed c doubled | REFUTED | REFUTED |

## 3. Verifier hardening

- **Verdict whitelist** (`mv/verifier.py`): a handler bug returning an unknown verdict string (e.g. `"CERTIFED"`) now gives ERROR. Before, it would have been passed through unchanged. Non-dict `details` are wrapped.
- **Version:** `gen43-mv/0.7.2-B6.2`, package `0.7.2-stageB-B6.2`.

## 4. New test suite: `tests/test_stage_b62_properties.py` (36 tests, about 20 s)

- **Design:** property-based and differential tests of the exact-arithmetic core that every verdict rests on.
  - All randomness uses fixed seeds, so every run is identical.
  - SymPy comparisons run when SymPy is installed and are skipped otherwise. The verifier itself still needs no SymPy.
- **Univariate polynomials:**
  - Division identity, gcd divides both arguments, the xgcd Bézout identity with a monic gcd.
  - Evaluation is a ring homomorphism; composition; product rule.
  - Square-free part.
  - **Sturm root counts against known rational roots,** plus a comparison with SymPy `count_roots`.
- **Multivariate polynomials:**
  - Ring axioms, exact division inverts multiplication and rejects non-multiples, evaluation homomorphism, affine substitution.
  - **Soundness of the interval extension and of the Bernstein range enclosure.** The Bernstein enclosure is the basis of every box proof: every exact value at sampled points must lie inside it.
  - Comparison with SymPy `expand`.
- **Box proofs:**
  - `prove_nonneg` is never wrong on 200 random cases. Every PROVEN case is nonnegative (or positive, for strict proofs) at every sampled exact point, and every REFUTED case carries a genuine counterexample inside the box.
  - A known sum of squares plus 1 is PROVEN.
  - Tilings: random partitions are accepted; a gap, an overlap or a leaf outside the rectangle is rejected.
- **Intervals:** +, −, × and powers enclose pointwise results.
- **Matrices over ℚ(i):**
  - det(AB) = det(A)·det(B), and cofactor and elimination determinants agree.
  - A·A⁻¹ = I, and a singular matrix raises.
  - The rank of a constructed rank-k product is k and is invariant under invertible multiplication.
  - ℚ determinants and ranks.
  - Determinant and rank match SymPy.
- **Algebraic numbers (AEVAL):**
  - θ = √2 given by the *reducible* (x² − 2)(x − 3), with no irreducibility assumed: zero tests, exact signs, and rank(\[\[1, θ\], \[θ, 2\]\]) = 1.
  - f·f⁻¹ = 1 in ℚ(5^{1/3}) for 100 random f.
  - Enclosures contain √2 and are narrow.
  - A non-isolating interval or a root at an endpoint is rejected.
- **Number theory:** n = k²d with d square-free; √d enclosures; the exact sign of a + b√d agrees with the enclosure; QSQRT normalization.
- **Verifier robustness:**
  - **Structural fuzzing:** for one certificate of each claim type, 9 corruptions (missing or wrong-typed fields, an unknown claim type, a wrong schema, a swapped representation, a dropped or garbled object field). The verifier must never raise, and essential-field corruptions must never certify.
  - Repeatability and cache safety: verify A, then certificates of other backgrounds (B35), then A again; the results must be identical.
  - Batch order independence: the same verdicts for a reversed batch.
  - The unknown-verdict guard (§3).
  - **Stage A:** a false downstream inequality is REFUTED. That check had no failing fixture before.
- **Bugs found while writing the tests:** three were in the new tests themselves and none in the verifier. They were the xgcd return order (the verifier's own caller uses it correctly), the fixture record format, and a "corruption" that did not change a QQ-represented certificate.

## 5. New planted bugs (10; total 144 = Stage A 51 + Stage B 93)

- **Removal of each newly covered check:** flip-invariance claim, Q̂ dependence claim, δ₂ factorization, μ = 0 product, v1 = 0 chain, evenness-in-μ claim, the verdict whitelist, downstream inequalities.
- **Two core-arithmetic faults** that the property tests target:
  - the interval product drops its cross terms;
  - the box prover uses the *largest* Bernstein coefficient instead of the smallest. That is an unsound proof, which would "prove" false claims.
- **One planned fault was replaced.** "Bernstein weight inverted" made every box proof subdivide to maximum depth: over 28 CPU-minutes in the pipeline without a verdict. That risked the runner's one-hour per-mutant limit on the owner's PC, which would turn the whole verdict into ERROR. It was replaced by the faster and sharper unsound-proof fault above, which targets the same component.
- **Build-machine result for the 11 newest bugs (B6-14 … B6-24):** **11/11 caught**, with the runner's own mutant machinery, 2 workers.

| Planted bug | Caught by |
|---|---|
| B6-14 raw zip name not checked (B6.1) | unit tests |
| B6-15 flip-invariance claim | pipeline |
| B6-16 Q̂ dependence claim | pipeline |
| B6-17 δ₂ factorization | pipeline |
| B6-18 μ = 0 product | pipeline |
| B6-19 v1 = 0 accepted | pipeline |
| B6-20 evenness-in-μ claim | pipeline |
| B6-21 unknown verdict passed through | unit tests |
| B6-22 downstream inequality not enforced | unit tests |
| B6-23 interval product drops cross terms | **unit tests only** |
| B6-24 box proof uses the largest Bernstein coefficient | pipeline |

- **Finding (B6-23):** with an interval product that drops cross terms, **all 328 certificates and all 98 controls still passed**. Only the new property tests (`IntervalSoundness`, `test_interval_extension_encloses_values`) caught it.
- Before B6.2 this core-arithmetic defect would have gone undetected. It is the clearest evidence of what the new tests add.
- Runner expected total on the owner's PC: `VERDICT: COMPLETE_PASS   144/144 caught`.

## 6. Checks on the build machine (Linux, Python 3.13)

| Run | Result |
|---|---|
| `stageb --regenerate` | 328 certificates CERTIFIED, 98/98 controls, regeneration MATCH, digest `136873e77026a69d2f97420e3a0269cee849fbf5945600006a7969701058159e` |
| `unittest` | 111 tests OK (75 + 36) |
| `selftest` | ALL PASS, digest `091c17724e9a9ba1491980e7154f1f224df1f32e181a122b82858f5cf3199c50` |

## 6a. Coverage after B6.2 (same method as §1)

- **Statement coverage:** 92 % (4,643 statements, 365 not run), up from 91 % (401 not run).
- **Largest gains:** AEVAL 78 % → 87 %, multivariate polynomials 95 % → 96 %, verifier 92 % → 93 %.
- **Caution:** coverage measures which lines run, not whether they are right. The planted bugs (§5) test the latter.

## 7. Owner's runs of B6.2

- Planted-bug runner (144): not run separately: the owner tests B6.2 together with B6.3; see the B6.3 addendum
- Short form: not run separately: the owner tests B6.2 together with B6.3; see the B6.3 addendum

## 8. What remains open (verifier side)

- **48 refusal branches** are still never triggered by any control. They are internal-construction guards, and the T-mutants cover their fault class only indirectly. Broken-object tests for each would close this.
- **123 malformed-input error paths** are untested individually. The fuzz test covers them statistically.
- **SymPy differential tests run only where SymPy is installed** (here, and on the owner's PC if SymPy is present).
