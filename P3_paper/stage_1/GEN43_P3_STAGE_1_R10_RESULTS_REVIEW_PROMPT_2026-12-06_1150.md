# GEN43 Paper 3, Stage 1 run 10 (runner 1.7.0, Amendment A-1): results review prompt

Two rounds in ChatGPT, each in a new message.

Round 1 (calibration). Attach the 11 files in Round1_calibration: the calibration copy, the pre-registration,
Amendment A-1, the seven CHANGES files and DEVIATIONS. Then paste the PROMPT.

Round 2 (the real record). Attach the 15 files in Round2_real: the real record in place of the copy, the same ten
other files, and the four pictures. Paste the same PROMPT.

---
PROMPT

You are reviewing, as a critical referee, the results record of run 10 of the Stage 1 validation ladder of GEN43
Paper 3. You reviewed run 9 (ACCEPT WITH CHANGES, nine required changes) and Amendment A-1 (ACCEPT; ratified by the
owner 2026-12-06 11:03 CT, prospectively for run 10 onward). Run 10 is a full run with runner 1.7.0 and no engine or
driver code change; it was made to satisfy A-1 and to carry your nine required changes. The record may contain
errors.

Please answer briefly:
1. Errors: list any statement that is wrong, internally inconsistent, or contradicts the pre-registration, Amendment
   A-1 or the deviation log. Quote it and say why.
2. Your nine required changes from the run-9 review: is each one made adequately (section 1F, the dated
   qualifications appended to CHANGES_1.3.0, 1.4.0 and 1.6.0, and D-1-38 to D-1-40)? Name any that is not.
3. A-1 execution audit: does section 1F show that F2 ran on 4e and F4 on 4c (the RUNG5_SUB line, the driver's SHA-256
   equal at start and end of the run), and that each was caught by its required part (T5b, T5a) without issuing a
   valid result?
4. Is it right that runs 3-9 remain a protocol deviation for F2/F4 and are not counted, and that run 10 stands on its
   own?
5. Every result and truth file of run 10 has the same reproducibility digest as run 9's; only the manifests differ
   (documentation). Is that sufficient to show the corrections changed words, not results?
6. Outcome: is "PASS on this run, pending review" now correct under sections 7 and 9 and A-1, with no remaining
   protocol deviation for run 10? What exactly remains before Stage 1 can be closed?

Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
