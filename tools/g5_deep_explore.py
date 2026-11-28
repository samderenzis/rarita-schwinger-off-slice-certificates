"""G-5 deep exploration (B4). EXPLORATORY: generator-side exact algebra (SymPy, tag EXACT-GEN) and
high-precision numerics (mpmath, tag NUM). Nothing here is proof authority; anything that matters is
promoted to an M-V certificate separately. Frozen files are read only through the M0-verified bundle.

Usage (from the folder containing gen43_trackb/ and tools/; needs SymPy 1.14 and mpmath):
    python tools/g5_deep_explore.py --out DIR [--sections S1,S2,...]
Writes DIR/deep_results.json and DIR/DEEP_REPORT.md.

Pre-registration: GEN43_DEEP_EXPLORE_PREREGISTRATION_2026-11-26_2110.md (written before the first run).
"""
import argparse
import json
import os
import pickle
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import mpmath as mp          # noqa: E402
import sympy as sp           # noqa: E402
from sympy import Rational as Q  # noqa: E402

from gen43_trackb.stageb import g5_model as GM            # noqa: E402
from gen43_trackb.stageb import m2b_generate as GEN       # noqa: E402

mu, tau, X = GEN.mu, GEN.tau, GEN.X
eps = GM.eps
Y, V, NU = sp.symbols("y v nu")
M2 = Q(823, 142944)
W2 = 3 * M2                                               # witness mu^2 (lam^2 = 1/2)
RES = {}
LOG = []


def say(s=""):
    print(s, flush=True)
    LOG.append(s)


def rat(z):
    z = sp.Rational(z)
    return str(z)


# ---------------------------------------------------------------- data
def load_data(cache):
    if os.path.exists(cache):
        with open(cache, "rb") as f:
            return pickle.load(f)
    t = time.time()
    d = GEN.compute()
    Qh = d["Qhat"]
    P = sp.Poly(sp.expand(Qh.subs(X ** 2, Y)), Y)
    d["a"] = [P.coeff_monomial(Y ** k) for k in (0, 1, 2)]          # a0, a1, a2
    with open(cache, "wb") as f:
        pickle.dump(d, f)
    say(f"[data] generator compute {time.time() - t:.1f}s")
    return d


def even_to(p, sub_mu2=None, sub_eps2=None):
    """p even in mu and eps -> substitute mu^2 and/or eps^2 (exact)."""
    pp = sp.Poly(sp.expand(p), mu, eps, tau, X)
    out = 0
    for (a, b, c, e), co in pp.terms():
        assert a % 2 == 0 and b % 2 == 0, "odd power"
        f = co * tau ** c * X ** e
        f *= (sub_mu2 ** (a // 2)) if sub_mu2 is not None else mu ** a
        f *= (sub_eps2 ** (b // 2)) if sub_eps2 is not None else eps ** b
        out += f
    return sp.expand(out)


def mpc_of(z, prec=70):
    """Full-precision conversion of an exact SymPy number to mpmath (no float64 step)."""
    re, im = sp.N(sp.re(z), prec), sp.N(sp.im(z), prec)
    return mp.mpc(mp.mpf(str(re)), mp.mpf(str(im)))


def mp_matrix(M, prec=70):
    return mp.matrix([[mpc_of(M[i, j], prec) for j in range(M.shape[1])] for i in range(M.shape[0])])


class FastEval:
    """Exact evaluator of a polynomial in (mu, eps, tau) with Fractions."""

    def __init__(self, p):
        self.t = [(tuple(int(k) for k in m), Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)))
                  for m, c in sp.Poly(sp.expand(p), mu, eps, tau).terms()]

    def __call__(self, m, e, t):
        s = Fraction(0)
        for (a, b, c), co in self.t:
            s += co * m ** a * e ** b * t ** c
        return s


# ---------------------------------------------------------------- S1 thresholds
def S1(d):
    say("S1  crossing thresholds at the witness (EXACT-GEN)")
    a0, a1, a2 = d["a"]
    r = 1 + tau ** 2
    g = sp.expand(a2 * r ** 4 + a1 * r ** 2 + a0)
    gw = even_to(g, sub_mu2=W2, sub_eps2=V)
    out = {}
    for name, t0, A, B, C in (("eps_L (tau = 0)", 0, 34404, 12, 5659689), ("eps_U (tau = 1)", 1, 58228, 20, 1645345)):
        p = sp.Poly(sp.expand(gw.subs(tau, t0)), V)
        mpoly = sp.Poly((823 * V - A) ** 2 - B ** 2 * C, V)
        rem = sp.rem(p, mpoly)
        root = sp.sqrt((A - B * sp.sqrt(C)) / Q(823))
        fac = [str(f.as_expr()) for f, k in sp.factor_list(p)[1]]
        out[name] = {"divisible_by_frozen_quadratic": rem.is_zero, "frozen_value": float(sp.N(root, 15)),
                     "factors_in_v": fac}
        say(f"    {name}: g(mu_w, eps, {t0}) divisible by (823 v - {A})^2 - {B}^2*{C}: {rem.is_zero};"
            f" frozen eps = {sp.N(root, 10)}")
    RES["S1"] = out
    d["g"] = g
    return g


# ---------------------------------------------------------------- S2 crossing counts
def S2(d):
    say("S2  number of crossings tau in (0, 1) over a rational (mu, eps) grid (exact Sturm, EXACT-GEN)")
    g = d.get("g") or S1(d)
    d0 = d["d0"]
    mus = [Q(1, 20), Q(1, 10), Q(13, 100), Q(131, 1000), Q(3, 20), Q(17, 100), Q(1, 5), Q(1, 4)]
    epss = [Q(0), Q(1, 100), Q(1, 10), Q(1, 2), Q(1), Q(2), Q(5, 2), Q(27, 10), Q(4), Q(6), Q(63, 10), Q(8), Q(9)]
    table = []
    for m0 in mus:
        row = []
        for e0 in epss:
            dv = d0.subs({mu: m0, eps: e0})
            if dv == 0:
                row.append("d0=0")
                continue
            p = sp.Poly(sp.expand(g.subs({mu: m0, eps: e0})), tau)
            n = p.count_roots(0, 1) if not p.is_zero else "identically 0"
            # exclude endpoints
            n_end = sum(1 for t0 in (0, 1) if p.eval(t0) == 0)
            row.append(f"{n - n_end}{'*' if dv < 0 else ''}" + (f"+{n_end}end" if n_end else ""))
        table.append({"mu": rat(m0), "lam2": float(m0 ** 2 / (6 * M2)), "counts": dict(zip([rat(e) for e in epss], row))})
        say(f"    mu={rat(m0):>9} (lam^2={float(m0 ** 2 / (6 * M2)):.4f}): " + " ".join(f"{rat(e)}:{c}" for e, c in zip(epss, row)))
    say("    (* = det S0 < 0 there; d0=0 = det S0 vanishes; +kend = roots at tau = 0 or 1)")
    RES["S2"] = table


# ---------------------------------------------------------------- S3/S4 phase map
def classify(A2, A1, A0, r2):
    disc = A1 * A1 - 4 * A2 * A0
    if A2 == 0:
        return "d0=0", None
    if disc < 0:
        return "complex", None
    import math
    # exact bin decisions using signs (rational point)
    def side(c):
        pv = (A2 * c * c + A1 * c + A0) * (1 if A2 > 0 else -1)
        vv = (-A1 - 2 * A2 * c) * (1 if A2 > 0 else -1)
        if disc == 0:
            return (2, 0, 0) if vv < 0 else ((0, 2, 0) if vv == 0 else (0, 0, 2))
        if pv < 0:
            return (1, 0, 1)
        if pv == 0:
            return (0, 1, 1) if vv > 0 else (1, 1, 0)
        return (0, 0, 2) if vv > 0 else (2, 0, 0)
    b0, e0_, _ = side(Fraction(0))
    _, eL, aL = side(r2)
    ymax = (-A1 + (1 if A2 > 0 else -1) * mp.sqrt(mp.mpf(disc.numerator) / disc.denominator)) / (2 * A2) if True else None
    key = f"neg{b0}/zero{e0_}/in{2 - b0 - e0_ - eL - aL}/on{eL}/out{aL}"
    return key, float(ymax / r2) if A2 else None


def S3(d):
    say("S3  phase map of the extra roots y = x^2 over (mu, eps, tau) (exact signs, EXACT-GEN)")
    a0, a1, a2 = [FastEval(p) for p in d["a"]]
    mus = [Fraction(k, 100) for k in (2, 5, 8, 10, 13, 15, 18, 20, 25, 30)]
    epss = [Fraction(k, 2) for k in range(-24, 25, 2)]
    taus = [Fraction(k, 20) for k in range(0, 21)]
    counts = {}
    special = []
    s4 = []
    for m0 in mus:
        for e0 in epss:
            best = None
            for t0 in taus:
                r2 = (1 + t0 * t0) ** 2
                key, ratio = classify(a2(m0, e0, t0), a1(m0, e0, t0), a0(m0, e0, t0), r2)
                d0s = a2(m0, e0, t0)
                tag = key + ("|d0<0" if d0s < 0 else "")
                counts[tag] = counts.get(tag, 0) + 1
                if key in ("complex",) or key.startswith("neg1") or key.startswith("neg2") or "zero1" in key:
                    special.append({"mu": str(m0), "eps": str(e0), "tau": str(t0), "class": key, "d0_sign": (d0s > 0) - (d0s < 0)})
                if ratio is not None and (best is None or ratio > best[0]):
                    best = (ratio, str(t0))
            s4.append({"mu": str(m0), "eps": str(e0), "max_y_over_r2": best[0] if best else None, "at_tau": best[1] if best else None})
    say(f"    {len(mus) * len(epss) * len(taus)} points; classes: " + "; ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    say(f"    points with complex or negative extra roots: {len(special)}")
    for s in special[:12]:
        say(f"      {s}")
    RES["S3"] = {"class_counts": counts, "special_points": special, "grid": {"mu": [str(z) for z in mus], "eps": [str(z) for z in epss], "tau": [str(z) for z in taus]}}
    RES["S4"] = s4
    w = [z for z in s4 if z["mu"] in ("13/100",)]
    say("S4  max over tau of y_max/r^2 at mu = 13/100 (near the witness): " +
        ", ".join(f"eps={z['eps']}: {z['max_y_over_r2']:.4f}@tau={z['at_tau']}" for z in w if z['max_y_over_r2'] is not None and Fraction(z['eps']) >= 0))


# ---------------------------------------------------------------- S5 triple crossings
def S5(d):
    say("S5  real triple crossings at the witness: Qhat(r) = d/dy Qhat(r) = 0 (resultant in tau, EXACT-GEN)")
    a0, a1, a2 = d["a"]
    r2 = (1 + tau ** 2) ** 2
    g = d.get("g") or S1(d)
    h = sp.expand(2 * a2 * r2 + a1)
    gw = sp.Poly(even_to(g, sub_mu2=W2, sub_eps2=V), tau)
    hw = sp.Poly(even_to(h, sub_mu2=W2, sub_eps2=V), tau)
    t = time.time()
    R = sp.resultant(gw.as_expr(), hw.as_expr(), tau)
    R = sp.Poly(sp.expand(R), V)
    say(f"    resultant degree in v = eps^2: {R.degree()} ({time.time() - t:.1f}s)")
    fl = sp.factor_list(R)
    out = []
    for f, k in fl[1]:
        f = sp.Poly(f, V)
        for rt in f.real_roots():
            if rt <= 0:
                if rt == 0:
                    out.append({"eps": 0.0, "factor_degree": f.degree(), "note": "slice"})
                continue
            e = float(sp.sqrt(sp.N(rt, 40)))
            # the common tau
            gt = sp.Poly(gw.as_expr().subs(V, sp.N(rt, 60)), tau)
            ht = sp.Poly(hw.as_expr().subs(V, sp.N(rt, 60)), tau)
            taus = [complex(z) for z in sp.Poly(gt, tau).nroots(n=40, maxsteps=200)]
            common = [z.real for z in taus if abs(z.imag) < 1e-12 and abs(complex(ht.eval(z.real))) < 1e-6 * max(1, abs(complex(ht.eval(0))))]
            out.append({"eps": e, "factor_degree": f.degree(), "common_real_tau": common})
    out.sort(key=lambda z: z["eps"])
    for o in out:
        say(f"    eps = {o['eps']:.6f}   (factor degree {o['factor_degree']})  common real tau: {o.get('common_real_tau', o.get('note'))}")
    RES["S5"] = out


# ---------------------------------------------------------------- S6' / S7 exact ranks at slice points
def A_at_slice(d, t0):
    At, d0 = d["At"], d["d0"]
    def ev(e):
        p = sp.Poly(sp.expand(e.subs({eps: 0, tau: t0})), mu)
        return sum(c * W2 ** (a // 2) for (a,), c in p.terms()) if not p.is_zero else 0
    return At.applyfunc(ev) / ev(d0)


def rank_seq(B, kmax=13):
    rho = [B.shape[0]]
    P = sp.eye(B.shape[0])
    for _ in range(kmax):
        P = P * B
        rho.append(P.rank())
        if rho[-1] == rho[-2]:
            break
    return rho


def S6p(d):
    say("S6' nature of the slice double root y0 of Qhat (exact ranks of (A^2 - y0)^k, EXACT-GEN)")
    a0, a1, a2 = d["a"]
    out = []
    for t0 in (Q(0), Q(1, 20), Q(1, 5), Q(1, 2), Q(9, 10)):
        A = A_at_slice(d, t0)
        A2v = even_to(a2, sub_mu2=W2).subs({eps: 0, tau: t0})
        A1v = even_to(a1, sub_mu2=W2).subs({eps: 0, tau: t0})
        y0 = sp.Rational(-A1v / (2 * A2v))
        rho = rank_seq(A * A - y0 * sp.eye(12))
        r2 = (1 + t0 ** 2) ** 2
        out.append({"tau": rat(t0), "y0": rat(y0), "y0_over_r2": float(y0 / r2), "ranks_A2_minus_y0": rho})
        say(f"    tau={rat(t0):>5}: y0/r^2 = {float(y0 / r2):.6f}; ranks (A^2 - y0)^k = {rho}  ->  "
            + ("Jordan structure" if len(rho) > 2 and rho[1] != rho[2] else "semisimple"))
    RES["S6p"] = out


def S6(d):
    say("S6  eigenvalue splitting near the slice crossing vs eps at tau = 1/10 (NUM, 50 digits)")
    mp.mp.dps = 50
    At, d0 = d["At"], d["d0"]
    muw = sp.sqrt(W2)
    t0 = Q(1, 10)
    r = mp.mpf(101) / 100
    pts = []
    for k in range(2, 9):
        e0 = Q(1, 10 ** k)
        M = (At / d0).subs({mu: muw, eps: e0, tau: t0})
        A = mp_matrix(M)
        ev = mp.eig(A, left=False, right=False)
        devs = sorted(abs(z - r) for z in ev)
        # the 4 light eigenvalues are exactly r (certified light factor); the next one is the extra root nearest r
        pts.append((float(e0), float(devs[4]), float(devs[3])))
    import math
    slopes = [math.log(pts[i + 1][1] / pts[i][1]) / math.log(pts[i + 1][0] / pts[i][0]) for i in range(len(pts) - 1) if pts[i][1] > 0 and pts[i + 1][1] > 0]
    # tau direction on the slice (eps = 0)
    pts_t = []
    for k in range(2, 9):
        dt = Q(1, 10 ** k)
        M = (At / d0).subs({mu: muw, eps: 0, tau: t0 + dt})
        rt = 1 + (t0 + dt) ** 2
        ev = mp.eig(mp_matrix(M), left=False, right=False)
        devs = sorted(abs(z - mpc_of(rt)) for z in ev)
        pts_t.append((float(dt), float(devs[4])))
    slopes_t = [math.log(pts_t[i + 1][1] / pts_t[i][1]) / math.log(pts_t[i + 1][0] / pts_t[i][0]) for i in range(len(pts_t) - 1)]
    say("    tau direction (eps = 0): " + ", ".join(f"{a:.0e}: {b:.3e}" for a, b in pts_t) + f"; slopes {[round(z, 4) for z in slopes_t]}")
    RES["S6_tau"] = {"points": pts_t, "slopes": slopes_t}
    say("    |eigenvalue - r|: 4th smallest (light, should be ~0) and 5th (extra root) vs eps: "
        + ", ".join(f"{e:.0e}: {l:.1e} / {v:.3e}" for e, v, l in pts))
    say(f"    log-log slopes: {[round(s, 4) for s in slopes]}  (1/2 => square-root splitting; 1 => linear)")
    RES["S6"] = {"points": pts, "slopes": slopes}


def S7(d):
    say("S7  full P (constraint modes included) at the slice crossing and off it, pi' in {1/2, 1, 2} (exact ranks, EXACT-GEN)")
    out = []
    for pv in (Q(1, 2), Q(1), Q(2)):
        W = GM.G5(b1_=1, b2_=Q(1, 3), pip_=pv)
        for t0 in (Q(1, 10), Q(1, 5)):
            v = (2 * t0, 0, 1 - t0 ** 2, 0)
            B = W.Bnum(v).applyfunc(GEN.to_mu)
            d0 = GEN.to_mu(W.d0)
            def ev(e):
                p = sp.Poly(sp.expand(e.subs(eps, 0)), mu)
                return sum(c * W2 ** (a // 2) for (a,), c in p.terms()) if not p.is_zero else 0
            P = (W.MM.inv() * B.applyfunc(ev)) / ev(d0)
            r = 1 + t0 ** 2
            rho = rank_seq(P - r * sp.eye(16))
            out.append({"pip": rat(pv), "tau": rat(t0), "ranks_P_minus_r": rho})
            say(f"    pi'={rat(pv):>3} tau={rat(t0):>5}: ranks (P - r)^k = {rho}  (16 - rank = geometric multiplicity {16 - rho[1]})")
    RES["S7"] = out


# ---------------------------------------------------------------- S8 other backgrounds
def S8(d):
    say("S8  other backgrounds: zero blocks, R8, light factor (M-V exact construction)")
    from gen43_trackb.mv import g5 as G
    from gen43_trackb.mv import g5_claims as GC
    from gen43_trackb.mv.gpoly import GPoly, det_cofactor
    out = []
    for b1, b2 in ((1, Fraction(1, 3)), (1, Fraction(1, 2)), (1, 1), (Fraction(1, 2), Fraction(1, 3)), (2, Fraction(1, 5))):
        t = time.time()
        M = G.model("ray", b1, b2, Fraction(823, 142944))
        R = GC._restricted(M)
        At, D = R["At"], R["d0"]
        zb, _ = GC._zero_blocks(At, GC.REQ_ZERO)
        tt = GPoly.var(4, 3)
        rr = GPoly.const(4, 1) + tt * tt
        r8 = None
        light = None
        if zb:
            r8 = True
            for a, b in ((0, 4), (8, 12)):
                Mk = [[At[i][j] - (rr * D if i == j else GPoly(4)) for j in range(a, b)] for i in range(a, b)]
                if any(not v.is_zero() for _, _, v in G.minors(Mk, 3)):
                    r8 = False
            X_ = [[GC._drop_pip(e) for e in row] for row in At]
            Dx = GC._drop_pip(D)
            x = GPoly.var(4, 0)
            r4 = GPoly.const(4, 1) + GPoly.var(4, 3) * GPoly.var(4, 3)
            lf = (x - r4) * (x - r4) * (x + r4) * (x + r4)
            light = all((det_cofactor([[(x * Dx if i == j else GPoly(4)) - X_[i][j] for j in range(a, b)] for i in range(a, b)])
                         - Dx * Dx * Dx * Dx * lf).is_zero() for a, b in ((0, 4), (8, 12)))
        out.append({"b1": str(b1), "b2": str(b2), "zero_blocks": zb, "R8_block_bound": r8, "light_factor_(x^2-r^2)^4": light,
                    "seconds": round(time.time() - t, 1)})
        say(f"    b1={b1}, b2={b2}: zero blocks {zb}; R8 block bound {r8}; (x^2 - r^2)^4 factor {light}")
    RES["S8"] = out


# ---------------------------------------------------------------- S9 conditioning
def S9(d):
    say("S9  eigenvector conditioning vs distance to the off-slice crossing (NUM)")
    mp.mp.dps = 40
    At, d0 = d["At"], d["d0"]
    g = d.get("g") or S1(d)
    muw = sp.sqrt(W2)
    e0 = Q(1, 2)
    gt = sp.Poly(sp.expand(g.subs({mu: muw, eps: e0})), tau)
    roots = sorted(float(sp.re(z)) for z in gt.nroots(n=30) if abs(sp.im(z)) < 1e-20 and 0 < sp.re(z) < 1)
    say(f"    crossings in (0,1) at eps = 1/2: {roots}")
    out = []
    if roots:
        tc = roots[0]
        for k in range(1, 7):
            dt = 10.0 ** (-k)
            t0 = sp.Rational(str(tc + dt))
            M = (At / d0).subs({mu: muw, eps: e0, tau: t0})
            A = mp_matrix(M)
            E, Vv = mp.eig(A)
            # normalize columns so cond(V) is the standard eigenvector condition number
            for j in range(12):
                nj = mp.norm(Vv[:, j], 2)
                for i in range(12):
                    Vv[i, j] /= nj
            cond = mp.norm(Vv, 2) * mp.norm(mp.inverse(Vv), 2)
            out.append((dt, float(cond)))
        import math
        sl = [math.log(out[i + 1][1] / out[i][1]) / math.log(out[i + 1][0] / out[i][0]) for i in range(len(out) - 1)]
        say("    cond(V) vs delta tau: " + ", ".join(f"{a:.0e}: {b:.3e}" for a, b in out))
        say(f"    log-log slopes: {[round(s, 3) for s in sl]}")
        RES["S9"] = {"crossings": roots, "cond": out, "slopes": sl}


SECTIONS = {"S1": S1, "S2": S2, "S3": S3, "S5": S5, "S6p": S6p, "S6": S6, "S7": S7, "S8": S8, "S9": S9}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--sections", default=None, help="comma-separated; default: all")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    d = load_data(os.path.join(a.out, "generator_cache.pkl"))
    prev = os.path.join(a.out, "deep_results.json")
    if os.path.exists(prev):                                    # merge with earlier runs into the same folder
        with open(prev, "r", encoding="utf-8") as f:
            RES.update(json.load(f))
    for s in (a.sections.split(",") if a.sections else list(SECTIONS)):
        t = time.time()
        SECTIONS[s](d)
        say(f"    [{s} {time.time() - t:.1f}s]")
        with open(os.path.join(a.out, "deep_results.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(RES, f, indent=1, sort_keys=True, default=str)
    with open(os.path.join(a.out, "DEEP_LOG.txt"), "a", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(LOG) + "\n")



# ---------------------------------------------------------------- S10 hyperbolicity inside the slice component
def S10(d):
    """Exact scan of the det S0 != 0 component C0 that contains the slice segment 0 < lam^2 < lam2_*: for each mu,
    |eps| below the first det S0 zero; count points where an extra root y is non-real or negative."""
    say("S10 extra roots inside the slice component C0 (exact signs, EXACT-GEN)")
    a0, a1, a2 = [FastEval(p) for p in d["a"]]
    b, c, a, a3, b3 = 1560853184, 49695209, 19607152, 39214304, 141895744
    mus = [Fraction(k, 200) for k in range(2, 36)]            # 0.01 .. 0.175 (< 0.17843)
    taus = [Fraction(k, 40) for k in range(0, 41)]
    bad = []
    n = 0
    for m0 in mus:
        e12 = abs((b * m0 * m0 - c) / (a * m0))             # first zero (f1, f2) in |eps|
        e34 = (b3 * m0 * m0 + c) / (a3 * m0)               # f3, f4
        emax = min(e12, e34)
        epss = [emax * Fraction(k, 20) for k in range(-19, 20)]
        for e0 in epss:
            for t0 in taus:
                n += 1
                key, _ = classify(a2(m0, e0, t0), a1(m0, e0, t0), a0(m0, e0, t0), (1 + t0 * t0) ** 2)
                if key in ("complex", "d0=0") or key.startswith("neg1") or key.startswith("neg2") or "zero1" in key or "zero2" in key:
                    bad.append({"mu": str(m0), "eps": str(e0), "tau": str(t0), "class": key})
    say(f"    {n} exact points in C0 (|eps| < 0.95 x first det S0 zero, 0.01 <= mu <= 0.175, tau in [0,1]);"
        f" non-real or non-positive extra roots: {len(bad)}")
    for z in bad[:10]:
        say(f"      {z}")
    RES["S10"] = {"points": n, "bad": bad}


def S11(d):
    """Slice window: on eps = 0 the crossing exists for tau in (0,1) only for lam^2 between the roots of
    g(mu, 0, 0) and g(mu, 0, 1) in mu^2 (exact)."""
    say("S11 lam^2 window for light-cone crossings on the slice (exact, EXACT-GEN)")
    g = d.get("g") or S1(d)
    out = {}
    for t0 in (0, 1):
        p = sp.Poly(even_to(g.subs(tau, t0), sub_mu2=V, sub_eps2=0), V)
        rts = [rt for rt in p.real_roots() if rt > 0]
        out[f"tau={t0}"] = [{"mu2": str(rt), "lam2": float(sp.N(rt / (6 * M2), 15))} for rt in rts]
        say(f"    g(mu, 0, {t0}) = 0 at lam^2 = " + ", ".join(f"{float(sp.N(rt / (6 * M2), 12)):.10f}" for rt in rts))
    RES["S11"] = out


SECTIONS.update({"S10": S10, "S11": S11})



def S12(d):
    """N1 redone at full precision (B3's N1 passed entries through float64)."""
    say("S12 N1 at full precision: ||exp(-i s A)|| (NUM, 40 digits, coordinate norm in the K basis)")
    mp.mp.dps = 40
    At, d0 = d["At"], d["d0"]
    muw = sp.sqrt(W2)
    out = []
    for label, e0, t0 in (("slice crossing", 0, Q(1, 10)), ("slice, off crossing", 0, Q(1, 5)), ("eps=1/2, tau=1/10", Q(1, 2), Q(1, 10))):
        A = mp_matrix((At / d0).subs({mu: muw, eps: e0, tau: t0}), 60)
        vals = []
        for s_ in (1, 10, 100, 1000):
            E = mp.expm(-1j * s_ * A)
            vals.append((s_, float(max(mp.svd_c(E, compute_uv=False)))))
        out.append({"point": label, "norms": vals})
        say(f"    {label}: " + ", ".join(f"s={a}: {b:.4g}" for a, b in vals))
    RES["S12"] = out


SECTIONS.update({"S12": S12})



def S13(d):
    """Off-light degenerate direction: along tau = 0, D (disc_y = eps^2 mu^2 D) is a perfect square; on its zero curve
    the extra roots coincide off the light cone. Exact rank test of (A^2 - y0)^k over Q(i, sqrt(v)) (SymPy DomainMatrix)."""
    from sympy.polys.matrices import DomainMatrix
    say("S13 tau = 0: D is a perfect square; nature of the off-light double root (exact over Q(i, sqrt v), EXACT-GEN)")
    a0, a1, a2 = d["a"]
    At, d0 = d["At"], d["d0"]
    disc = sp.expand(a1 ** 2 - 4 * a2 * a0)
    D = sp.cancel(disc / (eps ** 2 * mu ** 2))
    D0 = sp.factor(sp.expand(D.subs(tau, 0)))
    base_, expo = (D0.as_numer_denom()[0].as_base_exp())
    is_square = (expo == 2) or all(k % 2 == 0 for _, k in sp.factor_list(sp.expand(D.subs(tau, 0)))[1])
    say(f"    D(mu, eps, 0) is a perfect square: {is_square}")
    fl = [f for f, k in sp.factor_list(sp.expand(D.subs(tau, 0)))[1]]
    F_ = fl[0] if fl else None
    zs = [z for z in sp.Poly(sp.expand(F_.subs(eps, 0)), mu).real_roots() if z > 0] if F_ is not None else []
    say(f"    zero curve at eps = 0: mu = {[float(sp.N(z, 12)) for z in zs]}")
    out = {"D_tau0_is_square": bool(is_square), "zero_mu_at_eps0": [str(z) for z in zs], "points": []}
    if F_ is not None:
        for m0 in (Q(1, 10), Q(13, 100), Q(137, 1000)):
            sol = sp.solve(F_.subs(mu, m0), eps ** 2) if False else None
            pe = sp.Poly(sp.expand(F_.subs(mu, m0)), eps)
            vs = [z for z in sp.Poly(sum(c * V ** (k[0] // 2) for k, c in pe.terms()), V).real_roots() if z > 0]
            if not vs:
                continue
            v0 = vs[0]
            e0 = sp.sqrt(v0)
            y0 = sp.nsimplify(-(a1 / (2 * a2)).subs({mu: m0, eps: e0, tau: 0}))
            K = sp.QQ.algebraic_field(e0, sp.I)
            A = (At.subs({mu: m0, eps: e0, tau: 0}) / d0.subs({mu: m0, eps: e0})).applyfunc(sp.radsimp)
            DM = DomainMatrix.from_Matrix(A * A - y0 * sp.eye(12)).convert_to(K)
            Pm = DomainMatrix.eye(12, K)
            rho = [12]
            for _ in range(6):
                Pm = Pm * DM
                rho.append(Pm.rank())
                if rho[-1] == rho[-2]:
                    break
            rec = {"mu": str(m0), "eps": float(sp.N(e0, 12)), "y0": float(sp.N(y0, 12)), "ranks": rho}
            out["points"].append(rec)
            say(f"    mu={m0}, eps={float(sp.N(e0, 10)):.6f}: y0 = {float(sp.N(y0, 10)):.6f} (r^2 = 1); ranks (A^2 - y0)^k = {rho}"
                + ("  -> semisimple" if len(rho) == 3 and rho[1] == rho[2] else "  -> Jordan"))
    RES["S13"] = out


SECTIONS.update({"S13": S13})


if __name__ == "__main__":
    main()
