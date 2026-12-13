Round 3: review of Amendment A1 v3 only. Results record v2 is already accepted (round 2). Review is AI only, so be adversarial.

Attached:
- GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1900.md: A1 version 3.
- GEN43_P3_STAGE_34_A1_CODE_EVIDENCE_2026-12-08_1900.md: frozen-code excerpts, version 2.
  - E1: the complete G_audit construction.
  - E3: the frozen checker's without-points rule, S1 and S2.
  - E5: the route N / frozen g, d₀ equivalence.
  - E6: the executed tests.
- a1_tests.json: the executed test archive, 22/22 MATCH.
- The code of version 1.1.0 that implements A1, for inspection:
  - stepS_g4d.py: equivalence, the A1-3 rule, A1-4;
  - stepS.py: G4-b by kind, and the G4-f command with `--y2`;
  - a1_tests.py: the tests.

Your round-2 required changes were:
1. Resolve the A1-3 multiplicity discrepancy: reproduce the frozen checker, or prove equivalence.
2. Establish the equivalence of route N's polynomials and the frozen checker's.
3. Supply the complete A1-1 construction evidence.
4. Supply the executed test archive.
5. Add the multiplicity and d₀ ≡ 0 edge tests.

Please check:
1. Is each of 1–5 met?
   - For 1: A1-3 now applies the frozen rule exactly: rest = g / gcd(g, d₀⁴), or g if d₀ ≡ 0, with zero real roots by Sturm. The factor table is reported alongside but is not the acceptance rule.
   - For 2: an exact bivariate proportionality check against the regenerated evidence's g and d₀ runs at every point, before any use.
2. Does the code in stepS_g4d.py implement what A1 v3 says? Look at `without_points_rule`, `proportional`, `bivariate`, `from_evidence`, the degenerate-interval branch, and T₁/T₂ with the overlap and duplicate checks.
3. Is anything in A1 v3 still a loosening relative to v8, or to the frozen checker?
4. Is A1 v3 acceptable for the owner to ratify?

Answer format:
- a verdict on A1 v3 (ACCEPT, ACCEPT WITH CHANGES, or REJECT);
- numbered required changes;
- optional suggestions, kept separate.
