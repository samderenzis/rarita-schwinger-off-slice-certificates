# rarita-schwinger-off-slice-certificates

![Status](https://img.shields.io/badge/status-AI--reviewed_·_not_human--verified-yellow?style=flat-square)
![Release](https://img.shields.io/badge/release-P3-blue?style=flat-square)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24645483-blue?style=flat-square)](https://doi.org/10.5281/zenodo.24645483)

> **This is AI-collaborative work. It was built by Claude (Anthropic) under the owner's direction, and reviewed by two other AI systems (ChatGPT and Perplexity). No human expert has verified it.** Passing the checks below shows that the stated exact claims are certified by the included verifier. It does not establish anything beyond those claims.

## What this is

This repository holds exact-arithmetic **certificates**, an **independent verifier**, and the **tests that check the verifier itself**, for the principal symbol of the charged, Pauli-coupled massive spin-3/2 (Rarita–Schwinger) "G-5" model **off the Pauli slice**, where the charge q is varied independently of the coupling.

It continues two earlier repositories:

- [rarita-schwinger-well-posedness](https://github.com/samderenzis/rarita-schwinger-well-posedness): the paper (release v1.0.11, paper version 2; also on rxiVerse: [2611.0051](https://rxiverse.org/abs/2611.0051)), with the obstruction proved at one exact point **on** the Pauli slice. Unchanged by this work.
- [rarita-schwinger-off-slice](https://github.com/samderenzis/rarita-schwinger-off-slice): the exploratory off-slice continuation (snapshot of 2026-11-25). This repository checks its inputs against that snapshot by hash and does not modify it.

The second paper, written up from release B1, is in [`paper_persistence_note_v1_0/`](paper_persistence_note_v1_0/) and on rxiVerse: [2612.0001](https://rxiverse.org/abs/2612.0001) (*The charged spin-3/2 Jordan-block obstruction off the Pauli slice: exact points, whole curves and an open parameter set*, version 1.0, AI review only).

The pre-registered **Paper 3, Phase 1** work (C26: the Jordan structure on the whole crossing curve; S1: a sweep over 37 couplings; S2: other values of b₂ and of the mass; S3: varying the Pauli structure coefficient c), with an interpretive note on the Jordan structure, is in [`P3_phase1/`](P3_phase1/); see [Paper 3, Phase 1](#paper-3-phase-1-c26-and-the-s1-coupling-sweep).

Internally this is the GEN43 project, Track B, Stage B, revision **B6.6.1** (package `0.7.8-stageB-B6.6.1`, verifier `gen43-mv/0.7.3-B6.6`), plus the **Stage B0** add-on (package `0.8.0-stageB-B0`, checker `gen43-mv-b0/0.8.0`; see [Stage B0](#stage-b0-pointwise-hypotheses-of-theorem-44)) and the exploratory **B1** checks (package `0.9.0-B1`; see [B1](#b1-persistence-and-the-secondary-constraint-exploratory)). B0 and B1 add new files only; no B6.6.1 or B0 file was changed. Paper 3, Phase 1 (C26 runner 1.3.0, gen43-sweep 1.0.0, gen43-s3 1.0.0, gen43-s2 1.0.0) adds new stage files and updates repository documentation and metadata.

## What it shows

Status labels:
- **EXACT** = an exact-arithmetic certificate accepted by the verifier.
- **NUM** = high-precision numerics, not proof.
- **DERIVED** = an argument built on certificates.
- **HYP** = a hypothesis, not shown.

| Result | Status |
|---|---|
| All characteristic roots real on certified boxes covering about 97.5 % of the region C₀ for μ ∈ [0.10, 0.17] (area in (μ, ε), all τ). Every covector direction is reduced to the one-parameter family ξ′(τ), τ ∈ [0, 1], by rotation equivariance (certificate B14). Real roots = **weak** hyperbolicity only. | EXACT (B40) + DERIVED |
| At 4 certified off-slice light-cone crossings (B36) the frozen-coefficient principal symbol has Jordan type J2 ⊕ 3J1: it is not diagonalizable there, hence **not strongly hyperbolic at those points**. 3 of the 4 lie inside the certified real-root boxes; the 4th lies outside C₀. | EXACT at 4 points |
| The same J2 ⊕ 3J1 pattern at 38 off-slice crossings sampled along the crossing curve (μ = μ_w, τ ∈ [1/50, 7/10]); J2 ⊕ J2 ⊕ 2J1 where two crossings merge on the Pauli slice (τ = 1/10, ε = 0). | NUM |
| τ = 0 double roots (B37) and zero-speed points (B41) are semisimple **at the 3 + 3 certified points** (not over whole surfaces). | EXACT at points |
| det S⁰ = ∏ over σ₀, σ₁₂ = ±1 of [s + i(σ₀g + σ₁₂c₁₂ + σ₀σ₁₂c₃₄)], independent of τ; all 35 B6 strip bounds lie inside C₀. Confirmed by a blind derivation from a second AI model family and by an independent re-implementation (see the review record). | EXACT |
| **Stage B0:** at the same 4 off-slice crossings, det S⁰ ≠ 0 (H3) and an explicit Jordan chain v → w with (P − r)v = 0, (P − r)w = v, v ≠ 0 (H12); dims ker Bʲ = (4, 5, 5) and multiplicity 5 at π′ = 1/2, the same J₂ ⊕ 3J₁ type that B36 found on ker L; the same chain at π′ ∈ {0, 1/3, 1/2, 1} | EXACT at 4 points (B42–B45) |
| **Paper 3, Phase 1:** on the whole crossing curve (d₀ ≠ 0, \|τ\| < 1) at the witness coupling and at each of 37 sampled couplings μ ∈ [0.100, 0.170], no simple-root crossing is semisimple (all J₂ ⊕ 3J₁); every off-slice m_Q ≥ 2 point is J₃ ⊕ 3J₁; the slice node is J₂ ⊕ J₂ ⊕ 2J₁ where it exists. See [Paper 3, Phase 1](#paper-3-phase-1-c26-and-the-s1-coupling-sweep) | EXACT-GEN at the sampled couplings only (AI review only) |
| **Paper 3, S2:** at 9 pre-registered points in b₂ and the mass (one coupling each), 8 are COMPLETE with the same structure on the whole crossing curve (every simple crossing J₂ ⊕ 3J₁; slice node J₂ ⊕ J₂ ⊕ 2J₁; off-slice m_Q ≥ 2 points J₃ ⊕ 3J₁, which are absent at b₂ = 1/2 and 2/3); b₂ = 1 is INCONCLUSIVE (the elimination cannot settle it). See [Paper 3, Phase 1](#paper-3-phase-1-c26-and-the-s1-coupling-sweep) | EXACT-GEN at the 8 COMPLETE points only (AI review only) |
| **Paper 3, S3:** in the one-parameter Pauli family X_A(c) = −(m/3)Γ_A + λc₁(F̸Γ_A + c Γ_AF̸), a constant-matrix divergence operator of the frozen form (needed by the C26 method) exists at the paper's c = −1/3 and at none of 8 other pre-fixed values; so the Jordan question at those values was **not evaluated** (NOT APPLICABLE). See [Paper 3, Phase 1](#paper-3-phase-1-c26-and-the-s1-coupling-sweep) | EXACT at the 9 grid values, with re-verified inconsistency certificates (AI review only) |
| **Paper 3 (release P3):** at each of 46 frozen parameter points, on both branches (+r and −r), in the ray chart's admissible domain (d₀ ≠ 0, −1 < τ < 1), every admissible simple light-cone crossing has Jordan type J₂⊕3J₁ and none is semisimple; b₂ = 1 (inconclusive in S2) is classified there. A formulation result covers +r at 45 points and −r at 41 only. Nothing between the points, at τ = ±1, or at higher-multiplicity crossings (observations only). See [Paper 3 (release P3)](#paper-3-release-p3) | EXACT-GEN at the 46 points only (AI review only) |
| The paper's Theorem 4.4 extends off the slice | **HYP** (not shown). At the 4 points every point-specific and machine-checkable hypothesis is now covered (H2, H4, H11 with q free; H3, H12 by B0); the analytic hypotheses, notably H8, and the theorem's proof are not machine-checked. See [`GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md`](GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md) |

The γ-matrix identity det[γ^μ(a_μ + γ⁵b_μ)] = (a+b)²(a−b)² used in the det S⁰ argument is due to Deser and Waldron (hep-th/0112182, §2.1). It is also used in arXiv:2606.17139, eqs. 14–16.

**Not shown:** anything over whole surfaces or open sets beyond the certified boxes; μ < 0.10; the thin sliver between the certified boxes and the boundary of C₀; which part of well-posedness fails; any physical consequence. See [Open items](#open-items).

## How this connects to the other repositories

All three repositories describe the same object. The paper's witness covector ξ* = (20/99, 0, 1, 0) is the direction τ = 1/10 of the family ξ′(τ) = (2τ, 0, 1 − τ², 0) used here, and ε = 0 is the paper's Pauli slice q = λ√(2/3)·m, so ε here is the off-slice repository's ε, with q = (1 + ε)·λ√(2/3)·m. Here μ = √6·λ·m, and μ² = 823/47648 at the witness.

**The paper** ([rarita-schwinger-well-posedness](https://github.com/samderenzis/rarita-schwinger-well-posedness), unchanged by this work). At the witness this repository certifies again, in its own verifier, the algebraic multiplicity 6 at the crossing (B16) and the type J₂ ⊕ J₂ ⊕ 2J₁ on ker L (B22). The paper's OUTLOOK lists the crossing-cone claim (A4) as unaudited; these certificates cover it at the witness point only. They share the frozen model definitions with the paper's code, so an error in those definitions would be shared rather than caught.

**The off-slice repository** ([rarita-schwinger-off-slice](https://github.com/samderenzis/rarita-schwinger-off-slice), snapshot of 2026-11-25, used here only through the hash-checked frozen zip):

| Off-slice result | Here | Agreement |
|---|---|---|
| det S⁰ at the witness, zeros at ε ≈ ±8.823, ±10.118 | B10, and the closed form for det S⁰ (B04) | exact |
| Thresholds ε_L ≈ 2.6674, ε_U ≈ 6.2912 | B29: ε_L = 2.667449016, ε_U = 6.291211595 | exact |
| Theorem J: J₂ ⊕ 3J₁ at both split crossings for 0 < \|ε\| ≤ ε_L / ε_U | B36 at three points inside those ranges (ε ≈ 0.3447, 0.3533, 1.7454) | exact at those points |
| No real crossing for ε_U < \|ε\| < ≈ 8.746 (exploratory there) | none of the 40 sampled crossings falls there | consistent (numerical) |
| Triple crossings at ε ≈ 10.133, 10.397, type J₃ ⊕ 3J₁ (external GEN43 certificate) | located (B4 report, S5) | location agrees; the J₃ ⊕ 3J₁ type is now checked exactly on the whole crossing curve at the witness coupling (C26-L5) and at the 25 sampled couplings where these points exist (S1); see [Paper 3, Phase 1](#paper-3-phase-1-c26-and-the-s1-coupling-sweep) |

New here, relative to the off-slice repository:
- **Crossings between and beyond the det S⁰ zeros.** Of the 40 sampled crossings, 6 lie between the two zeros (8.823 < |ε| < 10.118) and 14 beyond 10.118 (up to |ε| ≈ 10.54). Its table in `audit/JORDAN_STRUCTURE_COMPLETE.md` does not cover these ranges. All 20 show J₂ ⊕ 3J₁ (NUM); the one at ε ≈ 9.958 (ε² = 81608/823, τ = 1/10) is EXACT (B36). All lie outside C₀.
- **Real roots near the slice, and non-real roots beyond.** See [What it shows](#what-it-shows).

## Review and reproduction

- **Who did what.** Sam DeRenzis (owner) directed the work, authorized each stage and re-ran every check on his own PC. Claude (Anthropic) wrote the verifier, certificates, tests and reports. Because Claude built it, its own checks are not counted as independent review; the independent review was done by ChatGPT and Perplexity.
- **AI review (2026-11-27):** ChatGPT did the main review: a blind derivation of det S⁰, an independent re-implementation at fresh points, a calibration copy with three planted defects (it found both code defects and missed the planted overclaim, so its overclaim review counts for less), and a full audit. Perplexity checked the claims, the code and the literature. Outcome: **accepted with items**. The code, test and wording items were addressed in B6.6 and B6.6.1; the open research items are listed under [Open items](#open-items). Record: [`review/GEN43_STAGE_B_REVIEW_RECORD_2026-11-27_1715.md`](review/GEN43_STAGE_B_REVIEW_RECORD_2026-11-27_1715.md), with every reply in [`review/`](review/). AI agreement is not human review.
- **Owner reproduction (2026-11-27):** the owner re-ran every check on his own Windows PC (Python 3.14). All results matched the build machine: 226 tests OK (3 symlink tests skipped on Windows), planted bugs 147/147 caught, mutation scan 522/557 with exactly the 35 expected survivors. The results, with personal paths redacted, are in [`reference_outputs/owner_run_B6_6_1_2026-11-27/`](reference_outputs/owner_run_B6_6_1_2026-11-27/). This shows the code is reproducible, not that the mathematics is correct.
- **History:** the Stage B reports and addenda are kept unedited in this folder (`GEN43_STAGE_B_*`). Later addenda supersede earlier ones where they conflict. The B6.6 addendum lists the errata, and the B6.6.1 addendum records a test-masking mistake that the owner's own run exposed (146/147) and its fix. A later erratum, [`GEN43_STAGE_B_ERRATUM_WITNESS_COVECTOR_2026-11-27_2130.md`](GEN43_STAGE_B_ERRATUM_WITNESS_COVECTOR_2026-11-27_2130.md), corrects the paper's witness covector as written in two documents; no result is affected.

## Stage B0: pointwise hypotheses of Theorem 4.4

Stage B0 certifies, at the four B36 crossings (τ ∈ {11/100, 9/100, 1/20, 1/10}), two hypotheses of the paper's Theorem 4.4: **H3** (det S⁰ ≠ 0) and **H12** (an explicit Jordan chain), plus the kernel structure and π′-invariance. The labels H1–H16 are those of the hypothesis table [`GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md`](GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md) (kept unedited); their current status is in [`GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md`](GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md). It was pre-registered before any code was written; the planning documents, the owner's decisions and the approved addenda are in [`b0_docs/`](b0_docs/).

- **Code:** `gen43_trackb_b0/` (checker, generator, controls, batch driver, tests) and `tools_b0/` (planted bugs, mutation scan, det S⁰ map, run recorder). The checker registers four new claim types with the unchanged B6.6.1 verifier and uses exact arithmetic in Q(i)[θ]/(p), with no inversion of ring elements.
- **Owner run (S10, 2026-11-28/29, Windows, Python 3.14):** `B0 CHECKS ALL PASS` (28/28 certificates CERTIFIED; all 22 negative controls gave their pre-registered verdict; the 328 B6.6.1 verdicts unchanged); unit tests 226 + 27 OK; planted bugs 147/147, and 8/8 pre-registered B0 planted bugs caught; mutation scan of the new code 316/440 killed (survivors classified in the results record). Outputs, with personal paths redacted, are in [`reference_outputs/owner_run_B0_2026-11-28/`](reference_outputs/owner_run_B0_2026-11-28/). Record: [`b0_docs/GEN43_STAGE_B0_RESULTS_RECORD_2026-11-29_0030.md`](b0_docs/GEN43_STAGE_B0_RESULTS_RECORD_2026-11-29_0030.md).
- **Cross-checks:** the full-space kernel dimensions (4, 5, 5) agree with B36's J₂ ⊕ 3J₁ on ker L; at π′ = 1 the multiplicity changes (report-only (6, 7, 7)) because the quotient eigenvalue π′r equals r, while the chain still holds. The det S⁰ map puts the τ = 1/10 point between the zeros of det S⁰ (det S⁰ < 0), consistent with it lying outside C₀; H3 and H12 hold there too.
- **Principal symbol (H11), exploratory:** the paper's CHECK 5 with q free and a fully symbolic covector passes (Claude-run, SymPy cancel test), which covers all four B0 covectors; see [`B0_audit_h11_symbolic/`](B0_audit_h11_symbolic/). The earlier audit had checked τ = 11/100 only.
- **Deviations, approved by the owner (Addendum 2, approved 2026-11-28; filed under its proposal name):** pre-registered control O5 could not be built on the registered data and was replaced by O5R; the generator uses the standard library instead of SymPy and shares `g5.py` with the checker; a new B0 mutation-scan tool replaces the planned command.
- **Limits:** pointwise at four points only; generator and checker share the model code; the independent checker exists only as a specification ([`b0_docs/GEN43_B0_C4_INDEPENDENT_CHECKER_SPECIFICATION_2026-11-28_2125.md`](b0_docs/GEN43_B0_C4_INDEPENDENT_CHECKER_SPECIFICATION_2026-11-28_2125.md)); AI review only.

**Run B0** (same frozen zip and digest as below):

```
python -m gen43_trackb_b0 run --zip PATH\TO\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --out outB0
python -m unittest discover -s gen43_trackb_b0\tests -t .
python tools_b0\run_planted_b0.py --zip PATH\TO\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
python tools_b0\mutation_scan_b0.py --zip PATH\TO\rarita-schwinger-off-slice_github_2026-11-25_2230.zip --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --workers 10
```

Expected: `B0 CHECKS ALL PASS` with deterministic SHA256SUMS sha256 `663576d5565d3b99392dad4be86b978b19ea72badbcd1367352584191dc33507` (identical on Windows and Linux); B0 unit tests OK (7 pipeline tests are skipped unless `GEN43_B0_ZIP` and `GEN43_B0_DIGEST` are set); `RUN_PLANTED_B0: COMPLETE_PASS`; mutation scan `killed 316/440`.

## B1: persistence and the secondary constraint (exploratory)

**B1 is exploratory: none of it is part of the pre-registered, certified pipeline, and it has AI review only.** Claude
wrote the scripts and notes (2026-11-29/30); ChatGPT reviewed them adversarially over sixteen rounds (final verdict: go, subject to clone verification); the owner re-ran
every script except C23b and C23c on his own PC (Windows 11, Python 3.14.7) with output identical to the build machine apart from
numerical residuals at the 10⁻¹⁴ level in C22. That is reproducibility of the same code, not independent replication.
Labels: **EXACT** (exact computation at stated points), **EXACT-GEN** (exact symbolic, SymPy), **EXACT-X** (exact,
exploratory standard-library script), **DERIVED**, **NUM**, **HYP**.

| Result | Status |
|---|---|
| Near each of the 4 B36 points, every point of the crossing set has det S⁰ ≠ 0 and type exactly J₂ ⊕ 3J₁ (Proposition A); the crossing polynomial g is irreducible over ℚ | DERIVED from EXACT + EXACT-X (C1, C2, C6) |
| H3 and H12 hold for every charge in open intervals around the 4 certified charges, and on an open set of (λ, q) around each point (Corollaries C, D) | DERIVED; interval sizes NUM (C5), matching ε_L, ε_U |
| On the whole witness crossing curve (\|τ\| < 1) the rank drops only where det S⁰ = 0 or at the known exceptional points | NUM (candidates generated exactly; not an exact rank certificate) (C3) |
| H11 at the 4 points: the CHECK 5 code and the verifier objects agree exactly, with every parameter symbolic | EXACT (two engines, shared model definition; not CERTIFIED) |
| Kronecker structure of the constrained pencil at the witness: left minimal indices (1,1,1,1), no right indices or infinite eigenvalues, regular part 2J₂ ⊕ 2J₁; every candidate time covector fails Abalos's necessary condition (eliminated system only) | EXACT (C13); off-slice Jordan types NUM (C14) |
| GEN43's Pauli operator is exactly the 5-D lift of a Deser–Pascalutsa–Waldron coupling, λc₁(8, −2, −4, 2, 0); within the one-parameter family, l₅ = 0 iff c = −1/3 (structural analogy only) | EXACT-GEN (C17–C19) |
| On the B20 null ray, det S(k(τ)) = g, where S(n) = n_ρS^ρ is the secondary-constraint matrix (two implementations of S, one construction of g) | EXACT-GEN (C20, C21) |
| For any constant S^ρ with det S⁰ ≠ 0: det(r − P(ξ)) = (r² − π′²ξ·ξ)²(r² − ξ·ξ)⁴ det S(r, ξ)/det S⁰; on ker L (real ξ ≠ 0) the quotient factor (r² − π′²ξ·ξ)² drops out. So the characteristic polynomial factors into a light-cone factor, a π′-dependent quotient factor and det S; every root of det S is an eigenvalue on ker L. On the B20 null ray the crossing condition is equivalent to det S(k) = 0, so these B20 crossings are intersections of the constraint-cone zero set with the light cone (not a global classification of the crossing set). Characteristic polynomial only, not Jordan structure | DERIVED + one EXACT-GEN step (C23); the ker L corollary for any constant S^ρ (C23c, EXACT-GEN), checked at 6 points (C23b) |
| At the covector direction of ξ* the constraint cone and the light cone intersect transversally; along the corresponding null ray the double constraint-cone root crosses the light-cone root, where the paper's Jordan chain sits | EXACT-GEN (C22); see the erratum in `B1_constraint_cone/README.md` |
| Flat 4-D benchmark: the Velo–Zwanziger factor n² + (2q/3m²)²(F̃n)² and the critical field q\|B\| = 3m²/2; on this background at λ = 0 the threshold shifts by the Einstein-tensor term | EXACT-GEN (C24, C25) |
| The paper's Theorem 4.4 extends off the slice | **HYP**. The analytic hypotheses H6–H10 and the theorem's proof have AI review only |

Files: `B1_persistence_checks/` (C1–C3, C5–C7), `B1_h11_and_limits/` (C4, H11-LINK, C8–C16), `B1_constraint_cone/`
(C17–C25, C23b, C23c; with its own README), `notes_B1_2026-11-29/` (correction note, persistence drafts, review record and
replies, round responses, the C23 proof, errata) and `reference_outputs/owner_run_B1_2026-11-29/` (owner logs). The paper
is also on rxiVerse: [2611.0051](https://rxiverse.org/abs/2611.0051) (version 2, the same PDF as on Zenodo). The B1 results are written up
as the second paper, rxiVerse [2612.0001](https://rxiverse.org/abs/2612.0001); PDF and source in `paper_persistence_note_v1_0/`.

## Paper 3, Phase 1: C26 and the S1 coupling sweep

**Pre-registered; AI review only; owner re-runs identical.** Claude wrote the runners and records (2026-12-01 and, for S2 and S3, 2026-12-02); ChatGPT
reviewed each pre-registration and each results record (each results review first ran on a calibration copy with
three planted errors; Perplexity checked the C26 literature and claims). The owner re-ran all four computations (C26, S1, S2, S3) on his own
PC (Windows 11, Python 3.14.7) with every digest identical. That is reproducibility of the same code, not independent
replication.

- **C26** answers the B1 open item at the witness coupling. A coupling-row criterion (L3, L3b; proofs included) decides
  the type at each crossing. An exact elimination over the whole crossing curve (L5), with certificates re-checked by
  an independent SymPy checker and a second, independent candidate generation (Addendum A), shows that no crossing
  with d₀ ≠ 0, |τ| < 1 is semisimple. The 8 triple crossings are J₃ ⊕ 3J₁.
- **S1** repeats L5 at 37 pre-fixed couplings (μ = 0.100 … 0.170, step 0.002, plus the witness). All 37 are COMPLETE,
  with the same structure at each. The triple crossings are present from μ = 0.124 and the slice node for
  0.128 ≤ μ ≤ 0.162; changes are bracketed between grid points (observed changes only). Nothing is claimed between
  sampled couplings.
- **S3** (2026-12-02) varies the Pauli structure coefficient c (the paper fixes c = −1/3) over 9 pre-fixed values at
  the witness coupling. The divergence operator that the C26 method relies on, in its frozen form (constant
  matrices), exists only at c = −1/3: at the 8 other values the defining linear system is inconsistent, with exact
  certificates re-verified by an independent checker. Those values are NOT APPLICABLE, so **S3 could not answer its
  Jordan question there**; nothing is claimed about the defect at c ≠ −1/3, and nothing about the consistency of those
  theories. The obstruction is proportional to (c + 1/3) (an observation outside the registered claims). One
  post-hoc amendment (A-1, owner-approved) and seven deviations are disclosed.
- **S2** (2026-12-02) repeats the analysis at 9 pre-registered points in the background parameter b₂ and the mass
  (one coupling each). 8 are COMPLETE with the same structure on the whole crossing curve; the off-slice triple
  crossings are absent at b₂ = 1/2 and 2/3. At b₂ = 1 (equal spheres) the crossing polynomial is reducible and the
  elimination cannot settle the point, so it is INCONCLUSIVE (its 32 pointwise roots are J₂ ⊕ 3J₁, pointwise only).
  The first attempt stopped on two builder errors before any grid point; one amendment (A-S2-1, the INCONCLUSIVE rule
  for that case) was ratified by the owner at 22:31 CT, after the run ended at 22:18 CT. Not every ChatGPT reply to S2 was kept (see its README).
- **Interpretive note** (2026-12-02): [`P3_phase1/Jordan_structure_note/`](P3_phase1/Jordan_structure_note/) explains
  why these types occur: by lemma L3, J₂ ⊕ 3J₁ at a simple crossing is the same statement as "the inter-block coupling
  u is non-zero" there, so the computational finding is that u does not vanish at any simple crossing on the whole curve at
  the COMPLETE points (+r only; not at b₂ = 1, between points, or at other c). It changes no
  result, label or scope, and makes no claim about strong hyperbolicity. Accepted by ChatGPT and Perplexity (six
  rounds, AI review only).

Results table, digests, how to re-run, and layout: [`P3_phase1/README.md`](P3_phase1/README.md).

## Paper 3 (release P3)

**Pre-registered; AI review only.** The paper *Certified Jordan classification at sampled light-cone crossings in a
fixed-background, Pauli-coupled charged Rarita–Schwinger model* (release P3, version 1.0) and its full record are in
[`P3_paper/`](P3_paper/): the paper (Markdown, the source of record, and PDF), Plan v5.2, stages R, 0, 1, 2 and 3/4
with every pre-registration, amendment, results record, runner, output and owner run record, the witness check, and
every review prompt and AI reply that was kept. One ratified record (amendment A1 v4 of Stage 3/4) is not in the
project archive; this is disclosed, and it was not reconstructed. Claims and limits: the paper, §1.3–1.4, and
[`P3_paper/README.md`](P3_paper/README.md). Stage 2 of the paper classifies b₂ = 1, which S2 above left INCONCLUSIVE;
the S2 record is unchanged. The paper is also posted on rxiVerse as
[2612.0022](https://rxiverse.org/abs/2612.0022) (version 1; the same PDF as `P3_paper/paper/`).

## Verdict meanings

- **CERTIFIED:** every check stated by the certificate was proven.
- **REFUTED:** a statement made by the certificate itself is false. This refutes the *certificate*, not necessarily the mathematical property, which may still hold by another argument.
- **INCONCLUSIVE:** not proven (method limit, inputs not bound to the provenance record, or dependencies not checked).
- **ERROR:** malformed input or internal failure.

Use `verify_batch` (or the `stageb` command) for final verdicts. `verify()` on a single certificate never returns CERTIFIED for a certificate that declares `depends_on`, because it does not check dependencies. `verify_one()` is the bare single-certificate check.

## How to check it

**You need:**
- **Python 3.10 or newer.** The verifier uses the standard library only.
- **The frozen input bundle** `rarita-schwinger-off-slice_github_2026-11-25_2230.zip`, SHA-256 `5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4`. It is attached to this repository's releases [B6.6.1](https://github.com/samderenzis/rarita-schwinger-off-slice-certificates/releases/tag/B6.6.1) and [B0](https://github.com/samderenzis/rarita-schwinger-off-slice-certificates/releases/tag/B0). Its hash is checked before anything runs; a GitHub "Download ZIP" of the off-slice repository will not have this hash.
- **SymPy 1.14 and mpmath:** only for the generator, the numerical cross-checks and some tests. Those tests are skipped without them.

**Run, from this folder (Windows paths shown):**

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

**Expected:**

| Command | Expected |
|---|---|
| `unittest` | `Ran 226 tests … OK` (3 symlink tests skipped on Windows) |
| `selftest` | `ALL PASS`; deterministic SHA256SUMS sha256 `31f1a6eea3f347b85131b31b53b0debf5cb9678b84eb617b153f52ee94e343f5` |
| `stageb` | `M0: PASS`, 129/129 MATCH, 328 certificates CERTIFIED, negative controls 98/98, `STAGE B CHECKS ALL PASS`; deterministic SHA256SUMS sha256 `e3ce751a9fdb75f3b2e832c668c00c4d82f5e1e1bc167001bd3e8bd05aa8bb2c` |
| `g5_svscaling.py` | `10/10 AGREE` (NUM) |
| `g5_crossing_curve.py` | `38/40 crossings show J2 + 3J1`; the other 2 are the merged on-slice crossing, pattern [2, 2, 1, 1] (NUM) |
| `b64_mutation_check.py` | `9/12 killed; survivors as expected: True` |
| `planted_bug_runner.py` (~40 min) | `VERDICT: COMPLETE_PASS   147/147 caught` |
| `mutation_scan.py` (~40 min) | about `522/557`; the 35 survivors are exactly those classified in the B6.5 addendum (32 equivalent, 3 open) |

**Checksums.** `SHA256SUMS.txt` covers every file in this repository; `SHA256SUMS` is the original B6.6.1 package list. On Linux or macOS run `sha256sum -c SHA256SUMS.txt`; on Windows use `certutil -hashfile <file> SHA256` for single files.

## Open items

- the sliver between the certified boxes and the C₀ boundary;
- μ < 0.10;
- zero-speed rank on whole surfaces;
- 3 unresolved Miller–Rabin mutants in the mutation scan;
- B1: the Jordan structure where the constraint cone meets the light cone, at points other than the witness (C26: answered on the whole crossing curve at the witness coupling and at 37 sampled couplings, and by S2 at 8 points in b₂ and the mass, see `P3_phase1/`; between the sampled points it remains open; b₂ = 1, unsettled by S2, is classified by Paper 3 at its frozen points, see `P3_paper/`); an independent construction of the B20 polynomial g; the Porrati–Rahman √(3/2) normalization question (the DPW map and the flat-space Velo–Zwanziger benchmark are now in B1);
- an independent B0 checker written from the C4 specification;
- B0 mutation-scan test gaps (malformed-input guards, reducible-quartic branches; see the B0 results record);
- the analytic hypotheses of Theorem 4.4 off the slice (H6–H10, notably H8 coercivity), which are not machine-checked;
- whether the paper's Theorem 4.4 extends off the slice (B0 certifies H3 and H12 at 4 points only).

**Review status:** AI review only (ChatGPT, Perplexity). No human expert review has been done or is planned, and every result is labelled accordingly.

## Layout

| Item | Where |
|---|---|
| Verifier (the only proof authority; standard library only) | `gen43_trackb/mv/` |
| Provenance check on the frozen bundle (M0) | `gen43_trackb/stageb/bundle_m0.py`, `gen43_trackb/m0_provenance.py` |
| Generator (SymPy; generates, never proves) | `gen43_trackb/stageb/g5_model.py`, `m2b_generate*.py` |
| Certificates, negative controls, runner | `gen43_trackb/stageb/certificates/`, `m2b_negative.py`, `run.py` |
| Tests | `gen43_trackb/tests/` |
| Verifier self-tests (planted bugs, mutation scan) | `tools/planted_bug_runner.py` (see `tools/RUNNER_README.txt`), `tools/mutation_scan.py`, `tools/b64_mutation_check.py` |
| Numerical cross-checks (NUM) | `tools/g5_crosscheck_16d.py`, `tools/g5_svscaling.py`, `tools/g5_crossing_curve.py`, `tools/g5_deep_explore.py` |
| Reference outputs (build machine and owner runs) | `reference_outputs/` |
| Stage B0 add-on: checker, generator, controls, tests | `gen43_trackb_b0/` |
| Stage B0 tools (planted bugs B7, mutation scan, det S⁰ map, run recorder) | `tools_b0/` |
| Stage B0 planning, decisions, addenda, release and results records | `b0_docs/` |
| Notes on the published B0 run outputs (redaction, omitted files) | `reference_outputs/owner_run_B0_2026-11-28/README.md` |
| AI review record and replies | `review/` |
| Reports, addenda and errata (unedited history) | `GEN43_STAGE_B_*.md`, `KNOWN_ISSUES_B6.md`, `GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md` |
| Current status of the Theorem 4.4 hypotheses | `GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md` |
| q-free audits of the paper's checks (H2, H4, H11; exploratory) | `B6_audit_q_free/`, `B0_audit_h11_symbolic/` |
| B1 exploratory checks (persistence, H11 link, Kronecker structure, secondary-constraint matrix) | `B1_persistence_checks/`, `B1_h11_and_limits/`, `B1_constraint_cone/` |
| B1 notes, review rounds, proofs, errata; owner logs | `notes_B1_2026-11-29/`, `reference_outputs/owner_run_B1_2026-11-29/` |
| Second paper (rxiVerse 2612.0001): PDF, LaTeX source, edit record | `paper_persistence_note_v1_0/` |
| Paper 3, Phase 1: C26, the S1 sweep, S2 and S3 (pre-registrations, results records, proofs, runners, reference outputs, owner logs, review replies), and the interpretive note on the Jordan structure | `P3_phase1/` |
| Paper 3 (release P3): the paper, Plan v5.2, stages R, 0, 1, 2, 3/4, the witness check, the release records | `P3_paper/` |
| Stage-specific READMEs | `README_STAGE_B.md`, `README_STAGE_A.md` |

## Ground rules

- Exact arithmetic for anything called a result; numerics only guide where exact work is done.
- SHA-256 for every file.
- Failed attempts and errors stay on the record.
- No claims of novelty, independent replication, human verification or physical consequence unless they actually exist.

## License

The code is under the [MIT License](LICENSE). Written material (reports, notes, review records) is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Citation

Archived on Zenodo. Concept DOI (all versions; resolves to the latest): [10.5281/zenodo.24645483](https://doi.org/10.5281/zenodo.24645483). Release B0: [10.5281/zenodo.24645484](https://doi.org/10.5281/zenodo.24645484). Release B1: [10.5281/zenodo.24703483](https://doi.org/10.5281/zenodo.24703483). Release P3-S1 (Paper 3, Phase 1): [10.5281/zenodo.24732872](https://doi.org/10.5281/zenodo.24732872). Release P3-S3 (Paper 3, stage S3): [10.5281/zenodo.24766372](https://doi.org/10.5281/zenodo.24766372). Release P3-S2 (Paper 3, stage S2 and the interpretive note): [10.5281/zenodo.24771166](https://doi.org/10.5281/zenodo.24771166). Release P3 (Paper 3): [10.5281/zenodo.25140919](https://doi.org/10.5281/zenodo.25140919). Release B6.6.1 was published before the Zenodo archive was enabled and has no DOI. See also [`CITATION.cff`](CITATION.cff).

Papers: S. DeRenzis, *A Jordan-block obstruction to L² well-posedness for charged spin-3/2 fields*, rxiVerse [2611.0051](https://rxiverse.org/abs/2611.0051) (2026); S. DeRenzis, *The charged spin-3/2 Jordan-block obstruction off the Pauli slice: exact points, whole curves and an open parameter set*, rxiVerse [2612.0001](https://rxiverse.org/abs/2612.0001) (2026); S. DeRenzis, *Certified Jordan classification at sampled light-cone crossings in a fixed-background, Pauli-coupled charged Rarita–Schwinger model*, rxiVerse [2612.0022](https://rxiverse.org/abs/2612.0022) (2026). All three are AI-collaborative and have AI review only.

## Contact

Sam DeRenzis · waitandhope123@gmail.com · Comments and corrections are welcome: please open an issue.
