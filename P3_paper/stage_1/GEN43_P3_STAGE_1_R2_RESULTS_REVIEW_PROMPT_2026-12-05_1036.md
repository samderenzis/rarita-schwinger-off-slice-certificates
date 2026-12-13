# GEN43 Paper 3, Stage 1 re-run (runner 1.1.0): results review prompt

Two rounds in ChatGPT, a new message each time (same chat as the Stage 1 reviews is fine).

Round 1 (calibration): attach GEN43_P3_STAGE_1_R2_RESULTS_CALIBRATION_COPY_2026-12-05_1036.md, the pre-registration
GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md, and CHANGES_1.1.0.md (inside the R2 runner zip, folder
Stage1_ladder_r2/runner_1.1.0). Paste the PROMPT.
Round 2 (the real record): attach GEN43_P3_STAGE_1_R2_RESULTS_RECORD_2026-12-05_1036.md and the same two files. Paste the same
PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of the Stage 1 validation ladder of GEN43 Paper 3, re-run
after a STOP with a fixed engine (runner 1.1.0; its change log is attached), against the pre-registration (v4,
attached), which you accepted. The record may contain errors.

Please answer briefly:
1. Errors: list any statement that is wrong, internally inconsistent, or contradicts the pre-registration. Quote it
   and say why.
2. The fix (CHANGES_1.1.0.md and record section 1): is the component-wise E2 handling sound? In particular: (a) is
   dropping conditions divisible by a component, and skipping rows with none left, sound for finding every semisimple
   simple-crossing point; (b) is "classified" (a single common theta0 in K = Q[tau]/(f), ranks over K(i), valid at every
   real root) sound; (c) does switching to the new path ONLY where runner 1.0.0 failed, with the calibration digests
   reproduced, adequately show that the model's results are unaffected?
3. Outcome: is INCOMPLETE right (F2 and F4 could not be built on host 4a, since 4a has no candidate factor), rather than
   PASS or FAIL?
4. Rung 4 and rung 5: do the tables support the SAFETY/CAPABILITY outcomes and the plant verdicts? Is F3 caught by T5b
   alone, as required?
5. Deviations D-1-7 to D-1-13, in particular D-1-13 (an evaluation defect fixed after a result was seen, with a full
   re-run) and D-1-9 (issuance checks added to give F1/F5 a checker): acceptable?
6. Section 10: what amendment do you require for F2 and F4 (new hosts F2 on 4e and F4 on 4c, or a new family), and must
   the whole stage be re-run, or only rung 5 for those plants?
Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
