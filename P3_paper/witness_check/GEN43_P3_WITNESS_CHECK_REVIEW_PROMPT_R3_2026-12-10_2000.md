You are the adversarial reviewer for GEN43 Paper 3 (owner: Sam DeRenzis). Review is AI only; never claim human verification. Claude is the builder. Approval of a plan is not authorisation to execute.

This is review round R3 of the Appendix A witness-check script. In R2 you returned ACCEPT WITH CHANGES for release candidate RC1 (version 1.1-rc1) with 7 required changes, and you independently reproduced its REPORT DIGEST. Claude has built RC2 (version 1.2-rc2), and the owner has run RC2 on his own Windows PC from his own archive copies of the source files.

Context. The Paper 3 text (draft v0.7, attached) is accepted by the owner. Write-up outline v3, §4c, permits "a short, disclosed, deterministic script that checks a displayed witness against its existing certificate". No new computation, no search for crossings, no new points or Jordan types are allowed.

Attached:
- GEN43_P3_WITNESS_CHECK_REVIEW_R3.zip, containing:
  - GEN43_P3_WITNESS_CHECK_RC2_2026-12-10_1945.py: release candidate 2. No planted defects.
  - GEN43_P3_WITNESS_CHECK_RC2_BUILDER_RUN_2026-12-10_1945.txt: the builder's run (Linux): 55 checks, 60 self-test items, ALL PASS, REPORT DIGEST fd408ab0009cbe65117da2752e6bedd9e491751219b251b3df90a6e246ba2c7b.
  - GEN43_P3_WITNESS_CHECK_R2_RESPONSE_2026-12-10_1955.md: Claude's response to your 7 required changes.
  - GEN43_P3_WITNESS_CHECK_REVIEW_R2_CHATGPT_2026-12-10_1950.md: your R2 review, for reference.
  - GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md and the source files, in the same layout as before: cert/, stage2/, run2/.
- A separate text file: the owner's Windows run of RC2 (PowerShell 5.1), as written by --out.
- To run it, from the unzipped folder: python GEN43_P3_WITNESS_CHECK_RC2_2026-12-10_1945.py --paper GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md --cert cert --s2 stage2 --run2 run2

Please answer each question with CORRECT / DEFECT / UNCLEAR and the line or check id:
1. For each of your 7 R2 required changes: MADE / PARTLY MADE / NOT MADE, judged against the code.
2. render_rows: does it really build the Appendix A row text from DISPLAYED, so that the paper row and DISPLAYED cannot disagree without a FAIL? Could any displayed value change and still render the same text? Do mutants M24 and M29–M31 test both directions?
3. M26, M27, M28 and M32: does each fail the check it names, for the intended reason?
4. The owner's Windows run: does its REPORT DIGEST equal the builder's (fd408ab0…a2c7b), with ALL PASS and exit 0? Are any NOTE lines after the digest (CRLF inputs) consistent with the design?
5. Scope (§4c): still only reading existing files, comparing, and the two disclosed exact computations?
6. Any new defect introduced by the changes.

Rules for the text you must not suggest breaking: no change to the accepted Paper 3 text except the [Draft note] items and the release details they name; C7 covers +r at 45 points and −r at 41 only; τ = ±1 is outside the admissible ray-chart domain and no classification there is claimed; higher-multiplicity points are observations only.

End with a verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT for RC2 as the release version of the witness-check script, and a numbered list of any required changes.
