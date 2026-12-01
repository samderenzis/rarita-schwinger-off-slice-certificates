# Check of the live B1 record (2026-11-30 19:48-20:00 CT, Claude; AI check only)

ChatGPT could not retrieve the Zenodo record. Claude checked it as follows.

1. Zenodo record https://zenodo.org/records/24703483 (reached through doi.org/10.5281/zenodo.24703483):
   title "rarita-schwinger-off-slice-certificates: exact-arithmetic certificates and an independent verifier ...",
   version B1, published 1 December 2026 (UTC; 30 November CT), linked to the GitHub tree at tag B1; archived file
   named "...-B1.zip" (Zenodo's GitHub integration archives the tagged tree).
2. GitHub tag B1 = commit 626bd0b (git ls-remote). A fresh clone checked out at B1: all 1362 entries of
   SHA256SUMS.txt match.
3. At tag B1 the tree holds, for the checks cited in the note:
   - scripts and Claude run logs: B1_persistence_checks/ (C1-C3, C5-C7), B1_h11_and_limits/ (C4, C8-C16, H11 link),
     B1_constraint_cone/ (C17-C25, C23b, C23c; RUN_LOG_C23b.txt and RUN_LOG_C23c.txt present);
   - owner reproduction logs, reference_outputs/owner_run_B1_2026-11-29/: C1, C2, C6; C3, C5; C7; C9-C11;
     C4, C4-all, C8, H11-LINK, C12-C25. No owner log for C23b or C23c, as the note states.
4. Not done: Claude did not download the Zenodo zip itself (Zenodo blocks this workspace), so the archived bytes
   were not compared directly with the tag; the comparison rests on Zenodo archiving tag B1.
5. Main after B1: commit f21bd21 adds only the DOI to README.md, CITATION.cff, CHANGELOG.md (and their checksums).
