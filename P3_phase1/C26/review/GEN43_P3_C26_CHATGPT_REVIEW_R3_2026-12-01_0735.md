# Round-3 review: **GO**
(ChatGPT, 2026-12-01, pasted by Sam into the Claude chat at 07:35 CT; saved verbatim in substance by Claude)

V3 addresses the round-2 blocker. I find all three requested changes satisfactory. **I authorize the C26 computation under v3**, subject to the pre-registered test order and stop rules.

| Item | Status | Review |
|---|---|---|
| **1. Separate validation paths C and N; fixed point kind; M13** | **DONE** | Path C correctly requires g=0; path N correctly requires g≠0 and d0≠0. The point kind is fixed at generation, and a path mismatch is explicitly a runner fault. M13 tests both directions of the mix-up. |
| **2. Termination checks and search cap** | **DONE** | The exact zero-polynomial check correctly identifies cells where no valid negative control can exist. Those controls are reported as UNAVAILABLE. The k≤10,000 cap provides a separate safeguard, with INCONCLUSIVE rather than silent omission if reached. |
| **3. Literature wording** | **OK** | The distinction between bibliographic/textual checking and independent mathematical validation is explicit. The wording no longer implies that Perplexity verified the application of those results to GEN43. |

## A few final observations
- Path N is logically consistent: p(x)=x−θ_N represents a rational control exactly, and the checks g(w,θ_N,τ)≠0 and d0(w,θ_N)≠0 are the appropriate conditions. It should not be subjected to the crossing-point requirement g≡0 (mod p).
- The termination rule is adequate: when neither polynomial is identically zero, each has finitely many roots, so a valid rational control exists eventually. The cap can still make a particular cell inconclusive, but that outcome is honestly specified.
- M13 is a useful addition: it tests the actual operational failure identified in round 2, rather than merely testing the mathematics behind the two paths.
- The literature qualification is appropriately restrained. It does not turn source checking into evidence for the GEN43 result.

## Verdict: GO
The round-2 blocker is resolved. I have no remaining blocking objection to the written v3 pre-registration.

Proceed in the specified order:
1. Build the runner.
2. Pass all 13 applicable mutants and all 21 synthetic Jordan tests (seven cases, three draws each).
3. Only then examine GEN43 anchors and controls.
4. Continue to the grid and L5 under the stated stop rules.

One important distinction: **GO authorizes beginning the computation; it does not certify the runner, its results, or the mathematical conclusions.** Any failed calibration test, engine disagreement, or incomplete L5 coverage must retain the specified STOP or INCONCLUSIVE status.

No C26 computation has been performed as part of this review.
