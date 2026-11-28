# GEN43 Track B — Stage B, revision B6.6.1

Exact-arithmetic certificates for the principal symbol of the charged spin-3/2 (Rarita–Schwinger) "G-5" model **off the Pauli slice**, with an independent verifier and the tests that check the verifier itself.

- **Owner:** Sam DeRenzis. **Implementer:** Claude (Anthropic).
- **AI review:** ChatGPT and Perplexity (record: `GEN43_STAGE_B_REVIEW_RECORD_2026-11-27_1715.md`).
- **No human expert has verified this work.** Passing these checks is not a mathematical conclusion beyond the exact claims listed in the reports.
- Package version 0.7.8-stageB-B6.6.1; verifier `gen43-mv/0.7.3-B6.6`.

## What it shows

Status labels:
- **EXACT** = an exact-arithmetic certificate accepted by the verifier;
- **NUM** = high-precision numerics, not proof;
- **DERIVED** = an argument built on certificates;
- **HYP** = a hypothesis.

| Result | Status |
|---|---|
| All characteristic roots real on certified boxes covering about 97.5 % of C₀ for μ ∈ [0.10, 0.17] (area in (μ, ε), all τ). Every covector direction is reduced to the one-parameter family ξ′(τ), τ ∈ [0, 1], by rotation equivariance (B14). Real roots = **weak** hyperbolicity only. | EXACT (B40) + DERIVED |
| At 4 certified off-slice light-cone crossings (B36) the frozen-coefficient principal symbol has Jordan type J2 ⊕ 3J1: it is not diagonalizable there, hence **not strongly hyperbolic at those points**. 3 of the 4 lie inside the certified real-root boxes; the 4th lies outside C₀. | EXACT at 4 points |
| The same J2 ⊕ 3J1 pattern at every one of 38 off-slice crossings sampled along the crossing curve (μ = μ_w, τ ∈ [1/50, 7/10]); J2 ⊕ J2 ⊕ 2J1 where two crossings merge on the Pauli slice (τ = 1/10, ε = 0). | NUM |
| τ = 0 double roots (B37) and zero-speed points (B41) are semisimple **at the 3 + 3 certified points** (not over whole surfaces). | EXACT at points |
| det S⁰ = ∏ over σ₀, σ₁₂ = ±1 of [s + i(σ₀g + σ₁₂c₁₂ + σ₀σ₁₂c₃₄)], independent of τ; all 35 B6 strip bounds lie inside C₀. Confirmed blind by a second AI model family and by an independent implementation (review record). | EXACT |
| The paper's Theorem 4.4 extends off the slice | **HYP** |

The γ-matrix identity det[γ^μ(a_μ + γ⁵b_μ)] = (a+b)²(a−b)² used in the det S⁰ argument is due to Deser and Waldron (hep-th/0112182, §2.1). It is also used in arXiv:2606.17139, eqs. 14–16.

## Verdict meanings
- **CERTIFIED:** every check stated by the certificate was proven.
- **REFUTED:** a statement made by the certificate itself is false (a claimed identity, or a claimed sub-proof such as "R > 0 on this box" with an exact counterexample point). This refutes the *certificate*, not necessarily the mathematical property, which may still hold by another argument.
- **INCONCLUSIVE:** not proven (method limit, inputs not bound to the M0 record, or dependencies not checked).
- **ERROR:** malformed input or internal failure.

**Use `verify_batch` (or the `stageb` command) for final verdicts.** `verify()` on a single certificate never returns CERTIFIED for a certificate that declares `depends_on`, because it does not check the dependencies (B6.6). `verify_one()` is the bare single-certificate check.

## What you need
- **Python 3.10 or newer.**
- **The frozen paper bundle** `rarita-schwinger-off-slice_github_2026-11-25_2230.zip`, SHA-256 `5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4`.
- **SymPy 1.14 and mpmath:** needed only for the generator (`--regenerate`), the cross-check tools and some tests. Those tests are skipped without them. The verifier itself uses the Python standard library only.

## How to run (from the folder that contains `gen43_trackb/` and `tools/`; Windows paths shown)

```
python -m unittest discover -s gen43_trackb\tests -t .
python -m gen43_trackb selftest --out outA
python -m gen43_trackb stageb --zip PATH\TO\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --out outB
python tools\g5_svscaling.py
python tools\g5_crossing_curve.py
python tools\b64_mutation_check.py
python tools\planted_bug_runner.py --zip PATH\TO\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
python tools\mutation_scan.py --workers 10
```

## Expected results (B6.6.1, Linux build machine)

| Command | Expected |
|---|---|
| `unittest` | `Ran 226 tests … OK`. On Windows, 3 symlink tests are skipped. |
| `selftest` | `ALL PASS`, deterministic SHA256SUMS sha256 `31f1a6eea3f347b85131b31b53b0debf5cb9678b84eb617b153f52ee94e343f5` |
| `stageb` | `M0: PASS`, 129/129 MATCH, 328 certificates CERTIFIED, `negative controls: 98/98`, `STAGE B CHECKS ALL PASS`, deterministic SHA256SUMS sha256 `e3ce751a9fdb75f3b2e832c668c00c4d82f5e1e1bc167001bd3e8bd05aa8bb2c` |
| `g5_svscaling.py` | `10/10 AGREE` (NUM) |
| `g5_crossing_curve.py` | `38/40 crossings show J2 + 3J1`. The other 2 are the merged on-slice crossing at τ = 1/10, ε = 0, with pattern [2, 2, 1, 1]. (NUM) |
| `b64_mutation_check.py` | `9/12 killed; survivors as expected: True` |
| `planted_bug_runner.py` (v1.0.2; ~40 min) | `VERDICT: COMPLETE_PASS   147/147 caught` (A 51, B1 28, B2 5, B3 14, B4 10, B5 12, B6 27) |
| `mutation_scan.py` (v1.2.0; ~40 min) | about `522/557`. The 35 survivors are exactly those classified in the B6.5 addendum §2c/§2d (32 equivalent, 3 open). |

The deterministic digests depend on the package version string, so they differ between revisions even when every verdict is unchanged. B6.6.1's 328 verdicts and 98 negative-control results are identical to B6.5's.

## Open items
- the sliver between the certified boxes and the C₀ boundary;
- μ < 0.10;
- zero-speed rank on whole surfaces;
- 3 unresolved Miller–Rabin mutants;
- the DPW secondary constraint, not tested;
- the Velo–Zwanziger flat-space benchmark (B1), including the Porrati–Rahman √(3/2) normalization question;
- human expert review.

## Module map

| Item | File |
|---|---|
| Verifier (the only proof authority; stdlib only) | `gen43_trackb/mv/` (`verifier.py`, `boxcheck.py`, `interval.py`, `aeval.py`, `g5*.py`, …) |
| Provenance (M0) on the frozen bundle | `gen43_trackb/stageb/bundle_m0.py`, `gen43_trackb/m0_provenance.py` |
| Generator (SymPy; generates, never proves) | `gen43_trackb/stageb/g5_model.py`, `m2b_generate*.py` |
| Shipped certificates / negative controls / runner | `gen43_trackb/stageb/certificates/`, `m2b_negative.py`, `run.py` |
| Tests | `gen43_trackb/tests/test_stage_a.py` … `test_stage_b66_review_items.py` |
| Verifier self-tests | `tools/planted_bug_runner.py` (+ `RUNNER_README.txt`), `tools/mutation_scan.py`, `tools/b64_mutation_check.py` |
| Numerical cross-checks (NUM) | `tools/g5_crosscheck_16d.py`, `tools/g5_svscaling.py`, `tools/g5_crossing_curve.py`, `tools/g5_deep_explore.py` |
| Reports | `GEN43_STAGE_B_*` (B1 … B6.6), `KNOWN_ISSUES_B6.md`, `GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md`, the release record and the review record |

Older reports are kept unedited; later addenda supersede them where they conflict (see the B6.6 addendum's errata list).
