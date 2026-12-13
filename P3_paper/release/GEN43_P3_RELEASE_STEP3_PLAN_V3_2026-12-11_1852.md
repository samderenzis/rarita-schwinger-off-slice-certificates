# GEN43 Paper 3, release step 3: release location and package plan (v3)

- **Written:** 2026-12-11, 18:45 CT (v1); v2 18:50 CT; v3 18:52 CT, by Claude (builder). For ChatGPT review, then
  the owner's decision.
- **Changes from v2** (ChatGPT step-3 R2, ACCEPT WITH CHANGES, one required change):
  1. Check 6 now names where each paper file comes from: the v0.7 acceptance record
     (GEN43_P3_PAPER3_TEXT_ACCEPTANCE_2026-12-10_1854.md) is already in the reviewed inventory and goes in `paper/`.
  2. **Builder error found while making change 1, disclosed:** inventory v1 left out the 25 paper drafts, diffs and
     paper review prompts and replies that §3 assigns to `paper/` and `paper/history/` (including the accepted text
     v0.7). Inventory v2 (GEN43_P3_RELEASE_STEP3_INVENTORY_V2_2026-12-11_1852.txt) adds them: 342 files,
     203,244,430 bytes; personal-path scan of the 25 clean. §3 and check 6 now match inventory v2.
- **Changes from v1** (ChatGPT step-3 R1, ACCEPT WITH CHANGES, GEN43_P3_RELEASE_STEP3_REVIEW_R1_CHATGPT_2026-12-11_1846.md):
  1. Manifest scope defined, non-circular (§3a): the two manifests in `P3_paper/` cover every payload file and not
     themselves or each other; the repository's root `SHA256SUMS.txt` covers them one way.
  2. The Appendix E sentence (§5) and the checks (§6) changed to match that scope.
  Also from the reviewer's notes: the README marks which records are accepted, superseded, historical or disclosed
  missing (§3a); check 6 compares the package with the reviewed inventory and folder structure. Nothing else changed.
- **Status:** PLAN ONLY. Approval of this plan is not authorisation to build or push anything. Claude never commits
  or pushes; Sam pushes.
- **Basis:** Paper 3 text v0.7 accepted (2026-12-10 18:54 CT); release step 1 (witness check v1.2) accepted
  2026-12-10; release step 2 (draft v0.9, canonical digests) accepted 2026-12-11 18:37 CT.

## 1. Where Paper 3 is released

- **Repository:** github.com/samderenzis/rarita-schwinger-off-slice-certificates (the repository that already holds
  Paper 3 Phase 1: releases P3-S1, P3-S3, P3-S2).
- **New folder:** `P3_paper/`. New files only. No existing file under `P3_phase1/`, `B*`, `tools*`, `review/` or
  `reference_outputs/` changes. Only these existing files change: `README.md`, `CHANGELOG.md`, `CITATION.cff`,
  `SHA256SUMS.txt`.
- **Release name and package version:** release **P3** (package **0.13.0-P3**), following 0.12.0-P3S2.
- **Archive:** Zenodo, through the existing GitHub integration, under the existing concept DOI
  10.5281/zenodo.24645483 (all versions; resolves to the latest). Zenodo mints the version DOI when Sam makes the
  GitHub release.

## 2. The DOI order

The version DOI does not exist until after the GitHub release, so it cannot be printed in a file that is part of
the release. As for P3-S1, P3-S3 and P3-S2:

1. The release copy of the paper names the release by its name, package version, folder and the **concept** DOI
   (10.5281/zenodo.24645483). It does not print the version DOI.
2. After Zenodo mints the version DOI, a separate documentation-only commit adds it to `README.md`,
   `CITATION.cff` and `CHANGELOG.md` ("After release P3: DOI added").
3. The pointer updates in the other repositories and the profile (release step 5) use the version DOI.

## 3. What goes in `P3_paper/` (inventory as of 2026-12-11 18:43 CT)

All from BHMAP `12_Paper3`, copied byte for byte, with their archive names unchanged:

| Subfolder | Contents | Files now |
|---|---|---|
| `paper/` | the release copy (Markdown, then PDF; made in step 4); the accepted text v0.7 (GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md) and its acceptance record (GEN43_P3_PAPER3_TEXT_ACCEPTANCE_2026-12-10_1854.md) | 2 + step 4 |
| `paper/history/` | drafts v0.1–v0.6, v0.8, v0.9, their diffs, every paper review prompt and ChatGPT reply, the bibliography check (Perplexity) and its prompt | 26 |
| `plan/` | Plan v5.2 | 1 |
| `stage_R/`, `stage_0/`, `stage_1/`, `stage_2/`, `stage_34/` | every pre-registration version, amendment, results record, closure, runner zip, output zip, diagnostics zip, owner run record, review prompt and AI reply; the A1 v4 missing-record note goes in `stage_34/` | 30, 33, 129, 27, 52 |
| `writeup/` | write-up outline versions, the owner's approval, review prompts and replies | 10 |
| `witness_check/` | witness-check script v1.2 (and RC1, RC2), results record, owner run files, acceptance, review prompts and replies | 24 |
| `release/` | the canonical-digest tool, the step-2 and step-3 records, reviews and acceptances | 8 + step 3 |
| `P3_paper/README.md` | what the paper claims and does not claim (copied from §1.3–1.4 of the accepted text, no new claims), the folder map, how to re-run, AI-only review | new |
| `P3_paper/SHA256SUMS` | raw SHA-256 of every payload file (§3a) | new |
| `P3_paper/DIGESTS.txt` | gen43-canon-text/1 (or gen43-canon/1 for JSON) digest of every payload file (§3a), printed by the step-2 tool; this is the list that Appendix E's draft note promises | new |

Current count (inventory v2), without the step-3 and step-4 files: 342 files, 203.2 MB. Largest files: Stage 3/4 run-1 and
run-2 outputs, 49.1 MB each (under GitHub's 50 MB warning size and 100 MB limit). The repository is about 24 MB
now; it will be about 230 MB after this release.

Every record listed in Appendix E of v0.9 is in this inventory, except A1 v4, which is not in the archive (its
missing-record note is included instead).

### 3a. Manifest scope (non-circular)

- **Payload files:** every file under `P3_paper/` except the two manifests `P3_paper/SHA256SUMS` and
  `P3_paper/DIGESTS.txt`. The payload includes `P3_paper/README.md`.
- `P3_paper/SHA256SUMS` and `P3_paper/DIGESTS.txt` each list every payload file exactly once. Neither lists itself
  or the other.
- One-way cover: the repository's root `SHA256SUMS.txt` lists every file of the repository except itself, as it does
  now; so it covers the two `P3_paper/` manifests. Nothing covers the root file, as in earlier releases.
- `P3_paper/README.md` states this scope in one sentence, and marks each record's status: accepted (ratified or
  accepted by the owner), superseded (an earlier version, kept as history), historical (review prompts and AI
  replies), or disclosed missing (A1 v4, with its note).

## 4. What is NOT uploaded

- Calibration copies (18 in these groups) and their runs: they contain planted errors.
- Every answer key (`06_StageB/PRIVATE`).
- BHMAP's own files (sorter, launcher, data files, logs, AI instructions, resume briefs, handoff manifests).
- Anything with a personal path. A scan of all 342 candidate files (inventory v2), including the text files inside every zip, found
  none; it is repeated on the final package.

## 5. The three release-location draft notes (resolved in step 4, wording here for review)

- §9.3 (line 542): "The stage code, inputs and outputs are in release P3 (package 0.13.0-P3) of the certificates
  repository, folder `P3_paper/`, archived on Zenodo under the concept DOI 10.5281/zenodo.24645483. The frozen S1/S2
  sources are in releases P3-S1 (10.5281/zenodo.24732872) and P3-S2 (10.5281/zenodo.24771166)."
- Appendix A (line 623): "The script and its report are in the same release, folder `P3_paper/witness_check/`."
- Appendix E (line 747): "Every release payload file (every file in `P3_paper/` except the two manifests
  `SHA256SUMS` and `DIGESTS.txt`) is listed with its digest in `P3_paper/DIGESTS.txt`."

These are release details named by the draft notes, so they are within the text acceptance. No other text changes
in step 3.

## 6. Checks before Sam pushes (in the package, step 4 onward)

1. `verify_clone.py`, root: every entry of the root `SHA256SUMS.txt` matches, and no repository file except the
   root file itself is unlisted (as in P3-S2).
2. `verify_clone.py`, `P3_paper/`: every payload file (§3a) is listed exactly once in `P3_paper/SHA256SUMS` and
   exactly once in `P3_paper/DIGESTS.txt`, each entry matches, no listed file is missing, no unlisted payload file
   exists, and neither manifest lists itself or the other.
3. Every Appendix E digest printed in the release copy equals the digest that the step-2 tool prints for the file
   in `P3_paper/`.
4. No file name contains CALIBRATION, ANSWER_KEY or PRIVATE; personal-path scan clean, including the text files
   inside every zip.
5. No existing file outside the four named in §1 changes (`git status` shows only those as modified).
6. The payload equals the 342 files of inventory v2 (by SHA-256), each exactly once, plus only these new files:
   `P3_paper/README.md`, the release copy and its PDF (`paper/`), and the step-3 and step-4 records (`release/`).
   Each file is in the subfolder that §3 gives it; in particular the accepted text v0.7 and its acceptance record
   (both in inventory v2) are each present exactly once, in `paper/`.
7. ChatGPT reviews the package before the push; Sam pushes and makes the GitHub release.

## 7. Order from here

1. This plan: ChatGPT review, then owner acceptance (step 3).
2. Step 4: release copy (the [Draft note] items removed or resolved as in §5), PDF; review; acceptance.
3. Package `GITHUB_UPDATE_P3_RELEASE_<stamp>.zip` built to this plan; review; Sam pushes; GitHub release P3.
4. DOI commit (documentation only).
5. Step 5 pointers (all repositories and the profile), then step 6 (rxiVerse).

## 8. Questions for the reviewer

1. Is the certificates repository the right place, and is a new top-level folder `P3_paper/` (new files only)
   better than adding to `P3_phase1/`?
2. Is the DOI order in §2 sound (concept DOI in the paper, version DOI added afterwards)?
3. Is the inventory rule in §3 right: every version and every review of the Plan v5.2 stages and of the paper,
   not only the final versions?
4. Is anything in §4 missing from the exclusions, or anything excluded that should be public?
5. Are the three sentences in §5 accurate and within the text acceptance?
6. Is ~200 MB of outputs in the repository acceptable, or should any output zip be left out (and if so, how is it
   then kept reproducible)?
