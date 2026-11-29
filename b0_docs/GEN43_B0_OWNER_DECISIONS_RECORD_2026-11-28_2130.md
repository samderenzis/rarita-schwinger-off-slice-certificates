GEN43 B0 - OWNER DECISIONS RECORD (2026-11-28 21:30)

Recorded by: Claude (implementer), from the owner's chat message.
Owner: Sam DeRenzis.

1. THE OWNER'S MESSAGE (verbatim, 2026-11-28 20:50 America/Chicago)
    "I approve them all, lets get moving"

2. WHAT IT APPROVES
The message answers the four-line decision block Claude presented in the same
conversation (most recently in its 20:46 and 20:49 messages). That block, which
the owner approved in full, reads:

  I approve Addendum 1 as written, SHA-256 38a84e0cf31c257a28708ca47b37d80046f8b88e5a39508dc7789e51fb4191e3.
  I approve v5 Amendment 1 as written, SHA-256 1d92781de0e48d8765f384b56b0b759b9dbdce31d9c519bebba7089f26724f62 (effective only together with Addendum 1).
  OQ-2 to OQ-6: I accept the stated defaults.
  OQ-7: Claude may run development and debugging tests during implementation solely to diagnose and correct code. All such runs must be labelled NON-EVIDENCE and kept separate from the formal execution record. They must not be represented as preregistered results, acceptance results, formal execution results, or certificate-generation evidence. This permission does not authorize formal B0 execution, registered evidence runs, negative-control campaigns, planted-bug campaigns, mutation scans, or certificate generation.

3. RESULTING STATUS
  Decision 1  Addendum 1, rev. 2 (38a84e0c...91e3) ........ APPROVED
              -> OQ-1 RESOLVED: Option A, Bnum := d0 P = M^{-1} Bnum_code
  Decision 2  v5 Amendment 1, rev. 4 (1d92781d...4f62) .... APPROVED, EFFECTIVE
              (Decision 1 is approved, so its condition is met)
  Decision 3  OQ-2 .. OQ-7 .................................. RESOLVED:
                OQ-2 supplementary controls run and reported, not acceptance criteria
                OQ-3 SS-6 not included
                OQ-4 B45 pi'-invariance at all 4 points
                OQ-5 fallback batch driver only if runtime registration fails at
                     build; then stop and prepare an addendum first
                OQ-6 B7-01 tag-level detection accepted, reported as tag-level
                OQ-7 development tests permitted as NON-EVIDENCE (wording above)
  Decision 4  Final implementation specification ........... PENDING (prepared:
              GEN43_B0_FINAL_IMPLEMENTATION_SPECIFICATION_2026-11-28_2135.md)
  Decision 5  Implementation authorization ................. NOT GRANTED
  Decision 6  Execution, certificate generation, controls, planted bugs,
              mutation scans, release, publication ......... NOT GRANTED
  "Lets get moving" is read as a request to proceed to the next step (the final
  specification), not as authorization to implement or execute.

4. HASH CHECKS COMPLETED 2026-11-28 (source-authentication categories)
  Category B - owner's copies (owner's PC, Get-FileHash, output pasted in chat):
    GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_2000.md                  MATCH
    GEN43_B0_IMPLEMENTATION_PACKAGE_v5_AMENDMENT_1_PROPOSED_2026-11-28_2030.md MATCH
    GEN43_B0_PREREGISTRATION_v2_2026-11-27_2230.md                             MATCH
    GEN43_B0_IMPLEMENTATION_PACKAGE_v5_2026-11-28_1915.md                      MATCH
    (the four above from the owner's unpacked copy of
     GEN43_B0_PLANNING_2026-11-28_2125.zip, d3e0af33...2426, itself MATCH)
    rarita-schwinger-off-slice_github_2026-11-25_2230.zip (5d92969c...62d4)    MATCH
    rs_model.py inside it (76cdd39e6b7ef4cb71390e6b0303e6e008b55f0f206a1c39de3e3bd2ca2310aa) MATCH
    GEN43_TRACKB_STAGE_B_B6_6_1_2026-11-27_1825.zip (7629505f...dbae)          MATCH
    certificates snapshot rarita-schwinger-off-slice-certificates_github_2026-11-27_2200.zip
      (9a71f1d6...b23f); inside it: verifier.py, g5.py, g5_claims.py,
      g5_model.py, G5-B00, B03, B09, B15, and the four B36 certificates        12 of 12 MATCH
    BHMAP full verify with bhmap_sort 1.8.0: RESULT PASS (118 files)
  Category B - hosted sources (Claude, read-only clones of the public GitHub repos):
    rarita-schwinger-off-slice-certificates @ main (0492e1c) and @ tag B6.6.1
      (463b431): the same 12 files                                            12 of 12 MATCH each
    rarita-schwinger-off-slice @ tag frozen-2026-11-25 (a3ef936):
      scripts/rs_model.py                                                     MATCH
    rarita-schwinger-well-posedness @ tag v1.0.11 (fc5ed44): paper/main.pdf
      41522f91...e3f3, equal to that tag's SHA256SUMS line                    MATCH
    release B6.6.1 asset rarita-schwinger-off-slice_github_2026-11-25_2230.zip
      (direct download)                                                       MATCH 5d92969c...62d4
  Not checked / not applicable:
    Zenodo v1.0.11 record (lists MD5 only) ................ skipped
    B6.6.1 package zip on GitHub (not a release asset) .... n/a; owner copy MATCH
    Recorded verdicts (G5-B00, 328 / 98 / 147 baselines) .. not re-run; re-run in
                                                            the build's regression step
