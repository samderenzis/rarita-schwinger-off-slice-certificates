"""B6.6 (review item P1-12): does the off-slice Jordan block persist ALONG the light-cone crossing curve? NUM, not proof.

At the paper witness mu = mu_w = sqrt(823/47648) (m^2 = 823/142944, pip = 0), for each tau on a grid:
  1. solve the crossing condition Qhat(x = 1 + tau^2, mu_w, eps, tau) = 0 for real eps (the dynamical root meets the light
     cone x = |xi'| = 1 + tau^2), using the certified Qhat (from any B40 certificate; verified by M-V there);
  2. at each real root, compute the singular-value slopes of P - (lam* + d) I (tools/g5_svscaling.py method, 60 digits).
A slope pattern [2, 1, 1, 1] at every crossing means the J2 + 3J1 structure found at the 4 certified B36 points persists
along the whole crossing curve (in the sampled range), not only at isolated points.
Usage:  python tools/g5_crossing_curve.py [--json OUT.json] [--taus 1/20,1/10,...] [--epsmax 30]
"""
import argparse
import glob
import json
import os
import sys
from fractions import Fraction

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import g5_svscaling as SV  # noqa: E402
XC = SV.XC
VERSION = "g5-crossing-curve/1.0.0"
DEFAULT_TAUS = ["1/50", "1/20", "1/10", "3/20", "1/5", "3/10", "2/5", "1/2", "3/5", "7/10"]


def qhat():
    f = sorted(glob.glob(os.path.join(XC.CERTS, "G5-B40-real-roots*.json")))[0]
    with open(f, "rb") as fh:
        o = json.loads(fh.read().decode("utf-8"))["objects"]["claimed_Qhat"]
    x, mu, eps, tau = sp.symbols("x mu eps tau")
    expr = sum(sp.Rational(c) * x ** e[0] * mu ** e[1] * eps ** e[2] * tau ** e[3] for e, c in o["terms"])
    return expr, (x, mu, eps, tau)


def run(taus, epsmax):
    expr, (x, mu, eps, tau) = qhat()
    w = sp.Rational(823, 47648)
    rows = []
    with mp.workdps(60):
        mu_n = mp.sqrt(mp.mpf(823) / 47648)
        for ts in taus:
            t = sp.Rational(ts)
            r = 1 + t * t
            pe = sp.Poly(sp.expand(expr.subs({x: r, tau: t})), mu, eps)
            # even in mu? substitute mu^2 = w exactly where possible, else numerically
            coeffs = {}
            for (a, b), c in pe.terms():
                val = sp.Rational(c) * (w ** (a // 2)) * (sp.sqrt(w) if a % 2 else 1)
                coeffs[b] = coeffs.get(b, 0) + val
            deg = max(coeffs)
            cl = [mp.mpf(sp.N(coeffs.get(k, 0), 80)) for k in range(deg, -1, -1)]
            roots = mp.polyroots(cl, maxsteps=500, extraprec=500)
            real = sorted(mp.re(z) for z in roots if abs(mp.im(z)) < mp.mpf(10) ** -30 and abs(mp.re(z)) <= epsmax)
            for e in real:
                P = XC.P16(mu_n, e, t, 0)
                sl, sv = SV.slopes(P, mp.mpf(r.p) / r.q)
                rows.append({"tau": ts, "eps": mp.nstr(e, 20), "slopes": [round(s, 3) for s in sl],
                             "pattern": [int(round(s)) for s in sl]})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--taus", default=",".join(DEFAULT_TAUS))
    ap.add_argument("--epsmax", type=float, default=30.0)
    a = ap.parse_args(argv)
    rows = run(a.taus.split(","), a.epsmax)
    for r in rows:
        print(f"tau={r['tau']:>5s}  eps={r['eps']:>24s}  slopes {r['slopes']}  pattern {r['pattern']}")
    j2 = sum(r["pattern"] == [2, 1, 1, 1] for r in rows)
    print(f"{j2}/{len(rows)} crossings show J2 + 3J1  (NUM diagnostic, not proof)")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"tool": VERSION, "status": "NUM", "rows": rows}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
