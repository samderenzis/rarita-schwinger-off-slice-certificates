# Paper 3, Phase 1: C26 and the S1 coupling sweep

**Pre-registered. AI review only (ChatGPT, Perplexity); no human expert has reviewed it.** Claude (Anthropic) built
it; Sam DeRenzis (owner) authorised every stage and re-ran both computations on his own PC with identical digests.
Passing tests are not mathematical correctness. Characteristic speeds are not signal speeds (no causality claims).
Whether the paper's Theorem 4.4 extends off the slice remains a hypothesis.

## What was asked

B1 left one item open (C26): what is the Jordan structure where the constraint cone meets the light cone, away from
the witness point? Two steps answered it on the stated model (G-5, frozen definitions shared with the earlier
repositories), each with its own pre-registration, adversarial AI review, a calibration copy with planted errors, and
an owner re-run.

## Results

Labels:
- **EXACT** = exact computation at stated points.
- **EXACT-GEN** = candidate completeness independently confirmed by two exact implementations using different
  methods, with the settlement certificates independently verified (EXACT-X on the same stated mathematical model).
- **NUM** = numerics, never the basis of a classification.

| Result | Status |
|---|---|
| **C26-L3 / L3b:** at a light-cone crossing with d₀ ≠ 0, the Jordan type on ker L is decided by one coupling row c: J₂⊕3J₁ if c ≠ 0, semisimple if c = 0; at m_Q = 2 points the type follows from N_D, rank K and N_D·K (lemmas with proofs; hypothesis (a) is automatic) | DERIVED (proofs in `C26/GEN43_P3_C26_L3_PROOF_2026-12-01_0914.md`), checked against the direct rank sequence at every point |
| **C26 grid:** 127 crossing points in 36 cells at 5 couplings: every simple-root point is J₂⊕3J₁ (96 of them new predictions at the 4 non-witness couplings); the witness node is 2J₂⊕2J₁ | EXACT (two engines on the same model) |
| **C26-L5:** on the whole crossing curve at the witness coupling (d₀ ≠ 0, \|τ\| < 1) there is **no semisimple point**; the 8 triple crossings (ε ≈ ±10.13298, ±10.39692) are **J₃⊕3J₁** | EXACT-GEN (Addendum A); J₃ type exact over the extension field, NUM corroboration |
| **S1 sweep:** the same L5 analysis at 37 pre-fixed couplings (μ = 0.100 … 0.170, step 0.002, plus the witness): all 37 COMPLETE; at every one, no simple-root crossing is semisimple (all J₂⊕3J₁); every off-slice m_Q ≥ 2 point is J₃⊕3J₁ | EXACT-GEN at each of the 37 sampled couplings |
| S1: off-slice triple crossings (8 points) present for μ ≥ 0.124, absent for μ ≤ 0.122; the slice node (2J₂⊕2J₁, 2 points) present for 0.128 ≤ μ ≤ 0.162 | EXACT counts at sampled couplings; changes bracketed between grid points: (0.122, 0.124), (0.126, 0.128), (0.162, 0.164) — observed changes only |

**Not shown:** anything between grid couplings; exact transition locations or their mechanism; other m, b₁, b₂ or
coupling structures; strong hyperbolicity or the Main Theorem; signal speeds or causality; the full 16×16 operator.

## Digests (both runs, build machine and owner PC)

| Run | Digest |
|---|---|
| C26 grid (runner 1.0.0–1.3.0) | `c9631626bfe45fbd222e43636ba2b9917020f894ec79b4bd83444f2802c23b0a` |
| C26-L5 record | `2f40409e821e209e99cfa9899a88e0789a4de5b740246d89f7261520046ec201` |
| C26-L5 evidence | `1cc5759475b02ddb2bda3a3cf4654bc093b08070da51df238ed724fdacb2b1b0` |
| S1 GRID DIGEST (37 couplings) | `0ee5305c131a53ec67316616d95dfb9463c43070ea7b35aa94e89e8fa52d2a54` |
| S1 code hash (gen43-sweep 1.0.0) | `e6673cd9ad77052141e84dd4ea93d82ebd68a725057d4fedea6ca941f4874c72` |

## How to re-run

Needs Python 3.10+, `python-flint`, `sympy`, `mpmath`. Both runners read this repository read-only (the verifier
package `gen43_trackb.mv` and `B6_audit_q_free/bhmap_defs.py`) and check the certificate hashes first. From the
repository root (Windows paths shown):

```
python P3_phase1\C26\runner_1.3.0\run_c26.py --repo . --out out_c26 --stage all --workers 8
python P3_phase1\S1_sweep\runner_1.0.0\gen43_sweep.py --repo . --out out_sweep --stage all --workers 8
```

Expected: the C26 runner prints the three C26 digests, `L5 CHECK PASS`, `L5 GENERATION CHECK PASS` and `L5 COMPLETE`.
The sweep prints `CALIB PASS`, `Y2 PASS`, `COMPLETE 37` and the GRID DIGEST above. Time on a 12-core desktop: about
2 minutes (C26) and 20 minutes (sweep, 20 workers).

## Layout

| Folder | Contents |
|---|---|
| `C26/` | pre-registration v3, results record v1.2, L3/L3b/L5 proofs v1.1, Addendum A (independent candidate generation) |
| `C26/runner_1.3.0/` | the C26 runner (Claude-written) |
| `C26/reference_outputs/` | the build-machine run: digests, calibration, anchors, controls, grid, L5 record, L5 evidence, deviations (per-point cache omitted; re-running recreates it) |
| `C26/owner_runs/`, `S1_sweep/owner_runs/` | the owner's console logs (paths redacted, so their hashes differ from the private archive) |
| `C26/review/`, `S1_sweep/review/` | every ChatGPT and Perplexity reply. Each results review was first run on a calibration copy with 3 planted errors: C26, 3/3 found; S1, 2/3 found (it missed a changed count). The copies and answer keys are not published. |
| `S1_sweep/` | pre-registration v3 and results record v4 |
| `S1_sweep/runner_1.0.0/` | gen43_sweep.py and the c26 package with the five documented changes D-S1–D-S5 (`DEVIATIONS.md`); the C26 witness results are reproduced exactly |
| `S1_sweep/reference_outputs/` | the build-machine sweep: log, calibration, Y2, summary, and per coupling `result.json`, `gen_audit.json` (G1–G4 audit) and `l5.json` (per-coupling evidence files omitted; their SHA-256 is in each `result.json`) |
| `S1_sweep/audit/` | the post-hoc check that d divides g and every row-0 condition (18/18), outside the pre-registered run and not independent |

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
