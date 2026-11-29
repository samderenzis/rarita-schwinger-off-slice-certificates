# GEN43 Track B — Stage B0 code release: RELEASE RECORD (DRAFT)

Date: 2026-11-28 21:50 (supersedes the 21:35 draft; changes: O5R per proposed Addendum 2, see D-3)
Release folder: `GEN43_TRACKB_STAGE_B0_2026-11-28_2150`
Status: **DRAFT for owner code review (S9 hand-off). Not a results record.**
Built by: Claude (implementation). Review so far: AI only. Nothing here is human-verified.

## 1. Authorization

Owner (Sam DeRenzis), 2026-11-28 20:52, verbatim:

> I approve the final B0 implementation specification, SHA-256 798c54e7faa18d741540ebf9f04bdf42aae1ab85615300c4447d2bbc8aa4f358.
> I authorize B0 implementation (stages S1-S9) under that specification.

**Not authorized, and not done:** the formal evidence run (S10); registered certificate generation; formal
negative-control, planted-bug or mutation campaigns; commits, pushes, uploads, releases or publication.

Governing documents (copies in `b0_docs/`):

| Document | SHA-256 |
|---|---|
| `GEN43_B0_PREREGISTRATION_v2_2026-11-27_2230.md` | `f777f7a1bb79e312980f01d95a146a69857a53fe673ad2d8a44195b3cdc253c1` |
| `GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_2000.md` (approved; OQ-1 = Option A) | `38a84e0cf31c257a28708ca47b37d80046f8b88e5a39508dc7789e51fb4191e3` |
| `GEN43_B0_IMPLEMENTATION_PACKAGE_v5_2026-11-28_1915.md` | `ca147b3b12b5ae78463c00f1481f572c0b1b544eb916ce10a18719c1603e9ad0` |
| `GEN43_B0_IMPLEMENTATION_PACKAGE_v5_AMENDMENT_1_PROPOSED_2026-11-28_2030.md` (approved rev 4) | `1d92781de0e48d8765f384b56b0b759b9dbdce31d9c519bebba7089f26724f62` |
| `GEN43_B0_OWNER_DECISIONS_RECORD_2026-11-28_2130.md` | `6f3dd8a6906bed9e44076af787d938c3cd10148e267dd51bcc6eb33e9ffdec62` |
| `GEN43_B0_FINAL_IMPLEMENTATION_SPECIFICATION_2026-11-28_2135.md` (approved) | `798c54e7faa18d741540ebf9f04bdf42aae1ab85615300c4447d2bbc8aa4f358` |
| `GEN43_B0_PREREGISTRATION_v2_ADDENDUM_2_PROPOSED_2026-11-28_2145.md` (**PROPOSED, not yet approved**) | see `SHA256SUMS_B0.txt` and the hand-off message |

New in this hand-off (also in `b0_docs/`): the standalone C4 independent-checker specification
`GEN43_B0_C4_INDEPENDENT_CHECKER_SPECIFICATION_2026-11-28_2125.md` (an assembly, word for word, of v2 §7, v5 §9,
Addendum 1 and Amendment 1, with a header saying later parts govern) and this record.

## 2. What the release contains

The unchanged B6.6.1 tree (from `GEN43_TRACKB_STAGE_B_B6_6_1_2026-11-27_1825.zip`,
SHA-256 `7629505f…`), plus two new folders. No existing file was edited.

**No existing file changed (S1 and S9 checks).** All 1118 entries of the B6.6.1 `SHA256SUMS` match. In addition,
every one of the 1122 files in the B6.6.1 zip (the 1118 plus the zip's own `SHA256SUMS` files) is byte-identical
in the release. The only files not in the B6.6.1 zip are the 17 listed below. Root file `SHA256SUMS_B0.txt`
covers the whole release; the original `SHA256SUMS` is kept unchanged.

| New file | SHA-256 |
|---|---|
| `gen43_trackb_b0/__init__.py` | `41352c8a6576c4addae994050d656610979a4890c2f9e1c18d0df14bed501a16` |
| `gen43_trackb_b0/__main__.py` | `1fb112a6023474415198614ab8d060d203a4f7ce1c9a123e35e82a452bf16d3d` |
| `gen43_trackb_b0/checker.py` | `b2d8c33e286c0a5947f7e2cc3f967808395c3d08ac8c7b5882233e64edc261b9` |
| `gen43_trackb_b0/generate_b0.py` | `5a07518667dcc77590107c0d932d789d4a87693975613c2b935bf04c17a05ec6` |
| `gen43_trackb_b0/negative_b0.py` | `072552854b0aed3f037c4e6be209cfbf37f77e3187c0d9a5c80690d294f6a60e` |
| `gen43_trackb_b0/qitheta.py` | `c312b8024a12fdabe656a0bcd0b298cb004e858199ab6938f54b8bf4ee108335` |
| `gen43_trackb_b0/register.py` | `bcec44281b3d844b2838f4f071c3baac24fcff020c381957573d7b5aefcc0d4d` |
| `gen43_trackb_b0/run_b0.py` | `5c612f3591f95d81dcfbec8e14566c273790d35d3f42e4753c6efa27613abd20` |
| `gen43_trackb_b0/tests/__init__.py` (empty) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `gen43_trackb_b0/tests/test_stage_b0.py` | `669d72e43f7d7a918c6c5aedd92d8ba4259e5c292a633256a0191ed586dd1715` |
| `gen43_trackb_b0/tests/test_synthetic_b0.py` | `bd9118c83ef799abb7227da4bc3a8b768deca9f37bdaa179f865f67c2cd19aa8` |
| `gen43_trackb_b0/certificates/README.txt` (placeholder; no certificates shipped) | `f93b68a25a54fd5d8d3ad964ded3e137b2f2c14145a5579f01068a51e7dc7f37` |
| `tools_b0/b0_detS0_map.py` | `e4523460d475b74144fcd75de5aa8045fe94c12fb2de5c6003f72eb5a4cfaff9` |
| `tools_b0/b0_manifest.py` | `a320b50ee754dcd77f976ebd2e6807e68e29cafb82740416b6970a10134b5898` |
| `tools_b0/mutation_scan_b0.py` | `11f2896cd3938c9227319d73806a1c2be32bd40f1f95a516fdd6584a6bf7d627` |
| `tools_b0/planted_bug_check_b0.py` | `fb14e5d52fdb0cc076bc5bde7e31a14f4624f62e8f9595a2ea23f50c2b5d436b` |
| `tools_b0/run_planted_b0.py` | `6af3673ba85a6ee740e60f109c1f13ae00850120a9a5f3e08a6834a352938ec5` |

Package version `0.8.0-stageB-B0`; checker version `gen43-mv-b0/0.8.0`. B0 handlers are added in memory to the
unchanged `verifier.HANDLERS` (verifier.py `d4829a72…`, hash checked at registration).

## 3. Development work (OQ-7) — NON-EVIDENCE

Development and debugging runs were made in Claude's workspace **only to find and fix code faults**. They are not
results, they are not in this release, and they must not be quoted as results. All development scratch, including
every development certificate (about 520 JSON files), was deleted before hand-off. The formal run (S10) decides
everything.

## 4. Deviations from the approved specification (owner decision or acknowledgement needed)

**D-1 — Generator uses the standard library, not SymPy** (pre-reg 5.1; v5 compliance row 5.1). `generate_b0.py`
works in exact field arithmetic over Q(i)[θ]/(p), with inversion allowed (generator only), and imports the frozen
model `gen43_trackb/mv/g5.py`, which the checker also imports. Effect: the generator and the checker share the
model code. The checker never trusts the generator's numbers, since it rebuilds P, L, S, M and M⁻¹ itself. This
does reduce generator–checker independence, though: add `g5.py` to the C5 shared-dependency list. The C4
independent checker remains the planned remedy.

**D-2 — Mutation scan command 5 cannot run as written.** The unchanged `tools/mutation_scan.py` only mutates
`gen43_trackb/mv/<module>.py` and only runs the Stage A/B detectors, so
`--modules gen43_trackb_b0.checker,gen43_trackb_b0.qitheta` fails. New `tools_b0/mutation_scan_b0.py` imports the
frozen tool's own mutation operators (`sites`, `apply`; unchanged) and applies them to `checker.py` and
`qitheta.py` (440 mutants). Its detector is the B7 detector: the synthetic tests, plus verifying a fixed set of
certificates against the unmutated baseline. Proposed replacement command:
`py -3.14 tools_b0\mutation_scan_b0.py --zip <zip> --owner-zip-digest <digest> --out mutation_scan_b0`.

**D-3 — Pre-registered control O5 is NOT constructible; replaced by O5R (owner chose option (b)).** At all four
registered points the isolating interval has width 10⁻¹² and the enclosure of Re d₀ on it already excludes 0, so no
admissible sub-interval gives an undecidable enclosure. Proposed Addendum 2
(`GEN43_B0_PREREGISTRATION_v2_ADDENDUM_2_PROPOSED_2026-11-28_2145.md`) replaces O5 by **O5R**: the d₀ nonzero proof
is given on the half of I that does not contain θ\*; expected INCONCLUSIVE [NONZERO-d0]. O5R tests a neighbouring
property, not O5's; O5's own property stays covered only by the SYNTHETIC tests `T_O5_SYNTHETIC` and `T-REFINE`.
The O5 attempt is still made and reported each run. Code: `negative_b0.py` (`PRE_REGISTERED` now lists O5R;
new `_o5r`). **This code follows the proposed addendum and is valid only if the owner approves it.**

**D-4 — Planted-bug detection levels** (as planned in v5 §8 and Amendment 1, recorded here for review):
- B7-01 is tag-level only (F-8, OQ-6 default).
- B7-09, B7-16 and B7-21 are classed as EQUIVALENT on the registered data, with reasons in
  `planted_bug_check_b0.py`. B7-16 is equivalent because every registered p is irreducible, so f_θ = p.
- B7-18 and B7-19 are NOT APPLICABLE, because no D-report checker is built in B0.
- B7-02 needs two text edits to accept v = 0 (the per-entry test and the all-zero test); both are listed.

The harness never counts a survivor as caught. "COMPLETE_PASS" requires all 8 pre-registered mutants (B7-01 to
B7-08) to be caught and no unexplained survivor.

**D-5 — det S⁰ map input.** `b0_detS0_map.py` reads the B44 certificates written by the formal run. It reports
the real roots of det S⁰ in ε, and for each point the sign of det S⁰ and the distance to the nearest root. This is
context only, not a pass criterion (pre-reg 5.4).

## 5. What has NOT been done or verified

- No formal run, no registered certificate, no formal control, planted-bug or mutation campaign.
- No independent (C4) checker exists. The C4 file is a specification only.
- The 147-mutant frozen planted-bug run, the 328/98/147 regressions and the owner's reproduction are all for S10.
- Carried forward from the specification: U-1 to U-16 (notably runtime results U-3b and U-9; U-4 is now answered
  by D-3 as development information only).
- Passing tests do not establish mathematical correctness, and AI agreement is not human review.

## 6. Commands for S10 (only after a separate execution authorization)

Run from the release root on Windows with Python 3.14. `<zip>` is the owner's path to
`rarita-schwinger-off-slice_github_2026-11-25_2230.zip`, and `<digest>` is
`5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4`. Wrap each command as
`py -3.14 tools_b0\b0_manifest.py --watch <its out folder> -- <command>`.

1. **Regression:** `py -3.14 -m gen43_trackb stageb --zip <zip> --owner-zip-digest <digest> --out outB`
2. **B0:** `py -3.14 -m gen43_trackb_b0 run --zip <zip> --owner-zip-digest <digest> --out outB0`
3. **Tests:**
   - `py -3.14 -m unittest discover -s gen43_trackb\tests -t .`
   - `set GEN43_B0_ZIP=<zip>` and `set GEN43_B0_DIGEST=<digest>`, then
     `py -3.14 -m unittest discover -s gen43_trackb_b0\tests -t .`
4. **Planted bugs:** `py -3.14 tools_b0\run_planted_b0.py --zip <zip> --owner-zip-digest <digest> --out b0_planted_out`
5. **Mutation scan (D-2, Addendum 2 §4):**
   `py -3.14 tools_b0\mutation_scan_b0.py --zip <zip> --owner-zip-digest <digest> --out mutation_scan_b0`
6. **det S⁰ map (report only):**
   `py -3.14 tools_b0\b0_detS0_map.py outB0\deterministic\certificates_b0 --out b0_detS0_map.json`
7. **C4 checker:** not yet written; it needs its own authorization.

Expected per the approved criteria, stated before the run: (1) the 328 verdicts unchanged; (2) B0 CHECKS ALL PASS, with O5R
INCONCLUSIVE [NONZERO-d0] and O5 reported as not constructible; (4) the frozen runner COMPLETE_PASS 147/147, and B7 COMPLETE_PASS.
These are expectations, not results.

## 7. Authorization status for S10

The owner answered on 2026-11-28 21:22: S10 is authorized **once the owner approves Addendum 2 by its SHA-256**.
Until then, S10 is not authorized. D-1 and D-2 were approved by the owner at 21:22 and are recorded in Addendum 2 §4.

## 8. Statement

Claude built this release. Claude did not commit, push, upload or publish anything; the owner updates GitHub by
hand. Phase 2.1 files were not touched, and the flooring PDF was not used. The private answer key is not in this
release.
