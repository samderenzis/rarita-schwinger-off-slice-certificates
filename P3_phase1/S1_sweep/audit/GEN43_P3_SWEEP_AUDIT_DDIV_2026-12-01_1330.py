"""Post-hoc audit (Claude-written 2026-12-01; NOT part of the pre-registered gen43_sweep run).
For every E1 settlement ("excluded_E1") in a sweep output: d (taken from the job's l5_evidence.json) divides g and
every row-0 condition in K[theta], K = Q[tau]/(f). Uses the engine's own field arithmetic (c26.l5), so it is NOT
independent; the exclusion itself only needs the Bezout direction, which the SymPy checker verifies.

Usage: python GEN43_P3_SWEEP_AUDIT_DDIV_<stamp>.py REPO SWEEP_RUNNER_DIR SWEEP_OUT_DIR
(one JSON line per coupling with an E1 settlement)
"""
import glob
import json
import os
import sys
from fractions import Fraction

REPO, RUNNER, OUTD = (os.path.abspath(x) for x in sys.argv[1:4])
sys.path.insert(0, RUNNER)
from c26 import common as C  # noqa: E402
C.setup(REPO)
from c26 import points as PT, l5 as L5  # noqa: E402
import flint  # noqa: E402

ctx = PT.Ctx()
for rf in sorted(glob.glob(os.path.join(OUTD, "jobs", "*", "result.json"))):
    jd = os.path.dirname(rf)
    r = json.load(open(rf))
    if not r.get("l5_candidates_E1"):
        continue
    C.W_WIT = Fraction(r["w_expected"])
    S = L5.build(ctx)
    _, F0 = L5._row_minors(S["Bm"], 0)
    ev = json.load(open(os.path.join(jd, "l5_evidence.json")))
    out = []
    for s in ev["settlements"]:
        if s["settled"] != "excluded_E1":
            continue
        fq = lambda c: flint.fmpq(*map(int, (c.split("/") + ["1"])[:2]))  # noqa: E731
        f = flint.fmpq_poly([fq(c) for c in s["factor"]])
        K = L5.KField(f)
        d = [flint.fmpq_poly([fq(x) for x in c]) for c in s["per_row"]["0"]["d"]]
        polys = [S["g"]] + F0
        ok = all(not L5.kpoly_rem(L5.mp_to_Kpoly(P, K), d, K) for P in polys)
        out.append({"factor_degree": f.degree(), "d_degree": len(d) - 1, "n_polys": len(polys), "d_divides_all": ok})
    print(json.dumps({"key": r["key"], "w": r["w_expected"], "E1": out}), flush=True)
