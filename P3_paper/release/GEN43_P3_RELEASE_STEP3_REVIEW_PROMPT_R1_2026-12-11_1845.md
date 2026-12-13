GEN43 Paper 3. You are the adversarial reviewer (owner: Sam DeRenzis). Review is AI only; never claim human verification. Claude is the builder. Approval of a plan is not authorisation to execute.

Context. The Paper 3 text (v0.7) is accepted. Release step 1 (witness check v1.2) and release step 2 (draft v0.9, canonical-content digests in Appendices A and E) are accepted by you and by the owner. This is release step 3: where Paper 3 is released and what the release package contains. It is a plan only; nothing is built or pushed in this step.

Attached: GEN43_P3_RELEASE_STEP3_REVIEW_R1.zip, containing:
- GEN43_P3_RELEASE_STEP3_PLAN_2026-12-11_1845.md: the plan (release P3, package 0.13.0-P3, new folder P3_paper/ in the certificates repository, DOI order, inventory rule, exclusions, the three release-location sentences, checks, order).
- GEN43_P3_RELEASE_STEP3_INVENTORY_2026-12-11_1845.txt: the 317 candidate files with SHA-256 and size.
- GEN43_P3_PAPER3_DRAFT_V0_9_2026-12-10_2115.md: the accepted draft, for the draft notes at lines 542, 623 and 747 and for Appendix E.

Please answer each with CORRECT / DEFECT / UNCLEAR:
1. Location: is the certificates repository right, and is a new top-level folder P3_paper/ with new files only (plus README.md, CHANGELOG.md, CITATION.cff, SHA256SUMS.txt) the right layout?
2. DOI order (plan §2): concept DOI in the paper, version DOI added in a documentation-only commit afterwards. Sound?
3. Inventory (plan §3 and the inventory file): does it contain every record listed in Appendix E of v0.9 that exists (A1 v4 does not; its missing-record note is included)? Is including every version and every review, not only final versions, the right rule?
4. Exclusions (plan §4): anything missing, or anything excluded that should be public?
5. The three sentences in plan §5: accurate, and within the text acceptance (only [Draft note] items and the release details they name may change)?
6. Size: about 200 MB of outputs added to a 24 MB repository, largest file 49.1 MB. Acceptable? If not, what should be left out and how does it stay reproducible?
7. Checks before push (plan §6): enough?
8. Any other defect.

Rules you must not suggest breaking: C7 covers +r at 45 points and −r at 41 only; τ = ±1 is outside the admissible ray-chart domain; higher-multiplicity points are observations only; owner reproduction of Stage 3/4 was 264 of 265 files, never "byte-identical"; missing records are disclosed, never reconstructed.

End with a verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT for this plan as release step 3, and a numbered list of required changes.
