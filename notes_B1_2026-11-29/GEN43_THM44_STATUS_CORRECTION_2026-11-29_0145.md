# Correction to the Theorem 4.4 hypothesis table and status note (2026-11-29)

- **Written by:** Claude, 2026-11-29 01:45 CT. AI-reviewed project; **not human-verified**.
- **Corrects (does not edit):** `GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md` and
  `GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md`. Both stay unchanged as history; where they conflict with this
  note, this note applies.
- **Source of the corrections:** ChatGPT review round 1, finding A4 (H10), and round 2, finding F3 (H11); plus Claude's
  own re-reading. See `GEN43_OFFSLICE_REVIEW_RECORD_2026-11-29_0145.md`.
- **The status of the extension of Theorem 4.4 to the off-slice points is unchanged: HYP.**

## C-1. H10, (H_X), the constrained test-function estimate

**Was:** table: "follows from H4 … conditional on H4"; status note: "Covered by machine checks at the 4 points: H2, H3,
H4, H11, H12 (and H5, H10 follow from them)".

**Correct statement:** H10 is Prop. 4.2 of the paper. It is derived **under the assumed reduced well-posedness package**
(the (E), (U), (B) hypothesis that Theorem 4.4 shows cannot hold), using the constraint-preservation and transfer
identities (Prop. 3.5, Lemmas 3.6, 3.7; inputs H2–H4). Its use in Theorem 4.4 also needs the admissibility of the
corrected wave packets, which rests on Appendix B.5: Lemmas B.1, B.4, B.5, B.6 and the regularity (Reg_s) — C^{1,1}
regularity of μ, Lⱼ and C^{0,1} of L₀ for Lemma B.4, full (Reg_s) for Lemma B.5, Aⱼ Lipschitz and 𝔅 bounded on B.

So H10 is **not** a consequence of the machine checks. It is an analytic step that has had AI review only (three
rounds, no error found; see the review record). The H2–H4 machine checks supply only its algebraic inputs.

## C-2. H5, transfer and equivalence

**Was:** "follows from H2–H4 (logic)".

**More precise:** Lemmas 3.6 and 3.7 are proved in the paper for general q (AI review round 1, A2: no Pauli-slice
cancellation). Given H2–H4 at the parameter point, they apply. The machine checks verify the **identities** H2–H4,
not the lemmas' proofs, which have had AI review only.

## C-3. H11, P(ξ) is the principal symbol of K′

**Was:** table: "CLOSED (machine check, q free)"; status note: "q free, covector symbolic (exploratory, Claude-run)";
and in Claude's reply to the reviewer: "H11 is certified only at the B36 covector τ = 11/100".

**Correct statement:** H11 is **not certified at any off-slice point.** What exists:
- `B6_audit_q_free/check_5q_b36.py`: CHECK 5 of the paper with q symbolic, at the B36 covector τ = 11/100 (SymPy,
  rational zero test). Exploratory, Claude-run, owner-reproduced.
- `B0_audit_h11_symbolic/`: CHECK 5 with q and the covector symbolic, at the witness m, λ. Exploratory, Claude-run.

These are strong evidence that the principal-symbol formula is charge- and covector-general, but they are SymPy
checks of a symbolic identity, not certificates. ChatGPT's F3 lists what a certificate at a new point must contain:
exact parameters with q ≠ λ√(2/3)·m checked; L(y₀, ξ; q) built fresh; rank L = 4 exactly with an exact kernel basis;
P(y₀, ξ; q) built fresh from the reduced system and identified with the principal symbol of the same K′; exact chain
identities Lv = Lw = 0, (P − r)v = 0, (P − r)w = v, v ≠ 0, r real; same-point consistency; provenance, hashes and an
independent reproduction. **B0 (B42) already supplies the chain identities, rank and same-point consistency at the four
points in the verifier; the missing piece is the identification "P is the principal symbol of K′" at those points
by a certificate rather than an exploratory SymPy run.**

## C-4. Corrected summary (replaces "What this means" in the 2026-11-29 01:00 status note)

| Kind | Hypotheses | At the 4 off-slice points |
|---|---|---|
| Certified by the project's verifier | H3, H12 (with H13 r real, H14 π′) | B0 |
| Exploratory machine checks (SymPy, Claude-run) | H2, H4 (q free); H11 (q free; covector symbolic) | Yes, not certificates |
| Analytic, AI review only (no error found in 3 rounds) | H5's lemmas, H6–H10, Theorem 4.4 itself | — |
| Not required | H16 | — |

The paper's conclusion at the four points remains a **hypothesis (HYP)**. The weakest links, in order: human review
of the analytic part (Prop. 4.3, Prop. 4.2, Appendix B, Theorem 4.4); an H11 certificate to the F3 standard.
