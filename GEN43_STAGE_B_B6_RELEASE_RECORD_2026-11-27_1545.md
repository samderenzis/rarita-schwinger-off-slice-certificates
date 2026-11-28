# GEN43 Track B — Stage B, B6 final release record

- **Recorded:** 2026-11-27 15:45 CT.
- **Owner:** Sam DeRenzis. **Implementer:** Claude. **Review:** pending (ChatGPT main review, Perplexity issue-finding). No human review.
- **Released package:** `GEN43_TRACKB_STAGE_B_B6_FINAL_2026-11-27_1545.zip`. Its code is byte-identical to `GEN43_TRACKB_STAGE_B_B6_5_WIP_2026-11-27_1345.zip` (zip SHA-256 `df7b9a6d04a923230847e71dc4268b51e106126f1bc5d23a279f2c59b2fdd4df`), version 0.7.6-stageB-B6.5. Only this record and the owner's run outputs were added.
- **Read with:** the B6 report (0200), the B6.1–B6.3 addenda, B6.4 (rev. 1015), B6.4.1 (1135), B6.5 (1345), `KNOWN_ISSUES_B6.md` and `GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md`.
- Phase 2.1 stays CLOSED and FROZEN. No N0b / Phase 2.2.

## 1. Owner verification runs on B6.5 (Windows, Ryzen 9 9900X, Python 3.14)

| # | Run | Result | Record |
|---|---|---|---|
| 1 | Unit tests | **213 run, OK**, 3 skipped (symlink tests, Windows), 107 s | console |
| 2 | `g5_svscaling.py` | **10/10 AGREE** (B36 [2,1,1,1]; B37, B41 [1,1]) | console |
| 3 | `b64_mutation_check.py` | **9/12**, survivors as expected | console |
| 4 | `planted_bug_runner.py` v1.0.2 | **COMPLETE_PASS 144/144**. Baseline pipeline + unit tests pass. 25 unit-test catches, each naming a relevant failing test. 42 m 05 s | JSON sha256 `86dd07cc26b2f00f7283f4d606ad2f5c0514ea431d39c9fa3b304c4050fe7ac3` |
| 5 | `mutation_scan.py` v1.1.0 | **521/556 = 93.7 %**. The 35 survivors are exactly the set predicted in the B6.5 addendum (§2c: 32 equivalent; §2d: 3 unresolved Miller–Rabin loop variants) | JSON sha256 `e2b7801c53f917b3d1d7e294fda05cb98c960de8846a41e7391f99ba84ff4e6a` |

Build machine (Linux, Python 3.13), same code:
- 213 tests OK;
- Stage B pipeline ALL PASS, 98/98 negative controls, deterministic SHA256SUMS sha256 `5a8f011953b481883795b34eb9b34b892477e28907ee4a722df57b6bb0835369`;
- Stage A self-test ALL PASS, `7ac8bb547170ffc85d85412dd6508aa419b60f68a9855a88efa1f6ddb09e4fca`.

## 2. What the certificates state (status labels as in the reports)

| Claim | Status |
|---|---|
| All characteristic roots real on certified boxes covering about **97.5 % of C₀ for μ ∈ [0.10, 0.17]**, all directions (B40 + B14 equivariance) | EXACT (M-V) + DERIVED |
| Off-slice light-cone crossings (B36): Jordan type J2 ⊕ 3J1 | EXACT; agrees with the 16-D NUM cross-check and the singular-value NUM diagnostic |
| τ = 0 double roots (B37) and zero-speed points (B41): semisimple | EXACT; agrees with the NUM checks |
| det S⁰ = ∏ over σ₀, σ₁₂ of [s + i(σ₀g + σ₁₂c₁₂ + σ₀σ₁₂c₃₄)]; τ-independent; all 35 B6 strip bounds inside C₀ | EXACT (both transcriptions) |
| Published γ-identity (2606.17139 eq. 15); DPW primary-constraint count 16 − 4 | EXACT / NUM |
| Off-slice extension of the paper's Theorem 4.4 | **HYP**: pending B0 and review |

## 3. Open items carried forward
1. The sliver between 0.99× / 0.999× and the det S⁰ zero (R vs c·S² near the C₀ boundary). The SOS route is planned.
2. μ < 0.10 tiling (about 4.6 h on the owner's PC).
3. Zero-speed rank on the whole surface (certified at points only).
4. B1: the Velo–Zwanziger flat 4-D benchmark (three-variant protocol). Needs owner authorization.
5. B0, B7, B8, B10: need owner authorization. B9 deferred to the owner.
6. The 3 unresolved Miller–Rabin mutants (numth-029, -036, -037): low risk, OPEN.
7. The DPW secondary constraint is not tested.
8. Human expert review: none.

## 4. Correction log for this stage (kept on record)
- The earlier "133/133" planted-bug result counted 2 false catches (B6-04, B6-13), caused by a Windows-only unit-test failure (K1) and a runner baseline that did not run the unit tests. Fixed in runner v1.0.2 and by the B6.4.1 tests.
- The earlier mutation figure 148/160 came from a sample; the full scan scored 84.2 %. Fixed by B6.5: now 93.7 %, with every survivor classified.
- B6.4 rev. 1000 overclaimed the det S⁰ factorization as locating the sliver, and misread a spin-2 formula as a spin-3/2 conflict. Both corrected in rev. 1015.

## 5. Status

| Item | Status |
|---|---|
| Stage B (B1–B6.5) software and certificates | RELEASED for review |
| AI review (ChatGPT, Perplexity) | PENDING; see the review kit |
| Human verification | none |
| Theorem 4.4 off-slice | HYP |
| Phase 2.1 | CLOSED / FROZEN |
