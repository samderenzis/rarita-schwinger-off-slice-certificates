# GEN43 persistence check C5 (NUMERICAL, report only; Claude-written 2026-11-29). Needs mpmath (as the repo does).
"""C5: how far does the crossing curve through each P_i continue as a graph tau = tau_i(eps), at mu = mu_w?

Numerical continuation in eps (both directions) of g(mu_w, eps, tau) = 0 from each certified point, by Newton's
method in tau.  At every accepted step it also evaluates, numerically:
  d0 (H3), dQhat/dx at r (simple root), dg/dtau (graph condition), and the singular values of A - r
  (rank 8 expected: s_8 clearly > 0 and s_9 ~ 0).
The continuation stops at the first of: eps reaches 0 (the Pauli slice, where C3 finds a node of the curve and a
double root of Qhat; sign tests cannot see it because h and dg/dtau vanish to even order there), |tau| >= 0.999, dg/dtau changes sign (fold), d0 changes sign,
dQhat/dx(r) changes sign, the rank gap closes (s_8 / s_1 < 1e-12), Newton fails, or |eps| > EPS_MAX.
The reported eps-range is NUMERICAL evidence only (label NUM): it sizes the intervals of Corollary C but certifies
nothing.  Charges: q = (1 + eps) * lambda * sqrt(2/3) * m.
"""
import json
import os
import sys
import time

import mpmath as mp

import persist_common as pc

mp.mp.dps = 40
OUT = os.path.join(pc.HERE, "c5_result.json")
EPS_MAX = 15
STEP0 = mp.mpf("0.002")


def mp_eval(mpoly, mu, eps, tau, x=0):
    s = mp.mpf(0)
    for e, c in mpoly.t.items():
        s += mp.mpf(c.numerator) / c.denominator * x ** e[0] * mu ** e[1] * eps ** e[2] * tau ** e[3]
    return s


def gp_eval(gp, mu, eps, tau):
    s = mp.mpc(0)
    for (a, b, pp, t), (cr, ci) in gp.t.items():
        if pp:
            raise SystemExit("pip in d0*A")
        mon = mu ** a * eps ** b * tau ** t
        s += mp.mpc(mp.mpf(cr.numerator) / cr.denominator, mp.mpf(ci.numerator) / ci.denominator) * mon
    return s


def main():
    t0 = time.time()
    g = pc.b20_g()
    gt = g.deriv(3)
    results = []
    for f in pc.b36_files():
        P = pc.load_point(f)
        At, D0 = P["R"]["At"], P["R"]["d0"]
        a0, a1, a2 = pc._y_coeffs(P["qh"])
        r_ = pc.r_poly()
        hq = a2 * r_ * r_ * pc.MPoly.const(4, 2) + a1                # dQhat/dx(r) = 2 r h
        mu = mp.sqrt(mp.mpf(P["w"].numerator) / P["w"].denominator)
        th = pc.theta_float(P)
        eps_i = mp.mpf(th.numerator) / th.denominator / mu
        tau_i = mp.mpf(P["tau"].numerator) / P["tau"].denominator

        def state(eps, tau):
            d0 = gp_eval(D0, mu, eps, tau).real
            r = 1 + tau * tau
            M = mp.matrix(12, 12)
            for i in range(12):
                for j in range(12):
                    M[i, j] = gp_eval(At[i][j], mu, eps, tau) / d0 - (r if i == j else 0)
            sv = sorted([abs(z) for z in mp.svd_c(M, compute_uv=False)], reverse=True)
            return {"d0": d0, "h": mp_eval(hq, mu, eps, tau), "gt": mp_eval(gt, mu, eps, tau),
                    "gap": sv[7] / sv[0], "s9": sv[8] / sv[0]}

        s_ref = state(eps_i, tau_i)
        ends = {}
        for direction in (+1, -1):
            eps, tau, step = eps_i, tau_i, STEP0
            reason, nsteps, worst_s9 = None, 0, s_ref["s9"]
            while True:
                e_new = eps + direction * step
                if abs(e_new) > EPS_MAX:
                    reason = f"|eps| > {EPS_MAX}"
                    break
                if mp.sign(e_new) != mp.sign(eps_i):
                    reason = "reaches the Pauli slice eps = 0 (C3: node, the two crossings merge there)"
                    eps = mp.mpf(0)
                    break
                tt = tau
                ok = False
                for _ in range(60):
                    gv, gd = mp_eval(g, mu, e_new, tt), mp_eval(gt, mu, e_new, tt)
                    if gd == 0:
                        break
                    dt = gv / gd
                    tt -= dt
                    if abs(dt) < mp.mpf(10) ** -30:
                        ok = True
                        break
                if not ok or abs(tt - tau) > 0.05:
                    if step > mp.mpf("1e-7"):
                        step /= 4
                        continue
                    reason = "Newton failed or curve turns (near fold)"
                    break
                if abs(tt) >= mp.mpf("0.999"):
                    reason = "|tau| reached 0.999"
                    break
                s = state(e_new, tt)
                stop = None
                if mp.sign(s["gt"]) != mp.sign(s_ref["gt"]):
                    stop = "dg/dtau changes sign (fold)"
                elif mp.sign(s["d0"]) != mp.sign(s_ref["d0"]):
                    stop = "d0 changes sign"
                elif mp.sign(s["h"]) != mp.sign(s_ref["h"]):
                    stop = "dQhat/dx(r) changes sign"
                elif s["gap"] < mp.mpf("1e-12"):
                    stop = "rank gap closes"
                if stop:
                    if step > mp.mpf("1e-7"):
                        step /= 4
                        continue
                    reason = stop
                    break
                eps, tau = e_new, tt
                worst_s9 = max(worst_s9, s["s9"])
                nsteps += 1
                step = min(step * 2, mp.mpf("0.25"))
            ends[direction] = {"eps": float(eps), "tau": float(tau), "reason": reason, "steps": nsteps,
                               "max_s9_over_s1": float(worst_s9)}
        lo, hi = ends[-1]["eps"], ends[+1]["eps"]
        rec = {"point": P["name"], "eps_i": float(eps_i), "tau_i": float(tau_i),
               "eps_range_NUM": [lo, hi], "q_over_q_slice_range_NUM": [1 + lo, 1 + hi],
               "lower_end": ends[-1], "upper_end": ends[+1]}
        results.append(rec)
        lb = "(0" if lo == 0 else f"[{lo:.5f}"
        ub = "0)" if hi == 0 else f"{hi:.5f}]"
        print(f"{P['name']}: eps_i = {float(eps_i):.6f}  graph continues for eps in {lb}, {ub}  (endpoints approximate)")
        print(f"   lower end: {ends[-1]['reason']} (tau = {ends[-1]['tau']:.5f});  "
              f"upper end: {ends[+1]['reason']} (tau = {ends[+1]['tau']:.5f});  "
              f"max s9/s1 on the path {max(ends[-1]['max_s9_over_s1'], ends[1]['max_s9_over_s1']):.1e}")
    out = {"check": "C5 numerical size of the charge intervals (report only, NUM)", "status": "NUMERICAL, Claude-run",
           "mp_dps": mp.mp.dps, "points": results, "seconds": round(time.time() - t0, 1)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("C5 DONE (numerical report; certifies nothing)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
