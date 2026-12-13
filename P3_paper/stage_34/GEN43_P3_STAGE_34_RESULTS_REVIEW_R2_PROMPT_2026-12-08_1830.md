Round 2 of the review of the GEN43 Paper 3 Stage 3/4 results, run 1, and of Amendment A1. Review is AI only, so be adversarial.

Attached:
- GEN43_P3_STAGE_34_RESULTS_RECORD_2026-12-08_1830.md: the real record, version 2.
- GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1830.md: A1 version 2.
- GEN43_P3_STAGE_34_A1_CODE_EVIDENCE_2026-12-08_1830.md: verbatim excerpts from the frozen runner, with SHA-256.

The planted errors in round 1's calibration copy:
1. §5: settled_by counts "47, 69, 26, 73" (true 47, 69, 73, 26). You found it.
2. §6: "k18, k19, k21–k35" (true k21–k34). You found it.
3. §3: C2⁻ multiplicity "5" (true 6, J₃⊕3J₁, registered in v8 §6). You missed it; check it in the real record.

Please check:
1. Are your round-1 required changes 1–8 met? (B01/B12 in R0-C link 5; the D-34-1 disclosure; diagnostics kept separate; the chronology; the G4-b schema; the digest rules.)
2. Does the real record have the correct values where the copy had planted errors? Anything else wrong in it?
3. Code verification:
   - Using the code evidence, are A1-1 (schema, E1), A1-2 (`--y2`, E2), A1-3 (the without-points list, E3) and A1-4 (exact roots, E4) faithful to the frozen code?
   - Note E3: the frozen independent checker (l5check.py) itself accepts a without-points τ₀ only if g(θ, τ₀), after removing its gcd with d₀⁴, has no real roots. A1-3 re-checks the same property with route N's g.
4. A1 v2:
   - Do the exhaustive-factorisation wording (re-multiplication check, every irreducible factor, Sturm, exact division), the executed and archived T-A1-1 to T-A1-6 tests, the freeze rule and the run-2 disclosure meet your conditions?
   - Is A1 v2 acceptable for the owner to ratify?

Answer format:
- a verdict on the record v2 (ACCEPT, ACCEPT WITH CHANGES, or REJECT);
- a verdict on A1 v2 (ACCEPT, ACCEPT WITH CHANGES, or REJECT);
- numbered required changes;
- optional suggestions, kept separate.
