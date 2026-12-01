# ChatGPT review round 3 of gen43_sweep pre-registration v3 (received 2026-12-01 10:13 CT, pasted by Sam; summary)

Verdict: GO. This approves the plan only; computation begins only after Sam explicitly accepts v3.

Remaining item: FIXED. G1 non-degenerate combination; G2 Sylvester bound deg_tau Res <= cb + ae is a valid bound for
exact interpolation; G3 avoiding leading-coefficient zeros keeps specialisation exact; G4 no zero resultant or gcd
counts as a pass. The INCONCLUSIVE rule (no EXACT-GEN label) is correct.

New over-claims: none found. Limitations remain stated (37 sampled couplings only; brackets cover observed changes
only; Y3 and Y4 are predictions; Y5 and Y6 make no prediction; NUM is secondary; S2-S5 are excluded; human expert
review is outstanding).

Implementation reminder: the runner's evidence record should keep the exact degree-bound calculation, the chosen
interpolation points and the non-degeneracy checks, so they can be audited.
