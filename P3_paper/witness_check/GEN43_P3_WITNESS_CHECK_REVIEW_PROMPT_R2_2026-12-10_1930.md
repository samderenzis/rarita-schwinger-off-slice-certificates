You are the adversarial reviewer for GEN43 Paper 3 (owner: Sam DeRenzis). Review is AI only; never claim human verification. Claude is the builder. Approval of a plan is not authorisation to execute.

This is review round R2 of the Appendix A witness-check script. In R1 you reviewed a calibration copy and returned REJECT with 12 required changes. Calibration result: the copy carried 3 planted defects and you found all 3 (missing sort_keys in canon_bytes; pa * pb <= 0 in the root test; W2-agree comparing only field and E). Claude has now built a release candidate from the real script.

Context. The Paper 3 text (draft v0.7, attached) is accepted by the owner. Write-up outline v3, §4c, permits "a short, disclosed, deterministic script that checks a displayed witness against its existing certificate". No new computation, no search for crossings, no new points or Jordan types are allowed.

Attached (GEN43_P3_WITNESS_CHECK_REVIEW_R2.zip):
- GEN43_P3_WITNESS_CHECK_RC1_2026-12-10_1920.py: the release candidate, version 1.1-rc1. No planted defects.
- GEN43_P3_WITNESS_CHECK_RC1_BUILDER_RUN_2026-12-10_1920.txt: its output (55 checks, 53 self-test items, ALL PASS, REPORT DIGEST ec25000757b99072b50a4dd0d9aef89035a13340e88fd1c17a8ae1f6e916e41c).
- GEN43_P3_WITNESS_CHECK_R1_RESPONSE_2026-12-10_1925.md: Claude's point-by-point response to your 12 required changes.
- GEN43_P3_WITNESS_CHECK_REVIEW_R1_CHATGPT_2026-12-10_1909.md: your R1 review, for reference.
- GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md and the source files, in the same layout as R1: cert/, stage2/, run2/.
- To run it, from the unzipped folder: python GEN43_P3_WITNESS_CHECK_RC1_2026-12-10_1920.py --paper GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md --cert cert --s2 stage2 --run2 run2

Please answer each question with CORRECT / DEFECT / UNCLEAR and the line or check id:
1. For each of your 12 required changes: MADE / PARTLY MADE / NOT MADE, judged against the code, not the response document.
2. Required change 9 was made differently: Claude says "exactly one" matching summary row would be wrong because the τ = 0 slice has 4 recorded crossings, and the check now requires result.json's τ = 0 rows to equal l5.json's row for row. Is that right? Check it in l5.json and result.json.
3. W2-E: Claude deliberately does not check the recorded Jordan types at τ = ±1, because the paper claims no classification there. Is that the right choice, and does the check still establish E ∩ (−1, 1) = ∅?
4. The new --paper check (SHA-256 of v0.7 and the exact Appendix A row texts). Does it close the transcription gap you raised in §8B? Could it pass with a wrong transcription?
5. Self-test: does every mutant really fail the check it names, for the reason intended? Is any important mutant still missing? Does the "baseline" item matter?
6. Determinism and Windows: the report is one UTF-8/LF byte string, hashed, written to the binary stdout and to --out; CRLF line endings are noted only after the digest. Will the owner on Windows PowerShell 5.1 (Python 3.8 or later) get REPORT DIGEST ec250007…e41c? Name any remaining risk.
7. Scope (§4c): anything beyond reading existing files and comparing, and the two disclosed exact computations?
8. Any new defect introduced by the changes.

Rules for the text you must not suggest breaking: no change to the accepted Paper 3 text except the [Draft note] items and the release details they name; C7 covers +r at 45 points and −r at 41 only; τ = ±1 is outside the admissible ray-chart domain and no classification there is claimed; higher-multiplicity points are observations only.

End with a verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, and a numbered list of required changes. If ACCEPT, say so for the release candidate as it stands, so that the owner can reproduce it on his PC.
