# GEN43 Paper 3, release step 2: canonical-content digests (record for review)

- **Written:** 2026-12-10 by Claude (builder). Owner go-ahead 2026-12-10 18:40 CT ("go"). Review is AI only.
- **Status:** for ChatGPT review, then the owner's acceptance. Approval of this step authorises no later step.
- **Limit (text acceptance, GEN43_P3_PAPER3_TEXT_ACCEPTANCE_2026-12-10_1854.md):** only the [Draft note] items and the
  release details they name may change; anything else goes back to the owner and ChatGPT.

## 1. Files

| File | What | SHA-256 |
|---|---|---|
| GEN43_P3_PAPER3_DRAFT_V0_8_2026-12-10_2055.md | draft v0.8 | `54e529b9a252341af5b3286fccbbe510065323e02ba346e69ef63db83b60fa51` |
| GEN43_P3_PAPER3_DRAFT_V0_8_DIFF_FROM_V0_7_2026-12-10_2055.txt | complete diff from the accepted v0.7 (8055446a…d5b4) | |
| GEN43_P3_CANON_DIGEST_V1_0_2026-12-10_2045.py | read-only tool that prints gen43-canon/1 (JSON) and gen43-canon-text/1 (other files) digests; standard library; built-in self-test | `f5020530840147be49425adfaabece4f89a8efd10fcd5b15bd640b2542d47f6e` |
| GEN43_P3_STAGE_34_A1_V4_MISSING_RECORD_NOTE_2026-12-10_2050.md | disclosure that A1 v4 is not in the archive (owner agreed 18:48 CT) | |

## 2. What changed (the diff is the authority)

1. **Appendix A** (its [Draft note] named both release details: the witness-check script and canonical digests):
   - the four raw-byte SHA-256 values → gen43-canon/1 digests, the five values pinned by the accepted witness-check
     script 1.2 (results record GEN43_P3_WITNESS_CHECK_RESULTS_RECORD_2026-12-10_2030.md, §3); the G4-d record's digest
     added to the m_Q = 2 row (it is a named source of that row); "(builder copy, LF)" removed;
   - the [Draft note] replaced by a definition of the digest and a statement of the witness check (script, scope,
     result, owner reproduction, AI-only review), plus a shorter [Draft note] on the release location;
   - **the row data cells are unchanged.** Check: witness-check 1.2 run against v0.8 renders all three rows and finds
     each verbatim (PAPER-W1, PAPER-W2, PAPER-NODE PASS); it reports FAIL only for its checks pinned to v0.7 (the
     paper's SHA-256 and the four raw SHA cells, and hence the baseline item). That is expected: 1.2 certifies the
     accepted text v0.7, and v0.8's Appendix A digests are exactly the digests 1.2 pins.
2. **Appendix E** (its [Draft note] named the record digests and "list every record"):
   - new rule gen43-canon-text/1 defined; every listed record given a digest. All Markdown records are stored with LF
     endings, so their digests equal the plain SHA-256 values v0.7 printed (660dcff8…, 5faac0e9…, 17c96e44…, 8ff994e2…
     unchanged). The owner re-run digests file is stored with Windows line endings: digest f64bf487…, raw a164b607….
   - rows split so that each record has its own digest; rows added for the text acceptance (with v0.7's digest), the
     witness-check script 1.2, its results record and its acceptance;
   - **A1 v4 row:** the file is not in the archive (see the missing-record note); the row cites the note and the filed
     predecessor A1 v3 instead of a digest;
   - the [Draft note] shortened to the remaining release detail.
3. **Header comment and title line:** v0.7 → v0.8, change list u–w.

Nothing else changed: §1–§10, Appendices B–D and the references are byte-identical to v0.7.

## 3. Found during step 2: Amendment A1 v4 is not in the archive

GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1915.md (ratified 2026-12-08 18:44 CT) and ChatGPT's round-3 review of A1
v3 are missing from BHMAP. The owner does not have them. They are **not** recreated. Details, the filed evidence and
the effect (none on results) are in GEN43_P3_STAGE_34_A1_V4_MISSING_RECORD_NOTE_2026-12-10_2050.md.

## 4. Proposed, NOT made (outside the step-2 limit; owner's decision, then ChatGPT)

Raw-byte hashes outside Appendices A and E:

| Where | Now | Proposal |
|---|---|---|
| §8, witness 1 | l5.json "SHA-256 45cbbeb6…6a76a6631e" | gen43-canon/1 `1325943e…4097a`, matching Appendix A |
| §9.2, erratum | gate.json "SHA-256 66a8f2aa… (builder copy)" | its gen43-canon/1 digest (to be computed from the run-1 outputs) |
| §9.2, erratum | run-1 record "SHA-256 816cd4ec…" | no value change needed (LF; digest = SHA-256); relabel only |
| Appendix C, intro | run-2 record "SHA-256 8ff994e2…" | no value change needed; relabel only |

Only §8 and the gate.json value would change a number. Leaving all four as raw SHA-256 is also correct as written
(they are labelled SHA-256, and builder copy where relevant).

## 5. Reproduction on the owner's PC

The owner runs GEN43_P3_CANON_DIGEST_V1_0 on his own BHMAP copies of every file in Appendices A and E; every printed
digest must equal v0.8. That run is the step-2 owner check.
