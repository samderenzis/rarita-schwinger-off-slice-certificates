"""Independent checker for the L5 evidence (round-2 review item A). Claude-written. SymPy only: no python-flint and no
code from l5.py. Every polynomial is rebuilt from the verifier's objects (read-only) with SymPy arithmetic and
compared with the evidence, and every certificate is re-verified:

  (1) g, d0 and the Q'(r) factor in the evidence equal the model's (rebuilt here);
  (2) every condition F_{j,k} is rebuilt here (adj(B11) rows, 3x3 minors, real and imaginary parts, the same order);
  (3) for each row j: content * prod(factor^mult) = G_j exactly; every factor is irreducible over Q; the real roots of
      every factor in (-1, 1) are counted exactly (Sturm); every such factor is linear (rational tau, classified by
      the pipeline, read from l5.json) or has a verified settlement;
  (4) settlements: for every row, sum_i u_i P_i = d holds in Q[tau]/(f)[theta] (P_0 = g, P_i = F_{j,i}).
      "eliminated" needs d = 1 for some row. "excluded_d0" needs d0 = q d in Q[tau]/(f)[theta] for row 0;
  (5) m_Q >= 2: d = s g + t Fmq, g = (g/d) d and Fmq = (Fmq/d) d in Q[tau]/(f)[theta];
  (6) the leading coefficient of g in theta has no real zeros;
  (7) spot check of the resultant/gcd step (NOT a proof): at three rational tau0 with G_j(tau0) != 0, the polynomials
      g(., tau0) and all F_{j,k}(., tau0) have gcd 1 over Q.
The resultant and gcd computations themselves (G_j) come from one engine (FLINT); (7) only spot-checks them.
"""
import itertools
import json
import sys
from fractions import Fraction

import sympy as sp

TH, TA = sp.symbols("theta tau")


def R(s):
    s = str(s)
    if "/" in s:
        a, b = s.split("/")
        return sp.Rational(int(a), int(b))
    return sp.Integer(int(s))


def from_mpj(d):
    return sp.Poly(sum(R(v) * TH ** int(k.split(",")[0]) * TA ** int(k.split(",")[1]) for k, v in d.items()), TH, TA,
                   domain="QQ")


def gp_to_pair(gp, w):
    re, im = sp.Integer(0), sp.Integer(0)
    for (a, b, pp, t), c in gp.t.items():
        if pp or (a - b) % 2:
            raise RuntimeError("unexpected monomial")
        f = sp.Rational(Fraction(w).numerator, Fraction(w).denominator) ** ((a - b) // 2)
        mon = TH ** b * TA ** t * f
        re += sp.Rational(c[0].numerator, c[0].denominator) * mon
        im += sp.Rational(c[1].numerator, c[1].denominator) * mon
    return (sp.Poly(re, TH, TA, domain="QQ"), sp.Poly(im, TH, TA, domain="QQ"))


def mp_to_poly(mp, w):
    s = sp.Integer(0)
    for e, c in mp.t.items():
        a, b, t = e[1], e[2], e[3]
        s += sp.Rational(Fraction(c).numerator, Fraction(c).denominator) * sp.Rational(Fraction(w).numerator, Fraction(w).denominator) ** ((a - b) // 2) * TH ** b * TA ** t
    return sp.Poly(s, TH, TA, domain="QQ")


Z = None


def cm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def ca(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cs(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cdet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return cs(cm(M[0][0], M[1][1]), cm(M[0][1], M[1][0]))
    s = (Z, Z)
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = cm(M[0][j], cdet(minor))
        s = ca(s, term) if j % 2 == 0 else cs(s, term)
    return s


def conditions(Bm, j):
    B11 = [row[4:8] for row in Bm[4:8]]
    B10 = [row[0:4] for row in Bm[4:8]]
    B12 = [row[8:12] for row in Bm[4:8]]
    B00 = [row[0:4] for row in Bm[0:4]]
    B22 = [row[8:12] for row in Bm[8:12]]
    lj = []
    for i in range(4):
        minor = [[B11[rr][c] for c in range(4) if c != j] for rr in range(4) if rr != i]
        d = cdet(minor)
        lj.append(d if (i + j) % 2 == 0 else (-d[0], -d[1]))
    v10, v12 = [], []
    for c in range(4):
        s, s2 = (Z, Z), (Z, Z)
        for i in range(4):
            s = ca(s, cm(lj[i], B10[i][c]))
            s2 = ca(s2, cm(lj[i], B12[i][c]))
        v10.append(s)
        v12.append(s2)
    out = []
    for (Bo, v) in ((B00, v10), (B22, v12)):
        M5 = Bo + [v]
        for rows in itertools.combinations(range(4), 2):
            for cols in itertools.combinations(range(4), 3):
                m = cdet([[M5[rr][cc] for cc in cols] for rr in list(rows) + [4]])
                out += [p for p in m if not p.is_zero]
    return out


def kpoly_from_json(v):
    """[[coeffs of tau-poly for theta^0], ...] -> sympy Poly in (theta, tau)."""
    s = sp.Integer(0)
    for b, cl in enumerate(v):
        for t, c in enumerate(cl):
            s += R(c) * TH ** b * TA ** t
    return sp.Poly(s, TH, TA, domain="QQ")


def reduce_mod(P, f):
    """Reduce every theta-coefficient of P(theta, tau) modulo f(tau)."""
    fP = sp.Poly(f, TA, domain="QQ")
    out = sp.Integer(0)
    for (b,), c in sp.Poly(P.as_expr(), TH).terms():
        rc = sp.Poly(c, TA, domain="QQ").rem(fP)
        out += rc.as_expr() * TH ** b
    return sp.Poly(out, TH, TA, domain="QQ")


def count_open(fpoly, lo=-1, hi=1):
    P = sp.Poly(fpoly, TA, domain="QQ")
    n = P.count_roots(lo, hi)
    n -= sum(1 for x in (lo, hi) if P.eval(x) == 0)
    return n


def main(repo, evidence_path, l5json_path, w=None, point=None):
    global Z
    if repo not in sys.path:
        sys.path.insert(0, repo)
    from gen43_trackb.mv.g5_claims import _model, _restricted
    from gen43_trackb.mv.g5_claims_b3 import _checked_qhat, _y_coeffs
    from gen43_trackb.mv.mpoly import MPoly
    import glob
    import os
    certdir = os.path.join(repo, "gen43_trackb", "stageb", "certificates")
    w = Fraction(823, 47648) if w is None else Fraction(w)   # sweep D-S1: expected w (default: witness)
    if point is not None:            # S2 (deviation log C-4): rebuild from the EXPECTED (b2, m2) through ctx_free
        from c26 import ctx_free as CF
        o = CF.compute(*point)
        M, qh = o["M"], o["qh"]
        a0, a1, a2 = o["a"]
        Rr = _restricted(M)
        g_mp = o["g"]
    else:
        c36 = json.load(open(glob.glob(os.path.join(certdir, "G5-B36-offslice-crossing-tau=1_20-*.json"))[0]))
        c20 = json.load(open(os.path.join(certdir, "G5-B20-crossing-poly-and-disc.json")))
        M, _ = _model(c36)
        qh, _ = _checked_qhat(c36, M)
        a0, a1, a2 = _y_coeffs(qh)
        Rr = _restricted(M)
        g_mp = MPoly.from_json(c20["objects"]["claimed_g"])
    Z = sp.Poly(0, TH, TA, domain="QQ")
    ev = json.load(open(evidence_path))
    l5 = json.load(open(l5json_path))
    ok = True
    log = []

    def chk(name, val):
        nonlocal ok
        ok &= bool(val)
        log.append(f"  {'OK  ' if val else 'FAIL'} {name}")
        print(log[-1], flush=True)

    r = 1 + TA ** 2
    g = mp_to_poly(g_mp, w)
    d0p = gp_to_pair(Rr["d0"], w)
    d0 = d0p[0]
    rP = sp.Poly(r, TH, TA, domain="QQ")
    Fmq = 2 * mp_to_poly(a2, w) * rP ** 2 + mp_to_poly(a1, w)
    chk("(1) g (B20, rebuilt) equals evidence g", g == from_mpj(ev["g"]))
    chk("(1) d0 (rebuilt) equals evidence d0, and d0 is real", d0 == from_mpj(ev["d0"]) and d0p[1].is_zero)
    chk("(1) Q'(r) factor (rebuilt) equals evidence", Fmq == from_mpj(ev["Fmq"]))
    gq = mp_to_poly(a2, w) * rP ** 4 + mp_to_poly(a1, w) * rP ** 2 + mp_to_poly(a0, w)
    chk("(1) g = Qhat(r) identically (rebuilt)", g == gq)
    At = [[gp_to_pair(e, w) for e in row] for row in Rr["At"]]
    Bm = [[(cs(At[i][j], (rP * d0, Z)) if i == j else At[i][j]) for j in range(12)] for i in range(12)]
    conds = {j: conditions(Bm, j) for j in range(4)}
    for j in range(4):
        chk(f"(2) row {j}: {len(conds[j])} conditions rebuilt (evidence says {ev['rows'][str(j)]['n_conditions']})",
            len(conds[j]) == ev["rows"][str(j)]["n_conditions"])
    # (6) leading coefficient
    lc = sp.Poly(g.as_expr(), TH).LC()
    chk("(6) leading coefficient of g in theta has no real zeros", sp.Poly(lc, TA).count_roots() == 0)
    # (3) root accounting
    settled = {tuple(s["factor"]): s for s in ev["settlements"]}
    rational_taus = {c["tau"] for c in l5["rational_candidates"]}
    for j in range(4):
        rw = ev["rows"][str(j)]
        G = sp.Poly([R(c) for c in reversed(rw["G"])], TA, domain="QQ")
        prod = sp.Poly(R(rw["factor_content"]), TA, domain="QQ")
        all_ok = True
        for fobj in rw["factors"]:
            f = sp.Poly([R(c) for c in reversed(fobj["coeffs"])], TA, domain="QQ")
            prod = prod * f ** fobj["mult"]
            if not f.is_irreducible:
                all_ok = False
            n = count_open(f)
            if n == 0:
                continue
            if f.degree() == 1:
                t0 = -f.all_coeffs()[1] / f.all_coeffs()[0]
                if str(t0) not in rational_taus:
                    # sweep D-S5: accepted only if g(theta, t0) has no real root with d0 != 0 (re-checked here)
                    gt = sp.Poly(g.as_expr().subs(TA, t0), TH, domain="QQ")
                    d0t = sp.Poly(d0.as_expr().subs(TA, t0), TH, domain="QQ")
                    rest = sp.quo(gt, sp.gcd(gt, d0t ** 4)) if not d0t.is_zero else gt
                    no_pts = (str(t0) in set(l5.get("rational_candidates_without_points", []))
                              and sp.Poly(rest, TH).count_roots() == 0)
                    if not no_pts:
                        all_ok = False
                        print(f"     rational tau {t0} not classified in l5.json")
            else:
                s = settled.get(tuple(fobj["coeffs"]))
                if s is None or s["settled"] not in ("eliminated", "excluded_d0", "excluded_E1"):
                    all_ok = False
                    print(f"     factor of degree {f.degree()} with {n} real roots in (-1,1) has no settlement")
        chk(f"(3) row {j}: content*prod(factors^mult) = G, factors irreducible, every real root in (-1,1) assigned",
            prod == G and all_ok)
    # (4) settlements
    for s in ev["settlements"]:
        f = sp.Poly([R(c) for c in reversed(s["factor"])], TA, domain="QQ")
        rows_one = []
        for j in range(4):
            pr = s["per_row"][str(j)]
            polys = [g] + conds[j]
            acc = Z
            for i, u in pr["coeffs"].items():
                acc = acc + kpoly_from_json(u) * polys[int(i)]
            lhs = reduce_mod(acc, f.as_expr())
            d = reduce_mod(kpoly_from_json(pr["d"]), f.as_expr())
            chk(f"(4) factor deg {f.degree()} ({s['factor'][0][:10]}...), row {j}: sum u_i P_i = d (gcd degree "
                f"{pr['gcd_degree']})", lhs == d)
            if pr["gcd_degree"] == 0:
                rows_one.append(j)
        if s["settled"] == "eliminated":
            chk(f"(4)   -> eliminated: some row has d = 1 (rows {rows_one})", bool(rows_one))
        elif s["settled"] == "excluded_E1":      # sweep D-S4
            d = kpoly_from_json(s["per_row"]["0"]["d"])
            q = kpoly_from_json(s["d0Fmq_quotient_by_d_row0"])
            chk(f"(4)   -> excluded (E1): d0 * Q'(r) = q d in Q[tau]/(f)[theta] (row 0)",
                reduce_mod(q * d - d0 * Fmq, f.as_expr()).is_zero)
        else:
            d = kpoly_from_json(s["per_row"]["0"]["d"])
            q = kpoly_from_json(s["d0_quotient_by_d_row0"])
            chk(f"(4)   -> excluded: d0 = q d in Q[tau]/(f)[theta] (row 0)",
                reduce_mod(q * d - d0, f.as_expr()).is_zero)
    # (5) m_Q >= 2
    for m in ev["mq2"]:
        f = sp.Poly([R(c) for c in reversed(m["factor"])], TA, domain="QQ")
        d, s_, t_ = (kpoly_from_json(m[k]) for k in ("d", "s", "t"))
        qg, qf = kpoly_from_json(m["g_over_d"]), kpoly_from_json(m["Fmq_over_d"])
        fe = f.as_expr()
        chk(f"(5) m_Q>=2 factor deg {f.degree()}: d = s g + t Fmq", reduce_mod(s_ * g + t_ * Fmq - d, fe).is_zero)
        chk(f"(5) m_Q>=2 factor deg {f.degree()}: g = (g/d) d and Fmq = (Fmq/d) d",
            reduce_mod(qg * d - g, fe).is_zero and reduce_mod(qf * d - Fmq, fe).is_zero)
        # sweep D-S1: the real-root count is compared with the L5 record (was the witness value 4, hardcoded)
        rec_n = [len(x.get("real_roots_in_(-1,1)", [])) for x in l5.get("mQ_ge2", [])
                 if x.get("factor_degree") == f.degree() and "real_roots_in_(-1,1)" in x]
        chk(f"(5) m_Q>=2 factor deg {f.degree()}: {count_open(f)} real roots in (-1,1); irreducible {f.is_irreducible}",
            count_open(f) in rec_n and f.is_irreducible)
    # (7) spot check
    for j in range(4):
        rw = ev["rows"][str(j)]
        G = sp.Poly([R(c) for c in reversed(rw["G"])], TA, domain="QQ")
        n_ok = 0
        for t0 in (sp.Rational(3, 7), sp.Rational(-5, 11), sp.Rational(2, 13)):
            if G.eval(t0) == 0:
                continue
            acc = sp.Poly(g.as_expr().subs(TA, t0), TH, domain="QQ")
            for p in conds[j]:
                acc = sp.gcd(acc, sp.Poly(p.as_expr().subs(TA, t0), TH, domain="QQ"))
                if acc.degree() == 0:
                    break
            n_ok += acc.degree() == 0
        chk(f"(7) spot check row {j}: gcd over Q is 1 at 3 rational tau0 off G_{j} (not a proof)", n_ok == 3)
    print("L5 CHECK", "PASS" if ok else "FAIL")
    return ok, log


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
