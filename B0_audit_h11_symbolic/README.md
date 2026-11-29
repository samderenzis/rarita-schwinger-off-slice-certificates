# H11 audit with a symbolic covector (2026-11-29)

**Status: exploratory, Claude-run. Not independent replication; not human-verified.**

Hypothesis H11 of the Theorem 4.4 table (`GEN43_THM44_HYPOTHESIS_TABLE_2026-11-27_0315.md`) is the identification of P(ξ)
as the principal symbol of the curved operator K′. The 2026-11-27 audit (`B6_audit_q_free/`) checked it with the charge q
free, but at only two covectors (the paper's, and τ = 11/100). The B0 points also use τ = 9/100, 1/20 and 1/10.

These scripts run the same check (the paper's CHECK 5, with the q-free `bhmap_defs.py` from `B6_audit_q_free/`):
- `check_5q_symxi.py`: with the covector ξ = (x1, x2, x3, x4) fully symbolic (k = E(y₀)^{-T} ξ), at the witness m, λ, b, y₀;
- `check_5q_tau_9100.py`, `check_5q_tau_120.py`, `check_5q_tau_110.py`: at τ = 9/100, 1/20 and 1/10.

Result (`RUN_LOG.txt`): the cancel zero test is True in all four, with q symbolic and at four substituted values of q.
As in the 2026-11-27 audit, the expand-only test returns False: it cannot cancel rational functions of q.

Since the principal symbol is linear in ξ, the symbolic run covers every covector at the witness parameters, including the
four B0 points. Run (SymPy 1.14), from this folder: `python check_5q_symxi.py` (about 1–2 minutes).
