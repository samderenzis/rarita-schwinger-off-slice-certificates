GEN43 B0 - FINAL IMPLEMENTATION SPECIFICATION (2026-11-28 21:35)

Status: FOR OWNER APPROVAL (Decision 4). Not yet approved.
Implementation: NOT AUTHORIZED. Execution: NOT AUTHORIZED.
Prepared by Claude. This document composes approved documents; it rewrites none.

1. COMPOSITION AND PRECEDENCE (highest first; a higher document wins any conflict)
  1 GEN43_B0_PREREGISTRATION_v2_2026-11-27_2230.md                 controlling
      f777f7a1bb79e312980f01d95a146a69857a53fe673ad2d8a44195b3cdc253c1
  2 GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_2000.md      approved 2026-11-28
      38a84e0cf31c257a28708ca47b37d80046f8b88e5a39508dc7789e51fb4191e3
  3 GEN43_B0_IMPLEMENTATION_PACKAGE_v5_AMENDMENT_1_PROPOSED_2026-11-28_2030.md
      1d92781de0e48d8765f384b56b0b759b9dbdce31d9c519bebba7089f26724f62   approved, effective
  4 GEN43_B0_IMPLEMENTATION_PACKAGE_v5_2026-11-28_1915.md            frozen baseline
      ca147b3b12b5ae78463c00f1481f572c0b1b544eb916ce10a18719c1603e9ad0
  5 GEN43_B0_IMPLEMENTATION_PACKAGE_v2_2026-11-27_2355.md section 7.A (exact
      definitions; referenced by v5 9.A)
      236a9dfa11796b4ff9f143e33abe6144c8778ef931a3ea01ec8712c034a7f9ad
  6 OQ resolutions in GEN43_B0_OWNER_DECISIONS_RECORD_2026-11-28_2130.md
  7 GEN43_B0_IMPLEMENTATION_SEQUENCE_PLAN_2026-11-28_1930.md (stages, gates,
      rollback)  649f7b03de631141790a8383cc4abf3711148389438f5155a06ae38a0b5b31e1
  Where v5 shows Reading A and Reading B side by side (9.C), Reading A
  controls (Addendum 1); Reading B is history only.

2. WHAT B0 CERTIFIES (unchanged from pre-registration v2)
  POINTWISE only, at the four registered points tau in {11/100, 9/100, 1/20,
  1/10} (mu_w^2 = 823/47648): H3 (d0 != 0) and H12 (an explicit chain v -> w
  with L v = L w = 0, (P - r)v = 0, (P - r)w = v, v != 0), checked with
  Bnum = d0 P = Minv Bnum_code, modulo p, plus the M-form as a consistency
  check; the structure checks B43/B45 (B45 at all four points, OQ-4). Claim
  limits: pre-registration v2 section 9.

3. ACCEPTANCE CRITERIA (all must hold in the owner's authorized evidence run)
  - Pre-registration v2 section 6, unchanged: all four B42 CERTIFIED by
    verify_batch; expected structure values; every pre-registered negative
    control gives its pre-stated verdict; every pre-registered planted bug
    caught (B7-01 at tag level, OQ-6); 147 existing planted bugs still caught;
    328 / 98 baselines unchanged; no unexplained mutation survivor; owner
    reproduction.
  - Amendment 1: [M-CONST] checks pass; U-15 (T-MINV T0-T7) holds; T8, T9
    mutation assertions run as planned; B7-21 reported as equivalent.
  - v5: T-O1LINK assertions A1-G3; O1 linked to the positive tau = 11/100
    certificate in the same batch.
  - Supplementary controls are run and reported only (OQ-2); SS-6 omitted
    (OQ-3).

4. WHAT IMPLEMENTATION AUTHORIZATION WOULD COVER (stages S1-S9 of the
   sequence plan)
  - S1 pre-build checks: every existing file against the B6.6.1 SHA256SUMS;
    pre-registration v2, Addendum 1 and Amendment 1 hashes. Stop on mismatch.
  - S2-S8 writing new files only, under gen43_trackb_b0/ and tools_b0/:
    registration, Q(i)[theta] arithmetic, checker (stages 1-14 with
    [M-CONST]), generator, controls, batch driver, tools, all unit tests
    including T-MINV and T-O1LINK.
  - Development and debugging runs in Claude's workspace, labelled
    NON-EVIDENCE and kept apart from any formal record (OQ-7). Any
    certificates produced during development are scratch, deleted before
    hand-off, and never presented as results.
  - S9 hand-off: the release folder with SHA256SUMS, the standalone C4
    independent-checker specification, a release-record draft, and proof that
    no existing file changed. For owner (and AI) code review.
  It would NOT cover: the formal evidence run (S10), registered certificate
  generation, formal negative-control, planted-bug or mutation campaigns,
  commits, pushes, uploads, releases or publication.

5. STOP CONDITIONS DURING IMPLEMENTATION (Claude stops and reports)
  - Any hash mismatch at S1.
  - Runtime handler registration fails (then the OQ-5 fallback needs an
    addendum before use).
  - Any need to change an equation, criterion, control or planted bug of the
    approved documents (it goes to the owner as a proposed amendment).
  - Any development result suggesting a registered claim is false: reported
    as a development observation (NON-EVIDENCE), never as a result, and the
    formal run still decides.

6. STILL UNVERIFIED (carried forward)
  U-1 .. U-16 of v5 and Amendment 1, notably: runtime registration (U-1), the
  positive certificates and their verdicts (U-3b, U-9), O1/O5/SF
  constructibility (U-3, U-4, U-5), the B0 checker's T0-T7 (U-15), and the
  recorded verdicts not re-run (U-16). Source files: authenticated against the
  owner's copies and GitHub (decisions record, section 4).

7. APPROVAL AND AUTHORIZATION (separate statements)
  Decision 4: "I approve the final B0 implementation specification, SHA-256 <hash of this file>."
  Decision 5: "I authorize B0 implementation (stages S1-S9) under that specification."
  Execution (S10 onward) remains a later, separate written authorization.
