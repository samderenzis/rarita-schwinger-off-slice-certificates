# GEN43 Paper 3: dated note on the C26, S1 and S2 records after the Stage 1 STOP (DRAFT for the owner)

- **Date:** 2026-12-05. Drafted by Claude; to be added by the owner (not an edit of any frozen record).
- **Applies to:** the C26, S1 (sweep) and S2 results records and their certificates in
  `rarita-schwinger-off-slice-certificates/P3_phase1/`. Nothing in them is changed.

Stage 1 of plan v5.2 (the validation ladder, pre-registration v4) stopped at rung 4 on 2026-12-05
(GEN43_P3_STAGE_1_RESULTS_RECORD_2026-12-05_0906.md). On synthetic families whose crossing curve lies entirely in the
L5 engine's exceptional set E2 (a row of adj(B₁₁) that gives no usable condition along a whole component), the engine
raised an exception or returned INCONCLUSIVE. It never issued a wrong result. The code documents E2 handling ("switch to
another row") that it does not perform.

Under the plan's stop rule, the results in these records are not used for any claim until the cause is fixed in new
files and Stage 1 is re-run in full. Their reliance on the L5 engine's E2 handling is under review. The reference job
logs show that every COMPLETE job in these records produced non-zero conditions in all four rows, so none of them took
the failing path; this is an observation, not a re-verification. Review is AI-only; no human expert has reviewed this
work.
