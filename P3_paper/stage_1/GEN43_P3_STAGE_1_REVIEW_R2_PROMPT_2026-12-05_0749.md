Round 2. Attached: GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0749.md (Stage 1 pre-registration, version 2). It applies all 13 of your required amendments (R1–R13) and four of your five optional suggestions; §12 maps each one to the section it changed.

Points to check in particular:
1. §1 (R6): the generator/checker dependency boundary. l5check (T5a) is stated to be a certificate verifier only (it takes the resultant/gcd from the FLINT engine); l5gen (T5b) is the independent completeness check, by a different method and library. Plants F2/F3 delete a candidate from the engine's output only, so T5b is what must catch them. Is this boundary clear and sufficient?
2. Appendix A and §3 rung 4 (R4): every family is written out entry by entry; a design check in exact arithmetic (no pipeline code) confirmed the block pattern, det(x − A) = (x² − r²)⁴ Q̂, g = Q̂(r), and the Jordan type at each listed point. Can you reconstruct the truth from Appendix A alone?
3. §3 rung 4 (R5): ctx_synth supplies only d₀A and d₀; Q̂, g and r go through the production path; the one bypass (model → d₀A) is tested in rung 3 and Stage 0. Acceptable?
4. §3 rung 3: case 3c's expected restricted type is now J₂⊕J₁ (v1 said J₂). Correct?
5. §3 rung 4 (R7): SAFETY vs CAPABILITY, with capability required for 4a, 4b, 4c, 4e, 4g and safety only for 4d, 4f, 4h. Right split?
6. Rung 5 (R8–R11), §2 (R10), §4–§5 (R12), §8 (R13): adequate?

Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with numbered required changes.
