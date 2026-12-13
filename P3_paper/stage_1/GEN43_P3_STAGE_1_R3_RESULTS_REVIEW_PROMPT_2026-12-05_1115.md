# GEN43 Paper 3, Stage 1 run 3 (runner 1.2.0): results review prompt

Two rounds in ChatGPT, a new message each time (same chat as the Stage 1 reviews is fine).

Round 1 (calibration): attach GEN43_P3_STAGE_1_R3_RESULTS_CALIBRATION_COPY_2026-12-05_1115.md, the pre-registration
GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md, GEN43_P3_STAGE_1_R3_CHANGES_1.1.0_2026-12-05_1115.md,
GEN43_P3_STAGE_1_R3_CHANGES_1.2.0_2026-12-05_1115.md and GEN43_P3_STAGE_1_R3_DEVIATIONS_2026-12-05_1115.md. Paste the PROMPT.
Round 2 (the real record): attach GEN43_P3_STAGE_1_R3_RESULTS_RECORD_2026-12-05_1115.md and the same four other files. Paste the
same PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of run 3 of the Stage 1 validation ladder of GEN43 Paper 3,
against its pre-registration (v4, attached), which you accepted. After a STOP in run 1, the engine was fixed (runner
1.1.0) and then enhanced (runner 1.2.0); both change logs and the deviation log are attached. None of these changes
has been reviewed by you yet. The record may contain errors.

Please answer briefly:
1. Errors: list any statement that is wrong, internally inconsistent, or contradicts the pre-registration. Quote it
   and say why.
2. The fix (CHANGES_1.1.0): is the component-wise E2 handling sound (dropping conditions divisible by a component;
   skipping rows with none left; "classified" points over K(i)), and does switching only where 1.0.0 failed, with the
   calibration digests reproduced, show that the model's path is unchanged?
3. The enhancements (CHANGES_1.2.0): is the whole-component typing correct? The argument: at a simple crossing with
   d0 != 0, rank B11 = 3 so some adj row l_j != 0, and the outer blocks have rank exactly 2, so "all conditions of row j
   vanish" is EQUIVALENT to c = 0. Is the per-component statement (J2+3J1 off the listed candidates) justified the same
   way? Are the -r certificates and the stricter issuance (E1 = E2 at both shifts) sound?
4. D-1-14 moved F2 to 4e and F4 to 4c (owner-ratified, without your prior check). Do you accept these hosts? Are F2
   (deleting the candidate tau from 4e, caught by T5b) and F4 (altering a settlement coefficient of 4c, caught by T5a)
   faithful to the pre-registered plants?
5. Outcome: is "PASS on this run, pending review" correct under sections 7 and 9, and is anything claimed beyond the
   synthetic cases?
6. Deviations D-1-1 to D-1-18: acceptable, or which require changes?
Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
