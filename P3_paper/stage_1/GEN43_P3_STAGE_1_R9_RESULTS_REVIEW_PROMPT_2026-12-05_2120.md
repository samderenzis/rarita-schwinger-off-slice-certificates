# GEN43 Paper 3, Stage 1 run 9 (runner 1.7.0): results review prompt

Two rounds in ChatGPT, each in a new message (the same chat as the Stage 1 reviews is fine).

Round 1 (calibration). Attach:
- GEN43_P3_STAGE_1_R9_RESULTS_CALIBRATION_COPY_2026-12-05_2120.md
- the pre-registration GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0759.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.1.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.2.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.3.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.4.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.5.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.6.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_CHANGES_1.7.0_2026-12-05_2120.md
- GEN43_P3_STAGE_1_R9_DEVIATIONS_2026-12-05_2120.md

Then paste the PROMPT.

Round 2 (the real record). Attach:
- GEN43_P3_STAGE_1_R9_RESULTS_RECORD_2026-12-05_2120.md
- the same nine other files
- the pictures GEN43_P3_STAGE_1_R9_PICTURE_LAW_COVERAGE_2026-12-05_2120.png, GEN43_P3_STAGE_1_R9_PICTURE_EXT_FAMILIES_2026-12-05_2120.png, GEN43_P3_STAGE_1_R9_PICTURE_K_WHOLE_CURVE_2026-12-05_2120.png and GEN43_P3_STAGE_1_R9_PICTURE_K_LAW_2026-12-05_2120.png

Then paste the same PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of run 9 of the Stage 1 validation ladder of GEN43 Paper 3,
against its pre-registration (v4, attached), which you accepted. Since run 1 (FAIL), the engine has been:
- fixed (runner 1.1.0);
- enhanced (1.2.0);
- given exact sharper measurements (1.3.0/1.3.1);
- given a theory-driven extension (1.4.0: the k law k = max(0, m_g - m_F), a second crossing direction, the rank of the
  leading Laurent coefficient, and the -r branch);
- upgraded where its data was weakest (1.5.0: k on whole curve pieces by the valuation of the projector along each
  component, k at 4c's irrational u = 0 points over Q(sqrt 2)(e)(i), and a diagonal crossing direction);
- extended beyond the all-straight-line ladder (1.6.0: five curved extension families X1-X5, not pre-registered and
  findings only; tangent cones and k along tangent lines; k at irrational sampled points);
- refined and expanded where the k law was untested (1.7.0: a six-direction sweep plus tangents at every point, the
  law tabulated by cell (m_g, m_F), a branch rule at non-simple points as an observation, and four more extension
  families X6-X9 aimed at the cells where gap and coupling vanish together).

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
5. The upgrades (CHANGES_1.5.0):
   (a) Is the valuation of P(theta, tau) along an irreducible component c the pole order at every point of c outside
       a finite set, and is the generic law mult_c(g) - m_F the right statement there?
   (b) Is computing k at the algebraic points over K(e)(i), K = Q[tau]/(f), once for all real roots of f, sound?
   (c) Is "transversal = the paths with the least m_g" (D-1-28, chosen after a truth-side check) acceptable?
   (d) Is it right to report "k at a node = the largest k of its branches" as an observation from one point only?
6. The extension (CHANGES_1.6.0, D-1-30 to D-1-34):
   (a) Are X1-X5 (parabola, irreducible circle, cusp, tangent coupling, tacnode) a sensible test of curved crossing
       curves, and is it right that they are findings only, outside the pre-registered outcome?
   (b) Is "k along a tangent = contact order minus coupling order" (45/45) consistent with what is known about
       exceptional points approached tangentially, and does it change how the k law should be stated?
   (c) Is D-1-33 (the cusp is an m_Q = 1 point; truth corrected after a dev run on a dev variant) acceptable?
7. The refinement (CHANGES_1.7.0, D-1-35 to D-1-37):
   (a) Does the law-by-cell table (1023 paths, 11 cells) support stating the k law as k = max(0, m_g - m_F) for
       simple crossings, given that the m_g = 3 cells rest on one path each? What would make it a theorem?
   (b) X6: k = 1 along the tangent at a point whose type is 5J1 (diagonalisable). Is the interpretation right that a
       pointwise Jordan type does not settle uniform diagonalisability nearby?
   (c) Is the branch rule at non-simple points (10/10 at two points) correctly reported as an observation only?
8. D-1-14 (F2 to host 4e, F4 to host 4c; owner-ratified without your prior check), and D-1-13, D-1-22 and D-1-26 (void
   attempts and post-hoc fixes, each with a full re-run): are these acceptable?
9. Outcome:
   (a) Is "PASS on this run, pending review" correct under sections 7 and 9?
   (b) Is anything claimed beyond the synthetic cases?
   (c) Is it right that the 45 model results remain unused for claims until Stage 1 is closed?

Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
