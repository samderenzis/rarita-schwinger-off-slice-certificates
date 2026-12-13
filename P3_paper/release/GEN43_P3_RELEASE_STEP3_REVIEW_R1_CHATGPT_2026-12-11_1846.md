# GEN43 Paper 3 — Release Step 3, R1 Review

**Review basis:** the supplied plan, 317-file inventory, and accepted v0.9 draft. I also checked the public certificates repository. This is an AI-only review. No package has been built or pushed in this step.

## 1. Location — **CORRECT**

The certificates repository is the right location. It already holds the Paper 3 Phase 1 releases and identifies the existing concept DOI `10.5281/zenodo.24645483`. A separate top-level `P3_paper/` folder is preferable to putting this material inside `P3_phase1/`: it distinguishes the paper and its supporting record from the earlier Phase 1 release structure. [GitHub](https://github.com/samderenzis/rarita-schwinger-off-slice-certificates)

The rule that existing files under `P3_phase1/`, `B*`, `tools*`, `review/`, and `reference_outputs/` remain unchanged is important. Limiting existing-file changes to `README.md`, `CHANGELOG.md`, `CITATION.cff`, and `SHA256SUMS.txt` is a sensible boundary.

The proposed layout also separates the release paper, its history, the stages, the witness-check materials, and the release records clearly.

## 2. DOI order — **CORRECT**

The order is sound:

1. The release copy cites the existing concept DOI.
2. Sam makes the GitHub release.
3. Zenodo mints the version DOI.
4. A separate documentation-only commit adds that version DOI to the repository documentation.

The concept DOI is the stable identifier for the record across versions; the version DOI identifies the particular release. The paper should not attempt to cite a version DOI that does not exist when the release copy is prepared.

The plan also correctly keeps the later pointer updates out of this step.

## 3. Inventory — **CORRECT**

I compared the Appendix E record names with the inventory.

All existing Appendix E records are represented. The A1 v4 file is the sole missing record, and the inventory includes the disclosed missing-record note. The filed A1 v3 predecessor is also present.

The inventory contains 317 candidate files and totals **202,658,768 bytes**. The listed largest file is 49,083,252 bytes.

Including every version and every review is the right rule for this release. The package is intended to preserve the audit trail, not merely provide the final documents. Keeping superseded drafts, amendments, results records, review prompts, and AI replies makes the project history inspectable.

The important distinction is that inclusion does not make every historical version current or authoritative. The folder map and README should make clear which records are accepted, superseded, historical, or disclosed as missing.

## 4. Exclusions — **CORRECT**

The exclusions are justified:

- Calibration copies with planted errors should not be included in the public release package.
- Private answer keys should remain excluded.
- BHMAP's own sorter, launcher, data files, logs, AI instructions, resume briefs, and handoff manifests are project infrastructure rather than Paper 3 release materials.
- Files containing personal paths should be excluded or appropriately redacted.

I found no obvious category in the stated exclusions that should instead be made public.

The final scan should cover both the outer package and the contents of nested ZIP files. The plan says this will be repeated on the final package, which is the right approach.

## 5. Three release-location sentences — **DEFECT**

The first two sentences are accurate and within the accepted-text boundary:

- **§9.3:** identifies the release, package version, repository folder, concept DOI, and frozen S1/S2 sources.
- **Appendix A:** identifies the location of the witness-check script and report.

Both resolve the relevant [Draft note] items without changing the paper's mathematical claims.

The third sentence in Appendix E is also within the accepted-text boundary, but its accuracy depends on fixing the manifest problem in §3. It currently promises:

> “Every file of the release package is listed with its digest in `P3_paper/DIGESTS.txt`.”

That statement cannot literally include `DIGESTS.txt` itself: the file cannot contain its own final digest without a self-reference problem. The plan also says `SHA256SUMS` contains the raw SHA-256 of every file in `P3_paper/`, which creates the same problem.

This is not a reason to remove the Appendix E release note. It is a reason to define exactly what the manifests cover before using the word “every.”

## 6. Size — **CORRECT**

About 200 MB of added outputs in a repository growing from about 24 MB to about 230 MB is acceptable for this kind of certificate-backed release.

The largest listed file, 49,083,252 bytes, is below GitHub's 50 MB warning threshold and its 100 MB individual-file limit. The package is not unusually large for a repository whose purpose includes preserving reproducible computational records.

I would **not** remove the Stage 3/4 output ZIPs merely to reduce repository size. Those outputs are part of the evidence trail and are useful for reproducing and auditing the reported results.

If size becomes a practical problem later, a separate archival strategy could be considered, but it would need to preserve stable identifiers, checksums, and clear retrieval instructions. Moving outputs out of the repository without such a strategy would weaken reproducibility.

## 7. Checks before push — **DEFECT**

The checks are a good start, but the manifest checks need a precise rule.

The plan currently specifies:

- `SHA256SUMS` contains every file in `P3_paper/`;
- `DIGESTS.txt` contains every file in `P3_paper/`;
- `verify_clone.py` confirms every SHA256SUMS entry and that no file is unlisted.

As written, those requirements are not executable because the manifests cannot include their own final contents in their own digest lists. They also create a circular dependency if each manifest includes the other.

The plan needs to specify a non-circular manifest scope. For example:

- Both manifests list all **release payload files**, including the README, but exclude `SHA256SUMS` and `DIGESTS.txt` themselves.
- The README explicitly states that the two manifest files are excluded from their own coverage.
- The verification script checks that every payload file is listed exactly once and that no unexpected payload file is present.

Alternatively, one manifest can cover the other through a carefully defined one-way dependency, but the scope must be explicit and non-circular.

The other checks are appropriate. I would also ensure the final verification confirms the intended release folder structure and that the package's actual contents match the reviewed inventory, not just that its checksums pass.

## 8. Other defect — **CORRECT**

I found no additional release-plan defect.

The plan properly distinguishes the release plan from the later build, package review, owner push, DOI commit, and pointer updates. The order is sensible, and the plan does not authorize execution.

The paper's stated limits must remain intact in the release copy and README:

- C7 covers +r at 45 points and −r at 41 only.
- τ = ±1 is outside the admissible ray-chart domain.
- Higher-multiplicity points are observations only.
- Stage 3/4 owner reproduction was 264 of 265 files, not byte-identical.
- A1 v4 remains disclosed as missing; it must not be reconstructed.

---

# Verdict: **ACCEPT WITH CHANGES**

The repository, folder structure, DOI sequence, inventory rule, exclusions, package size, and release order are sound. The two manifest descriptions currently make an impossible self-referential requirement, and that must be corrected before this plan is accepted.

## Required changes

1. **Define the manifest coverage precisely.** Specify which files `SHA256SUMS` and `DIGESTS.txt` cover. Use a non-circular rule that excludes each manifest from its own digest coverage, or define a clear one-way dependency. Include the README and all other payload files.
2. **Align the Appendix E sentence and verification check with that scope.** If the manifests exclude themselves, change the release-note wording from “Every file of the release package” to an accurate description such as “Every release payload file is listed with its digest.” Update `verify_clone.py` checks accordingly.

No other changes are required for this plan review.

**This is approval conditional on those two corrections, not authorization to build the package, modify the repository, make a commit, or push a release.**