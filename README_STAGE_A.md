# GEN43 Track B — Stage A, Revision R3 (synthetic fixtures only)

R3 is a single focused M0 fix: the manifest must be a plain file name inside the bundle, read once through the contained reader. See `REVISION_R3_REPORT.md`, which also covers the Stage A acceptance status and the Stage B readiness plan.

R2 fixes F3 (vacuous or incomplete evidence collections) and F4 (an M0 manifest time-of-check/time-of-use race), and separates the batch structure status from the mathematical status. See `REVISION_R2_REPORT.md`. The R1 history is in `REVISION_R1_REPORT.md`.

R1 corrects the review findings (an empty Krawczyk claims list, duplicate claim ids) and further defects found during the revision. See `REVISION_R1_REPORT.md` for the change log, conformance table and test report. The original package `GEN43_TRACKB_STAGE_A_2026-11-26_1650.zip` is preserved unchanged.

Design baseline: `GEN43_TRACKB_GROUNDWORK_PLAN_v0_2_7_2026-11-26_1915.md`
(SHA-256 `293a85cffad4ad4af2c9877e6c0a82d74c1a25ece6d066e4bb7a37ee0643939d`).
Built 2026-11-26 under the owner's instruction to proceed in phases. This package covers **Stage A only**.

## Scope and boundaries

- **Stage A covers:** M0 (provenance with manifest authentication), M1 (independent slice oracle), M-V (the exact verifier, §4A–§4D), the certificate schema `gen43-cert/1`, and the M6 reproducibility basics.
- **Synthetic fixtures only.** No G-5 matrices, real parameters, frozen Phase 2.1 files or frozen code were used or read.
- **Not done here:** Stage A-F, B, C, D, E-T1 and E-T2. Each still needs its own owner authorization.
- **What a pass means:** a pass shows the software behaves as specified on these fixtures. It is **not** a mathematical result about G-5 or R-4. Every one of the 31 OPEN / NOT VERIFIED items in the plan (U1–U31) is unchanged.
- **No human verification.**

## Requirements

You need Python 3.10 or newer; the owner's PC has 3.14. The package uses the standard library only, so `pip install` is not needed.

The verifier deliberately avoids Arb, mpmath and python-flint. It uses `fractions.Fraction` and nothing else, so no floating-point value can act as proof.

## How to run (Windows, from the folder that contains `gen43_trackb\` and `tools\`)

```
python -m gen43_trackb selftest --out out
python -m unittest discover -s gen43_trackb\tests -t .
python tools\planted_bug_check.py
```

Expected results:
- `selftest` covers 168 certificate fixtures, 19 batch cases and 32 M0 cases. It prints criteria (1)–(9), R-F1, R-F2, R-H, R-M0, R2-F3, R2-F4 and R3-M0 as PASS, then `ALL PASS`, then the deterministic digest. On the build machine (Linux, Python 3.13.18) that line read:
  `deterministic SHA256SUMS sha256: 29d2da73f414aa7ff045a39829ae7da30a97d58fa5f6373d4f51c272cd31d994`
  The same digest on your PC means **MATCH**: the canonical outputs are byte-identical across machines. A different digest means **DIFFER**; compare `out\deterministic\` file by file against `reference_outputs\deterministic\`.
- `unittest`: 28 tests, `OK`. On Windows, the symlink test (and, on filesystems without file identities, the atomic-replace test) may report `skipped`; that is expected.
- `planted_bug_check`: `51/51 planted bugs caught` (this takes a little longer: it also runs the unit tests for each mutant the selftest does not catch).

`out\run_manifest.json` records your machine, Python version and time. It is expected to differ between machines and is not evidence.

## What the fixtures check (plan §9, Stage A exit criteria)

| # | Criterion | Fixtures |
|---|---|---|
| 1 | Irreducibility certificates accepted when valid, rejected when invalid (lowdeg, modular, biquadratic) | 8 |
| 2 | Exact ZERO vs nonzero sign decisions (AEVAL, QSQRT), including values within 10⁻¹⁶ of √2 | 11 |
| 3 | Primitive-element checks (θ = √2 + √3, recovering √2 and √3, with wrong root and wrong expression refuted) | 4 |
| 4 | Splitting on reducible submitted polynomials ((x−1)(x−2), (x²−2)(x²−3)), including ranks | 8 |
| 5 | INCONCLUSIVE when irreducibility or the field cannot be certified (x⁴+1 and √2+√3 are reducible mod every prime; AEVAL is not a field) | 8 |
| 6 | CONTAINMENT FAILED for understated radii (S1) and inward rounding (S2), with a counterexample point given | 11 |
| 7 | Krawczyk K-Y/K-EX/K-UN/K-RG and the n = 1 crossing C-EX/C-UN/C-TR, each sub-claim checked separately. Includes the singular-Y trap (K(X) ⊆ X but Y singular, so existence is not accepted) | 10 |
| 8 | M0 fails closed: missing, malformed or mismatched anchor; file and manifest entry replaced consistently; anchor stored inside the bundle; tampered file; signature mode | 9 |
| 9 | QSQRT: d = 1 and d = 4 rejected; square radicands become QQ; 8/3 normalized to (2/3)√6 | 8 |

Supporting fixtures cover polynomial identity, tiling gaps and overlaps, uniform minor nonvanishing, the inverse-norm test, the `depends_on`/domain rule, and float rejection. M1 outputs are checked independently by M-V, including a wrong-branch (S3) case.

## Module map

| Plan | File |
|---|---|
| M0 | `gen43_trackb/m0_provenance.py` |
| M1 | `gen43_trackb/m1_slice_oracle.py` |
| M-V | `gen43_trackb/mv/` — `poly` (Q[x], Sturm), `interval`, `mpoly` (Q[x₁..xₙ], Bernstein), `aeval` (dynamic evaluation), `qsqrt`, `irreducible`, `boxcheck` (sign/tiling/containment), `linalg`, `krawczyk`, `verifier` (dispatcher) |
| M6 | `gen43_trackb/canon.py`, `gen43_trackb/runner.py` |
| Stage A fixtures | `gen43_trackb/fixtures.py` |

## Methods and sources

- **Sturm's theorem:** for square-free p, the count of distinct real roots in an interval is V(a) − V(b). Wikipedia, "Sturm's theorem"; Basu–Pollack–Roy, Thm 2.50.
- **Bernstein range enclosure:** the minimum and maximum Bernstein coefficients over a box bound the range. Garloff, *The Bernstein Algorithm*, Interval Computations 2 (1993).
- **Krawczyk operator:** with C invertible, K ⊆ U gives existence by Brouwer; uniqueness comes from a contraction bound (Krawczyk 1969; Neumaier 1990). See, e.g., arXiv:1812.07279 §A and Kearfott, *Interval Fixed Point Theory*. The strict-inclusion uniqueness route is not used.
- **Dynamic evaluation (D5):** computing with algebraic numbers without factorization. Della Dora, Dicrescenzo and Duval, EUROCAL '85; Dahan et al., *On the complexity of the D5 principle* (2005).
- **Modular irreducibility:** distinct-degree factorization over F_p, plus intersecting the factor-degree sets over several primes. Musser, J. ACM 25 (1978); arXiv:2409.09533 §IV.

## Deviations and limitations (Stage A)

- Domain endpoints are all treated as closed. Per-endpoint open/closed flags from the schema are not yet supported.
- M0 implements only the digest trust anchor. Signature mode fails closed, as allowed by the plan.
- No generator (Arb) side is built. The fixtures are hand-written certificates, and M-V is the only proof authority. The optional mpmath corroboration is not included.
- Trial-division and primality bounds:
  - integers above about 10¹⁴ for square parts, and primes at or above 3.3·10²⁴, give INCONCLUSIVE rather than a guess;
  - the AEVAL refinement cap gives an error rather than a guess.
- Bernstein subdivision can be declared, or automatic up to `max_depth`. If depth runs out, the result is INCONCLUSIVE, never CERTIFIED.
- Automatic refutation only looks at box corners and centres. A false claim whose violation lies elsewhere reports INCONCLUSIVE rather than REFUTED.
- The 51-bug planted check is a Stage A self-check of the test suite. It is not the Stage D harness and not a mathematical proof.
- `input_hashes` in certificates is not cross-checked against M0 (Stage A has no frozen inputs). This is a Stage B prerequisite.
- Batch verification (`python -m gen43_trackb verify ...`) now returns `{batch_structure_status, problems, results, mathematical_summary, all_claims_certified, note}`. A structural PASS says nothing about mathematics. Exit code 3 means the batch is structurally invalid (duplicate or invalid ids, cycles, malformed `depends_on`).

## Next gate

Stage B (M2-B symbolic prerequisites on the real G-5 definitions) needs **separate explicit owner authorization**. It also needs **read-only access to the frozen definitions**, which is itself an authorization decision.
