"""B5 certificate generator (self-review promotions; GENERATE role, SymPy). M-V checks everything."""
import pickle
from fractions import Fraction as F

import sympy as sp

from . import g5_model as GM
from .m2b_generate import INPUTS, MODEL, RAY_NAMES, X, base, mpoly_json, mu, tau
from .m2b_generate_b3 import fr
from .m2b_generate_b4 import _numeric_class

GEN = "gen43-stageB-m2b-generator-b5 0.1.0"
W_WIT = sp.Rational(823, 47648)
B, C, A, A3, B3 = 1560853184, 49695209, 19607152, 39214304, 141895744


def _theta_interval(val, digits=12):
    x = sp.N(val, 50)
    lo = sp.floor(x * 10 ** digits) / sp.Integer(10) ** digits
    return [fr(lo), fr(lo + sp.Rational(1, 10 ** digits))]


def _e1(m):
    return min(abs((B * m * m - C) / (A * m)), (B3 * m * m + C) / (A3 * m))


def tiling_plan():
    """Deterministic strip/leaf plan (found by the generator-side adaptive search; every leaf is re-verified by M-V)."""
    strips = [(F(k, 100), F(k + 1, 100)) for k in range(10, 17)]
    plan = []
    for mlo, mhi in strips:
        E = min(min(_e1(mlo), _e1(mhi), _e1((mlo + mhi) / 2)) * F(9, 10), F(3))
        E = F(int(E * 10), 10)
        n = max(2, int(2 * E) + (1 if 2 * E != int(2 * E) else 0))
        edges = [-E + 2 * E * F(i, n) for i in range(n + 1)]
        plan.append((mlo, mhi, E, [(edges[i], edges[i + 1]) for i in range(n)]))
    return plan


def certificates_b5(input_hashes, data):
    eps = GM.eps
    ih = {k: input_hashes[k] for k in INPUTS}
    e4 = (X, mu, eps, tau)
    qj = mpoly_json(data["Qhat"], e4)
    Y, V, TH = sp.symbols("y v th")
    P = sp.Poly(sp.expand(data["Qhat"].subs(X ** 2, Y)), Y)
    a2, a1, a0 = [P.coeff_monomial(Y ** k) for k in (2, 1, 0)]
    r = 1 + tau ** 2
    g = sp.expand(a2 * r ** 4 + a1 * r ** 2 + a0)
    certs = []
    add = lambda c: certs.append(dict(c, generator=GEN))
    # ---- E1': exact off-slice crossings at the witness lam (w = mu_w^2) ----
    for t0, which in ((sp.Rational(11, 100), 0), (sp.Rational(9, 100), 0), (sp.Rational(1, 20), 0), (sp.Rational(1, 10), 1)):
        pp = sp.Poly(sp.expand(g.subs(tau, t0)), mu, eps)
        G = sp.Poly(sp.expand(sum(c * W_WIT ** (a // 2) * V ** (b // 2) for (a, b), c in pp.terms())), V)
        a_, b_, c_ = [G.coeff_monomial(V ** k) for k in (2, 1, 0)]
        if c_ == 0:                                   # tau = 1/10: v = -b/a rational, theta^2 = w v
            v = -b_ / a_
            p = [fr(-W_WIT * v), "0", "1"]
            th = sp.sqrt(W_WIT * v)
        else:
            vs = sorted(z for z in sp.Poly(G, V).nroots(n=50) if sp.im(z) == 0 and z > 0)
            v = vs[which]
            p = [fr(z) for z in sp.Poly(a_ * TH ** 4 + b_ * W_WIT * TH ** 2 + c_ * W_WIT ** 2, TH).all_coeffs()[::-1]]
            th = sp.sqrt(W_WIT * v)
        epsv = float(sp.N(sp.sqrt(v), 10))
        add(base(f"G5-B36-offslice-crossing-tau={fr(t0)}-eps-approx-{epsv:.4f}", "g5_point_spectrum_theta",
                 {"mode": "ray", "model": MODEL, "claimed_Qhat": qj, "point": {"w": fr(W_WIT), "tau": fr(t0)},
                  "theta": {"p": p, "interval": _theta_interval(th)}, "operator": "A_minus_r", "require_crossing": True,
                  "claimed_ranks": [12, 8, 7, 7]}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion", "G5-B15-parity"]))
    # ---- E1: S13 off-light double roots at tau = 0 (theta = mu * sqrt(v), v rational) ----
    D = sp.cancel(sp.expand(a1 ** 2 - 4 * a2 * a0) / (eps ** 2 * mu ** 2))
    D0 = sp.expand(D.subs(tau, 0))
    cst, fl = sp.factor_list(D0)
    S = sp.Integer(1)
    for f, k in fl:
        S *= f ** (k // 2)
    for m0 in (sp.Rational(1, 10), sp.Rational(13, 100), sp.Rational(137, 1000)):
        pe = sp.Poly(sp.expand(S.subs(mu, m0)), eps)
        vs = [z for z in sp.Poly(sum(c * V ** (k[0] // 2) for k, c in pe.terms()), V).real_roots() if z > 0]
        v = sp.Rational(vs[0])
        y0 = sp.nsimplify(-(a1 / (2 * a2)).subs({mu: m0, eps: sp.sqrt(v), tau: 0}))
        add(base(f"G5-B37-tau0-double-root-mu={fr(m0)}", "g5_point_spectrum_theta",
                 {"mode": "ray", "model": MODEL, "claimed_Qhat": qj, "point": {"w": fr(m0 ** 2), "tau": "0"},
                  "theta": {"p": [fr(-m0 ** 2 * v), "0", "1"], "interval": _theta_interval(m0 * sp.sqrt(v))},
                  "operator": "A2_minus_y0", "y0": fr(y0), "claimed_ranks": [12, 8, 8]}, RAY_NAMES, ih,
                 depends_on=["G5-B09-dispersion", "G5-B15-parity"]))
    # ---- E2: tiling of the slice component C0 by real-roots boxes ----
    Sj = mpoly_json(S, e4)
    for mlo, mhi, E, chunks in tiling_plan():
        leaf_ids = []
        for elo, ehi in chunks:
            cid = f"G5-B38-real-roots-mu={fr(mlo)}..{fr(mhi)}-eps={fr(elo)}..{fr(ehi)}"
            leaf_ids.append(cid)
            add(base(cid, "g5_real_roots_box_sq", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj, "claimed_S": Sj,
                     "claimed_c": fr(cst), "d0_sign": 1, "max_depth": 5}, RAY_NAMES, ih,
                     depends_on=["G5-B09-dispersion"], domain=[[fr(mlo), fr(mhi)], [fr(elo), fr(ehi)], ["0", "1"]]))
        add(base(f"G5-B38-tiling-mu={fr(mlo)}..{fr(mhi)}", "tiling",
                 {"leaves": [[[fr(mlo), fr(mhi)], [fr(elo), fr(ehi)], ["0", "1"]] for elo, ehi in chunks]},
                 RAY_NAMES, ih, domain=[[fr(mlo), fr(mhi)], [fr(-E), fr(E)], ["0", "1"]], rep="QQ"))
    # ---- E3: boundary pairs across the first det S0 = 0 curve ----
    for m0, t0 in ((sp.Rational(13, 100), sp.Rational(1, 10)), (sp.Rational(16, 100), sp.Rational(1, 2))):
        ez = abs(B * m0 * m0 - C) / (A * m0)
        for side, ee in (("inside", ez * sp.Rational(99, 100)), ("outside", ez * sp.Rational(101, 100))):
            add(base(f"G5-B39-boundary-{side}-mu={fr(m0)}-tau={fr(t0)}", "g5_root_location",
                     {"mode": "ray", "model": MODEL, "claimed_Qhat": qj, "witness_mu2": fr(m0 ** 2), "eps": fr(ee),
                      "tau": fr(t0), "claimed_class": _numeric_class(a2, a1, a0, m0, ee, t0)}, RAY_NAMES, ih,
                     depends_on=["G5-B09-dispersion"]))
    return certs
