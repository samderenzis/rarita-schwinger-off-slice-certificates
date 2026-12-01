# Owner runs of the B1 persistence checks (2026-11-29)

Output pasted by the owner from his Windows PC (Ryzen 9 9900X, Python 3.14), with paths redacted. These scripts are the
ones in `B1_persistence_checks/`, run from a fresh clone of this repository. Every result matches Claude's run
(`B1_persistence_checks/RUN_LOG_*.txt`) line for line, apart from timings.

| File | Checks |
|---|---|
| `OWNER_RUN_C1_C2_C6.txt` | C1, C2, C6 (`run_all.py`) |
| `OWNER_RUN_C3_C5.txt` | C5, C3 |
| `OWNER_RUN_C7.txt` | C7 and its control |
| `OWNER_RUN_C9_C10_C11_2026-11-29_1511.txt` | C9 (and control), C10, C11 from `B1_h11_and_limits/`, run from the self-contained run kit `GEN43_RUNKIT_C9_C11_2026-11-29_1530` (Python 3.14.7, SymPy 1.14.0, mpmath 1.3.0, Windows 11). All 67 result lines identical to `RUN_LOG_C9/C10/C11_build_machine.txt`; only timings differ |

| `OWNER_RUN_C4_C25_2026-11-29_2247.txt` | C4, C4-all, C8, H11-LINK, C12–C16 (`B1_h11_and_limits/`) and C17–C25 (`B1_constraint_cone/`), 19 jobs, from run kit `GEN43_RUNKIT_C4_C25_2026-11-29_2218` (Python 3.14.7, SymPy 1.14.0, mpmath 1.3.0, NumPy 2.5.5, Windows 11). All 19 exit 0. 18 match the build-machine logs line for line apart from timings. C22 differs only in the two numerical residuals of items 6 and 7 (owner 4.2e-14 and 2.0e-14; build machine 8.2e-14 and 9.9e-15), both far below their thresholds (1e-12, 1e-10); every exact line of C22 matches |

The C9–C11 and C4–C25 runs used self-contained kits, not a fresh clone. Same code on two machines: cross-environment reproducibility, not independent replication.
