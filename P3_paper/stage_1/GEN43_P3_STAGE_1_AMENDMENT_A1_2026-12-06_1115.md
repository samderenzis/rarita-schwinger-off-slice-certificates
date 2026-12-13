# GEN43 Paper 3, Stage 1: Amendment A-1 to pre-registration v4 (plant hosts F2 and F4)

Drafted 2026-12-06 11:05 CT by Claude, in response to ChatGPT's run-9 review (required change 3); revised 11:10 CT with
ChatGPT's two clarifications (A: truth-file precedence; B: the exact F2 mutation). Status: **checked by ChatGPT (ACCEPT)
and ratified by the owner, 2026-12-06 11:03 CT. It applies to run 10 onward.**

## What changes

The plant table of pre-registration v4 (section on rung 5) lists two plants with host family 4a:

| Plant | Defect | Host in v4 | Host after A-1 | Required catcher (unchanged) |
|---|---|---|---|---|
| F2 | one true candidate factor deleted from the engine's output | 4a | **4e** (delete the candidate factor τ corresponding to the double crossing at (θ, τ) = (0, 0)) | T5b (independent generation check), which must reject the deletion before any apparently valid result is issued (R11) |
| F4 | one exact settlement coefficient altered | 4a | **4c** (alter one coefficient of the settlement certificate for 2τ² − 1) | T5a re-verification |

Nothing else changes: not the defects, the required catchers, the pass rule ("caught by the required part"), the other
plants, the truth file, or any other rung.

**Precedence (clarification A).** For runs from 10 onward, A-1 is authoritative for the F2 and F4 host assignments.
The original host entries in the unchanged truth file are superseded by this amendment. All mathematical truth data
and other plant definitions remain unchanged. This is auditable: the driver takes the rung-5 hosts from its table
`RUNG5_SUB` in `gen43_ladder.py` (F2 on 4e, F4 on 4c), and that file's SHA-256 is recorded in run 10's start and end
manifests. Run 10's record will quote the table and the manifest entry.

## Why

Family 4a has no candidate factor. A plant that deletes or alters a candidate or a settlement certificate therefore
has nothing to act on there, and in run 2 both F2 and F4 were NOT TESTABLE. 4e and 4c are the ladder families
that have the needed objects: 4e has a candidate τ at its double crossing, and 4c has a settlement certificate for
2τ² − 1.

## What this does not change about the past

Runs 3 to 9 used the new hosts under D-1-14, before any ChatGPT check of the change. That remains a protocol
deviation and stays in the deviation log as such. Those runs' rung-5 results are **not** counted as compliant with
the pre-registration. Only a run made after A-1 has been checked and ratified counts.

## The confirming run

After the ChatGPT check and the owner's ratification:
- **Run 10.** A full run with runner 1.7.0, with no change to the engine code (code hash 5e00712c…dc52f). The only
  changes are documentation: this amendment, and the wording corrections required by the run-9 review.
- **Rung 5.** F2 on 4e and F4 on 4c, each must be caught by its required part, as in v4.
- **Then as usual:** the owner re-runs run 10 and matches the digests, ChatGPT reviews run 10's record, and the owner
  accepts.

## Ratification

- ChatGPT check of A-1: 2026-12-06, ACCEPT WITH CLARIFICATIONS; after clarifications A and B, 2026-12-06, ACCEPT (no
  further amendments required). Audit point carried to run 10: quote `RUNG5_SUB` and its manifest SHA-256 in the record.
- Owner ratification, prospective, for run 10 onward: "I ratify A-1 for run 10 onward." (Sam DeRenzis, 2026-12-06
  11:03 CT)
