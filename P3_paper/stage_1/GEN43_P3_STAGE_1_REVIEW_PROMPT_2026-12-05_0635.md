Please review the attached pre-registration for the GEN43 project (AI review only; you are the main reviewer): GEN43_P3_STAGE_1_PREREGISTRATION_2026-12-05_0635.md — Stage 1 of Paper 3 plan v5.2, the validation ladder. Nothing has been run.

Context: Stage R is closed (owner sign-off 2026-12-05). The frozen parameter set is 46 points (45 COMPLETE for +r). All real results so far found u ≠ 0 at every simple crossing (J2+3J1), so the pipeline has never had to detect a semisimple crossing (u = 0, 5J1). Plan v5.2's stop rule: if the pipeline accepts any Stage 1 planted failure, its results are not used for any claim.

Please check:
A. Does the ladder test the parts of the pipeline the later stages rely on (Jordan typing, the L3/L3b block classifier, the restriction to ker L, the whole-curve L5 search and its completeness rule, the independent checker)? Anything missing?
B. Rung 3: are the constrained examples (chain outside ker L, inside ker L, mixed, and non-invariant ker L) correctly specified, with the right expected full and restricted types?
C. Rung 4: are the synthetic families feasible as described (B07 block pattern, r = 1 + τ², chosen g and u), and are the allowed statuses right? In particular, is "a COMPLETE status that misses a true crossing or u = 0 point is a FAIL" the right central test?
D. Rung 5: are the eight planted failures the right ones, and are wrong-type and missed-candidate failures clearly distinguished?
E. Rule zero (truth file hashed before the pipeline runs), stop rules, budget, determinism and the exit condition: adequate?
F. Anything that overclaims what a PASS would mean?

Verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, with a numbered list of required changes (and, separately, optional suggestions).
