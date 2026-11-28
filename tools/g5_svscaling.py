"""B6.4: singular-value scaling diagnostic of the Jordan structure at the certified points (B36, B37, B41). NUM, not proof.

Literature: arXiv:1707.05011 (Abalos) -- for a non-diagonalizable operator T with eigenvalue lam, T - (lam + delta) I has
a singular value of order delta^2 (for a 2x2 Jordan block; delta^k for a block of size k); a semisimple eigenvalue
gives only order-delta singular values.

Method (different from the rank-of-powers test in M-V and in g5_crosscheck_16d.py):
  full 16x16 P from the SymPy transcription, mpmath at 60 digits; at the certified eigenvalue lam, the singular values
  of P - (lam + delta) I for delta = 1e-10 and 1e-15; each small singular value gets a slope
  log(s(d1)/s(d2)) / log(d1/d2), rounded to the nearest integer = the size of the Jordan block it belongs to.
Expected (from the exact certificates):
  B36 off-slice crossing  J2 + 3 J1  -> slopes [2, 1, 1, 1]
  B37 tau=0 double root   2 J1        -> slopes [1, 1]
  B41 zero speed          2 J1        -> slopes [1, 1]
Usage:  python tools/g5_svscaling.py [--json OUT.json] [--only PREFIX]
"""
import argparse
import glob
import json
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import g5_crosscheck_16d as XC  # noqa: E402  (P16, theta, q; sets mp.dps = 60)

D1, D2 = mp.mpf(10) ** -10, mp.mpf(10) ** -15
SMALL = mp.mpf(10) ** -5          # singular values below this at delta = D1 are "small"
EXPECT = {"G5-B36": [2, 1, 1, 1], "G5-B37": [1, 1], "G5-B41": [1, 1]}
VERSION = "g5-svscaling/1.0.0"


def point(c):
    pre = c["claim_id"][:6]
    o = c["objects"]
    tau = XC.sp.Rational(o["point"]["tau"])
    mu = mp.sqrt(XC.q(o["point"]["w"]))
    eps = XC.theta(o["theta"]) / mu
    if pre == "G5-B36":
        lam, pip = 1 + XC.q(o["point"]["tau"]) ** 2, 0
    elif pre == "G5-B37":
        lam, pip = mp.sqrt(XC.q(o["y0"])), 0
    else:
        lam, pip = mp.mpf(0), XC.sp.Rational(1, 2)
    return mu, eps, tau, pip, lam


def slopes(P, lam):
    with mp.workdps(60):
        return _slopes(P, lam)


def _slopes(P, lam):
    n = P.rows
    s1 = sorted(abs(z) for z in mp.svd_c(P - (lam + D1) * mp.eye(n), compute_uv=False))
    s2 = sorted(abs(z) for z in mp.svd_c(P - (lam + D2) * mp.eye(n), compute_uv=False))
    k = sum(1 for z in s1 if z < SMALL)
    out = [mp.log(s1[i] / s2[i]) / mp.log(D1 / D2) for i in range(k)]
    return [float(x) for x in out], [mp.nstr(s1[i], 4) for i in range(k)]


def run(only=None):
    rows = []
    for pre in ("G5-B36", "G5-B37", "G5-B41"):
        if only and not pre.startswith(only) and not only.startswith(pre):
            continue
        for f in sorted(glob.glob(os.path.join(XC.CERTS, pre + "*.json"))):
            with open(f, "rb") as fh:
                c = json.loads(fh.read().decode("utf-8"))
            if only and not c["claim_id"].startswith(only):
                continue
            with mp.workdps(60):
                mu, eps, tau, pip, lam = point(c)
                sl, sv = slopes(XC.P16(mu, eps, tau, pip), lam)
            got = [int(round(x)) for x in sl]
            ok = got == EXPECT[pre] and all(abs(x - round(x)) < 0.05 for x in sl)
            rows.append({"claim_id": c["claim_id"], "slopes": [round(x, 4) for x in sl], "rounded": got,
                         "expected": EXPECT[pre], "small_sv_at_1e-10": sv, "verdict": "AGREE" if ok else "DISAGREE"})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--only")
    a = ap.parse_args(argv)
    rows = run(a.only)
    for r in rows:
        print(f"{r['claim_id'][:58]:58s} slopes {r['slopes']} expected {r['expected']} {r['verdict']}")
    bad = sum(r["verdict"] != "AGREE" for r in rows)
    print(f"{len(rows) - bad}/{len(rows)} AGREE  (NUM diagnostic, not proof)")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"tool": VERSION, "status": "NUM", "rows": rows}, f, indent=1)
    return 1 if bad or not rows else 0


if __name__ == "__main__":
    sys.exit(main())
