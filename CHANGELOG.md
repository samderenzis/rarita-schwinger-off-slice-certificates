# Changelog

## After release P3 (2026-12-15): rxiVerse identifier added (documentation only)
- Paper 3 is posted on rxiVerse as 2612.0022 (version 1), the same PDF as `P3_paper/paper/`. README: the Paper 3
  (release P3) section and the Citation section give the identifier. CITATION.cff: a reference for Paper 3 added. No
  other file changed; `P3_paper/` is unchanged.

## After release P3 (2026-12-12): DOI added (documentation only)
- Zenodo archived release P3: version DOI 10.5281/zenodo.25140919; the concept DOI 10.5281/zenodo.24645483 is unchanged and now resolves to P3. README: the Citation section gives the P3 DOI. CITATION.cff: the P3 DOI added to identifiers. No other file changed.

## Release P3 (package 0.13.0-P3), 2026-12-12: Paper 3 (new folder, plus documentation and metadata updates)
- New: `P3_paper/`: Paper 3, *Certified Jordan classification at sampled light-cone crossings in a fixed-background,
  Pauli-coupled charged Rarita–Schwinger model*, release copy version 1.0 (Markdown, the source of record, and PDF),
  with Plan v5.2, stages R, 0, 1, 2 and 3/4, the witness check, the paper's drafts and reviews and the release records
  (393 payload files; the plan and inventory accepted as release step 3). Two manifests, `P3_paper/SHA256SUMS` and
  `P3_paper/DIGESTS.txt`, list every payload file (not themselves). Amendment A1 v4 of Stage 3/4 is not in the project
  archive (disclosed in `P3_paper/stage_34/`).
- README: release badge P3; one results row; a Paper 3 (release P3) section; a layout row; the Citation section.
  CITATION.cff: version 0.13.0-P3, date and one abstract sentence.
- No certificate, verifier, earlier P3 record, test or reference output changed. `SHA256SUMS.txt` regenerated.

## After release P3-S2 (2026-12-03): DOI added (documentation only)
- Zenodo archived release P3-S2: version DOI 10.5281/zenodo.24771166; the concept DOI 10.5281/zenodo.24645483 is unchanged and now resolves to P3-S2. README: the Citation section gives the P3-S2 DOI. CITATION.cff: the P3-S2 DOI added to identifiers. No other file changed.

## Release P3-S2 (package 0.12.0-P3S2), 2026-12-03: Paper 3, stage S2 and the interpretive note (new stage files, plus documentation and metadata updates)
- New: `P3_phase1/S2_mass_and_b2/`: stage S2 (other values of b₂ and the mass), with pre-registration v7, owner
  acceptance, results record v1.4, the deviation log (C-1–C-5, D-S2-1–D-S2-17; amendment A-S2-1), the two fix
  documents after attempt 1, gen43-s2 1.0.0 (code hash `a69bb126…2f45`) with its fix and controller tests, reference
  outputs, attempt 1 (sandbox paths redacted), the fix-test results, the post-run b₂ = 1 diagnostic, the owner re-run
  record (paths redacted) and ChatGPT's results-review round-6 reply. S2 GRID DIGEST `f905bb49…35e8` from the builder
  run (documented in results record v1.4); the owner's later re-run, documented separately in `owner_runs/`, gave the
  same digest. The other ChatGPT replies to S2 were not kept in the project archive; this is stated in
  the folder's README.
- New: `P3_phase1/Jordan_structure_note/`: the interpretive clarification of the Jordan structure (C26, S1, S2),
  version 6, its acceptance record and every ChatGPT and Perplexity reply (rounds 1–6). It changes no result, label or
  scope.
- New: `P3_phase1/C26/README.md` and `P3_phase1/S1_sweep/README.md`: pointers to the note (and, for C26, to the
  EXACT-GEN label set by Addendum A). The frozen C26 and S1 records are unchanged.
- README and `P3_phase1/README.md`: S2 results rows and paragraph, the note, digests, re-run command, layout, open
  items; the L3 coupling row is called u (the proof file calls it c), because c also names the S3 coefficient.
  Release badge P3-S2. CITATION.cff: version 0.12.0-P3S2, date and one abstract sentence. `.gitignore`: `/out_s2/`.
- No certificate, verifier, earlier P3 record, test or reference output changed. `SHA256SUMS.txt` and
  `P3_phase1/SHA256SUMS` regenerated.

## After release P3-S3 (2026-12-02): DOI added (documentation only)
- Zenodo archived release P3-S3: version DOI 10.5281/zenodo.24766372; the concept DOI 10.5281/zenodo.24645483 is unchanged and now resolves to P3-S3. README: the Citation section gives the P3-S3 DOI. CITATION.cff: the P3-S3 DOI added to identifiers. No other file changed.

## Release P3-S3 (package 0.11.0-P3S3), 2026-12-02: Paper 3, stage S3 (new files only)
Release preparation (documentation only): CITATION.cff version 0.11.0-P3S3, date and one abstract sentence; README release badge. The contents below were added in commit cf9786a; nothing else changed.

- New: `P3_phase1/S3_coupling_c/`: stage S3 (the Pauli structure coefficient c), with pre-registration v9, owner
  acceptance, results record v1.3, the revised deviation log (D-S3-1–D-S3-7, post-hoc amendment A-1), gen43-s3 1.0.0
  (code hash `aa417161…1c11`), reference outputs, the two builder STOP records of the first attempt, the post-run
  checker audit A-S3-1, the owner's console log (paths redacted) and every ChatGPT reply. S3 GRID DIGEST
  `f0be3085…96dc` (build machine and owner PC identical).
- README and `P3_phase1/README.md`: S3 results row, summary paragraph, digests, re-run command, layout.
  `.gitignore`: `/out_s3/`.
- No certificate, verifier, earlier P3 file, test or reference output changed. `SHA256SUMS.txt` and
  `P3_phase1/SHA256SUMS` regenerated.

## After release P3-S1 (2026-12-01): DOI added (documentation only)
- Zenodo archived release P3-S1: version DOI 10.5281/zenodo.24732872; the concept DOI 10.5281/zenodo.24645483 is unchanged and now resolves to P3-S1. README: the Citation section gives the P3-S1 DOI. CITATION.cff: the P3-S1 DOI added to identifiers. No other file changed.

## Release P3-S1 (package 0.10.0-P3S1), 2026-12-01: Paper 3, Phase 1 (new files only)
Release preparation (documentation only): CITATION.cff version 0.10.0-P3S1, date and one abstract sentence; README release badge. The contents below were added in commit 1e0de81; nothing else changed.

No certificate, verifier, B0 or B1 file, test or reference output changed; every earlier hash in `SHA256SUMS.txt` is unchanged except README.md, CHANGELOG.md and .gitignore.
- New: `P3_phase1/` with two pre-registered computations, each with its pre-registration, results record, runner, reference outputs, the owner's console log (paths redacted) and every ChatGPT/Perplexity reply:
  - `C26/`: the Jordan structure on the whole crossing curve at the witness coupling (L3/L3b proofs, grid of 127 points, L5 exact elimination with an independent SymPy checker and an independent candidate generation). Runner 1.3.0.
  - `S1_sweep/`: the same analysis at 37 pre-fixed couplings, with the five documented code changes D-S1–D-S5 and a post-hoc divisibility audit. gen43-sweep 1.0.0, GRID DIGEST `0ee5305c…2a54`.
- README: a Paper 3 section, one results row, the triple-crossing comparison row (the J₃ type is now checked), the C26 open item, and the layout. `.gitignore`: the two runners' default output folders.
- `SHA256SUMS.txt` regenerated.

## After release B1 (2026-11-30): second paper added (documentation only)
- New folder `paper_persistence_note_v1_0/`: the second paper, version 1.0, as posted on rxiVerse 2612.0001 v1 (PDF byte-identical, SHA-256 87901eac...22dfec), its LaTeX source, the 0.8-to-1.0 edit record, Claude's check of the live B1 record, a README and SHA256SUMS. README: links to the paper (opening section, B1 section, Layout, Citation). CITATION.cff: the paper added under references. No code, certificate or check changed.

## After release B1 (2026-11-30): DOI added (documentation only)
- Zenodo archived release B1: version DOI 10.5281/zenodo.24703483; the concept DOI 10.5281/zenodo.24645483 is unchanged and now resolves to B1. README: the Citation section gives the B1 DOI. CITATION.cff: the B1 DOI added to identifiers. No other file changed.

## Release B1 (package 0.9.0-B1), 2026-11-30: exploratory checks and notes, new files only
No certificate, verifier, B0 code, test or reference output changed; every pre-B1 hash in `SHA256SUMS.txt` is unchanged.
- New: `B1_persistence_checks/` (C1, C2, C3, C5, C6, C7), `B1_h11_and_limits/` (C4, H11-LINK, C8–C16) and
  `B1_constraint_cone/` (C17–C25, C23b, C23c), all exploratory (Claude-written; SymPy or standard library).
- New: `notes_B1_2026-11-29/`: correction note on the hypothesis status, persistence drafts, reduction-independence lemma
  draft, the ChatGPT review rounds and Claude's responses (rounds 5–16), the constraint-cone and factorisation-theorem
  reports, the line-by-line proof of C23, source excerpts, literature notes, the timestamp erratum and the
  constraint-cone tangency erratum.
- New: `reference_outputs/owner_run_B1_2026-11-29/`: the owner's runs of C1–C3, C5–C7, C9–C11 and C4–C25 (user name redacted).
- README: B1 section, release badge, open items, layout. CITATION.cff: version, date, abstract, rxiVerse reference.
- `SHA256SUMS.txt` regenerated.

## After release B0 (2026-11-29): DOI added (documentation only)
- Zenodo archived release B0: version DOI 10.5281/zenodo.24645484; concept DOI (all versions) 10.5281/zenodo.24645483. README: DOI badge, a Citation section, and the frozen bundle is now also attached to release B0. CITATION.cff: both DOIs. Release B6.6.1 predates the Zenodo archive and has no DOI.

## Release B0 (package 0.8.0-stageB-B0), 2026-11-29: documentation and one exploratory audit
No certificate, verifier, B0 code, test or reference output changed.
- New: `GEN43_THM44_HYPOTHESIS_STATUS_2026-11-29_0100.md`, the current status of the Theorem 4.4 hypotheses at the four B36 points. It updates, without editing, the table of 2026-11-27. Status of the extension: still HYP; every point-specific and machine-checkable hypothesis is now covered (H2, H4, H11 with q free; H3, H12 by Stage B0); the analytic hypotheses (notably H8) and the theorem's proof are not machine-checked.
- New: `B0_audit_h11_symbolic/` (exploratory, Claude-run): the paper's CHECK 5 with q free and a fully symbolic covector, and at τ = 9/100, 1/20, 1/10. All pass (cancel test). The 2026-11-27 audit had checked τ = 11/100 only.
- New: `reference_outputs/owner_run_B0_2026-11-28/README.md`: which published files are unchanged, which manifests were redacted (their hashes therefore differ from the results record), what was omitted, and the approval of Addendum 2.
- README: release badge B0; the Theorem 4.4 row now states what is covered; the B0 row states that the multiplicity is at π′ = 1/2; B0 cross-checks; links to the hypothesis table and status note; open items and layout updated.
- CITATION.cff: version, date and abstract.

## Stage B0 (package 0.8.0-stageB-B0), 2026-11-29: new files only
No B6.6.1 file, certificate, test or reference output changed. The files listed in `SHA256SUMS` are unchanged.
- New: `gen43_trackb_b0/` and `tools_b0/`, from the Stage B0 code release `GEN43_TRACKB_STAGE_B0_2026-11-28_2150.zip` (SHA-256 `3067b8a6c7e18cc9c92f9d0851d15192f487baaa2f8b6f20738d935d149a5b60`).
- New: `b0_docs/` with the B0 pre-registration v2, Addenda 1 and 2, Amendment 1, the owner decisions record, the final implementation specification, the C4 independent-checker specification, the release record and the results record.
- New: `reference_outputs/owner_run_B0_2026-11-28/` with the owner's S10 run: the 28 B0 certificates, 22 controls, the B0 report, the planted-bug, mutation-scan and det S⁰ map results, and the run manifests (personal paths redacted). The 378 per-claim verdict files are not included; re-running B0 recreates them, and their list hashes to `663576d5…3507`.
- README: Stage B0 section, results row, layout rows and open items. `.gitignore`: B0 output folders.

## Unreleased (2026-11-27): documentation only
No code, certificate, test or reference output changed. The B6.6.1 package files listed in `SHA256SUMS` are unchanged.
- New: `GEN43_STAGE_B_ERRATUM_WITNESS_COVECTOR_2026-11-27_2130.md`. Two documents wrote the paper's witness covector as (99/20, 0, 1, 0) at τ = 9/11; the correct value is (20/99, 0, 1, 0) at τ = 1/10. The code and certificates always used the correct value. The two documents are kept unedited.
- README and CITATION.cff now name Claude (Anthropic) as the AI that built this repository, with a "Who did what" note in the README (owner, builder, independent reviewers). The open items no longer list human expert review as planned work; the README states that review is AI-only (ChatGPT, Perplexity) and that none is planned.
- CITATION.cff: the reference to rarita-schwinger-well-posedness gave version 1.0.11 with 10.5281/zenodo.24413648, which is the DOI of release v1.0.0; it now gives 10.5281/zenodo.24446736, the DOI of v1.0.11.
- README: new section "How this connects to the other repositories" (common conventions; what is re-derived from the paper and the off-slice repository, and what is new); the History bullet and the Layout table mention the erratum.

## B6.6.1 (package 0.7.8-stageB-B6.6.1), 2026-11-27: first public release

- First upload to this repository. Content is the B6.6.1 package (`GEN43_TRACKB_STAGE_B_B6_6_1_2026-11-27_1825.zip`, SHA-256 `7629505fdd64ebf47ed1c9439b2b8e6aa930079e896dc4caa726e191b841dbae`), unchanged.
- Added for GitHub: `README.md`, `LICENSE`, `CITATION.cff`, `CHANGELOG.md`, `.gitignore`, `SHA256SUMS.txt`, `RELEASE_RECORD_B6_6_1_GITHUB_2026-11-27_2045.md`, and the owner's B6.6.1 run results in `reference_outputs/owner_run_B6_6_1_2026-11-27/` (personal paths redacted).
- History of the work before this release (B1 to B6.6) is in the `GEN43_STAGE_B_*` reports and addenda.
