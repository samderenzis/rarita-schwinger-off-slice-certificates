# Stage 3/4 preregistration — Round 4 review

**Verdict: ACCEPT WITH CHANGES**

Version 4 makes substantial progress. R11 and R12 are resolved. R10 is partly resolved: the split between independently re-verifying rational settlements and retaining certificate-reliant eliminated/excluded settlements is a reasonable approach, but the latter category still needs a more precise evidentiary rule.

## 1. R10–R12 disposition

| Item | Status | Reason |
|---|---|---|
| **R10 — Candidate settlements** | **PARTLY** | G4-d independently reclassifies rational settlements, while G4-c and G4-e reconcile the other categories. Explicitly labelling eliminated/excluded settlements as certificate-reliant is appropriately cautious. However, G4-f does not identify the exact certificate fields or state precisely what the independent `l5check` verifies for those settlements. |
| **R11 — Source/evidence binding** | **RESOLVED** | G1 now pins the complete expected contents of each S1/S2 job folder, includes the S2 stdout file and C26 evidence files, and rejects unexpected files. Combined with path-specific hashes and the witness evidence digest, this addresses the provenance/binding concern. |
| **R12 — Step D timeout reporting** | **RESOLVED** | The separate classification-method and Step D status fields correctly distinguish a result established by R0-C from a direct cross-check that timed out. The text expressly prohibits describing an unresolved cross-check as direct verification or E2–N agreement. |

### R10: Is the split acceptable?

**Yes, as a verification strategy.** It is not necessary to rederive every exact elimination if the source's certificates and independent checker genuinely establish the result. The distinction in v4 is useful:

- **Rational settlements:** independently reclassified using route N's exact pointwise rank sequence.
- **E1 exclusions:** reconciled against settled \(m_Q\geq2\) points or an explicitly recorded \(d_0=0\) exclusion.
- **Eliminated/excluded settlements:** retained as certificate-reliant, not represented as independently rederived.

That is an honest division of evidence. It also avoids claiming that the absence of a candidate alone proves \(u\ne0\).

The remaining issue is G4-f. Saying that the result rests on the frozen L5 engine and `l5check` is not yet the same as specifying what the checker certifies. G3 requires `l5check_pass=true` and an empty failure list, but does not spell out the checker’s coverage of the eliminated and excluded settlement categories. I would accept the split once that relationship is made explicit.

## 2. New issues

### R13 — The settlement vocabulary is not quite closed

G4-c describes a closed set using entries such as:

- `"rational tau…"`
- `"eliminated…"`
- `"excluded (E1)…"`
- `"excluded…"`

The ellipses leave it unclear whether these are literal strings, prefixes, or patterns with permitted suffixes. The disclosure reports the observed prefixes and counts, but does not define the permitted complete values.

**Required change:** define the exact allowed strings, or give an anchored prefix-and-suffix grammar. Step S should reject unrecognised values and should not accept an arbitrary string merely because it starts with an allowed prefix.

### R14 — G4-f needs a certificate-level acceptance rule

G4-f says eliminated and excluded settlements rely on the frozen L5 engine's exact elimination and the independent `l5check`. It does not identify:

- which certificate objects or fields establish each settlement;
- what the independent checker verifies for those objects;
- how Step S determines that the particular candidate factor was actually covered by the checked certificate.

**Required change:** specify the certificate fields or objects and their relationship to the candidate factor. State explicitly that a passing `l5check` covers the exact elimination/exclusion evidence being relied upon—not merely that the overall L5 record reports a pass.

This is the principal remaining part of R10.

### R15 — The \(d_0=0\) alternative in G4-e needs an exact link

G4-e allows an E1 candidate to be reconciled either with a settled \(m_Q\geq2\) record or with a record stating \(d_0=0\). The first alternative has a specified `mQ_ge2` match and status. The second does not say exactly where the \(d_0=0\) statement must appear or how it is matched to the candidate factor.

**Required change:** require an exact candidate-factor match to a recorded \(d_0=0\) exclusion, with its source evidence pinned. Otherwise, a generic statement that \(d_0=0\) somewhere should not settle a particular candidate.

### R16 — Specify the exact arithmetic for G4-d's quadratic \(\theta\)

G4-d gives the rational candidate's \(\tau\), quadratic \(p\), and isolating interval, then requires exact pointwise classification by route N.

That is a good independent check. However, the text should specify how the algebraic \(\theta\) represented by \(p\) and the interval is supplied to `rank_sequence`, and how exact arithmetic is maintained for that calculation.

**Required change:** state the exact algebraic-number representation and root-selection rule used by the pointwise computation. In particular, make clear that the isolating interval selects the intended root and that no floating-point approximation enters the rank calculation.

## 3. What looks sound

- **R0-C:** The symbolic N proof and independent E1 corroboration remain appropriately distinguished. The five-step kernel and induced-operator argument is coherent as written, conditional on the stated identities and rank/kernel facts.
- **Step D:** Running the direct \(-r\) classification at \(b_2=1\) remains a useful independent cross-check. The revised timeout reporting is particularly important here.
- **Fallback:** The four-point fallback remains honest. If R0-C is not proved, the result is PARTLY COMPLETE and does not meet plan v5.2's minimum two-branch finish line.
- **Calibration:** The negative-branch calibrations and route-specific mutants provide useful must-detect checks. They do not replace verification of the underlying certificates, but they are a sensible part of the preregistration.
- **Scope:** The frozen 46-point set, chart domain, boundary exclusions, and limits on claims remain clearly stated.

## 4. Final decision

**ACCEPT WITH CHANGES.**

The v4 changes resolve the provenance and timeout-reporting problems. The rational-versus-certificate-reliant settlement split is acceptable in principle, and the new labelling is appropriately transparent.

Before I would issue **ACCEPT**, I would require:

1. Exact settlement-label grammar (R13).
2. Explicit certificate and checker coverage for eliminated/excluded settlements (R14).
3. An exact evidence link for the \(d_0=0\) exclusion path (R15).
4. The exact algebraic-number representation used in G4-d (R16).

**Execution status remains NOT AUTHORISED.** This is an AI-only review of the preregistration text. Nothing has been run, and I have not independently inspected the source files, checked hashes, evaluated the 45 records, or reproduced any certificate. An ACCEPT in a later review would still not replace the owner's separate go-ahead.