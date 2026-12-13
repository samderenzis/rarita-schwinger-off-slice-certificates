# GEN43 Paper 3, Stage 1 run 6 (runner 1.4.0): results review prompt

Two rounds in ChatGPT, each in a new message (the same chat as the Stage 1 reviews is fine).

Round 1 (calibration). Attach:
- GEN43_P3_STAGE_1_R6_RESULTS_CALIBRATION_COPY_2026-12-05_1540.md
- the pre-registration GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md
- GEN43_P3_STAGE_1_R6_CHANGES_1.1.0_2026-12-05_1540.md
- GEN43_P3_STAGE_1_R6_CHANGES_1.2.0_2026-12-05_1540.md
- GEN43_P3_STAGE_1_R6_CHANGES_1.3.0_2026-12-05_1540.md
- GEN43_P3_STAGE_1_R6_CHANGES_1.4.0_2026-12-05_1540.md
- GEN43_P3_STAGE_1_R6_DEVIATIONS_2026-12-05_1540.md

Then paste the PROMPT.

Round 2 (the real record). Attach:
- GEN43_P3_STAGE_1_R6_RESULTS_RECORD_2026-12-05_1540.md
- the same six other files
- the pictures GEN43_P3_STAGE_1_R6_PICTURE_OVERVIEW_2026-12-05_1540.png and GEN43_P3_STAGE_1_R6_PICTURE_K_LAW_2026-12-05_1540.png

Then paste the same PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of run 6 of the Stage 1 validation ladder of GEN43 Paper 3,
against its pre-registration (v4, attached), which you accepted. Since run 1 (FAIL), the engine has been:
- fixed (runner 1.1.0);
- enhanced (1.2.0);
- given exact sharper measurements (1.3.0/1.3.1);
- given a theory-driven extension (1.4.0: the k law k = max(0, m_g - m_F), a second crossing direction, the rank of the
  leading Laurent coefficient, and the -r branch).

The change logs and the deviation log are attached. You have not reviewed any of these changes yet. The record may
contain errors.

Please answer briefly:
1. Errors: list any statement that is wrong, internally inconsistent, or contradicts the pre-registration or the
   deviation log. Quote it and say why.
2. The fix and enhancements (CHANGES_1.1.0 and CHANGES_1.2.0):
   (a) Is the component-wise E2 handling sound?
   (b) Is the whole-component typing argument right? The argument is: at a simple crossing with d0 != 0, rank B11 = 3
       and the outer blocks have rank exactly 2, so "all conditions of a row with l_j != 0 vanish" is equivalent to
       c = 0.
3. The sharper measurements (CHANGES_1.3.0):
   (a) Is the projector pole order k a sound measure of how diagonalisability is lost (Kato; the Kreiss condition)?
   (b) Is the certified topology adequate?
   (c) Is an independent SymPy truth supplement, digest-logged before the pipeline runs, an acceptable way to
       validate outputs the pre-registration did not foresee?
4. The k law (CHANGES_1.4.0):
   (a) Is the heuristic "eigenvector mixing ~ coupling / gap, so k = max(0, m_g - m_F)" correct at a simple crossing?
       Can you give a proof sketch, or a counterexample within this matrix family?
   (b) Is restricting it to simple crossings (D-1-24, fixed after a truth-side development check) acceptable?
   (c) Do direction independence at smooth points, and "rank of the leading Laurent coefficient = number of Jordan
       chains", hold in general or only here?
   (d) Is k = 0 on the -r branch the expected result?
5. D-1-14 (F2 to host 4e, F4 to host 4c; owner-ratified without your prior check), and D-1-13, D-1-22 and D-1-26 (void
   attempts and post-hoc fixes, each with a full re-run): are these acceptable?
6. Outcome:
   (a) Is "PASS on this run, pending review" correct under sections 7 and 9?
   (b) Is anything claimed beyond the synthetic cases?
   (c) Is it right that the 45 model results remain unused for claims until Stage 1 is closed?

Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
