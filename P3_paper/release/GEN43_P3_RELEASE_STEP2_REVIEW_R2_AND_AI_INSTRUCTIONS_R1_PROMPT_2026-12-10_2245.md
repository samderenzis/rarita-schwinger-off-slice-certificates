You are the adversarial reviewer for the BHMAP project and GEN43 Paper 3 (owner: Sam DeRenzis). Review is AI only; never claim human verification. Claude is the builder. Approval of a plan is not authorisation to execute.

The attached zip GEN43_CHATGPT_REVIEW_2026-12-10_2245.zip holds TWO separate reviews. Answer each one separately, each with its own verdict.

=== PART A: Paper 3 release step 2, round R2 (folder A_PAPER3_STEP2_R2) ===

Context. The Paper 3 text, draft v0.7, is accepted by the owner; only [Draft note] items and the release details they name may change. Release step 2 puts canonical-content digests in place of raw-byte hashes in Appendices A and E. In R1 you returned ACCEPT WITH CHANGES for draft v0.8 with two required wording corrections; you confirmed the scope, all 26 digests and the digest tool, and advised leaving the four out-of-scope hashes unchanged. The owner has reproduced all 26 digests on his own PC.

Files: GEN43_P3_PAPER3_DRAFT_V0_9_2026-12-10_2115.md (corrected draft); diffs from v0.8 and from v0.7; GEN43_P3_RELEASE_STEP2_R1_RESPONSE_2026-12-10_2120.md (Claude's response); your R1 review; GEN43_P3_STAGE_34_A1_REVIEW_R3_PROMPT_2026-12-08_1900.md (the filed A1 v3 review prompt that the missing-record note mentions, your R1 item 5); v0.8 for comparison.

Answer with CORRECT / DEFECT / UNCLEAR:
A1. Your two R1 required changes: MADE / PARTLY MADE / NOT MADE, judged against the diff.
A2. Is the new Appendix A sentence accurate about what witness-check 1.2 renders and what it checks separately?
A3. Does the diff from v0.8 change anything else? Does the diff from v0.7 stay within the step-2 limit (only Appendices A and E, the header comment and the title line)?
A4. Does the filed A1 v3 review prompt settle the filing claim in the missing-record note?
A5. Any new defect.
Verdict for Part A: ACCEPT / ACCEPT WITH CHANGES / REJECT for v0.9 as release step 2.

=== PART B: standing AI-instructions file and sorter rule, round R1 (folder B_AI_INSTRUCTIONS_R1) ===

Context. BHMAP is the owner's project archive. Files arrive only through the sorter's intake, which files each file by name rules and then verifies every file's SHA-256. The sorter code (bhmap_sort_2026-11-30_2315.py, run through bhmap.py) is a reviewed tool and is NOT changed. It reads the newest data file bhmap_data_<date>_<time>.json, which can only ADD reference hashes, rules, families, supersessions and prune entries (see load_data in the sorter).

The owner wants one standing AI-instructions file kept in BHMAP, updated by new dated copies. Proposed change, data file only:
- New data file bhmap_data_2026-12-10_2145.json = everything in bhmap_data_2026-12-03_0036.json unchanged, plus:
  - rule BHMAP_AI_INSTRUCTIONS_????-??-??_????.md -> 00_AI_Instructions (a new top-level folder; the sorter already accepts folder names starting with "0"); the exact dated form, so that look-alike names never count as instructions;
  - rule GEN43_RESUME_BRIEF_* -> 12_Paper3 (older resume briefs had no rule and were never filed);
  - family [00_AI_Instructions, BHMAP_AI_INSTRUCTIONS_????-??-??_????.md] (only the newest copy stays; older ones move to _superseded).
- The first instructions file, BHMAP_AI_INSTRUCTIONS_2026-12-10_2145.md.

Files: old and new data files, their diff, the sorter and launcher (unchanged), the instructions file, and TEST_INTAKE_REPORTS_ON_A_COPY_OF_BHMAP.txt with three test intakes on a copy of the archive: (1) the handoff itself: VERIFY PASS; (2) a dummy newer instructions file, which superseded the first: VERIFY PASS; (3) a decoy named BHMAP_AI_INSTRUCTIONS_REVIEW_PROMPT_R1.md, which was correctly NOT treated as instructions (left loose, PASS WITH WARNINGS, as for any unknown name).

Answer with CORRECT / DEFECT / UNCLEAR:
B1. Does the new data file carry over every entry of the old one unchanged, and add only the three entries listed? (Compare the JSON, not just the diff.)
B2. Using the sorter code: will the rules and the family do what is described (filing, supersession), on the first intake (the data file arrives in the same handoff) and on later updates? Any interaction with the built-in RULES or FAMILIES, the layout check (section E) or the "loose file in the top folder" rule?
B3. Risks: can these entries move, supersede or hide any existing file? Is a top-level folder 00_AI_Instructions safe with the verifier, prune and the GitHub check?
B4. The intake's clean-up step offers to delete the older data file bhmap_data_2026-12-03_0036.json. Is that safe, given that only the newest data file is used and the new one carries everything over?
B5. The instructions file: is anything in it wrong, unsafe or in conflict with the project's rules (review is AI only; approval is not authorisation; C7 covers +r at 45 points and −r at 41 only; the τ = ±1 wording; owner reproduction 264 of 265 files)? Is anything important missing?
Verdict for Part B: ACCEPT / ACCEPT WITH CHANGES / REJECT, and a numbered list of required changes.

Rules for the Paper 3 text you must not suggest breaking: C7 covers +r at 45 points and −r at 41 only; τ = ±1 is outside the admissible ray-chart domain and no classification there is claimed; higher-multiplicity points are observations only; owner reproduction of Stage 3/4 was 264 of 265 files, never "byte-identical".
