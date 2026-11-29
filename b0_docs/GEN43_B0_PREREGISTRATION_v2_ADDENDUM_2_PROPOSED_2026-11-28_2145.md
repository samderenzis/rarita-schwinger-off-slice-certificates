GEN43 B0 - PRE-REGISTRATION v2, ADDENDUM 2 (PROPOSED)
Replacement of control O5; recorded implementation deviations D-1, D-2

Date: 2026-11-28 21:45
Status: CANDIDATE TEXT FOR OWNER APPROVAL (not yet approved)
Controlling documents:
  GEN43_B0_PREREGISTRATION_v2_2026-11-27_2230.md
    SHA-256 f777f7a1bb79e312980f01d95a146a69857a53fe673ad2d8a44195b3cdc253c1
  GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_2000.md (approved)
    SHA-256 38a84e0cf31c257a28708ca47b37d80046f8b88e5a39508dc7789e51fb4191e3
  GEN43_B0_FINAL_IMPLEMENTATION_SPECIFICATION_2026-11-28_2135.md (approved)
    SHA-256 798c54e7faa18d741540ebf9f04bdf42aae1ab85615300c4447d2bbc8aa4f358
Owner decisions behind this text (2026-11-28 21:22, answers to three questions):
  O5: "(b) Replacement control".  D-1 and D-2: "Approve both".
  S10: "Yes, after the addendum" - S10 is authorized once the owner approves this addendum by its SHA-256.

1. Why O5 needs replacing
Pre-registered O5 (package v5 section 7) asks for a sub-interval J of the registered isolating interval I,
containing theta*, on which the interval enclosure of Re d0 contains 0, with max_refine 0. Expected:
INCONCLUSIVE [NONZERO-d0]. v5 allows moving to another of the four points, and forbids a J wider than I.
Development observation (NON-EVIDENCE, OQ-7): at all four registered points, I has width 10^-12, and the
enclosure of Re d0 on I already excludes 0. Since every admissible J lies inside I, its enclosure is no wider, so
O5 cannot be built at any registered point. The same holds for every nonzero entry of v (all decided at once).
So no registered-data control can produce an undecidable enclosure.

2. Replacement (O5 -> O5R)
  O5R  Base: the positive B42 certificate at tau = 11/100 (as O1-O4).
       Modification: objects.nonzero_proofs.d0 := {interval: J, max_refine: theta.max_refine}, where
         I = [lo, hi]; m = (lo + hi)/2, or (lo + 2 hi)/3 if f_theta(m) = 0; J = the one of [lo, m], [m, hi]
         that does NOT contain theta* (decided by exact signs of f_theta). Nothing else changes.
       Property: a nonzero claim whose proof interval does not contain the selected root theta* is not
         certified, even though d0(theta*) != 0 is true.
       First failure: [NONZERO-d0] (stages 1-10 do not read the nonzero proofs).
       Expected verdict: INCONCLUSIVE.  Pre-registered (replaces O5 in the set O1-O9).
  O5R tests a property next to O5's, not the same one. O5's own property ("an undecidable nonzero claim is not
  certified") stays covered only by the synthetic unit tests T_O5_SYNTHETIC and T-REFINE
  (gen43_trackb_b0/tests/test_synthetic_b0.py). These are labelled SYNTHETIC and are not registered controls.
  The O5 construction attempt is still made in every run and reported as "not constructible"; it is no longer
  an acceptance criterion.

3. Pass criterion (pre-registration v2 section 6), as amended
  "the pre-registered controls O1-O9" reads "the pre-registered controls O1, O2, O3, O4, O5R, O6, O7, O8, O9".
  Every other criterion is unchanged.

4. Implementation deviations recorded as approved (release record D-1, D-2)
  D-1  The certificate generator (generate_b0.py) uses exact standard-library arithmetic, not SymPy
       (pre-registration 5.1). It imports the frozen gen43_trackb/mv/g5.py, which the checker also imports.
       g5.py is added to the shared-dependency list (C5; package v5 9.I). The checker rebuilds every object
       itself and does not trust generator values. Generator-checker independence is reduced accordingly; the
       planned C4 checker is the remedy.
  D-2  Command 5 of package v5 section 12 is replaced by
         py -3.14 tools_b0\mutation_scan_b0.py --zip <zip> --owner-zip-digest <digest> --out mutation_scan_b0
       (the unchanged tools/mutation_scan.py cannot mutate files outside gen43_trackb/mv/). The new tool uses the
       frozen tool's mutation operators unchanged; its detector is the B7 detector. Survivors need inspection.

5. Not changed
  Equations, the Option A convention, the stages and tags, all other controls, the planted bugs B7-01 to B7-21
  and their expected detection levels, the four points, and the scope (POINTWISE).

6. Owner approval (to be completed by the owner)
  "I approve pre-registration v2 Addendum 2, SHA-256 <hash of this file>." With that approval, S10 (the formal
  run under the commands in the release record, section 6) is authorized, per the owner's answer of 21:22.
  Commits, pushes, releases and publication remain unauthorized.
