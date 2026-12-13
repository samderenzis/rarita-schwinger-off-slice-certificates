Worked for 1m 16s

### Adversarial review — BHMAP / GEN43 Paper 3

Review date: December 11, 2026 Reviewer: ChatGPT Review type: AI only Builder: Claude Owner: Sam DeRenzis

I inspected the uploaded ZIP, including both drafts and their diffs, the previous review and response, both JSON data files, the standing instructions, the sorter source, and all supplied intake test reports.

There are two separate verdicts.

### PART A — Paper 3 release step 2, R2

ACCEPT

Draft reviewed: `GEN43_P3_PAPER3_DRAFT_V0_9_2026-12-10_2115.md`

### A1. Were the two R1 required changes made?

CORRECT

Both MADE.

1\. Appendix A: MADE.

* The transcription claim is narrowed to the three witness label/data rows: witness 1, witness 2 and the node.

* Other source checks are described separately.

* The duplicate claim about pinning digests has been removed.

2\. Appendix E: MADE.

* The opening sentence now explicitly excludes Amendment A1 v4 from the records actually filed in the archive.

* Its absence is disclosed and linked to the missing-record note.

The diff confirms both changes.

### A2. Is the new Appendix A sentence accurate?

CORRECT

Yes.

The revised paragraph makes the necessary distinction:

* Rendered transcription: the three witness label/data rows.

* Separate source checks: the `result.json` summary, route N of witness 2, and the G4-d record.

* Digest checks: the five pinned digests.

It no longer suggests that the script renders every physical table row verbatim.

This resolves the specific overstatement identified in R1.

### A3. Does either diff exceed the permitted scope?

CORRECT

Diff from v0.8: No additional changes.

It changes:

* Header/status information.

* Title line.

* Appendix A wording.

* Appendix E wording.

The statement that nothing else changed is consistent with the diff.

Diff from v0.7: Within the permitted step-2 boundary.

Changes are confined to:

* Appendix A.

* Appendix E.

* Header comment.

* Title line.

The four out-of-scope raw-byte hashes remain untouched:

* §8: `l5.json`.

* §9.2: `gate.json`.

* §9.2: run-1 record.

* Appendix C: run-2 record.

The accepted mathematical text has not been reopened.

### A4. Does the filed A1 v3 review prompt settle the filing claim?

UNCLEAR

The supplied `GEN43_P3_STAGE_34_A1_REVIEW_R3_PROMPT_2026-12-08_1900.md` establishes that the prompt exists and identifies the A1 v3 review materials and requested checks.

However, its presence in this review ZIP does not independently establish that it was filed in the BHMAP archive.

I would distinguish:

* Existence of the prompt: established.

* Contents of the prompt: established.

* Filing in the BHMAP archive: not independently established by this package.

The owner's verifier report or an intake record identifying its archive location would settle the remaining question.

This is an evidentiary limitation, not proof that the filing claim is false.

### A5. Any new defect?

CORRECT

No new release-blocking defect identified.

The following important restrictions remain intact:

* C7 covers +r at 45 points and −r at 41 points only.

* The stated formulation class remains of the eliminated system.

* remains outside the admissible ray-chart domain. No boundary Jordan classification is claimed.

* Higher-multiplicity points remain observations only.

* Owner reproduction remains 264 of 265 files, not byte-identical reproduction.

### Part A verdict

ACCEPT

Release step 2

v0.9 satisfies the two required R1 corrections and stays within the accepted-text boundary.

No further wording changes are required for this release step.

A4 remains an evidentiary uncertainty, not a newly identified defect in v0.9.

### PART B — Standing AI instructions and sorter rule, R1

ACCEPT WITH CHANGES

Files reviewed:

* `BHMAP_AI_INSTRUCTIONS_2026-12-10_2145.md`

* `bhmap_data_2026-12-10_2145.json`

* `bhmap_data_2026-12-03_0036.json`

* `bhmap_sort_2026-11-30_2315.py`

* `bhmap.py`

* Supplied intake test reports.

### B1. Does the new data file preserve everything from the old file?

CORRECT

I compared the actual JSON structures, not just the supplied diff.

| Data section       | Result                      |
| ------------------ | --------------------------- |
| format             | Unchanged                   |
| known_full         | Unchanged — all 237 entries |
| Existing rules     | All 3 retained unchanged    |
| Existing families  | All 25 retained unchanged   |
| explicit_supersede | All 17 retained unchanged   |
| prune_baseline     | Unchanged — 1 entry         |
| New rules          | Exactly 2 added             |
| New families       | Exactly 1 added             |

The `created` and `note` metadata fields were updated appropriately.

No existing reference hashes, supersessions or prune entries were changed.

### B2. Will the rules and family work as described?

DEFECT

The overall architecture is correct.

I checked the actual sorter implementation.

First intake:

The intake process unpacks the handoff and then launches the sorting subprocess. That subprocess loads the newest data file, including the newly unpacked JSON.

Consequently, the first intake can use the new rules immediately.

Later updates:

The newest data file is loaded on subsequent runs. The instructions family is applied to existing and incoming matching files.

The family logic sorts matching filenames and moves all but the newest into `_superseded`.

The two new rules also interact correctly with the existing built-in rules:

* `GEN43_RESUME_BRIEF_*` does not conflict with the existing GEN43 rules.

* The new instructions rule is inserted ahead of built-in rules.

* The instructions family is appended without replacing existing families.

However, there is one important defect in the filename pattern.

The proposed pattern is:

```text
BHMAP_AI_INSTRUCTIONS_????-??-??_????.md
```

Python's `fnmatch` interprets `?` as any single character, not a digit.

Therefore, this pattern does not actually enforce a numeric date and time.

A filename such as:

```text
BHMAP_AI_INSTRUCTIONS_abcd-ef-gh_wxyz.md
```

can match the pattern.

That contradicts the instructions file's statement that only filenames of the exact dated form count as instructions.

The supplied decoy test does not catch this because its decoy has a different overall shape.

Required correction: Use digit-restricted character classes in BOTH the rule and family:

```text
BHMAP_AI_INSTRUCTIONS_[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]_[0-9][0-9][0-9][0-9].md
```

This enforces the numeric filename structure.

### B3. Can these entries move, supersede or hide existing files? Is 00_AI_Instructions safe?

DEFECT

The folder itself is safe.

I checked the relevant sorter behavior.

The new folder:

`00_AI_Instructions` is safe because:

* The sorter permits top-level directories beginning with `0`.

* `all_files()` still traverses and hashes its contents.

* The verifier does not prohibit the folder.

* The layout check does not flag the directory merely because it begins with `0`.

* The prune list does not include this folder.

* The GitHub check operates on four explicitly named snapshot folders, none of which is this folder.

Supersession:

The instructions family does move older matching files into `_superseded`.

It does not delete them.

The supplied tests demonstrate this behavior: the newer dummy instructions file replaced the first instructions file in the active folder, and verification passed.

Risk:

The wildcard defect identified in B2 means that an incorrectly named file with the right character positions could be moved into the instructions folder and subsequently superseded.

I cannot certify that no such existing file exists without an inventory of the actual archive.

After correcting the pattern, the intended supersession behavior is safe.

### B4. Is deleting the older data file safe?

CORRECT

Yes.

The sorter selects the newest data file using `newest_data()`.

The older data file is not treated as ordinary archive content; it is classified as a tool file.

The new JSON carries forward every existing reference hash, rule, family, supersession and prune entry.

Therefore, once the new data file has passed verification, removing:

```text
bhmap_data_2026-12-03_0036.json
```

does not lose any configuration information.

The intake cleanup offers this deletion after verification. It is not necessary to retain the older data file for the sorter to function.

### B5. Is the standing instructions file correct, safe and complete?

DEFECT

The substantive instructions are strong.

I specifically checked the restrictions you identified.

| Requirement                                      | Assessment |
| ------------------------------------------------ | ---------- |
| AI-only review                                   | CORRECT    |
| Never claim human verification                   | CORRECT    |
| Plan approval is not execution authorization     | CORRECT    |
| C7: +r at 45, −r at 41 only                      | CORRECT    |
| C7 formulation restriction                       | CORRECT    |
| Exact limitation                                 | CORRECT    |
| Higher-multiplicity points are observations only | CORRECT    |
| Owner reproduction: 264 of 265                   | CORRECT    |
| No unsupported byte-identical claim              | CORRECT    |
| Missing records disclosed, never reconstructed   | CORRECT    |
| Frozen files never edited                        | CORRECT    |

The instructions preserve the essential scientific and procedural restrictions.

One important omission remains.

The instructions do not explicitly establish that the sorter code and launcher are frozen, reviewed tools that must not be modified.

The proposed architecture relies on extending the data file rather than changing the sorter.

That restriction should be recorded in the standing instructions so a future AI session does not decide to modify the reviewed sorter when a new filing rule is needed.

I recommend adding this to §3, Hard Rules:

> Sorter integrity: `bhmap_sort_2026-11-30_2315.py` and `bhmap.py` are reviewed tools and must not be modified as part of ordinary archive maintenance. New reference hashes, filing rules, families, supersessions and prune entries are added through a new dated `bhmap_data_*.json` file only. The newest data file must carry forward all existing entries unchanged. Changes to the sorter itself require a separately reviewed and authorised change.

This is a standing procedural safeguard, not a request to change the sorter.

### Required changes for Part B

Two changes are required before acceptance.

Required 1

Correct the filename patterns

Replace the `?` wildcard pattern in both `rules` and `families` with the digit-restricted pattern specified in B2.

This prevents incorrectly shaped, nonnumeric filenames from being treated as instructions.

Required 2

Protect the reviewed sorter

Add the sorter-integrity rule to the standing instructions.

Future filing-rule additions should use the data-file mechanism, not modifications to the reviewed sorter or launcher.

No other changes to the scientific restrictions or the existing JSON entries are required.

### Part B verdict

ACCEPT WITH CHANGES

2 required

The data-file architecture is sound. The intake tests support the intended first-intake, supersession and decoy behavior.

However, the filename pattern does not enforce numeric dates, and the standing instructions should explicitly protect the reviewed sorter from modification.

### Final review summary

| Review                                         | Verdict | Required changes |
| ---------------------------------------------- | ------- | ---------------- |
| Part A — Paper 3 v0.9, step 2 R2               |         | 0                |
| Part B — BHMAP instructions and sorter rule R1 |         | 2                |

My recommendation: Keep Paper 3 v0.9 as accepted for release step 2. Return Part B to Claude for the two narrowly scoped corrections, then submit the corrected instructions and data file for another review.

One final procedural distinction: this review does not authorize Claude to make changes, Sam to execute an intake, or anyone to release or publish anything. Owner authorization remains separate.
