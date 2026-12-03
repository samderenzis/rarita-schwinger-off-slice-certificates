# Paper 3, stage S2: other values of m and b₂

**Pre-registered (v7). AI review only (ChatGPT); no human expert has reviewed it.** Claude (Anthropic) built it; Sam
DeRenzis (owner) authorised each step. The results record v1.4 documents the builder run; the owner's later re-run on
his own PC, documented separately in `owner_runs/`, gave an identical grid digest. Passing tests are not
mathematical correctness. Characteristic speeds are not signal speeds (no causality claims).

## What was asked

Does the Jordan structure found by C26 and S1 (at b₂ = 1/3, m² = m₀²) hold at other values of the background parameter
b₂ and of the mass? Nine pre-registered points, one coupling each (λ² = 1/2, w = 3m², b₁ = 1, c = −1/3): b₂ ∈ {1/5,
1/4, 1/2, 2/3, 1} at m² = m₀², and m²/m₀² ∈ {1/4, 1/2, 2, 4} at b₂ = 1/3 (m₀² = 823/142944).

## Results (results record v1.4, accepted)

- **8 of the 9 points are COMPLETE, label EXACT-GEN.** At each: every simple crossing on the whole real crossing curve
  (d₀ ≠ 0, |τ| < 1) is J₂⊕3J₁ (none semisimple); the slice node is 2J₂⊕2J₁; every off-slice m_Q ≥ 2 point is J₃⊕3J₁.
- **The off-slice J₃⊕3J₁ points are absent at b₂ = 1/2 and b₂ = 2/3** (an observed change on the grid; its location and
  mechanism were not computed).
- **b₂ = 1 (equal spheres) is INCONCLUSIVE.** There the crossing polynomial g is reducible over Q and shares a factor
  with a row-0 L5 condition, so the L5 resultant vanishes identically and the elimination cannot settle the point. The
  32 pointwise roots checked there are all J₂⊕3J₁, which is pointwise information only. The status rests on amendment
  A-S2-1, formally ratified by the owner at 22:31 CT, after the successful run ended at 22:18 CT. The early-return
  handling was already in the authorised rerun code, but the 21:28 CT GO did not expressly name the status-rule change
  (see the acceptance record and the results record §6).
- Nothing is claimed between grid points, at other couplings, at other c, or for b₁ ≠ 1. No claims about strong
  hyperbolicity, well-posedness, the paper's Theorem 4.4 off the slice, signal speeds, causality or physical viability.

An interpretive note on why these Jordan types occur (lemma L3/L3b), accepted by both AI reviewers, is in
[`../Jordan_structure_note/`](../Jordan_structure_note/).

## Reproducibility

- Code: gen43-s2 1.0.0, code hash `a69bb12649c833b28cb5bc8cc1a980b2ae1bf7f4d00a2717e421c069ee002f45` (the hash covers
  the `.py` files of `runner_1.0.0/`; the README files and `tests/` are not hashed).
- **S2 GRID DIGEST** `f905bb497135b4eaf0652a1f21d2a66dc7d447091125f6f10672bc66468e35e8`.
  - Builder run: 2026-12-02, 21:28–22:18 CT, 2 cores. This is the run documented in results record v1.4, which was
    written before the owner re-run and therefore says that the owner re-run had not yet been done.
  - Owner re-run: 2026-12-02, 22:45–23:16 CT, on the owner's PC (20 workers), from the same runner zip (its SHA-256
    checked before unpacking). It is documented separately in
    `owner_runs/GEN43_P3_S2_OWNER_RUN_1.0.0_2026-12-02_2319.md`, with the owner's full log. Same code hash, same
    digest; the two logs are line-for-line identical apart from timings. That is reproducibility of the same code, not
    independent replication.

## Layout

| Item | Contents |
|---|---|
| `GEN43_P3_S2_PREREGISTRATION_2026-12-02_2013.md` | the plan, v7 (ChatGPT GO on v7) |
| `GEN43_P3_S2_ACCEPTANCE_2026-12-02_2237.md` | owner acceptance, authorisations, HOLD and GO, amendment A-S2-1 |
| `GEN43_P3_S2_RESULTS_RECORD_2026-12-02_2244.md` | results record v1.4 (accepted, ChatGPT results review round 6) |
| `GEN43_P3_S2_DEVIATIONS_2026-12-02_2241.md` | changes to copied files (C-1–C-5), implementation choices (D-S2-1–D-S2-15), the two fixes after attempt 1 (D-S2-16, D-S2-17) |
| `GEN43_P3_S2_FIX_REVIEW_2026-12-02_2111.md`, `GEN43_P3_S2_FIX_VERIFY_2026-12-02_2123.md` | the two fixes after attempt 1 and their verification, as sent for review |
| `runner_1.0.0/` | gen43-s2 1.0.0 (the S3 runner plus the S2 files; `DEVIATIONS_S2.md`); `tests/` holds the fix and controller tests. Paths in the README files are redacted |
| `reference_outputs/` | the builder run: log, console, summary, manifest, calibration, S2-0, pilot, grid, per-task results, and per job `result.json`, `l5.json`, `gen_audit.json`. Omitted: the per-job evidence files and the S3 calibration sub-run (`s3_reference/`); their SHA-256 values are in `S2_MANIFEST.json`, and re-running recreates them |
| `attempt1_stops/` | attempt 1 (20:37–20:56 CT), which stopped in S2-0 on two builder errors before any grid point; sandbox paths redacted |
| `fix_tests/` | the fix and controller test results (5/5) |
| `audit/` | the post-run b₂ = 1 diagnostic (exact factorisation and gcds) and its script; context only, not a registered result |
| `owner_runs/` | the owner's re-run record with his S2_LOG.txt (paths redacted) |
| `review/` | ChatGPT's results review, round 6 (ACCEPT on v1.4) |

**Review replies.** Unlike C26, S1 and S3, this folder does not hold every ChatGPT reply. The replies to the
pre-registration rounds (v1–v7), the fix review and verification, and results rounds 1–5 were not saved in the
project archive before the builder's chat was deleted. Their outcomes are recorded in the acceptance record, in the
change logs of the results record, and in the review prompts kept in the private archive. The S2 calibration copy and
its answer key are not published.

*Builder: Claude (Anthropic). Owner: Sam DeRenzis. AI-reviewed only.*
