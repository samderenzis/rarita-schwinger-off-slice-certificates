# GEN43 Track B — Stage B, revision B6: continued checking and refinement

> **B6 release (2026-11-27 0420 CT).** The planted-bug check of the verifier was run by the owner on his PC: COMPLETE_PASS, 133/133 caught (A 51/51, B1 28/28, B2 5/5, B3 14/14, B4 10/10, B5 12/12, B6 13/13).

- **Written:** 2026-11-27, by Claude. **Not human-verified.** AI agreement is not human review. Passing tests is not mathematical correctness.
- **Owner instruction (verbatim, 2026-11-26 23:45 CT):** *"We must wait for chatgpt, until I can get him to evaluate lets continue checking and refining it all, we can reference online and our own work so far"*. This falls under the 21:03 CT authorization (*"i authorize it all"*).
- **Pre-registration:** `GEN43_B6_PREREGISTRATION_2026-11-26_2350.md` (SHA-256 `60a0879ea8f3caa49fe087e1425daf4b407d13f591b175f9dc70a0a6a9f5d01c`), recorded before any B6 computation. Work that went beyond it is marked **[beyond pre-registration]**.
- **Scope unchanged:**
  - Phase 2.1 is frozen; the frozen bundle is read only through the M0 record (129/129 MATCH).
  - No N0b or Phase 2.2 work was done.
  - Nothing was committed or pushed.
  - U1–U31 are unchanged.
- **Tags:** CERT / EXACT-GEN / NUM / DERIVED / HYP, as in B5. Literature is context only, never verification.

## 1. Summary

| ID | Pre-registered expectation | Outcome |
|---|---|---|
| F1 | 57/57 B2–B4 mutants still caught on the newer code | **Done on the owner's PC with the B6 code:** COMPLETE_PASS, 133/133 caught (A 51/51, B1 28/28, B2 5/5, B3 14/14, B4 10/10, B5 12/12, B6 13/13). That covers B2–B4 (57) as pre-registered, plus B1, B5, B6 and Stage A |
| F2 | Real roots certified up to about 0.97 × the det S⁰ zero for μ ∈ [0.10, 0.17] | **Exceeded. CERT** up to **0.999 ×** the zero in 31 of 35 strips and **0.99 ×** in the other 4, for all directions ξ (§3.1). The key was a new exact identity: **a0 is a perfect square** (§3.2) |
| F3 | Independent numerical method gives the same Jordan types at B36/B37 | **Agrees at all 7 points** (§3.4) |
| F4 | Our terminology matches the standard definitions | **Matches**; no errata (§4) |
| F5 | Wording audit of the B5 report | **3 small errata** (§5) |
| — | **[beyond pre-registration]** zero characteristic speed inside C₀ | **New finding. CERT:** the surface q = 0, where x = 0 is a double characteristic root, enters C₀ for μ ≲ 0.125. At 3 exact points that root is **semisimple** (§3.3) |

**Pipeline totals:**
- 328 certificates (142 from B1–B5 and 186 new), all CERTIFIED with inputs VERIFIED against the M0 record.
- 90/90 negative controls, 10 of them new.
- Regeneration is byte-identical.
- Deterministic digest `e27409b823351831c715b0cc9ba9ab80133d907dd764b103979ad8475390062f`, the same on three runs.

## 2. Process problems found and fixed during B6

These are disclosed, not silently fixed.

1. **Contaminated mutant run.**
   - The first full mutant run (F1) copied the *live* package for each mutant. When I added the B6 negative controls mid-run, they referenced certificates that were not yet shipped. Every later mutant would then have crashed the pipeline and been counted as "caught".
   - I stopped that run before reading any result and re-ran all mutants after the B6 code and certificates were final (§6).
   - Lesson: freeze the package before a mutant run.
   - The clean re-run was itself cut off twice when Claude's chat turn ended; only the B2 group (5/5) finished. The final run (§6) was restarted at 02:30 CT and monitored to completion within one turn.
2. **Hidden progress and a lost background job.**
   - The first F2 tiling job printed through a buffered pipe and hit the 30-minute background limit before reporting anything.
   - It was restarted detached, with per-strip checkpoints. No result was lost or reused from it.
3. **Plain-method branch not represented in the shipped certificates.**
   - Every shipped B40 leaf uses the square-split method, because the search tried it first.
   - The unit test for the plain branch builds a plain variant of a shipped leaf, first asserts that the unpatched variant is CERTIFIED, then breaks each sub-proof.

## 3. New results

### 3.1 Real characteristic roots on almost all of C₀ for μ ∈ [0.10, 0.17] (CERT, B40)

- **New claim type `g5_real_roots_box_a0sq`.** M-V checks two exact identities, then three Bernstein sign proofs on each box.
  - Exact identities:
    - a0 = c₀·q² with c₀ > 0 (§3.2);
    - for the square-split method, D(τ = 0) = c·S² with c > 0.
  - Sign proofs: R > 0 (or D > 0 for the plain method), d0 > 0, and −a1 > 0.
  - **DERIVED:** the extra roots satisfy y₁ + y₂ = −a1/d0 > 0 and y₁y₂ = a0/d0 ≥ 0, and they are real (D ≥ 0). So both are ≥ 0, and all 12 eigenvalues of A are real, with x = 0 allowed where q = 0.
- **Coverage:**
  - 35 strips of width 1/500, μ ∈ [0.10, 0.17], τ ∈ [0, 1], both signs of ε.
  - In each strip, |ε| ≤ f × the det S⁰ zero at the strip's upper μ, rounded down to 0.01:

| Strips | f |
|---|---|
| 31 strips | 0.999 |
| μ ∈ [0.114, 0.122] (4 strips) | 0.99 |

  - 148 leaves and 35 tiling certificates, all CERTIFIED.
  - **Share of area (precise wording):** the certified boxes cover about **97.5 % of C₀ for μ ∈ [0.10, 0.17]** (area in (μ, ε), all τ).
    - This is *not* 97.5 % of C₀. C₀ widens strongly at small μ.
    - Counting μ from 0.05 up to the end of C₀ (μ ≈ 0.178), the share is about 37 %; counting from μ = 0.01, it is about 15 %.
    - The band contains the witness μ_w ≈ 0.131 and the whole light-cone crossing window λ² ∈ (0.470, 0.773), i.e. μ ≈ 0.128–0.163.
- **Staircase:** the det S⁰ zero decreases with μ, so the uncovered sliver just under the true boundary is at most about 1–2 % of ε inside each strip.
- **All directions (DERIVED):** B14 rotation equivariance (rotations in the (ξ₁, ξ₂) and (ξ₃, ξ₄) planes, which preserve the background) maps every ξ ≠ 0 to (ρ₁, 0, ρ₂, 0) with ρ₁, ρ₂ ≥ 0. That is the ray ξ′ for τ ∈ [0, 1], up to a positive factor. Characteristic roots are homogeneous of degree 1, so the result holds **for all ξ**. The same argument applies to B31 and B38.
- **This supersedes B5's §3.3 coverage.** B5's |ε| ≤ 3 cap was far too cautious: leaves at large |ε| prove in about a second.
- **What remains uncovered:**
  - The 0.99–0.999 slivers in μ ∈ [0.114, 0.122]. There, D is not proven positive at depth 9, and R > 0 is REFUTED at a point (29/250, 1133/100, 0).
    - The reason: the τ = 0 curve S = 0 runs within 0.002–3 % of the det S⁰ = 0 curve. At 11 μ values, R > 0 exactly on that curve and D > 0 for τ > 0 (EXACT-GEN expressions, evaluated at 30 digits).
    - At μ = 21/200, S = 0 sits at 0.99998 × the det S⁰ zero.
    - **No counterexample. This is a method limit.**
  - μ < 0.10: one exploratory strip at μ = 0.050 certified |ε| up to 23.30, about 0.95 × the zero, in 11 minutes. It is not shipped, and the full range would take about 4.6 hours (open item).
- **Real eigenvalues are still not strong hyperbolicity** (§4). The crossings (§3.4) remain Jordan points.

### 3.2 a0 is an exact perfect square (CERT, inside every B40 leaf)

- The constant term of Q̂ in y satisfies a0 = c₀·q(μ, ε, τ)² with c₀ = 1/60604952835067424792959597940736.
- q has degree 8 and is quadratic in τ². M-V checks the identity exactly in every B40 leaf.
- This explains the B5 band failures: the old handlers demanded strict a0 > 0, and a0 touches 0 where q = 0.
- It also corrects the E3 statement "a0 > 0 on the det S⁰ = 0 curve". At the points tested that is true, but in general only a0 ≥ 0 holds.

### 3.3 Zero characteristic speed inside C₀, semisimple (CERT, B41) [beyond pre-registration]

- **Where:** on the surface q = 0, a0 = 0, so y = 0 is a root of Q̂ and x = 0 is a characteristic root.
- **Extent:** the surface enters C₀ for μ ≲ 0.125 (NUM: at μ = 0.10 it reaches down to 0.88 × the det S⁰ zero, at τ = 1).
  - It lies outside C₀ at the witness μ_w ≈ 0.1314 (1.026 ×) and beyond.
- **New claim type `g5_zero_speed_point`.** At an algebraic point (θ = μ·ε, with ε² rational on q = 0), M-V certifies a0 = 0, a1 ≠ 0 (so y = 0 is a simple root and x = 0 has algebraic multiplicity 2) and d0 ≠ 0, then the exact ranks of Aᵏ.

| (μ, τ) | ε | Fraction of the det S⁰ zero | Ranks of Aᵏ |
|---|---|---|---|
| (1/10, 9/10) | 11.658 | 0.894 | (12, 10, 10) |
| (3/25, 1/10) | 10.382 | 0.944 | (12, 10, 10) |
| (1/10, 1/2) | 13.018 | 0.9987 | (12, 10, 10) |

- **Result:** x = 0 is a **semisimple** double root, so there is no Jordan block and no loss of diagonalizability there.
- **NUM cross-check:** the full 16-dimensional P (π′ = 1/2) gives the same at four points, three of them inside C₀.
- **Physical reading (HYP, for the owner and reviewers):** in these directions two modes have zero characteristic speed. That is unusual but not a hyperbolicity defect at the tested points.

### 3.4 Independent cross-check of the Jordan types (NUM)

- **Method, deliberately different from M-V's:**
  - mpmath at 60 digits;
  - the full 16 × 16 P from the generator's SymPy transcription (not M-V's own G-5 build), not the 12-dimensional chart;
  - floating singular values instead of exact AEVAL ranks.
  - **What it is independent of:** M-V's own G-5 construction, the 12-dimensional chart reduction, exact AEVAL and the realification.
  - **What it is not independent of:** it uses the generator's SymPy transcription of the same frozen definitions. It therefore cannot detect an error in the model or Lagrangian itself, only in how M-V computes Jordan types from it (comment from the Perplexity review, accepted).
  - **Chart-artifact check:** the full 16 × 16 P does not use chart K. So agreement at the B41 zero-speed points shows that x = 0 there is not a chart artifact (answers Perplexity Q3).
- **Results:**

| Points | Ranks of (P − λ)ᵏ | Reading |
|---|---|---|
| B36, 4 points, λ = r | (16, 12, 11, 11) | J₂ ⊕ 3J₁ |
| B37, 3 points, λ = √y₀ | (16, 14, 14) | semisimple |

  - Kept singular values were ≥ 8 × 10⁻³ and dropped ones ≤ 3 × 10⁻⁶¹. **They agree with the exact certificates.**
  - The same tool also checks the 3 B41 zero-speed points (λ = 0, π′ = 1/2): ranks (16, 14, 14), semisimple, agree. That is **10/10 in total**.
  - It ships as `tools/g5_crosscheck_16d.py` (needs SymPy and mpmath, about 15 seconds); reference output is in `reference_outputs/crosscheck_16d.txt`.
- **π′ dependence at B36:**
  - π′ = 1/2 gives the same as π′ = 0.
  - π′ = 1 gives (16, 10, 9, 9): two more eigenvectors and no new block. This is because C₁ has eigenvalues ±π′r, which hit the light root at π′ = 1, consistent with B33 on the slice.

## 4. Literature check (F4; context only)

| Term or claim in our reports | Standard source | Status |
|---|---|---|
| Minimally coupled charged RS: superluminal wave fronts in an external field | Velo & Zwanziger, Phys. Rev. 186, 1337 (1969) | consistent |
| Quantization inconsistency of the charged spin-3/2 field | Johnson & Sudarshan, Ann. Phys. 13, 126 (1961) | consistent (cited as context) |
| Non-minimal couplings do not cure acausality in general | Deser, Pascalutsa & Waldron, PRD 62, 105031 (2000), arXiv:hep-th/0003011: none of the general non-minimal models, including truncated N = 2 supergravity, is free of the minimal model's acausality | consistent with treating G-5's pathologies as generic |
| A cure exists for a constant background | Porrati & Rahman, PRD 80, 025009 (2009), arXiv:0906.1432: a Lagrangian for a massive charged spin-3/2 field in a constant external background that propagates only physical degrees of freedom inside the light cone | context only. G-5 is a different model; nothing here tests their construction |
| Constant coefficients: L² well-posed ⇔ strongly hyperbolic (real eigenvalues, uniformly diagonalizable symbol) | the Kreiss matrix theorem as used for constant-coefficient systems; Strang, J. Math. Kyoto Univ. 6, 397 (1967) | consistent with B3–B6 usage |
| A Jordan block in the symbol ⇒ not strongly hyperbolic | Strang (1967): if a symbol fails to be diagonalizable, the resolvent has at least a double pole, which contradicts the strong-hyperbolicity estimate | consistent with B3/B5 ("weak hyperbolicity at crossings") |

**Consequence for the summary language.** Real eigenvalues on C₀ (B40) together with Jordan blocks at the light-cone crossings (B3 slice, B36 off-slice) mean the system is at most **weakly hyperbolic** on any region containing a crossing direction. That is the standard notion; the reports should keep saying "weakly hyperbolic at crossings", never "hyperbolic" without qualification.

## 5. Errata to the B5 report (F5)

1. **§1 and §3.4, "EXACT-GEN at 96 exact crossings".** The count is 96 cases, each over 21 values of τ (2,016 exact points). 48 cases are on the first curve and 48 on the second.
2. **§3.4, "on the curve a0 > 0 at every τ tested".** True at the tested points, but in general only a0 = c₀q² ≥ 0 holds (§3.2).
3. **§7, "208 changed lines".** That is 208 lines changed in each direction (416 diff lines), all version strings or hashes.
4. **§3.3 coverage** is superseded by §3.1 here; that is not an error, just out of date.

## 6. Verification of the verifier (B6 part)

- **Negative controls, 10 new (90 total), each with its expectation fixed before running:**
  - B40 leaf: perturbed q → REFUTED; negative c₀ → ERROR; doubled c₀ → REFUTED; d0_sign −1 → ERROR; unknown D_method → ERROR; box extended past det S⁰ = 0 → REFUTED or INCONCLUSIVE.
  - Tiling with a missing leaf → REFUTED.
  - Zero-speed point claiming a Jordan block → REFUTED; the same θ at τ = 1/5, off q = 0 → REFUTED; isolated version with the true claim [12, 12] there → REFUTED.
- **Unit tests, 3 new (74 total):**
  - Each Bernstein sub-proof of the a0-square box, for both D methods, failing alone (patched) → REFUTED.
  - An unproven sub-proof → INCONCLUSIVE.
  - a1 patched to 0 at a zero-speed point → REFUTED.
- **Planted-bug mutants:** 13 new for B6 (82 Stage B mutants in total, plus 51 Stage A).
  - A new parallel runner, `tools/planted_bug_runner.py` v1.0.0 (§6a), ran all 133 on the owner's PC.
  - Result: **COMPLETE_PASS: 133/133 caught**, per group A 51/51, B1 28/28, B2 5/5, B3 14/14, B4 10/10, B5 12/12, B6 13/13. Runner v1.0.0, 10 workers, Python 3.14.7, Windows-11-10.0.26300-SP0, started 2026-11-27T09:41:56Z UTC, wall 1384.4 s. Baseline: Stage A PASS, Stage B PASS. Package manifest 2907c01399e48fa7…. JSON sha256 `68dff5bc5e2d240ec526dbe0a03484db9f07084dee860b16378e251a44b20db7` (in `reference_outputs/owner_planted_bug_run/`). This tests the verifier, not the physics.

## 6a. The parallel planted-bug runner (new in B6)

- **Why:** the old tools ran mutants one at a time, which was several hours. Two runs here were cut off when the chat turn ended, and one was contaminated by live edits (§2).
- **Design**, modelled on the owner's validator `bhmap_validate_v1_7.py`:
  - **Frozen snapshot:** gen43_trackb is copied once at the start, and its manifest hash is recorded. Every mutant is planted in a copy of that snapshot, so edits during a run cannot contaminate it.
  - **Baseline:** the unmodified snapshot must pass first, or the run stops with ERROR. Otherwise every mutant would look "caught" for the wrong reason.
  - Parallel workers, a per-mutant time limit, a heartbeat, a partial report on Ctrl-C, and `--resume` from a fingerprinted checkpoint.
  - JSON and CSV results, written atomically, with the SHA-256 of the JSON printed at the end.
  - Verdicts: COMPLETE_PASS, PARTIAL_PASS, FAIL or ERROR.
- **First run on the owner's PC (03:38 CT):** `baseline Stage B: FAIL (0.2 s)`, VERDICT ERROR, 0 mutants run.
  - Cause: the bundle zip was no longer at the `--zip` path (only the extracted folder remained).
  - The baseline guard worked as intended: nothing misleading was reported.
  - Known issue, kept unchanged so that the release contains the exact runner the owner used: v1.0.0 does not say "zip not found". It will be fixed in the next revision.
- **The run that counts:** started 03:41 CT on the owner's PC after the zip was restored.
- Claude's own test of the runner here: the Stage B baseline passed, with the same digest `e27409b8…062f`.

## 7. Open items

- **The slivers** between 0.99 × and 0.999 × the zero for μ ∈ [0.114, 0.122], and the last 0.1 % everywhere. This needs an argument that uses c·S² against negative R, for example a certified bound |R| ≤ k·S² where R < 0.
- **μ < 0.10:** the tiling works but is slow, about 11 minutes per strip. It needs rescaled variables, or simply time on Sam's PC.
- **Is the q = 0 zero-speed root semisimple on the whole surface?** At present this is certified at 3 points. A symbolic rank argument on q = 0 would settle it.
- **Strong hyperbolicity away from crossing directions:** uniform eigenvector bounds have not been attempted.
- **Known issue K1 (`KNOWN_ISSUES_B6.md`):** `test_backslash_member` fails on Windows because of Python zip-name normalization. The checker is safe, but it is stricter on Linux than on Windows. Fix in the next revision: also check `orig_filename`.
- **Runner v1.0.1:** report a missing `--zip` file plainly, and tag the B1 mutants in their names.
- **Independent human review** of all of the above.

## 8. External AI review (Perplexity, 2026-11-27 02:28 CT) and responses

The review was based on abstracts and snippets. It is an AI review, not a human one.

| Perplexity point | Response |
|---|---|
| Q2: Jordan block ⇒ not strongly hyperbolic is valid if the reduction to ker L is invertible and smooth at the crossings, and if the full P matches | **Already checked.** Crossings are at τ ≤ 0.11, where δ = (1 − τ²)² ≠ 0 (chart 1 is valid). The full 16 × 16 P gives (16, 12, 11, 11) = J₂ ⊕ 3J₁ at all 4 B36 points (§3.4) |
| Q3: zero speed — check nullity 2 and chart artifact | **Already checked** at 3 points: exact ranks (12, 10, 10) and full-P ranks (16, 14, 14) without the chart. On the whole surface it is open; suggested route: a fixed nonzero 10 × 10 minor on {q = 0} |
| Q4: "det S⁰ = 0 bounds hyperbolicity" untested in the literature | Agreed; it stays HYP. Suggested comparisons: the b₂ → 0 and b₁ = b₂ limits, and an **in-house** 4-D benchmark built in the same pipeline. A published 4-D onset, quoted as 1 − (2e/3m²)²B² = 0 in a secondary source, has unverified conventions; Perplexity retracted its own benchmark claim (A1). If the in-house and published values differ, both will be reported, not reconciled by choice (open item) |
| Q5: slivers via SOS / Positivstellensatz with rational SDP | Adopted as the planned route for the open sliver item |
| Q6: logic correct; gaps: equal roots, d0 → 0, −a1 at samples only | Equal y-roots are still real, and semisimplicity is not claimed there. d0 > 0 and −a1 > 0 are **proven on each whole box by Bernstein subdivision, not sampled**. d0 → 0 occurs only at the excluded boundary |
| Overclaim: "97.5 % of C₀" | Wording fixed (§3.1) |
| The mpmath check shares the model construction | Accepted; §3.4 now says exactly what it is independent of |
| Controls and mutants test the verifier, not the physics; have a human re-derive P(ξ) for b₂ = 0 | Accepted; added to open items |
| "rXiv 2611.0051 (2026-11-21)", listed as the owner's prior work (Jordan-block obstruction to L² well-posedness, setting R_t × S²(1) × S²(3), Pauli coupling) | **Not verified by Claude.** It is not in the frozen bundle record seen here. Owner confirmation is pending; it will not be cited or compared until Sam confirms it and supplies the text |
| Literature: Benakli–Ke–Le Floch (arXiv:2406.09213; JHEP 02 (2026) 193), arXiv:2512.10001, arXiv:2603.24670, PRD 10.1103/qpnl-91n5 | Recorded as the reading list for the novelty check (not yet read in full). No claim of novelty is made in this report |

**Added open items:**
- A human re-derivation of P(ξ) for b₂ = 0.
- The limit comparisons (b₂ → 0, b₁ = b₂) against an in-house 4-D RS benchmark (B1).
- An SOS certificate for the slivers.
- A minor-based rank proof on q = 0.
- Full-text reading of the four recent papers.

## 9. Relation to the owner's paper (DeRenzis 2026, v2)

- **The paper:** "A Jordan-block obstruction to L² well-posedness for charged spin-3/2 fields", v2, November 2026.
  - It was supplied by the owner inside Complete.zip (SHA-256 41522f919bed08719fa9ec16314162ad44c1155d3896dcb3f450a4c69adbe3f3).
  - Code and data: github.com/samderenzis/rarita-schwinger-well-posedness, doi:10.5281/zenodo.24413648.
  - Perplexity referred to it as "rXiv 2611.0051".
  - The paper says it was produced and checked by AI and has not been human-reviewed.
- **Claude read the main text in full and skimmed the appendices.**

**Identification (checked parameter by parameter):**

| Item | Paper | G-5 |
|---|---|---|
| Background | F = b₁e¹∧e² + b₂e³∧e⁴, b₁ = 1, b₂ = 1/3, on R_t × S²(1) × S²(3) | same F; the Einstein-tensor term in S⁰ is the same |
| Clifford representation | Γ⁰ = iσ₃⊗1, Γ¹ = σ₁⊗σ₁, Γ² = σ₁⊗σ₂, Γ³ = σ₁⊗σ₃, Γ⁴ = σ₂⊗1 | identical |
| Pauli coupling | c₁ = i√(3/128) | iλ̃/16 = iλ√(3/128), the same |
| Charge | Pauli slice q = λ√(2/3)m | q = (1 + ε)λ√(2/3)m, so **ε = 0 is the paper's Pauli slice** |
| Mass, coupling | m² = 823/142944, λ² = 1/2 | μ² = 6λ²m² = 823/47648 = μ_w |
| Witness covector | ξ* = (99/20, 0, 1, 0), r = 101/99 | the ray ξ′ at τ = 9/11 (2τ/(1 − τ²) = 99/20) |

**What the paper proves (one point, one covector, on the slice):**
- det S⁰ ≠ 0.
- All characteristic speeds at ξ* are real.
- dim ker(P − r)ʲ = (4, 6, 6), i.e. two Jordan blocks of size 2 at r inside ker L. This is consistent with B3's slice-crossing ranks (12, 8, 6, 6) = J₂ ⊕ J₂ on ker L.
- Through a constrained necessity lemma (its Theorem 4.4), the package (existence, uniqueness, loss-free L² bound) is false on small cones.

**Delta: what B3–B6 add (Claude's assessment, not human-reviewed):**
1. **The paper's Open Problem 2** asks whether a Jordan chain inside ker L survives off the Pauli slice. **B36 (CERT) answers yes at 4 exact off-slice points:** J₂ ⊕ 3J₁ at the light root on ker L, confirmed by the 16 × 16 cross-check.
   - The paper notes its proof uses only one length-2 Jordan chain in ker L at a real eigenvalue with det S⁰ ≠ 0.
   - So the same obstruction plausibly extends to these points. **HYP:** each hypothesis of Theorem 4.4 must be re-checked at those points, ideally by a human.
2. **The paper's scope limit "one direction only":** B40 certifies all characteristic roots real on boxes covering about 97.5 % of C₀ for μ ∈ [0.10, 0.17], for all directions.
3. **New relative to the paper:** the perfect-square identities (a0 = c₀q², D|τ=0 = cS²), the zero-speed surface (semisimple at 3 points), the slice thresholds ε_L and ε_U and the λ² window, the semisimple τ = 0 double roots, and the det S⁰ boundary tests.
4. **Not addressed by B3–B6:** the paper's analytic chain (necessity lemma, coercivity, transfer) and its Open Problem 1 (which property fails, Levi-type analysis).

## 10. Reproduction (expected on Windows)

| Run | Expected |
|---|---|
| `stageb` | 328 certificates CERTIFIED, `negative controls: 90/90`, `STAGE B CHECKS ALL PASS`, digest `e27409b823351831c715b0cc9ba9ab80133d907dd764b103979ad8475390062f`. About 3 minutes |
| `unittest` | 74 tests OK |
| `selftest` | ALL PASS, digest `2a9a270e86feaecc1fe4609017da835f9102fa770b02f8527a5e5cf883267f41` (only version strings differ from B5) |
| `planted_bug_runner --workers 10` | `VERDICT: COMPLETE_PASS   133/133 caught` expected; the owner's run: COMPLETE_PASS, 133/133 caught (A 51/51, B1 28/28, B2 5/5, B3 14/14, B4 10/10, B5 12/12, B6 13/13) |
| `stageb` on the owner's Windows PC (03:18 CT) | identical digest `e27409b8…062f`: MATCH |
