"""B4 certificate generator (deep-exploration promotions; GENERATE role, SymPy/mpmath). M-V checks everything."""
from fractions import Fraction

import sympy as sp

from . import g5_model as GM
from .m2b_generate import INPUTS, MODEL, RAY_NAMES, X, base, mpoly_json, mu, tau
from .m2b_generate_b3 import W2, fr

GEN = "gen43-stageB-m2b-generator-b4 0.1.0"
INPUT_THRESH = "rarita-schwinger-off-slice/audit/JORDAN_STRUCTURE_COMPLETE.md"


def _numeric_class(a2, a1, a0, m0, e0, t0):
    import mpmath as mp
    mp.mp.dps = 50
    eps = GM.eps
    ev = lambda p: mp.mpf(str(sp.N(p.subs({mu: m0, eps: e0, tau: t0}), 60)))
    A2, A1, A0 = ev(a2), ev(a1), ev(a0)
    r2 = mp.mpf(str(sp.N((1 + t0 ** 2) ** 2, 60)))
    disc = A1 * A1 - 4 * A2 * A0
    tol = mp.mpf(10) ** -35
    if disc < -tol:
        return "complex pair (non-real x^2 roots)"
    sq = mp.sqrt(max(disc, 0))
    bins = [0] * 5
    for y in ((-A1 - sq) / (2 * A2), (-A1 + sq) / (2 * A2)):
        if abs(y) <= tol:
            bins[1] += 1
        elif y < 0:
            bins[0] += 1
        elif abs(y - r2) <= tol:
            bins[3] += 1
        elif y < r2:
            bins[2] += 1
        else:
            bins[4] += 1
    cls = f"real; y<0: {bins[0]}; y=0: {bins[1]}; 0<y<r^2: {bins[2]}; y=r^2: {bins[3]}; y>r^2: {bins[4]}"
    return ("double root; " + cls) if abs(disc) <= tol else cls


def certificates_b4(input_hashes, data):
    eps = GM.eps
    ih = {k: input_hashes[k] for k in INPUTS}
    ihT = dict(ih)
    ihT[INPUT_THRESH] = input_hashes[INPUT_THRESH]
    e4 = (X, mu, eps, tau)
    qj = mpoly_json(data["Qhat"], e4)
    Y = sp.Symbol("y")
    P = sp.Poly(sp.expand(data["Qhat"].subs(X ** 2, Y)), Y)
    a2, a1, a0 = [P.coeff_monomial(Y ** k) for k in (2, 1, 0)]
    certs = []
    add = lambda c: certs.append(dict(c, generator=GEN))
    v = sp.Symbol("v")
    for name, t0, A, B, C, iv in (("eps_L", 0, 34404, 12, 5659689, ("7", "36/5")), ("eps_U", 1, 58228, 20, 1645345, ("39", "40"))):
        q = sp.Poly((823 * v - A) ** 2 - B ** 2 * C, v).all_coeffs()[::-1]
        add(base(f"G5-B29-threshold-{name}", "g5_threshold", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
                 "witness_mu2": fr(W2), "tau": str(t0), "claimed_quadratic_in_v": [fr(z) for z in q],
                 "isolating_interval_v": list(iv), "frozen_source": "audit/JORDAN_STRUCTURE_COMPLETE.md (eps_L, eps_U)"},
                 RAY_NAMES, ihT, depends_on=["G5-B09-dispersion"]))
    # slice window
    r = 1 + tau ** 2
    g = sp.expand(a2 * r ** 4 + a1 * r ** 2 + a0)
    roots = {}
    for key, t0 in (("tau0", 0), ("tau1", 1)):
        pp = sp.Poly(sp.expand(g.subs({eps: 0, tau: t0})), mu)
        pv = sp.Poly(sum(c * v ** (a // 2) for (a,), c in pp.terms()), v)
        sf = sp.Poly(sp.quo(pv, sp.gcd(pv, pv.diff(v))), v)
        lst = []
        for rt in sf.real_roots():
            if rt > 0:
                x = sp.N(rt, 40)
                lst.append([fr(sp.floor(x * 10 ** 12) / sp.Integer(10) ** 12), fr(sp.ceiling(x * 10 ** 12) / sp.Integer(10) ** 12)])
        roots[key] = lst
    add(base("G5-B30-slice-window", "g5_slice_window", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
             "claimed_roots": roots}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"]))
    # real roots boxes
    add(base("G5-B31-real-roots-witness-band", "g5_real_roots_box", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
             "d0_sign": 1, "max_depth": 5}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"],
             domain=[["13/100", "133/1000"], ["-8", "8"], ["0", "1"]]))
    for lo, hi in (("1/20", "1/10"), ("1/10", "11/100"), ("11/100", "3/25"), ("3/25", "13/100"), ("7/50", "3/20"),
                   ("3/20", "4/25"), ("4/25", "17/100")):
        add(base(f"G5-B31-real-roots-strip-mu={lo}..{hi}", "g5_real_roots_box", {"mode": "ray", "model": MODEL,
                 "claimed_Qhat": qj, "d0_sign": 1, "max_depth": 5}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"],
                 domain=[[lo, hi], ["-1", "1"], ["0", "1"]]))
    # non-hyperbolic points outside the slice component (exact root location)
    for label, m0, e0, t0 in (("mu=1/5-eps=0-tau=1/2", sp.Rational(1, 5), 0, sp.Rational(1, 2)),
                              ("mu=13/100-eps=-12-tau=1/5", sp.Rational(13, 100), -12, sp.Rational(1, 5))):
        add(base(f"G5-B32-nonreal-roots-{label}", "g5_root_location", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
                 "witness_mu2": fr(m0 ** 2), "eps": fr(e0), "tau": fr(t0),
                 "claimed_class": _numeric_class(a2, a1, a0, m0, e0, t0)}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"]))
    # full P rank sequences (S7)
    s7 = {("1/2", "1/10"): [16, 12, 10, 10], ("1/2", "1/5"): [16, 12, 12], ("1", "1/10"): [16, 10, 8, 8],
          ("1", "1/5"): [16, 10, 10], ("2", "1/10"): [16, 12, 10, 10], ("2", "1/5"): [16, 12, 12]}
    for (pv_, t0), rho in s7.items():
        add(base(f"G5-B33-full-P-pip={pv_}-tau={t0}", "g5_point_spectrum_P", {"mode": "ray", "model": MODEL, "pip": pv_,
                 "point": {"mu2": fr(W2), "eps": "0", "tau": t0}, "claimed_ranks": rho}, RAY_NAMES, ih,
                 depends_on=["G5-B03-reduction-LP-C1L"]))
    # slice double root nature (S6')
    for t0 in (sp.Rational(0), sp.Rational(1, 20), sp.Rational(1, 5), sp.Rational(1, 2), sp.Rational(9, 10)):
        A2v = sp.Poly(sp.expand(a2.subs({eps: 0, tau: t0})), mu)
        A1v = sp.Poly(sp.expand(a1.subs({eps: 0, tau: t0})), mu)
        f = lambda pp: sum(c * W2 ** (a // 2) for (a,), c in pp.terms())
        y0 = sp.Rational(-f(A1v) / (2 * f(A2v)))
        add(base(f"G5-B34-slice-double-root-tau={fr(t0)}", "g5_double_root_nature", {"mode": "ray", "model": MODEL,
                 "claimed_Qhat": qj, "point": {"mu2": fr(W2), "eps": "0", "tau": fr(t0)}, "y0": fr(y0),
                 "claimed_ranks": [12, 8, 8]}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"]))
    # other backgrounds (S8): R8 block bound
    for b1, b2 in (("1", "1/2"), ("1", "1"), ("1/2", "1/3"), ("2", "1/5")):
        add(base(f"G5-B35-R8-background-b1={b1}-b2={b2}", "g5_R8", {"mode": "ray", "model": {"b1": b1, "b2": b2, "m2": "823/142944"}},
                 RAY_NAMES, ih))
    return certs
