"""Independent numerical cross-check of the exact Jordan-type certificates (B36, B37, B41). NUM, not proof.

Different method from M-V: the full 16x16 P from the generator's SymPy transcription (not M-V's G-5 build, not the
12-dimensional chart), mpmath at 60 digits, numerical ranks from singular values (threshold 1e-30).
Needs SymPy 1.14 and mpmath.  Usage:  python tools/g5_crosscheck_16d.py
"""
import glob
import json
import os
import sys

import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from gen43_trackb.stageb import g5_model as GM  # noqa: E402

mp.mp.dps = 60
M2 = sp.Rational(823, 142944)
CERTS = os.path.join(os.path.dirname(HERE), "gen43_trackb", "stageb", "certificates")


def q(z):
    r = sp.Rational(z)
    return mp.mpf(r.p) / r.q


def theta(o):
    p = [q(z) for z in o["p"]]
    lo, hi = q(o["interval"][0]), q(o["interval"][1])
    rts = [mp.re(r) for r in mp.polyroots(p[::-1], maxsteps=400, extraprec=400)
           if abs(mp.im(r)) < mp.mpf(10) ** -40 and lo < mp.re(r) < hi]
    assert len(rts) == 1
    return rts[0]


def P16(mu, eps, tau, pip):
    g = GM.G5(m_=sp.sqrt(M2), lt_=sp.Float(mu, 70) / sp.sqrt(M2), eps_=sp.Float(eps, 70), b1_=1,
              b2_=sp.Rational(1, 3), pip_=pip)
    return mp.matrix([[mp.mpmathify(sp.N(e, 65)) for e in row] for row in g.P([2 * tau, 0, 1 - tau ** 2, 0]).tolist()])


def ranks(B, n=16, tol=mp.mpf(10) ** -30):
    out, Pw, gaps = [n], B, []
    for _ in range(3):
        s = sorted((abs(z) for z in mp.svd_c(Pw, compute_uv=False)), reverse=True)
        r = sum(1 for z in s if z > tol)
        out.append(r)
        gaps.append((mp.nstr(s[r - 1], 3) if r else "-", mp.nstr(s[r], 3) if r < n else "-"))
        Pw = Pw * B
    return out, gaps


def main():
    for pre in ("G5-B36", "G5-B37", "G5-B41"):
        for f in sorted(glob.glob(os.path.join(CERTS, pre + "*.json"))):
            with open(f, "rb") as fh:
                c = json.loads(fh.read().decode("utf-8"))
            o = c["objects"]
            tau = sp.Rational(o["point"]["tau"])
            mu = mp.sqrt(q(o["point"]["w"]))
            eps = theta(o["theta"]) / mu
            if pre == "G5-B36":
                lam, pip, expect = 1 + q(o["point"]["tau"]) ** 2, 0, [16, 12, 11, 11]
            elif pre == "G5-B37":
                lam, pip, expect = mp.sqrt(q(o["y0"])), 0, [16, 14, 14, 14]
            else:   # zero speed; pip = 1/2 keeps the constraint roots (+-pip r) away from 0
                lam, pip, expect = mp.mpf(0), sp.Rational(1, 2), [16, 14, 14, 14]
            rk, gaps = ranks(P16(mu, eps, tau, pip) - lam * mp.eye(16))
            print(f"{c['claim_id'][:58]:58s} ranks {rk} expected {expect} "
                  f"{'AGREE' if rk == expect else 'DISAGREE'}  sv gap k=1 {gaps[0]}")


if __name__ == "__main__":
    main()
