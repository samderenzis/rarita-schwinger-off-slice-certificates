# GEN43 Track B — Stage B review record

- **Recorded:** 2026-11-27 17:15 CT. Owner: Sam DeRenzis. Implementer: Claude.
- **Reviewers:** ChatGPT (main review: C1–C4) and Perplexity (issue finding: P1–P4). This is AI review only; **not human verification**.
- **Reviewed release:** `GEN43_TRACKB_STAGE_B_B6_FINAL_2026-11-27_1545.zip`, SHA-256 `b41063b7e5854fd809e4f4a0df4ab1fb8f7a4ef6e5ee586715825600eb911fff` (code = B6.5, version 0.7.6-stageB-B6.5).
- **Method:** review method v2 (kit `GEN43_STAGE_B_REVIEW_KIT_2026-11-27_1545.zip`, `62b7b91d…7021`). The answer key was hash-committed before any review (`0a35f232…eb1a`). All replies are stored unedited in this folder with SHA-256 (`SHA256SUMS`); every finding was checked by Claude, by machine where possible (`GEN43_REVIEW_LOG_2026-11-27_1615.md`).

## 1. Results by step

| Step | Reviewer | Outcome |
|---|---|---|
| C1 blind det S⁰ | ChatGPT | Wrong: its own setup error (dropped 8 commutator pairs) while claiming "verified, 98 %" |
| C1b, after one pointer | ChatGPT | Matches the key exactly |
| **P4 blind det S⁰** | **Perplexity** | **Matches the key exactly, first attempt (fully blind, second model family)** |
| **C2 independent re-implementation + frozen code run** | ChatGPT | **Matches the key on every item.** First execution of the frozen `rs_model.py`: det S⁰ and full 16×16 characteristic polynomials at 2 rational points; B36 witness ranks [12, 11, 11] → J2 ⊕ 3J1; singular-value slopes [2, 1, 1, 1] |
| C3 calibration | ChatGPT | 2/3 planted defects found (both code defects, including the unsound one; missed the report overclaim). Also found a real stale README (R-1) |
| C4a | ChatGPT | Wrong zip uploaded; it detected the hash mismatch and refused (correct) |
| **C4b full audit** | ChatGPT | **ACCEPTED WITH ITEMS.** Reproduced the hashes, 213 tests, 328/328 certificates, 98/98 negative controls and both deterministic digests; found no false certification; agreed with 32 equivalent survivors and 3 OPEN |
| P1 claims | Perplexity | No contradiction with the literature; wording/scope items; suggested the random-direction test (done: equivariance holds to 10⁻³⁹) |
| P2 code | Perplexity | No soundness bug; verdict-semantics and defensive-check items |
| P3 literature | Perplexity | No contradiction; no independent prior art for the Jordan-block result found; the γ identity credited to Deser–Waldron (2001); Porrati–Rahman √(3/2) OPEN |

## 2. Disposition

**Stage B (B1–B6.5): ACCEPTED WITH ITEMS by AI review.** This covers the software and the certificates as a released, reproducible artifact, and the internal consistency of its exact results.

What this does **not** cover:
- human verification;
- the correctness of the frozen paper's definitions as physics (C2 confirms the code implements them, not that they are right);
- any upgrade of a status label: Theorem 4.4 off-slice stays **HYP**;
- strong hyperbolicity or well-posedness of the full problem.

How much weight each reviewer's verdict carries, per calibration: ChatGPT's code-soundness review is credible (C3: 2/2 code defects found, C4b reproductions exact). Its overclaim review is weaker (C3: 0/1). The overclaim review rests mainly on P1.

## 3. Strongest new evidence from the review
1. **det S⁰ closed form:** confirmed blind by a second model family (P4) and by an independent implementation (C2/C1b), in addition to our two transcriptions.
2. **Frozen code executed (C2):** our transcriptions match `rs_model.py` as run, at exact points and numerically at the B36 witness. This closes the "shared misreading of the frozen text" risk for those quantities.
3. **Weak-but-not-strong hyperbolicity at certified points:** 3 of the 4 B36 Jordan points lie inside certified real-root boxes (P1-4 check).
4. **Direction reduction:** B14 equivariance checked at 12 random covectors (P1-1).

## 4. Items carried forward

| ID | Item | Severity | Proposed action | Needs authorization? |
|---|---|---|---|---|
| C4-1 | `verify()` returns CERTIFIED without resolving `depends_on` (only `verify_batch()` does) | MEDIUM | `verify()` returns INCONCLUSIVE ("dependencies not checked; use verify_batch") when `depends_on` is non-empty; add tests; re-run everything | **Yes** (verifier code change) |
| C4-2 | Strip monotonicity sampled, not proven; fraction ≤ 1 not asserted | LOW | Exact derivative-sign test (C4b's f₁, f₂) and 0 < f ≤ 1 | Yes (tests only) |
| C4-3 / P1-6 | "Semisimple" claims need "at the certified points" | LOW | Wording | Yes (docs) |
| R-1 | `README_STAGE_B.md` stale (B6.3) | LOW | Rewrite for B6.5/B6.6 | Yes (docs) |
| P1-1 | "One ray" → "the one-parameter family ξ′(τ) by B14 (DERIVED)" | LOW | Wording; add the random-direction NUM test | Yes (docs + test) |
| P1-4/5 | Scope "not strongly hyperbolic" to the frozen-coefficient symbol at 4 certified points (3 inside C₀) | LOW | Wording | Yes (docs) |
| P1-12 | Persistence of the Jordan structure along the crossing curve | LOW | NUM scan tool | Yes (tool) |
| P2-1 | Meaning of REFUTED (the certificate's sub-claim is false, not the physics) | LOW | Document in README / verifier docstring | Yes (docs) |
| P2-4/6/8 | Defensive asserts (dimension, `d0_sign` type, `_power_ranks` size) | LOW | Add, with tests | Yes (code, defensive) |
| P3-2 | Credit Deser–Waldron (2001) for the γ identity | LOW | Docs | Yes (docs) |
| P3-3 | Porrati–Rahman √(3/2) vs 3m²/(2e) | OPEN | Resolve in B1 | B1 authorization |
| — | 3 Miller–Rabin survivors; whole-surface zero-speed rank; sliver; μ < 0.10; DPW secondary constraint; B0/B1/B7/B8/B10 | OPEN | As before | As before |
| — | Questions for a human expert: L² ill-posedness from isolated Jordan points vs open sets; Levi conditions; scope of "obstruction" (P1-11) | — | Human review | — |

## 5. Status

| Item | Status |
|---|---|
| Stage B (B1–B6.5) | **ACCEPTED WITH ITEMS (AI review: ChatGPT + Perplexity)** |
| det S⁰ closed form | EXACT; AI-confirmed blind (P4) and by independent implementation (C2) |
| Theorem 4.4 off-slice | HYP |
| Human verification | none |
| Phase 2.1 | CLOSED / FROZEN |
| B6.6 (items above) | PROPOSED; awaiting owner authorization |
