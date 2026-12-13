# GEN43 Paper 3, Stage 1: results review prompt

Two rounds in ChatGPT, a new message each time (the same chat as the Stage 1 pre-registration review is fine).

Round 1 (calibration): attach GEN43_P3_STAGE_1_RESULTS_CALIBRATION_COPY_2026-12-05_0906.md and the pre-registration
GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md. Paste the PROMPT.
Round 2 (the real record): attach GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md and the same pre-registration.
Paste the same PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of a pre-registered validation stage (GEN43 Paper 3,
Stage 1, the validation ladder), against its pre-registration (v4, attached), which you accepted in round 4. The record
may contain errors. Judge whether the reported outcome follows the pre-registration's rules, whether the diagnosis is
correct, and whether any claim goes beyond what was tested.

Please answer briefly:
1. Errors: list any statement that is wrong, internally inconsistent, or contradicts the pre-registration. Quote it
   and say why.
2. Outcome: is "FAIL (STOP at rung 4)" the right classification under sections 4 and 7? Were the steps run in the
   pre-registered order, and was refusing rung 5 (so no plant F1–F8, including F3, ran) correct?
3. Rungs 1–3 and the calibration suites: do the tables support PASS? Is rung 3's E2 route correctly recorded as NOT
   TESTABLE with R16 applied?
4. Rung 4 diagnosis (section 9, S1-1 to S1-3): is the explanation right? The middle block of Appendix A is two
   uncoupled 2×2 pairs, so adj(B₁₁) is block-diagonal; rows belonging to the non-crossing pair either give no non-zero
   condition (q = 0) or carry a factor of g (4e: h₂ and h₁; 4g: d₀), so the whole curve lies in the engine's
   exceptional set E2, which the engine documents but does not handle (a crash on an empty row; an early INCONCLUSIVE
   on a row sharing a factor with g).
5. Safety: is "SAFETY PASS in all eight families" justified, and is the remark about the 45 COMPLETE results (logs show
   four rows with non-zero conditions; neither failure path can issue COMPLETE) stated at the right strength?
6. Scope: does the record avoid claiming anything about candidate generation, settlements, T5a, T5b or F3, which never
   ran?
7. Deviations D-1-1 to D-1-6 (including D-1-3, the development runs on non-ladder data): acceptable?
8. Section 10 options (fix the engine in new files; add coupled-middle-block families to rung 4; or both): which would
   you require before Stage 1 is re-run, and what must be pre-registered for it?
Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
