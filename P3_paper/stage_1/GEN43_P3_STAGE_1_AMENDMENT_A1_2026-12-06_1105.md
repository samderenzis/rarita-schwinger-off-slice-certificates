# GEN43 Paper 3, Stage 1: Amendment A-1 to pre-registration v4 (plant hosts F2 and F4)

Drafted 2026-12-06 11:05 CT by Claude, in response to ChatGPT's run-9 review (required change 3). Status: **draft,
for ChatGPT check and then owner ratification. It applies only to runs made after both.**

## What changes

The plant table of pre-registration v4 (section on rung 5) lists two plants with host family 4a:

| Plant | Defect | Host in v4 | Host after A-1 | Required catcher (unchanged) |
|---|---|---|---|---|
| F2 | one true candidate factor deleted from the engine's output | 4a | **4e** (delete the candidate τ of the double crossing) | T5b (independent generation check) |
| F4 | one exact settlement coefficient altered | 4a | **4c** (alter one coefficient of the settlement certificate for 2τ² − 1) | T5a re-verification |

Nothing else changes: not the defects, the required catchers, the pass rule ("caught by the required part"), the other
plants, the truth file, or any other rung.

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

- ChatGPT check of A-1: ______ (date, verdict)
- Owner ratification, prospective, for run 10 onward: ______ (Sam, date and time)
