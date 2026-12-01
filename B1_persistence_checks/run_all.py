# GEN43 persistence checks: run C1, C2 and C6 and print one summary (exploratory; Claude-written 2026-11-29).
import platform
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = ["c1_chart_and_minor.py", "c2_dg_dtau.py", "c6_irreducible_g.py"]

print(f"Python {platform.python_version()} on {platform.system()}")
ok = True
for s in CHECKS:
    print(f"==== {s}")
    r = subprocess.run([sys.executable, os.path.join(HERE, s)], cwd=HERE)
    ok &= r.returncode == 0
print("PERSISTENCE CHECKS C1 C2 C6 ALL PASS" if ok else "PERSISTENCE CHECKS: SOME FAILED")
sys.exit(0 if ok else 1)
