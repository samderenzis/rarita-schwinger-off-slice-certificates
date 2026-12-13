# ChatGPT check of Amendment A-1, first round (received 2026-12-06 11:02 CT; verbatim as pasted by the owner)

Worked for 46s

### Referee check — Amendment A-1 to pre-registration v4

My preliminary verdict is ACCEPT WITH MINOR CLARIFICATIONS.

A-1 addresses the procedural problem identified in my run-9 review without attempting to rewrite history.

Its strongest feature is the explicit separation between:

* Runs 3–9, which used the changed hosts without prior approval and remain protocol deviations.

* Run 10, which will use the amended host assignments only after prospective approval.

That is the correct approach. The amendment does not attempt to retroactively legitimize the earlier runs.

The proposed changes also appear narrowly scoped: only two host assignments change, while the defects, catchers and pass rule remain unchanged.

### 1\. Verification against pre-registration v4

I checked the actual rung-5 table and D-1-14 in the supplied run-9 documents.

Both host changes are justified.

| Plant | Original host | New host | Assessment |
| ----- | ------------- | -------- | ---------- |
| F2    | 4a            | 4e       | Correct    |
| F4    | 4a            | 4c       | Correct    |

F2: The pre-registration requires T5b to independently regenerate candidate polynomials and catch deleted candidates. Family 4e supplies the double crossing at (0,0), giving F2 an actual candidate to delete.

F4: The pre-registration requires T5a to reverify an exact settlement certificate. Family 4c supplies the algebraic settlement involving . This gives F4 an actual certificate to corrupt.

The original hosts in 4a cannot exercise these defects because the required objects do not exist there.

The required catchers remain appropriate. Neither defect has been weakened.

### 2\. Two clarifications required before ratification

These are documentation requirements, not objections to the mathematical rationale.

A. Resolve the unchanged truth-file reference.

D-1-14 explicitly says the truth file still contains the original host assignments.

A-1 says the truth file remains unchanged.

That is acceptable only if the run-10 driver unambiguously obtains the effective host assignments from the amended pre-registration rather than silently following the stale truth-file plant table.

Please add:

> For runs from 10 onward, A-1 is authoritative for the F2 and F4 host assignments. The original host entries in the unchanged truth file are superseded by this amendment. All mathematical truth data and other plant definitions remain unchanged.

The run-10 manifest should make this precedence auditable.

B. Make the F2 mutation precise.

I recommend changing:

> delete the candidate τ of the double crossing

to:

> Delete the candidate factor τ corresponding to the double crossing at (θ, τ) = (0, 0).

This preserves the distinction between deleting a candidate factor and deleting an individual reported point.

The required T5b catcher must reject the deletion before any apparently valid result is issued, consistent with R11.

### 3\. Run 10

Approved in principle

The proposed confirming run is appropriate.

I agree with these conditions:

* Runner 1.7.0 remains unchanged.

* Code hash remains `5e00712c…dc52f`.

* The entire validation ladder is rerun.

* F2 is planted on 4e and must be caught by T5b.

* F4 is planted on 4c and must be caught by T5a.

* The owner's independent rerun must match the digests and per-case results.

* ChatGPT reviews the resulting run-10 record.

* The owner formally accepts Stage 1.

Importantly, the run-10 results must stand on their own. They must not rely on the earlier non-compliant runs 3–9 to satisfy the amended rung-5 requirements.

### 4\. Formal amendment decision

### ACCEPT WITH CLARIFICATIONS

ChatGPT check of A-1

Prospective approval

* F2 → 4e: Approved.

* F4 → 4c: Approved.

* Required catchers unchanged: Approved.

* Pass rule unchanged: Approved.

* Historical deviations preserved: Approved.

* Run 10 proposal: Approved.

Two documentation clarifications: truth-file precedence and precise F2 mutation wording.

Suggested ratification entry

ChatGPT check of A-1: 2026-12-06 — ACCEPT WITH CLARIFICATIONS

Owner ratification: Pending Sam's confirmation.

My recommendation: Make those two small edits, then present A-1 for your ratification. No further mathematical review of the host changes is necessary.

One final distinction: this approves the amendment prospectively. It does not close Stage 1, certify run 9 as compliant, or prejudge run 10. Those remain separate decisions.
