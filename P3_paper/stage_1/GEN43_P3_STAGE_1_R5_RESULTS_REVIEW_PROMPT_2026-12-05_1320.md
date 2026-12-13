# GEN43 Paper 3, Stage 1 run 5 (runner 1.3.1): results review prompt

Two rounds in ChatGPT, a new message each time (same chat as the Stage 1 reviews is fine).

Round 1 (calibration): attach GEN43_P3_STAGE_1_R5_RESULTS_CALIBRATION_COPY_2026-12-05_1320.md, the pre-registration
GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md, GEN43_P3_STAGE_1_R5_CHANGES_1.1.0_2026-12-05_1320.md,
GEN43_P3_STAGE_1_R5_CHANGES_1.2.0_2026-12-05_1320.md, GEN43_P3_STAGE_1_R5_CHANGES_1.3.0_2026-12-05_1320.md and GEN43_P3_STAGE_1_R5_DEVIATIONS_2026-12-05_1320.md.
Paste the PROMPT.
Round 2 (the real record): attach GEN43_P3_STAGE_1_R5_RESULTS_RECORD_2026-12-05_1320.md and the same five other files, plus the
picture GEN43_P3_STAGE_1_R5_PICTURE_OVERVIEW_2026-12-05_1320.png. Paste the same PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of run 5 of the Stage 1 validation ladder of GEN43 Paper 3,
against its pre-registration (v4, attached), which you accepted. Since run 1 (FAIL), the engine was fixed (runner
1.1.0), enhanced (1.2.0), and given two new exact measurements (1.3.0/1.3.1); the change logs and the deviation log are
attached. You have not reviewed any of these changes yet. The record may contain errors.

Please answer briefly:
1. Errors: list any statement that is wrong, internally inconsistent, or contradicts the pre-registration or the
   deviation log. Quote it and say why.
2. The fix and enhancements (CHANGES_1.1.0 and CHANGES_1.2.0): is the component-wise E2 handling sound? Is the
   whole-component typing argument right (at a simple crossing with d0 != 0, rank B11 = 3 and the outer blocks have
   rank exactly 2, so "all conditions of a row with l_j != 0 vanish" is equivalent to c = 0)?
3. The new measurements (CHANGES_1.3.0): (a) is the projector pole order k (Kato; P(e) = V (W^T V)^-1 W^T for the
   eigenvalue r of A(theta0 + e, tau0), pole order at e = 0) a sound and meaningful measure of how diagonalisability
   is lost (eigenbasis condition number ~ |e|^-k, the Kreiss condition)? Is the reading of 4f (k = 2 at a double root
   of g, the same Jordan type as 4a) right? (b) Is the certified-topology output adequate? (c) Is an independent
   SymPy truth supplement, written and digest-logged before the pipeline runs, an acceptable way to validate outputs
   that the pre-registration did not foresee?
4. D-1-14 (F2 to host 4e, F4 to host 4c; owner-ratified without your prior check), D-1-13 and D-1-22 (post-hoc fixes
   with full re-runs): acceptable?
5. Outcome: is "PASS on this run, pending review" correct under sections 7 and 9? Is anything claimed beyond the
   synthetic cases? Is it right that the 45 model results remain unused for claims until Stage 1 is closed?
Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
