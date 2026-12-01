# Changelog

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
