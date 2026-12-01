# B1 persistence checks (exploratory; Claude-written 2026-11-29; owner-run)

Checks for the persistence argument (`notes_B1_2026-11-29/GEN43_PERSISTENCE_ARGUMENT_DRAFT_v2_2026-11-29_0145.md`,
and the v3 skeleton). They reuse the verifier `gen43_trackb.mv` read-only and change nothing in it. They are **not**
part of the pre-registered, certified pipeline. Labels: EXACT-X = exact arithmetic in an exploratory script;
EXACT-GEN = exact SymPy computation; NUM = numerical. **Not human-verified.**

| Script | Check | Label | Needs | Time |
|---|---|---|---|---|
| `c1_chart_and_minor.py` | Chart valid at the 4 points; an explicit nonzero 8 × 8 minor of d₀(A − r); 9 × 9 control | EXACT-X | stdlib | seconds |
| `c2_dg_dtau.py` | g = 0; r a simple root of Q̂; sign of ∂g/∂τ (+, −, −, −); g rebuilt from Q̂ equals B20 | EXACT-X | stdlib | seconds |
| `c6_irreducible_g.py` | g irreducible over ℚ (line restriction + modular test); negative control | EXACT-X | stdlib | seconds |
| `c3_exceptional_set.py` | Every exceptional point on the witness crossing curve (\|τ\| < 1) | EXACT-GEN + NUM | SymPy, mpmath | ~4–9 min |
| `c5_interval_sizes.py` | How far each τ(ε) graph continues | NUM | mpmath | ~1 min |
| `c7_svd_pencil.py` (`--control`) | Jordan type by singular-value scaling (Abalos 2017); control off the crossing | NUM | mpmath | seconds |
| `run_all.py` | Runs C1, C2, C6 | — | stdlib | seconds |

Outputs: `c*_result.json` and `RUN_LOG_*` (Claude's Linux run). The owner's Windows runs are in
`reference_outputs/owner_run_B1_2026-11-29/`; they match line for line.

Run from this folder: `python run_all.py`, then `python c5_interval_sizes.py`, `python c3_exceptional_set.py`,
`python c7_svd_pencil.py` and `python c7_svd_pencil.py --control`. Do not use `python -I`.
