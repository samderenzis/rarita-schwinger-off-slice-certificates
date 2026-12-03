#!/usr/bin/env python3
"""GEN43 Paper 3, S3: post-run audit A-S3-1 (Claude-written 2026-12-02; not part of the registered run).

Question raised in the ChatGPT calibration review: does the checker rebuild the EXACT coefficient system of the
Yhat derivation, or only agree with it at two chart points?

This audit repeats the checker's test-function construction at a SYMBOLIC chart point: psi = (x_k - s_k) in one
component, evaluated at x = s, with s = (t, th1, ph1, th2, ph2) left symbolic. The result is the exact coefficient of
d_k p_rs as a function on the chart, built from the frozen bhmap_defs.Model with the checker's OWN X(c) (S3 v9 1.1
inputs) and Yhat = 80 unknowns. For every c in the grid it checks, identically on the chart V'
(bhmap_defs.vanishes_on_chart), that this equals the runner's row group sum_mon expr * mon / den, for every spinor row,
component and coordinate. Groups with no runner row must vanish identically. It then re-verifies each grid c's
certificate (from the run's evidence) on the checker's exact rows: y M = 0 and y b(c) != 0.

Usage: python audit_checker_symbolic.py <certificates repo> <gen43_s3 code dir> <run out dir> <result json>
"""
import json
import os
import sys
import time
from fractions import Fraction


def main():
    repo, code, out, res_path = sys.argv[1:5]
    sys.path[:0] = [repo, os.path.join(repo, "B6_audit_q_free"), code]
    import sympy as sp
    import bhmap_defs as bd
    from c26 import common as C
    from c26 import s3zero as Z
    C.setup(repo)
    G, eta = bd.G, bd.eta
    Fs = G[1] * G[2] - G[2] * G[1] + sp.Rational(1, 3) * (G[3] * G[4] - G[4] * G[3])
    lamc1 = sp.I * Z.S3 / 16
    Mo = bd.Model(Z.MM, Z.S3 / sp.sqrt(6), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=Z.QS)
    Mo.X = [-(Z.MM / 3) * eta[a] * G[a] + lamc1 * (Fs * eta[a] * G[a] + Z.CSYM * eta[a] * G[a] * Fs) for a in range(5)]
    Mo.Y = Z.ysyms()
    svars = sp.symbols("s_t s_th1 s_ph1 s_th2 s_ph2")
    back = dict(zip(svars, bd.COORDS))
    t0 = time.time()
    chk = {}
    for r in range(5):
        for s in range(4):
            for k, xk in enumerate(bd.COORDS):
                psi = [sp.zeros(4, 1) for _ in range(5)]
                psi[r][s] = xk - svars[k]
                v = Mo.div(Mo.R(psi))
                vals = [sp.expand(e.subs(dict(zip(bd.COORDS, svars)))).subs(back) for e in v]
                chk[(r, s, str(xk))] = vals
    t_chk = round(time.time() - t0, 1)
    trig = {bd.C1: sp.cos(bd.th1), bd.S1: sp.sin(bd.th1), bd.C2: sp.cos(bd.th2), bd.S2: sp.sin(bd.th2)}
    loc = {"S1": bd.S1, "S2": bd.S2, "C1": bd.C1, "C2": bd.C2}
    grid = ["-1", "-2/3", "-1/2", "-1/3", "-1/4", "-1/6", "0", "1/3", "1"]
    out_c = {}
    for cs in grid:
        c = Fraction(cs)
        cc = sp.Rational(c.numerator, c.denominator)
        rows, _, _ = Z.yhat_equations(c)
        groups = {}
        for idx, (i, dstr, mon, den, expr) in enumerate(rows):
            rr, ss, var = Z._parse_der(dstr)
            groups.setdefault((i, rr, ss, var), []).append((mon, den, expr))
        bad = []
        for (r, s, var), vals in chk.items():
            for i in range(4):
                tot = sp.Integer(0)
                for mon, den, expr in groups.get((i, r, s, var), []):
                    m_ = sp.Integer(1)
                    for sym, e in zip((bd.C1, bd.S1, bd.C2, bd.S2), mon):
                        m_ *= trig[sym] ** e
                    tot += expr * m_ / sp.sympify(den, locals=loc).subs(trig)
                d = sp.expand(vals[i].subs(Z.CSYM, cc) - tot)
                if d != 0 and not bd.vanishes_on_chart(d):
                    bad.append([i, r, s, var])
        # certificate on the checker's exact rows (rows are constants, proved by the identity above)
        cert_ok = None
        cp = os.path.join(out, "evidence", f"certificate_c={cs.replace('/', '_')}.json")
        if os.path.exists(cp):
            with open(cp, encoding="utf-8") as fh:
                cert = json.load(fh)
            ys = [sym for Y in Z.ysyms() for sym in Y]
            accM = [sp.Integer(0)] * 80
            accb = sp.Integer(0)
            for key, (re_, im_) in cert["y_nonzero_entries"].items():
                i, dstr, mon, den, expr = rows[int(key)]
                rr, ss, var = Z._parse_der(dstr)
                row = sp.expand(vals_den(chk[(rr, ss, var)][i].subs(Z.CSYM, cc), den, loc, trig, bd))
                yy = sp.Rational(Fraction(re_).numerator, Fraction(re_).denominator) + sp.I * sp.Rational(
                    Fraction(im_).numerator, Fraction(im_).denominator)
                lin = [row.coeff(sym) for sym in ys]
                const = sp.expand(row - sum(l * sym for l, sym in zip(lin, ys)))
                accM = [a + yy * l for a, l in zip(accM, lin)]
                accb += yy * (-const)
            yM0 = all(sp.expand(a) == 0 or bd.vanishes_on_chart(sp.expand(a)) for a in accM)
            ybK = Z.to_K(sp.expand(accb)) if not sp.expand(accb).free_symbols - {Z.S3, Z.MM} else None
            cert_ok = bool(yM0 and ybK is not None and not Z.k_iszero(ybK))
        out_c[cs] = {"rows_identical_on_chart": not bad, "mismatches": bad[:5], "certificate_on_exact_checker_rows": cert_ok}
        print(cs, out_c[cs], flush=True)
    res = {"audit": "A-S3-1 checker at a symbolic chart point", "checker_seconds": t_chk, "per_c": out_c,
           "pass": all(v["rows_identical_on_chart"] and (v["certificate_on_exact_checker_rows"] in (True, None))
                       for v in out_c.values())
                   and all(out_c[c]["certificate_on_exact_checker_rows"] is True for c in grid if c != "-1/3")}
    with open(res_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, sort_keys=True, indent=1)
    print("AUDIT A-S3-1:", "PASS" if res["pass"] else "FAIL")


def vals_den(v, den, loc, trig, bd):
    import sympy as sp
    e = sp.expand(sp.radsimp(v * sp.sympify(den, locals=loc).subs(trig)))
    # the identity check above proves the row is constant on the chart; evaluate at th1 = th2 = pi/2 to read it off
    return e.subs({bd.th1: sp.pi / 2, bd.th2: sp.pi / 2})


if __name__ == "__main__":
    main()
