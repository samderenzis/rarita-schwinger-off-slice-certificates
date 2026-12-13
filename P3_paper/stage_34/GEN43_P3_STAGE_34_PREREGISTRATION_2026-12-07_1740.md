# GEN43 Paper 3, plan v5.2, Stage 3/4 (the −r branch and the semisimple search): pre-registration, version 8

- **Recorded:** v1 2026-12-07, about 15:15 CT; v2 about 16:00 CT; v3 about 16:10 CT; v4 about 16:55 CT;
  v5 about 17:10 CT; v6 about 17:20 CT; v7 about 17:30 CT; **v8 about 17:40 CT**, by Claude (builder).
  - v8 applies the v7 focused check (ACCEPT WITH CHANGES, R23 only; GEN43_P3_STAGE_34_REVIEW_R7_CHATGPT_2026-12-07_1705.md).
  - §17 maps the change. v1–v7 are kept unedited.
  - v7 applies the round-6 fresh review (ACCEPT WITH CHANGES, R20–R22 only;
    GEN43_P3_STAGE_34_REVIEW_R6_CHATGPT_2026-12-07_1702.md). §16 maps each change. v1–v6 are kept unedited.
  - v6 applies ChatGPT round 5 (ACCEPT WITH CHANGES, R14–R19 open; GEN43_P3_STAGE_34_REVIEW_R5_CHATGPT_2026-12-07_1654.md).
  - §15 maps each change. v1–v5 are kept unedited.
  - v5 applies ChatGPT round 4 (ACCEPT WITH CHANGES, R13–R16; GEN43_P3_STAGE_34_REVIEW_R4_CHATGPT_2026-12-07_1650.md).
  - §14 maps each change. v1–v4 are kept unedited.
  - v4 applies ChatGPT round 3 (ACCEPT WITH CHANGES, R10–R12; GEN43_P3_STAGE_34_REVIEW_R3_CHATGPT_2026-12-07_1645.md).
  - §13 maps each change. v1–v3 are kept unedited.
  - v3 applies ChatGPT round 2 (ACCEPT WITH CHANGES, R9 only; GEN43_P3_STAGE_34_REVIEW_R2_CHATGPT_2026-12-07_1552.md).
  - §12 maps the change. v1 and v2 are kept unedited.
  - v2 applies ChatGPT round 1 (ACCEPT WITH CHANGES, R1–R8; GEN43_P3_STAGE_34_REVIEW_R1_CHATGPT_2026-12-07_1545.md).
  - §11 maps each change. R5 is answered with a correction to the reviewer's premise.
  - v1 is kept unedited.
- **Status:** NOT AUTHORISED. Nothing here may run until ChatGPT gives an ACCEPT and the owner gives the go-ahead.
  Approval of this text is not authorisation to execute.
- **Plan:** Paper 3 plan v5.2 (GEN43_P3_PLAN_V5_2_2026-12-03_0757.md). The minimum Paper 3 path is
  R → 1 → 0 → 2 → **3/4**:
  - Stage R closed 2026-12-05;
  - Stage 1 closed 2026-12-06;
  - Stage 0 closed 2026-12-07 with AGREE;
  - Stage 2 closed 2026-12-07 with CLASSIFIED (GEN43_P3_STAGE_2_CLOSURE_2026-12-07_1505.md).
- **Review:** AI only. No human expert has reviewed this work.
- **Frozen files are not edited.** This covers:
  - runner_1.0.0;
  - the Stage 0, Stage 1 and Stage 2 runners;
  - the Phase 2.1 bundle;
  - `gen43_trackb`;
  - `bhmap_defs.py`;
  - all certificates.

  Stage 3/4 adds new files only.
- **Frozen point set (D-R-1):** 46 points.
  - 45 are COMPLETE for +r: the 37 S1 couplings (including the witness) and 8 S2 points.
  - The 46th is b₂ = 1.
  - No new points.

## 0. Question and deliverable

**Plan v5.2, Stage 3/4.** Using the R0 outcome, decide two things:
- the −r branch at every frozen point;
- the semisimple search on both branches.

The search reports, per point and branch, one of four outcomes:

| Outcome | Meaning |
|---|---|
| **u-ZERO** | a certified simple crossing with u = 0, i.e. a semisimple (5J₁) simple crossing |
| **u-NONZERO** | certified u ≠ 0 at every simple crossing on the whole admissible set, i.e. every simple crossing is J₂⊕3J₁ |
| **NO SIMPLE CROSSINGS** | no admissible simple crossing |
| **INCONCLUSIVE** | with the reason |

- u is the L3 coupling row, defined in the Jordan-structure note GEN43_P3_INTERPRETIVE_CLARIFICATION_JORDAN_STRUCTURE.
  At a simple crossing (m_Q = 1), with H1–H4: u ≠ 0 ⟺ J₂⊕3J₁, and u = 0 ⟺ 5J₁.
- The admissible set is d₀ ≠ 0, |τ| < 1, on the real crossing set.
- **EXACT-GEN is used only with two distinct exact methods and verified certificates. No interpolation.**

**Deliverable:** a 46 × 2 table (point × branch). Each entry has a traceability column with:
- the outcome;
- the method, one of **DIRECT**, **REUSED** (+r records), **R0** (Stage R) or **R0-C**;
- the exact source files with their SHA-256;
- the domain.

A coverage summary is added on top of the table. Every row states that the chart edge τ = ±1 is excluded.

**Scope of the claims (the covector coverage).**
- All sources and all steps use the ray chart ξ′(τ) = (2τ, 0, 1 − τ², 0), with r = 1 + τ², on the admissible domain
  d₀ ≠ 0, |τ| < 1.
- The chart covers the half-plane ξ₃ > 0 of the (ξ₁, ξ₃) plane.
- The opposite half-plane is covered by D1 (linearity), which holds at every point by (c) of §2. The type of ∓r at −ξ
  equals the type of ±r at ξ. So the two branches on the chart determine both branches at −ξ.
- No claim is made for covectors outside the (ξ₁, ξ₃) plane beyond what the source records state.

## 1. What is reused, and on what basis

| Entries | Source | Basis for reuse |
|---|---|---|
| +r at the 37 S1 couplings | S1 L5 records (`S1_sweep/reference_outputs/jobs/k00..k35, wit/l5.json`, status COMPLETE; label EXACT-GEN per the S1 record) | Stage 0 AGREE (the plan's stop rule is not triggered); file SHA-256 checked against Stage 0's frozen-input manifest |
| +r at the 8 S2 COMPLETE points | S2 records (`S2_mass_and_b2/reference_outputs/jobs/<key>/result.json`: `status` COMPLETE, `label` EXACT-GEN) | same |
| +r at b₂ = 1 | Stage 2 (CLASSIFIED; J₂⊕3J₁ at every admissible point, so u ≠ 0 by L3) | Stage 2 closure; the run digests |
| −r at the 41 points with b₂ = 1/3 | Stage R, R0 PROVED: the −r type equals the +r type at every admissible covector ("from +r by R0 (D3)") | the Stage R closure |

- Reused entries are **copied, not recomputed**. They are copied only after a **reuse gate**, run in Step S, passes
  for each source.

**The reuse gate.** A failed gate makes that entry INCONCLUSIVE, with the reason.
- **G1, pinning (R4, R11).** The **complete contents** of each source job folder are pinned:
  - S1 jobs: exactly `result.json`, `l5.json` and `gen_audit.json`;
  - S2 jobs: exactly those three plus `job_stdout.txt`;
  - in addition, the witness's C26 evidence files `l5.json`, `l5_evidence.json`, `l5_generation_check.json`,
    `grid.json` and `anchors.json` (C26 has no job folder; these are the files its record cites).

  Step S also checks that each job folder contains no file outside its list.

  Each file's SHA-256 must equal its line in the frozen repository's `P3_phase1/SHA256SUMS`, and its entry in the
  Stage 0 frozen-input manifest where it has one. For the Stage 2 sources (+r at b₂ = 1), the Stage 2 run digests and
  the closure note are pinned.
- **G2, chart and domain (R3).** The source's recorded chart and domain must be the ray chart and d₀ ≠ 0, |τ| < 1:
  - the source pre-registration or record states them;
  - the job's recorded point read-back (`point_readback_ok`, `readback_ok`, or the C26 anchors) is true;
  - its w matches the frozen point.
- **G3, an exhaustive simple-crossing search (R7, R9).** u-NONZERO is copied only if the source certifies that the
  search for u = 0 was exhaustive over the whole admissible curve.

  **Source format.** The S1 records (37 jobs, `k00`–`k35` and `wit`) and the S2 records (8 jobs) use the **same**
  `result.json` schema. Both were written by `gen43-sweep 1.0.0`. The witness is S1 job `wit`. Its `evidence_digest`
  equals the SHA-256 of C26's `l5_evidence.json`, and the C26 files are pinned under G1 as its evidence.

  **Every field below must exist and have the stated value.** An absent field, or any other value, fails G3 and makes
  the entry INCONCLUSIVE. No field is optional, and none is treated as passing when missing.

  | Field | Required value | What it establishes |
  |---|---|---|
  | `status` | `"COMPLETE"` | the point verdict |
  | `label` | `"EXACT-GEN"` | two exact implementations, verified certificates |
  | `status_L5` | `"COMPLETE"` | the L5 simple-crossing search settled |
  | `status_generation` | `"PASS"` | independent candidate generation |
  | `generation_pass` | `true` | same, as a flag |
  | `generation_leftover_ok` | `true` | no generation leftover |
  | `generation_G_failures` | empty list | no generation failure |
  | `l5check_pass` | `true` | the independent L5 checker passed |
  | `l5check_fails` | empty list | no checker failure |
  | `l5_candidates_unsettled` | empty list | every candidate settled |
  | each entry of `candidates` and of `l5_candidates_E1` | a non-empty `settled_by` | how it was settled |
  | each entry of `rational_candidate_points` with `m_Q` = 1 | `type` = `"J2+3J1"` and `valid` = `true` | no u = 0 at a found simple crossing |
  | `readback_ok` (and, for S2, `point_readback_ok`) | `true` | the job ran at the frozen point |
  | `w_readback` = `w_expected` = the frozen w | equal strings | the same |

- **G4, certificate-level checks of the exhaustive search (R10).** These are mapped to the actual pinned evidence. The
  structures were read (keys and settlement labels only, no values evaluated) in all 45 records while drafting v4.

  The **exhaustiveness argument** is that of the S1/S2 records' L5 method:
  - u = 0 at a simple crossing requires all four adjugate-row conditions to vanish together with g;
  - so the τ of any such point is a common root of the row resultants;
  - so the candidates are the real roots in (−1, 1) of each row's H_j (the gcd of two independent resultant
    combinations);
  - every such root must belong to a settled candidate factor.

  Step S checks the following, per record; any failure means INCONCLUSIVE:

  | Id | Check | Evidence |
  |---|---|---|
  | G4-a | For each of the 4 adjugate rows j = 0..3: both resultant-combination lines read "Res degree d (bound B), extra-point check OK" with d ≤ B, and the row line reads "…real roots left in (-1,1): 0 -> OK" (every real root of H_j in (−1, 1) lies on a settled candidate factor). Exactly 4 such row lines | `result.json` `generation_lines` |
  | G4-b | The generation audit: 12 entries (4 rows × 3 checks), each with `G1` = true, `G1_Phi_nonzero` = true and `G1_deg_theta_Phi_ge_1` = true; `G_failures` empty; `leftover_ok` = true; its `w` equals the frozen w | `gen_audit.json` |
  | G4-c | **Reconciliation (R13).** The authoritative candidate list is `l5.json` `candidates`. Every entry's `settled_by` must be **exactly** one of the four strings below (full-string equality, no prefix matching); any other value, or an empty one, means INCONCLUSIVE. **The E1-list match (R20).** Every entry of `result.json` `l5_candidates_E1` must match **exactly one** `l5.json` candidate. Equality is required on every field the two schemas share: `factor` (the stored list, element by element), `factor_degree`, `in_gcd_of_rows`, `deg_common_theta_per_row`, `real_roots_in_(-1,1)` and `settled_by`. Where the regenerated L5 evidence (G4-f) holds full factors, the canonical full factors (primitive over Z, positive leading coefficient) must also be equal. **Both directions:** the matched `l5.json` candidates must be exactly the `l5.json` candidates whose `settled_by` is the "excluded (E1)" string (string 4). Zero or several matches, or an unmatched entry on either side, means INCONCLUSIVE. `l5_candidates_unsettled` is empty. Every factor with real roots in (−1, 1) of every row's H_j must be one of the candidates: this is covered by G4-a's row lines and by the checker's item (3) under G4-f | `l5.json`, `result.json` |
  | G4-d | **Rational settlements, re-verified independently (R16, R17).** **Two-way reconciliation (R17).** Let T₁ be the set of τ of the "rational tau" candidates (each has a linear `factor` and its `tau`; check exactly that factor(τ) = 0), and T₂ the set of `tau` values in `rational_candidates`. Require T₁ = T₂. **Multiplicity (R21):** the "rational tau" candidate records must have pairwise distinct τ, so there is a **bijection** between those records and T₁. A duplicate record, a record whose τ is not in T₂, or a T₂ value without a record means INCONCLUSIVE. The entries of `rational_candidates` are grouped by τ, one group per record. For each τ₀ ∈ T₁, factor g(θ, τ₀) ∈ Q[θ] exactly (g from route N's own Q̂(r)) and isolate its real roots with d₀ ≠ 0 (Sturm). Then require a **bijection** between those real crossing roots and the `rational_candidates` entries at τ₀: each entry's `p` is the monic irreducible factor of g(θ, τ₀) carrying the root, and its `interval` isolates exactly that root. A missing, extra or ambiguous entry means INCONCLUSIVE. **The root–crossing link (R16):** for each entry, check exactly that g(θ, τ₀) ≡ 0 mod p(θ) and d₀(θ) ≢ 0 mod p(θ). Then every such entry is re-classified **exactly in Stage 3/4** by route N's own pointwise `rank_sequence` (Stage 0 code, unchanged) at +r. The rank sequence must equal the recorded `ranks`, and the type must be the recorded `type`: J₂⊕3J₁ for m_Q = 1, so u ≠ 0 there. **Arithmetic:** the field is Q[θ]/(p)(i), Stage 0's `NF` class: elements are pairs of polynomials in θ reduced mod p, with exact rational coefficients, and inverses by the extended Euclidean algorithm. Before use, Step S checks exactly that p is irreducible over Q and that `interval` isolates exactly one real root of p (Sturm count 1, p ≠ 0 at both ends); that root is the recorded crossing. The rank is computed in the abstract field, so it is the same at both real roots of p (conjugation preserves rank); the interval fixes which crossing is reported. No floating point enters | recomputed |
  | G4-e | **"excluded (E1)" settlements, reconciled (R15).** The candidate must match an entry of `result.json` `mQ_ge2` with `status` = "SETTLED" and a recorded type (these points are m_Q ≥ 2, not simple crossings). **The match rule (R15, R19):** the candidate's full factor is taken from the regenerated L5 evidence of G4-f, if that evidence contains it. It must then **equal** an entry's `factor_full` exactly, after making both canonical (primitive over Z, positive leading coefficient). Otherwise the fallback rule applies: equal `factor_degree`; the candidate's recorded leading coefficients (the stored `factor` list is abbreviated, with a literal "...") form a prefix of `factor_full`; and identical `real_roots_in_(-1,1)` interval lists. **Exactly one** `mQ_ge2` entry must match. Zero or several matches mean INCONCLUSIVE. Which rule was used is reported per candidate. `mQ_ge2_settled` = true. **The v4 alternative "or the record must state d₀ = 0" is removed:** an E1 candidate without such a match is INCONCLUSIVE. Any d₀ = 0 parts of an E1 settlement are covered by the checker's certificate items (4) and (5), re-verified under G4-f | `result.json` |
  | G4-f | **The "eliminated", "excluded" and "excluded (E1)" certificates, regenerated and re-checked (R14).** The S1/S2 job folders keep only the digest of each job's L5 evidence (`evidence_digest`), not the Bézout certificates themselves. So Step S **re-runs each of the 45 jobs with the frozen runner** (runner_1.0.0, `gen43_sweep.py --job`, unchanged) in a scratch folder. **The complete effective command (R18)** is built exactly as the frozen driver built it, and recorded verbatim in the outputs:
- **S1 points:** the S1 runner (`S1_sweep/runner_1.0.0/gen43_sweep.py`), built as at its line 373: `--job --repo REPO --jobdir DIR --w W --mu MU --key KEY --seed SEED`, where SEED = seed_of(job) = 20261201 for `wit` and 20261201 + 1000 + k for `k`. Nothing else is passed: no `--y2`, no `--mutant`.
- **S2 points:** the S2 runner (`S2_mass_and_b2/runner_1.0.0/gen43_sweep.py`), built as at `gen43_s2.py` line 126 (`run_s1_job`): the same arguments plus `--point "b₂,m²"`, with no `--compute-point`. W, MU, KEY and SEED are the job's recorded `w_expected`, `mu`, `key` and `seed`.
- **Configuration:** each runner's files must equal their lines in `P3_phase1/SHA256SUMS`. Python, python-flint and SymPy versions are recorded in the environment manifest. REPO is the frozen repository, and DIR is a fresh scratch folder. The precedent is S3's X1 (`gen43_s3.py`), which reproduced the witness job's digests this way. **Required (R14, R18):**
- the fresh `l5_digest`, `evidence_digest` and `gen_audit_digest` all equal the recorded ones;
- the fresh `result.json` equals the pinned original on **every field** except `seconds` and the numerical-corroboration fields (names containing `NUM`, which the gate does not use). In particular this covers every field used by G3, G4-a, G4-c and G4-e (`generation_lines`, `candidates`, `l5_candidates_E1`, `l5_candidates_unsettled`, `rational_candidate_points`, `mQ_ge2`, the status and label fields, and the flags);
- the fresh `l5.json` and `gen_audit.json` equal the pinned originals, except `seconds` and the `NUM` fields;
- the fresh `l5check_pass` = true, and the fresh `l5check_fails` is empty.

So the evidence the checker re-verifies is bound to the very result fields the gate reads. Any differing `NUM` field is reported as a finding and does not count as a failure. The regenerated evidence and the fresh result are archived in the Stage 3/4 outputs. **What the independent checker `l5check` verifies** (SymPy only; no python-flint and no code from `l5.py`; its docstring, items (1)–(7)): (1) g, d₀ and the Q̂′(r) factor rebuilt from the model equal the evidence; (2) every condition F_{j,k} (adj(B₁₁) rows, 3 × 3 minors, real and imaginary parts) rebuilt; (3) for each row j, content × Π factor^mult = G_j exactly, every factor irreducible over Q, the real roots in (−1, 1) counted by Sturm, and **every such factor either linear (rational τ, typed) or carrying a verified settlement**; this ties each candidate factor to its certificate; (4) the settlements, with Σᵢ uᵢPᵢ = d in Q[τ]/(f)[θ] (P₀ = g, Pᵢ = F_{j,i}): "eliminated" requires d = 1 for some row; "excluded" (d₀ = 0) requires d₀ = q d in Q[τ]/(f)[θ] for row 0; (5) m_Q ≥ 2: d = s g + t F_mq, with g = (g/d) d and F_mq = (F_mq/d) d in Q[τ]/(f)[θ]; (6) the leading coefficient of g in θ has no real zero; (7) a spot check of the resultant/gcd step at three rational τ₀. This is not a proof; the G_j themselves come from one engine (FLINT) and are cross-checked independently by the generation audit (G4-a, G4-b: two resultant combinations, the Sylvester bound and an extra-point check). **Failure** — a digest mismatch, a fresh checker failure, a job error, or a timeout — makes that entry INCONCLUSIVE | re-run, regenerated evidence |

- **The allowed `settled_by` strings (R13), exactly:**
  1. `rational tau: classified exactly by the C26 pipeline (all real crossing roots)`
  2. `eliminated: for some adjugate row no theta satisfies all necessary conditions, so no semisimple point lies over these tau`
  3. `excluded: every common theta has d0 = 0 (outside the claim)`
  4. `excluded (E1): every common theta has d0 = 0 or m_Q >= 2; the m_Q >= 2 points are classified in the m_Q >= 2 part`

  These are the strings written by runner_1.0.0's `l5.py` (lines 447 and 455 and their companions). In the 45 records
  they occur 47, 69, 73 and 26 times respectively.
- **The resulting label.** A reused u-NONZERO entry is labelled "EXACT-GEN (source); rational settlements re-verified
  (G4-d); certificates regenerated and re-checked by the independent checker (G4-f)". The G_j resultant step rests on
  one engine, cross-checked by the generation audit. That is stated, and the entry is never presented as re-derived by
  a new method.

- **What G3 does not require.** `l5_status_engine` (and `l5.json` `status`) is not required to be COMPLETE: in S2 it can read INCONCLUSIVE when
  the engine hands candidates to the E1 settlement, as recorded in `l5_candidates_E1`. The record's verdict is
  `status_L5`, and every handed-over candidate must still carry its `settled_by`.
- **Pinning.** `gen_audit.json` and `l5.json` (the generation audit and the L5 evidence) are pinned under G1.
- **Schema check.** While drafting v3, the builder read the keys of all 45 records: the schema is present in every
  one. Values were not evaluated. Step S checks every field at run time.

  This is the S2 record's definition: "every simple crossing on the whole real crossing curve (d₀ ≠ 0, |τ| < 1) is
  J₂⊕3J₁", by L5 elimination with two exact implementations (EXACT-GEN). Nothing is inferred from the absence of a
  candidate alone.

## 2. Step R0-C: the reflection for all b₂ (the separately authorised step Stage R described)

**Idea** (Stage R record §2.5):
- The half-turns in the (1, 2) and (3, 4) frame planes together send ξ ↦ −ξ.
- Their spinor factor is proportional to S_π = Γ¹Γ²Γ³Γ⁴.
- If this composite map is a symmetry of the principal symbol for all b₁ and b₂, then D2 (A(−ξ) is similar to A(ξ))
  holds at every frozen point.
- D1 (linearity) then gives D3: the −r type equals the +r type at every admissible covector.

**Maps, fixed now:**
- Frame reflection R = diag(1, −1, −1, −1, −1) on the indices ρ = 0..4.
- Spinor map S_π = Γ¹Γ²Γ³Γ⁴, in N's representation.
- Vector-spinor map Ŝ = (−I₄) ⊗ S_π on the 16 components (the vector index a = 1..4 picks up the sign −1).

**Checks.** All are exact, with b₁, b₂, m, λ̃, q, π′ and ξ₁..ξ₄ all **symbolic and independent**, using route N's
general symbol (Stage 0's `n_derive.Symbol`, unchanged):

| Id | Identity |
|---|---|
| (a) | S_π Γ^A S_π⁻¹ = R^A_A Γ^A for every A, and S_π S^ρ S_π⁻¹ = R^ρ_ρ S^ρ for every ρ. So d₀ = det S⁰ is unchanged |
| (b) | Ŝ · d₀P(ξ) = d₀P(−ξ) · Ŝ and L(−ξ) · Ŝ = S_π · L(ξ), as identities in symbolic ξ |
| (c) | d₀P and L are homogeneous of degree 1 in ξ (R0-1 and R0-2 at general b₂; B18 covered only b₂ = 1/3) |
| (d) | Ŝ and S_π are invertible (exact inverses exhibited) |

**Second route (R2).** E1 is the frozen model `bhmap_defs` (Psym and Lsym, S^ρ and its own Γ = `bhmap_defs.G`), through
Stage 0's unchanged `gate_g0` code. In **its own representation** it checks **all of (a)–(d)**:
- S_π^E1 = Γ¹Γ²Γ³Γ⁴ from E1's Γ;
- Ŝ^E1 = (−I₄) ⊗ S_π^E1. All four vector blocks carry the same S_π, so the vector-block order does not matter.

These checks are exact, with symbolic ξ:
- at each of the 5 uncovered points (b₂ = 1/5, 1/4, 1/2, 2/3, 1);
- at one covered point, b₂ = 1/3, as the positive control.

The other parameters take each point's frozen values.

**Derivation if (a)–(d) hold** (the argument of Stage R R0-4a, written out; R2):
1. By (c), L(−ξ) = −L(ξ), so ker L(−ξ) = ker L(ξ) =: W. Also d₀P(−ξ) = −d₀P(ξ).
2. By (b) and the invertibility of S_π (d), L(ξ)Ŝw = −L(−ξ)Ŝw = −S_π L(ξ)w = 0 for w ∈ W. So Ŝ maps W into W.
   Ŝ is invertible, and dim W = 12 (rank L = 4 for every real ξ ≠ 0: B01, B12; L depends only on the Γ's and ξ). So Ŝ
   maps W onto W.
3. P(ξ) preserves W by B03 (LP = C₁L), not by (b). Identity (b), Ŝ d₀P(ξ) = d₀P(−ξ) Ŝ, then gives the intertwining of the
   induced 12 × 12 operators: A(−ξ) = G A(ξ) G⁻¹, where G is the matrix of Ŝ restricted to W in the kernel chart. d₀ is a frame constant and is unchanged (a), so it cancels. This
   is D2.
4. By step 1, A(−ξ) = −A(ξ) on the same W (D1). Hence A(ξ) is similar to −A(ξ).
5. Therefore the rank sequences of (A(ξ) − r)^j and (A(ξ) + r)^j coincide for all j. The Jordan type at −r equals the
   type at +r at ξ (D3).

**The domain.** D3 compares the two branches at the **same** covector ξ, so at the same τ and the same d₀. The domain
conditions d₀ ≠ 0 and |τ| < 1 are therefore identical on both sides. The intermediate covector −ξ lies outside the chart
(ξ₃ < 0). It enters only through steps 2 and 3, which hold for every real ξ ≠ 0, and d₀ is constant there.

**Scope of the two routes.**
- N checks (a)–(d) symbolically in all parameters. This is the proof.
- E1 checks (a)–(d) at the 6 values. This is corroboration of every part at the frozen points, not a second
  general-parameter proof.

**Reporting (R22).** The results record reports each link of the chain separately, with its exact evidence:
1. (a), with the residual matrices S_π S^ρ S_π⁻¹ − R S^ρ and S_π Γ^A S_π⁻¹ − R Γ^A (all zero, or the first non-zero entry);
2. (b), with the residuals Ŝ d₀P(ξ) − d₀P(−ξ) Ŝ and L(−ξ) Ŝ − S_π L(ξ);
3. (c), with a per-entry homogeneity check;
4. (d), with the exhibited inverses and the products;
5. kernel preservation (steps 1–2: B01, B12 and the L identity);
6. the induced similarity (step 3: B03 and (b));
7. the type equality (steps 4–5).

These are reported for N, and for E1 at each of the 6 values. An overall PROVED never stands without the seven items.

**Outcomes:**

| Outcome | Condition | Consequence |
|---|---|---|
| **PROVED** | (a)–(d) by N, and E1 confirms (a)–(d) at all 6 values | −r = +r entry by entry at the 5 points (and again at the 41) |
| **NOT PROVED** | anything else | the 5 points need direct −r classification (Steps D and F) |

## 3. Step D: direct −r classification at b₂ = 1 (always run)

This is a direct check, independent of R0-C, at the one point where the machinery already exists.
- **Machinery:** Stage 2's line classifier (`line_classify`, `kfield`, unchanged), with the target −r instead of +r:
  - M_j = (A + r)^j, j = 1..12;
  - Smith forms by localisation, with the same certificates;
  - direct elimination at the candidate points;
  - m_Q⁻ = the multiplicity of x = −r in Q̂.
  - The **new code** is limited to a sign parameter and the wiring. It is listed in the record with its diff.
- **Crossing set:** Q̂ is even in x (I6, re-checked here exactly), so Q̂(−r) = Q̂(r) = g. The −r crossing set is
  therefore the same four lines. L-1's data are reused, and the evenness is re-checked.
- **Both routes**, E2 and N, on all four lines. Agreement is required as in Stage 2 §6.
- **Expected if R0-C is PROVED:** exactly the Stage 2 result: m_Q⁻ = 1, generic J₂⊕3J₁, E ∩ (−1, 1) = ∅. A mismatch is
  a **STOP**.
- **Boundary τ = ±1:** not classified and not claimed, as in Stage 2 (the charts degenerate there).

## 4. Step F: fallback for the 4 S2 b₂-axis points (only if R0-C is NOT PROVED)

Direct whole-curve −r classification at those points needs the S2 elimination pipeline adapted to −r. Plan v5.2 asks
for this, but it is a substantial new build.

**Path chosen (R1):** a controlled stopping rule. If R0-C is NOT PROVED:
- those 4 entries are recorded as INCONCLUSIVE ("−r not classified: R0-C not proved; direct whole-curve −r
  classification needs its own pre-registration");
- the stage closes with **PARTLY COMPLETE**.

This path **does not satisfy plan v5.2's minimum finish line** (two-branch coverage at every frozen point), and the
record must say so. Before Paper 3 may claim complete two-branch coverage, one of two things must happen:
- the owner explicitly approves the reduced scope;
- a separately pre-registered direct −r classification of the 4 points closes the gap.

Nothing is adapted silently.

**Context only, never a result:** Stage 0's I8 already compared −r rank sequences by E1, E2 and N at the stored points
of those 4 points. Those data are quoted, not used.

## 5. Step S: the semisimple-search table

Step S assembles the 46 × 2 table from §1, R0-C, D and F:

| Branch, points | Outcome rule |
|---|---|
| +r, the 45 COMPLETE points | u-NONZERO when the source record's simple-crossing status is COMPLETE with no u = 0 candidate (L5); its EXACT-GEN label is quoted. u-ZERO or INCONCLUSIVE, if a record says so, is copied as it is |
| +r, b₂ = 1 | u-NONZERO from Stage 2 (on the four lines, every admissible point is a simple crossing of type J₂⊕3J₁, two routes, exact) |
| −r, the 41 points | the +r entry, "by R0 (D3)" |
| −r, the 4 S2 b₂-axis points | the +r entry "by R0-C" if PROVED; otherwise INCONCLUSIVE (§4) |
| −r, b₂ = 1 | from Step D (direct), and, if R0-C is PROVED, also "by R0-C"; the two must agree |

- **NO SIMPLE CROSSINGS** is used only if a source record states that no admissible simple crossing exists.
- **The label EXACT-GEN** is given only where the source certifies two distinct exact methods with verified
  certificates:
  - the S1 and S2 records;
  - Stage 2: two routes, Smith forms and direct elimination, exact;
  - Step D: the same.

  An entry obtained by reflection carries its source's label plus "via R0 or R0-C (DERIVED)".

## 6. Calibration and mutants (must-detect, fixed now)

| Id | Target | Construction | Must |
|---|---|---|---|
| RC-P | R0-C positive control | the checks (a)–(d) specialised to b₂ = 1/3 (the Stage R B14 case) | pass |
| RC-M1 | R0-C must-fail | d₀P replaced by d₀P + ξ₁ d₀ I₁₆. The added term commutes with Ŝ but is odd in ξ, so the two sides of (b) differ by 2ξ₁d₀Ŝ ≠ 0 | (b) fails |
| RC-M2 | R0-C must-fail | S_π replaced by Γ¹Γ² (one half-turn only, which does not send ξ to −ξ), with Ŝ = (−I₄) ⊗ Γ¹Γ². **Registered witness, exact:** at ξ = (0, 0, 1, 0), the L-part residual L(−ξ)Ŝ − Γ¹Γ²L(ξ) is non-zero, with 8 non-zero entries, entry (0, 2) = 2. The true S_π gives 0 there. L depends only on the Γ's and ξ, so the witness is parameter-free; it was computed while drafting v2 with Stage 0's N code. No frozen point was used | (b) fails, with this witness reproduced |
| C1⁻–C7⁻ | Step D calibration | Stage 2's families C1–C7 (Stage 2 pre-registration v4 §5, with the C7 reading of Stage 2 results record v3 D-2-8: entry τ − (θ − 1)/2, θ the root of θ² − 3 in [−2, −1], zero ≈ −1.366 outside, extraneous norm root ≈ +0.366 rejected), with every block at −r instead of r (target −r) and the remainder at −r − k | Stage 2's expected answers, mirrored: C1⁻ {1/3, 5J₁}; C2⁻ {−2/5, J₃⊕3J₁, multiplicity 6}; C3⁻ ∅; C4⁻ {(√3 − 1)/2 with √3 = +1.732, 5J₁}; C5⁻ ∅; C6⁻ ∅ (τ = 1 boundary data, 5J₁); C7⁻ ∅ with one extraneous root rejected |
| Z-A⁻ | Step D mutant, E2, line 1 | d₀A + (d₀τ/7) I₁₂. The multiplicity of −r in A + τ/7 equals that of −r − τ/7 in A. That value equals −r only at τ = 0. It never equals +r: with **r = 1 + τ²** (the ray chart; not √(1 − τ²)), −r − τ/7 = r means 14τ² + τ + 14 = 0, whose discriminant is 1 − 784 < 0, so there is no real root. It equals ±s at most at isolated τ. So, as polynomials in τ, the multiplicity is ≤ 2, and the generic rank of A_mut + r is ≥ 10 against 8. The generic rank is computed exactly, not assumed | generic rank sequence differs |
| Z-B⁻ | Step D mutant, N, line 1 | T_N + I. The multiplicity of −r in T_N + I equals that of −r − 1 = −(2 + τ²) in T_N, which is neither ±r for real τ, so it is ≤ 2 and the generic rank is ≥ 10 | generic rank sequence differs |

- RC-M1 and RC-M2 are run with route N only.
- **Route coverage of the calibration.** C1⁻–C7⁻ test the line classifier with target −r, which is shared code: E2 and
  N differ only in their input matrices.
- The route-specific inputs are tested by the mutants: Z-A⁻ on E2 and Z-B⁻ on N.
- Every sign-sensitive component is recomputed for −r: the shift, the m_Q⁻ polynomial, the Smith certificates and the
  direct elimination. **No +r certificate is reused in Step D.**

## 7. Agreement, outcomes, stop rules

**Stage outcomes:**

| Outcome | Meaning |
|---|---|
| **COMPLETE** | every one of the 92 entries is u-ZERO, u-NONZERO or NO SIMPLE CROSSINGS, each with a source and a method |
| **PARTLY COMPLETE** | some entries INCONCLUSIVE, each with a reason (for example the Step F fallback) |

**STOP** (halt, investigate, record):
- a calibration or mutant answered wrongly;
- RC-P fails;
- route N and E1 disagree on R0-C at any of the 6 values;
- Step D disagrees with +r while R0-C is PROVED;
- E2 and N disagree in Step D;
- a reused source file's SHA-256 differs from Stage 0's manifest;
- any change to the environment or input manifest.

**What COMPLETE will mean, and what it does not.** It means a certificate-backed answer, at all 46 frozen points and
on both branches, to whether a semisimple simple crossing exists on the admissible set. It does **not** cover:
- types at the chart edge τ = ±1;
- m_Q ≥ 2 crossings beyond the existing records;
- new parameter points;
- the c-family;
- anything about the PDE;
- human verification.

## 8. Determinism, budget, records

- **Arithmetic:** exact only (python-flint; SymPy only inside the frozen E1 code). No floating point in any decision.
- **Budget (R6, revised in v5):** 17 hours of wall-clock time on the reference machine with 2 workers. The registered worst case is:

  | Step | Worst case |
  |---|---|
  | R0-C (N) and the controls | 30 min |
  | E1 at 6 values (15 min each, sequential) | 90 min |
  | Calibration C1⁻–C7⁻ and the mutants | 30 min |
  | Step D, 8 jobs × 90 min, 2 at a time | 360 min |
  | Step S, G4-f: 45 frozen-runner jobs × 20 min, 2 at a time | 460 min |
  | Step S, the rest (G1–G4-e, G4-d re-classification) | 20 min |
  | **Total** | **990 min (16 h 30 min)** |

  The total is within 17 hours. Expected: about 2–3 h with 2 workers, from the recorded job times of 25–300 s; well
  under 1 h with 20 workers.
- **Timeouts are deterministic.**
  - A job over its limit is killed and recorded as TIMEOUT.
  - When the global 17-hour limit expires, every running job is killed and recorded as TIMEOUT.
  - A TIMEOUT is never a success. For an E1 value it means NOT PROVED for R0-C, so Step F applies. For a Step D job it
    makes that line and route UNRESOLVED.
  - **The classification and the cross-check are reported separately (R12).** The 46 × 2 table has a classification
    method column (DIRECT, REUSED, R0, R0-C) and, for −r at b₂ = 1, a separate **Step D status** column for each route
    and line: DONE-AGREE, DONE-DISAGREE (a STOP), or TIMEOUT/UNRESOLVED.
  - If Step D is unresolved and R0-C is PROVED, the classification method is R0-C, and the cross-check is shown as
    TIMEOUT/UNRESOLVED. It is never reported as direct verification or as E2–N agreement.
  - If R0-C is NOT PROVED and Step D is unresolved, the entry is INCONCLUSIVE.
- **Manifests and logs:** as in Stage 2:
  - environment and input manifests at start and end;
  - an output manifest;
  - a hash-chained run log, with each result file's digest logged when it is written, before any comparison;
  - canonical reproduction digests (independent of line endings);
  - the Stage 0 and Stage 2 code, hash-pinned and unchanged.
- **Files:** new files only, in `P3_phase1/Stage34/`.
- **Calibration results in the record (R23).** The results record must give, for every test, its route, the observed
  result, the registered expectation, and MATCH or MISMATCH:

  | Test | What the record gives |
  |---|---|
  | RC-P | the observed result of (a)–(d) at b₂ = 1/3, route N |
  | RC-M1, RC-M2 | the identity that failed and its exact non-zero residual (for RC-M2, the registered witness entry (0, 2) = 2 at ξ = (0, 0, 1, 0), reproduced), route N |
  | C1⁻–C7⁻ | for each: generic type, m, the exceptional points with their types and m, the endpoints, the extraneous roots rejected, and Smith = direct; shared classifier |
  | Z-A⁻ (E2), Z-B⁻ (N) | the real and the mutant generic rank sequences, side by side |

  A mismatch is a STOP for that test. It is named individually and never summarised as a general calibration failure.
- **Review and closure:**
  - a results record with the 46 × 2 table and a claims table;
  - a ChatGPT review (calibration copy first, with the private key in 06_StageB/PRIVATE);
  - the owner's re-run with matching digests;
  - the owner's acceptance.

## 9. Not in Stage 3/4

- no new parameter points;
- no c-family (deferred to Stage 6);
- no Levi, C^∞ or Gevrey conditions, and no PDE growth;
- no boundary τ = ±1 types;
- no re-typing of the existing m_Q ≥ 2 records;
- no Paper 3 assembly (the witnesses and the coverage table for the paper are a later step);
- no comparisons (Stage 5).

## 10. Open questions for review

- **Q1.** Plan v5.2 says that if the reflection is proved, the −r results come from +r. Is R0-C, checked symbolically
  in b₁ and b₂ by N and confirmed by E1 at the 6 values, an adequate proof for the 5 uncovered points?
- **Q2.** Is the fixed fallback in §4 (INCONCLUSIVE and PARTLY COMPLETE, with a separate pre-registration for direct
  whole-curve −r) acceptable? Or must the direct −r pipeline be built in this stage regardless?
- **Q3.** Should Step D still run at b₂ = 1 if R0-C is PROVED? It is proposed as an independent cross-check.
- **Q4.** Are the calibrations and mutants (RC-P, RC-M1, RC-M2, C1⁻–C7⁻, Z-A⁻, Z-B⁻) sufficient?
- **Q5.** Is the u-NONZERO reading of the +r records right? The +r records are COMPLETE with no u = 0 candidate.

## 11. Change log v1 → v2 (ChatGPT round 1: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R1 | §4 | the fallback path is chosen explicitly: PARTLY COMPLETE does not satisfy the plan's minimum finish line, and an owner-approved scope reduction or a separate direct −r stage is required before any claim of complete two-branch coverage |
| R2 | §2 | the derivation is written out in steps 1–5; the domain is the same covector on both branches; E1 now checks all of (a)–(d) in its own representation; the scopes of N (proof) and E1 (corroboration) are stated |
| R3 | §0, §1 | the covector coverage is stated (the ray chart, the half-plane ξ₃ > 0, the opposite half by D1); reuse gate G2 |
| R4 | §1 | reuse gate G1: every source file is pinned against `P3_phase1/SHA256SUMS` and the Stage 0 manifest |
| R5 | §6 Z-A⁻ | **premise corrected.** r = 1 + τ² on the ray chart, not √(1 − τ²). The equation −r − τ/7 = r is 14τ² + τ + 14 = 0, with discriminant −783, so there is no real root, and the original statement was right. The algebra is now shown, and it is noted that the generic rank is computed exactly, not assumed |
| R6 | §8 | the budget is 9 h with a coherent worst case (8 h 40 min); deterministic TIMEOUT rules |
| R7 | §1 | reuse gate G3: the exact fields and certificates required for u-NONZERO; anything absent makes the entry INCONCLUSIVE |
| R8 | §6 | an exact RC-M2 witness (computed while drafting v2, parameter-free); the exact C7 reading and mirrored expected answers; the route coverage of the calibration; no +r certificate reused in Step D |

Optional suggestions, adopted:
- NO SIMPLE CROSSINGS;
- a traceability column;
- the method labels DIRECT, REUSED, R0, R0-C;
- the boundary exclusion on every row;
- the Stage 2 boundary distinction kept: Step D does not classify τ = ±1.

## 12. Change log v2 → v3 (ChatGPT round 2: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R9 | §1, G3 | the field rule is made explicit for the shared S1/S2 `result.json` schema (`gen43-sweep 1.0.0`): every listed field is mandatory with a stated passing value; absent or any other value means INCONCLUSIVE; `l5check_pass` exists in both formats and is mandatory; the role of `l5_status_engine` is explained; the witness's C26 evidence link is stated |
| Optional suggestions | §2, §5 | the results record will give the exact residual or certificate for each identity; the method labels and the per-row boundary exclusion are kept |

## 13. Change log v3 → v4 (ChatGPT round 3: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R10 | §1, G4 | certificate-level checks mapped to the real evidence: the per-row generation certificates (G4-a); the generation audit (G4-b); a closed-vocabulary reconciliation of every candidate (G4-c); **independent exact re-classification of every rational settlement by route N** (G4-d); the E1 exclusions reconciled with the settled m_Q ≥ 2 points (G4-e); the eliminated and excluded settlements stated as certificate-reliant (G4-f); the resulting label wording |
| R11 | §1, G1 | the complete folder contents are pinned (S1: 3 files; S2: 4 files, including `job_stdout.txt`), plus the C26 evidence files; a no-extra-file check |
| R12 | §8 | separate columns for the classification method and the Step D status; a timeout is never reported as direct verification or route agreement |

**Disclosure.** While drafting v4 the builder read the evidence structures of the 45 records: keys, the settlement-label
prefixes and the row-line counts. All 45 have 4 OK row lines. The settlement labels are {rational tau 47, eliminated 69,
excluded 73, excluded (E1) 26}. No value was evaluated or recomputed.

## 14. Change log v4 → v5 (ChatGPT round 4: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R13 | §1, G4-c | the four allowed `settled_by` strings given in full; full-string equality, no prefix matching |
| R14 | §1, G4-f | the certificates are **regenerated**: each of the 45 jobs is re-run with the frozen runner, the digests must match the records, and the fresh independent checker must pass; the checker's coverage (1)–(7) is stated, including item (3), which ties each candidate factor to its certificate, and the limits of item (7); the label wording is updated |
| R15 | §1, G4-e | an exact factor-match rule to a SETTLED m_Q ≥ 2 entry; the free-standing "d₀ = 0" alternative is removed (d₀ = 0 parts are certified by checker items (4) and (5) under G4-f) |
| R16 | §1, G4-d | the exact field Q[θ]/(p)(i) (Stage 0 `NF`); irreducibility and isolating-interval checks; rank independent of the conjugate root; no floating point |
| Budget | §8 | 17 h total to include G4-f (45 jobs × 20 min, 2 workers) |

**Disclosure.** While drafting v5 the builder read, without evaluating any value:
- the full `settled_by` strings and the candidate key sets in the 45 records;
- the docstring of runner_1.0.0's `l5check.py`;
- the `gen43_sweep.py --job` arguments, and S3's X1 precedent.

## 15. Change log v5 → v6 (ChatGPT round 5: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R14, R18 | §1, G4-f | the complete effective command for S1 and S2 jobs, as each frozen driver built it, recorded verbatim; the runner files pinned by SHA256SUMS; the regenerated `result.json`, `l5.json` and `gen_audit.json` must equal the originals on every field except `seconds` and the `NUM` corroboration fields, binding the checked evidence to the fields the gate uses |
| R15, R19 | §1, G4-e | an exact canonical full-factor match where the regenerated evidence has the full factor, otherwise the prefix rule; exactly one match required; zero or several means INCONCLUSIVE; the rule used is reported |
| R16 | §1, G4-d | the root–crossing link: g(θ, τ₀) ≡ 0 mod p and d₀ ≢ 0 mod p, checked exactly, and p is the irreducible factor of g(θ, τ₀) carrying the isolated root |
| R17 | §1, G4-d | two-way reconciliation: T₁ = T₂; a bijection between the real crossing roots at each rational τ₀ (factored and isolated exactly) and the `rational_candidates` entries |

**Disclosure.** While drafting v6 the builder read the job-command construction in the frozen drivers (S1
`gen43_sweep.py` line 373 and `seed_of`; S2 `gen43_s2.py` line 126) and the field lists of the job files. No value was
evaluated.

## 16. Change log v6 → v7 (round 6 fresh review: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R20 | §1, G4-c | an exact match rule for `l5_candidates_E1` ↔ `l5.json`: equality on every shared field (plus the canonical full factor where regenerated); exactly one match; two-way (exactly the string-4 candidates); otherwise INCONCLUSIVE |
| R21 | §1, G4-d | distinct τ per "rational tau" record and a bijection between records and T₁, beyond the set equality T₁ = T₂; duplicates or orphans mean INCONCLUSIVE |
| R22 | §2 | the results record reports the seven links of the R0-C chain separately, with their residuals or certificates, for N and for E1 at each value |
| Wording | §2, step 3 | preservation of W is attributed to B03; (b) supplies the intertwining |

## 17. Change log v7 → v8 (focused check of v7: ACCEPT WITH CHANGES)

| Change | Where | What changed |
|---|---|---|
| R23 | §8 | the results record must report every calibration and mutant individually: route, observed result, registered expectation and MATCH or MISMATCH, with the exact residuals for RC-M1 and RC-M2 and the rank sequences for Z-A⁻ and Z-B⁻; a mismatch is a named STOP |
