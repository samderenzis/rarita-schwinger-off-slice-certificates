# GEN43 Stage B — B6.4 addendum: tests derived from the published literature (rev. 1015, supersedes 1000)

Date: 2026-11-27 10:15 CT. Package version 0.7.4-stageB-B6.4.
Authorization: the owner (Sam DeRenzis) authorized this test-suite update on 2026-11-27 ("You will update the py its authorized"). He then asked for a deep accuracy pass, which produced this revision.
Scope: tests and tools only. No certificate, generator, verifier handler or frozen file was changed. Phase 2.1 stays frozen. No new physics stage (B0, B1, B7, B8, B10) was started.

Status labels:
- **EXACT** means an exact identity, checked in M-V (stdlib Fractions) and, where marked, also in the SymPy transcription.
- **NUM** means a high-precision numerical diagnostic, not a proof.

Agreement between two AI-written transcriptions is code consistency, not independent confirmation. Passing tests ≠ mathematical correctness. Nothing here is human review.

## Corrections to the 1000 revision (found in the accuracy pass)

1. **Overclaim removed (L2).** Rev. 1000 said the factorization lets the "sliver near det S⁰ = 0" be "located exactly instead of by tiling or SOS". That is wrong. The det S⁰ = 0 curve is the boundary of C₀, and B6 already used its location for the strip bounds. The open sliver problem is proving R > 0 (or D > 0) next to that boundary, where the τ = 0 curve S = 0 runs within 0.002–3 % of it.
   What L2 actually adds:
   - an exact closed form for d0;
   - an exact proof that d0 does not depend on τ;
   - an exact re-check that all 35 B6 strip bounds lie inside C₀ (new test, below).
2. **Literature "conflict" withdrawn.** Appendix A of arXiv:1011.6411 (eqs. A.26–A.28) is about the charged massive **spin-2** field, not spin-3/2. Its (3e/2m²) factor therefore does not conflict with the spin-3/2 value. For spin-3/2 the sources agree:
   - k = 2e/(3m²) in D(n) = (n²)⁴[n² + k²(F̃·n)²]⁴ (hep-ph/0606308 eq. 130);
   - critical field B² ≥ (3m²/2e)² (arXiv:1111.3366 eq. 45; hep-th/0404131).
   The earlier note in our session summary misattributed the formula.
3. **L3 wording narrowed.** Rev. 1000 said the π′ test is "an independent check that the 12-dimensional chart is the dynamical part". The test shows something narrower: 12 eigenvalues of P do not depend on π′, of which 8 are the light-cone roots ±|ξ| (4-fold each). It also shows exactly 4 eigenvalues sit at ±π′|ξ|, each double. That count is consistent with DPW's **primary** constraint R⁰ (16 − 4). DPW's secondary constraint is **not** tested.
4. **Test counts corrected.** The file now has 29 tests:
   - 22 are stdlib-only;
   - 3 need SymPy + mpmath;
   - 4 need SymPy + mpmath + `tools/`, and are skipped in the planted-bug runner's package-only snapshot.
5. **Weak tests strengthened, and gaps closed.** A planted-bug check showed 2 real gaps, now fixed (see below).

## Files

| File | Contents |
|---|---|
| `gen43_trackb/tests/test_stage_b64_literature.py` | 29 tests, groups L1–L5 |
| `tools/g5_svscaling.py` | singular-value Jordan diagnostic (NUM); `--json` |
| `tools/b64_mutation_check.py` | 12 planted bugs against the B6.4 tests; `--json` |
| `gen43_trackb/__init__.py` | version bump only |

Build machine:
- full suite **174 tests OK** (145 previous + 29 new), 173 s;
- `g5_svscaling.py` **10/10 AGREE**, 4 s;
- `b64_mutation_check.py` **9/12 killed, survivors as expected**, 2 min.

## The groups

**L1 — published γ-identity (arXiv:2606.17139, eq. 15). EXACT.**
- The identity det[γ^μ(a_μ + γ⁵b_μ)] = (a+b)²(a−b)² is checked with γ^0..3 = Γ^0..3 and γ⁵ = Γ⁴. In our representation Γ⁰Γ¹Γ²Γ³ = −iΓ⁴, so γ⁵ = iγ⁰γ¹γ²γ³ = Γ⁴, the standard convention.
- Coverage: 25 random rational cases plus a symbolic SymPy check.
- Controls:
  - a wrong γ⁵ breaks the identity;
  - `const_det` is checked against cofactor expansion on matrices that force pivot swaps (new).

**L2 — closed form of S⁰ and d0. EXACT, in both transcriptions.** Write S⁰ = s·1 + g·Γ⁰ + c₁₂·Γ¹Γ² + c₃₄·Γ³Γ⁴, with
- s = −i b₁b₂ lt²/6
- g = ((b₁²+b₂²)(lt² − 12) − 32m²)/24
- c₁₂ = −b₂ ε lt m/3
- c₃₄ = −b₁ ε lt m/3

Then d0 = ∏_{σ₀,σ₁₂=±1} [s + i(σ₀g + σ₁₂c₁₂ + σ₀σ₁₂c₃₄)]. Each factor is i × a real polynomial. The sign rule σ₀σ₁₂σ₃₄ = +1 is derived inside the test from Γ⁰⋯Γ⁴ = −i·1, not hard-coded. The opposite rule fails, as it should.

New in rev. 1015:
- the ray-mode product, written directly in μ and θ = εμ, equals M-V's d0 exactly;
- **B6 cross-check:** for all 35 B6 strips, E ≤ f × (exact smallest |ε| zero of d0 at the strip's upper μ), with the plan's 0.01 rounding;
- the zero decreases across each strip, checked exactly at 21 rational points per strip. This is a sampled check of the staircase argument, not a monotonicity proof.

**L3 — constraint count (DPW, hep-th/0003011).**
- EXACT: L(ξ) has rank 4 for random nonzero rational ξ.
- NUM: going from π′ = 1/2 to 3/4 fixes exactly 12 eigenvalues. The matching is now one-to-one, so multiplicities are respected. 8 of the 12 are ±|ξ|. Exactly 4 eigenvalues move, to ±π′|ξ|, each double.

**L4 — Jordan structure from singular-value scaling (arXiv:1707.05011). NUM.**

| Points | Slopes found | Exact certificate says |
|---|---|---|
| B36 crossings | [2, 1, 1, 1] | J2 ⊕ 3J1 |
| B37 τ = 0 double roots | [1, 1] | semisimple |
| B41 zero speed | [1, 1] | semisimple |

- Controls: a planted Jordan block gives [2, 1]; a semisimple double root gives [1, 1]; a B36 point with ε moved by 0.1 % gives [1, 1, 1, 1].
- Precision note: singular values move by at most ‖ΔP‖ ≈ 1e-60 under the 60-digit point error, far below δ² = 1e-30. The slopes are therefore not limited by the point's precision.

**L5 — Bernstein certification (Garloff; arXiv:2610.20701).**
- Soundness, never PROVEN:
  - a root at a non-dyadic interior point;
  - a sign change;
  - a 10⁻⁶ negative dip away from all sampled points, strict and non-strict, any depth ≤ 10 (new).
- Completeness: margins 1/10 and 1/1000 are PROVEN at depth ≤ 14.
- Subdivision never widens the enclosure.
- Corner coefficients equal the exact values.
- Spec pin (new): strict proofs require a Bernstein minimum > 0.

## Planted-bug check of the new tests (`tools/b64_mutation_check.py`)

**Killed (9):**
- S⁰ Einstein term ½ → ⅓ (M-V)
- λc₁ /16 → /8
- Γ⁴ sign flipped
- coupling iq/2 → iq
- `const_det` ignores the row-swap sign *(survived in rev. 1000; closed)*
- strict Bernstein uses ≥ *(survived in rev. 1000; closed)*
- Bernstein weight inverted
- `g5_svscaling` λ off by 1e-8
- SymPy S⁰ Einstein term ½ → ⅓

**Survived (3), all equivalent for what the tests check:**
- bisection at w/3: still a valid subdivision;
- second δ = 1e-12: same slopes;
- L → −L: same constraint L·ψ = 0.

Two further findings:
- Weakening "min > 0" to "≥ 0" in strict mode cannot make a false strict claim pass. With all coefficients ≥ 0, any zero in the box forces a zero corner coefficient, which equals a corner value, and the corner pre-check refutes it. The spec test pins the documented behaviour anyway.
- The existing planted-bug runner discovers `test_stage_b*.py`, so it now also runs the B6.4 file (with L4 skipped). That can only add kills, so its expected all-killed outcome is unaffected. Each mutant's Stage B run is about 5 s longer.

## Not done here (needs separate authorization)

- **B1:** an in-house flat 4-D minimal-coupling benchmark reproducing D(n) = (n²)⁴[n² + k²(F̃·n)²]⁴, k = 2e/(3m²), and B_crit = 3m²/(2e), under the three-variant protocol.
- The sliver proof (R vs c·S² near the C₀ boundary): still open; SOS remains the planned route.
- The mutation scan's detector list is unchanged, so the owner's pending 556-mutant run stays comparable.

## Owner re-run (Windows, Python 3.14), from the extracted package folder

```
python -m unittest discover -s gen43_trackb/tests -t .
python tools\g5_svscaling.py --json sv_out.json
python tools\b64_mutation_check.py --json b64mut_out.json
```

Expected:
- `Ran 174 tests ... OK`
- `10/10 AGREE`
- `9/12 killed; survivors as expected: True`

The B6.3 runs in progress remain valid. B6.4 adds tests only.
