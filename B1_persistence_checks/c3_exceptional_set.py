# GEN43 persistence check C3 (exploratory; Claude-written 2026-11-29). Needs SymPy 1.14 and mpmath (as the repo).
"""C3: the exceptional set on the witness curve {g(mu_w, eps, tau) = 0}, i.e. where Proposition A's conditions can
fail: rank(A - r) < 8, r a multiple root of Qhat (dQhat/dx(r) = 0), or d0 = 0.  Also the folds (dg/dtau = 0).

Coordinates: mu = mu_w = sqrt(w), w = 823/47648, theta = mu*eps.  By parity (B15) every object becomes a
polynomial in (theta, tau) with rational (or Gaussian-rational) coefficients:  mu^a eps^b tau^t -> w^((a-b)/2)
theta^b tau^t.  G(theta, tau) := g(mu_w, theta/mu_w, tau).

Chart edge.  tau = +-1 (delta = 0) is excluded: the kernel chart degenerates there (B06), so minors of d0(A - r) mean
nothing at tau = +-1 and real roots with |tau| >= 1 - 1e-10 are not listed.

Rank condition.  rank(A - r) < 8 at a point forces EVERY 8x8 minor of d0(A - r) to vanish there.  This script uses
the three distinct minors found by C1 (one per certified point; two points share one).  For each minor N_k (real or
imaginary part, whichever is nonzero; both if both are), R_k(theta) := Res_tau(G, part).  Any theta-coordinate of a
rank exception is a common root of all R_k, hence a root of Rgcd := gcd_k R_k.
  * If Rgcd has no real root, the rank condition holds at EVERY real point of the witness curve (exact, given the
    SymPy computation: label EXACT-GEN).
  * Otherwise each real root theta0 is classified numerically (NUM): real tau in (-1, 1) with G(theta0, tau) = 0,
    and the numerical rank of A - r there.
Simple-root condition: Rh(theta) := Res_tau(G, h), h := 2 a2 r^2 + a1 (dQhat/dx(r) = 2 r h); real roots with a real
tau in (-1, 1) are listed (NUM classification).  d0: d0 depends on theta only; its real roots are listed with the real
tau of the curve there.  Folds: Res_tau(G, dG/dtau) real roots, listed the same way.
"""
import json
import os
import sys
import time

import mpmath as mp
import sympy as sp
from sympy.polys.matrices import DomainMatrix

import persist_common as pc

OUT = os.path.join(pc.HERE, "c3_result.json")
th, ta = sp.symbols("theta tau")
mp.mp.dps = 50
RING = sp.QQ_I[th, ta]


def W(Pt):
    return sp.Rational(Pt["w"].numerator, Pt["w"].denominator)


def gp_to_ring(e, w):
    s = 0
    for (a, b, pp, t), (cr, ci) in e.t.items():
        if pp or (a - b) % 2:
            raise SystemExit("pip present or parity violated")
        c = sp.Rational(cr.numerator, cr.denominator) + sp.I * sp.Rational(ci.numerator, ci.denominator)
        s += c * w ** ((a - b) // 2) * th ** b * ta ** t
    return RING.from_sympy(sp.expand(s))


def mp_to_poly(m, w):
    s = 0
    for e, c in m.t.items():
        if e[0] or (e[1] - e[2]) % 2:
            raise SystemExit("x present or parity violated")
        s += sp.Rational(c.numerator, c.denominator) * w ** ((e[1] - e[2]) // 2) * th ** e[2] * ta ** e[3]
    return sp.Poly(s, th, ta)


def split_re_im(poly_ring_elem):
    p = sp.Poly(RING.to_sympy(poly_ring_elem), th, ta)
    re = sum((sp.re(c) * th ** i * ta ** j for (i, j), c in p.terms()), sp.Integer(0))
    im = sum((sp.im(c) * th ** i * ta ** j for (i, j), c in p.terms()), sp.Integer(0))
    return sp.Poly(re, th, ta), sp.Poly(im, th, ta)


def real_roots_theta(R):
    """Real roots of a univariate polynomial in theta: exact isolating intervals (SymPy), refined to width 1e-30."""
    if R.degree() <= 0:
        return []
    out = []
    for (lo, hi), _m in R.intervals(eps=sp.Rational(1, 10 ** 30)):
        mid = (sp.Rational(lo) + sp.Rational(hi)) / 2
        out.append({"interval": [str(lo), str(hi)], "theta": mp.mpf(mid.p) / mid.q})
    return out


def curve_taus(G, theta0):
    """Real tau in (-1, 1) with G(theta0, tau) = 0 (numerical)."""
    coeffs = sp.Poly(G.as_expr(), ta).all_coeffs()
    cs = [mp.mpf(0)] * len(coeffs)
    for k, c in enumerate(coeffs):
        cp = sp.Poly(c, th)
        cs[k] = mp.polyval([mp.mpf(sp.Rational(z).p) / sp.Rational(z).q for z in cp.all_coeffs()], theta0) if cp.degree() >= 0 else mp.mpf(0)
    roots = mp.polyroots(cs, maxsteps=200, extraprec=200)
    out = []
    for z in roots:
        if abs(mp.im(z)) < mp.mpf(10) ** -12 and abs(mp.re(z)) < 1 - mp.mpf(10) ** -10:
            if all(abs(mp.re(z) - u) > mp.mpf(10) ** -20 for u in out):
                out.append(mp.re(z))
    return out


def pev(Pl, theta0, tau0):
    s = mp.mpf(0)
    for (i, j), c in Pl.terms():
        c = sp.Rational(c)
        s += mp.mpf(c.p) / c.q * theta0 ** i * tau0 ** j
    return s


def pscale(Pl, theta0, tau0):
    s = mp.mpf(0)
    for (i, j), c in Pl.terms():
        c = sp.Rational(c)
        s += abs(mp.mpf(c.p) / c.q * theta0 ** i * tau0 ** j)
    return s


def main():
    t0 = time.time()
    files = pc.b36_files()
    P0 = pc.load_point(files[0])
    w = W(P0)
    mu_w = mp.sqrt(mp.mpf(P0["w"].numerator) / P0["w"].denominator)
    At, D0g = P0["R"]["At"], P0["R"]["d0"]
    D0 = gp_to_ring(D0g, w)
    r = RING.from_sympy(1 + ta ** 2)
    G = mp_to_poly(pc.b20_g(), w)
    a0, a1, a2 = pc._y_coeffs(P0["qh"])
    rr = pc.r_poly()
    h = mp_to_poly(a2 * rr * rr * pc.MPoly.const(4, 2) + a1, w)
    with open(os.path.join(pc.HERE, "c1_result.json"), encoding="utf-8") as fh:
        c1 = json.load(fh)
    minors = []
    for p in c1["points"]:
        key = (tuple(p["minor_rows"]), tuple(p["minor_cols"]))
        if key not in [m[0] for m in minors]:
            minors.append((key, p["point"]))
    Bfull = [[gp_to_ring(At[i][j], w) - (r * D0 if i == j else RING.zero) for j in range(12)] for i in range(12)]
    log = {"G_degrees": [G.degree(th), G.degree(ta)], "minors": []}
    res_list = []
    for (rows, cols), name in minors:
        t1 = time.time()
        N = DomainMatrix([[Bfull[i][j] for j in cols] for i in rows], (8, 8), RING).det()
        NR, NI = split_re_im(N)
        parts = [x for x in (NR, NI) if not x.is_zero]
        for part in parts:
            R = sp.Poly(sp.resultant(G.as_expr(), part.as_expr(), ta), th)
            res_list.append(R)
        log["minors"].append({"rows": list(rows), "cols": list(cols), "from_point": name,
                              "N_degrees": [max(p.degree(th) for p in parts), max(p.degree(ta) for p in parts)],
                              "nonzero_parts": ["re" if not NR.is_zero else None, "im" if not NI.is_zero else None],
                              "seconds": round(time.time() - t1, 1)})
        print(f"minor from {name}: N degrees (theta, tau) = {log['minors'][-1]['N_degrees']}, "
              f"{round(time.time() - t1, 1)} s")
    Rg = res_list[0]
    for R in res_list[1:]:
        Rg = sp.gcd(Rg, R)
    Rg = sp.Poly(Rg, th)
    rank_roots = real_roots_theta(Rg)
    rank_exc, rank_cand = [], 0
    Bnum = [[RING.to_sympy(Bfull[i][j]) for j in range(12)] for i in range(12)]
    Bpol = [[sp.Poly(Bnum[i][j], th, ta) for j in range(12)] for i in range(12)]
    for z in rank_roots:
        for tau0 in curve_taus(G, z["theta"]):
            rank_cand += 1
            Mx = mp.matrix(12, 12)
            for i in range(12):
                for j in range(12):
                    v = mp.mpc(0)
                    for (a, b), c in Bpol[i][j].terms():
                        cr, ci = sp.Rational(sp.re(c)), sp.Rational(sp.im(c))
                        v += mp.mpc(mp.mpf(cr.p) / cr.q, mp.mpf(ci.p) / ci.q) * z["theta"] ** a * tau0 ** b
                    Mx[i, j] = v
            sv = sorted([abs(x) for x in mp.svd_c(Mx, compute_uv=False)], reverse=True)
            d0v = pev(sp.Poly(RING.to_sympy(D0), th, ta), z["theta"], tau0)
            rec = {"theta": float(z["theta"]), "eps": float(z["theta"] / mu_w), "tau": float(tau0),
                   "s8_over_s1": float(sv[7] / sv[0]), "d0": float(d0v)}
            if sv[7] / sv[0] < mp.mpf(10) ** -12:
                rank_exc.append(rec)
    print(f"rank condition: gcd of {len(res_list)} resultants has degree {Rg.degree()}, {len(rank_roots)} real "
          f"roots, {rank_cand} real curve candidates with |tau| < 1, of which {len(rank_exc)} have numerical rank "
          f"of d0(A - r) below 8:")
    for p in rank_exc:
        print(f"     eps = {p['eps']:+.5f}, tau = {p['tau']:+.5f}, d0 = {p['d0']:+.1e}"
              + ("  (d0 = 0: already excluded, H3 fails)" if abs(p['d0']) < 1e-15 else "  ** d0 != 0: GENUINE **"))

    def listing(R, label, cond):
        pts, spurious = [], 0
        for z in real_roots_theta(R):
            for tau0 in curve_taus(G, z["theta"]):
                sc = pscale(cond, z["theta"], tau0)
                rel = abs(pev(cond, z["theta"], tau0)) / sc if sc else mp.mpf(0)
                if rel > mp.mpf(10) ** -25:
                    spurious += 1
                    continue
                pts.append({"theta": float(z["theta"]), "eps": float(z["theta"] / mu_w), "tau": float(tau0),
                            "relative_residual": float(rel)})
        print(f"{label}: {len(pts)} real curve points with |tau| < 1 (spurious candidates removed: {spurious})")
        for p in pts:
            print(f"     eps = {p['eps']:+.5f}, tau = {p['tau']:+.5f}")
        return pts

    Rh = sp.Poly(sp.resultant(G.as_expr(), h.as_expr(), ta), th)
    simple_exc = listing(Rh, "simple-root condition fails (dQhat/dx(r) = 0)", h)
    d0p = sp.Poly(RING.to_sympy(D0), th, ta)
    if d0p.degree(ta) > 0:
        raise SystemExit("d0 depends on tau?")
    d0_exc = listing(sp.Poly(d0p.as_expr(), th), "d0 = 0 (H3 fails; boundary of the crossing set)", d0p)
    Rf = sp.Poly(sp.resultant(G.as_expr(), sp.diff(G.as_expr(), ta), ta), th)
    folds = listing(Rf, "folds or singular points (dg/dtau = 0; tau = 0 is automatic, g is even in tau)", sp.Poly(sp.diff(G.as_expr(), ta), th, ta))
    out = {"check": "C3 exceptional set on the witness curve", "status": "EXPLORATORY (Claude-run); "
           "resultants and gcd by SymPy (EXACT-GEN); classification of real points numerical (NUM)",
           "log": log, "rank_gcd_degree": Rg.degree(), "rank_exceptions": rank_exc,
           "rank_exceptions_with_d0_nonzero": [p for p in rank_exc if abs(p["d0"]) >= 1e-15],
           "simple_root_exceptions": simple_exc, "d0_zeros_on_curve": d0_exc, "folds": folds,
           "seconds": round(time.time() - t0, 1)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print("C3 DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
