"""B6 certificate generator (GENERATE role, SymPy). M-V checks everything.

The tiling plan (strips, staircase heights, leaf boxes and the D method per leaf) was found by a generator-side
adaptive search and is shipped as data (data/b6_tiling_plan.json); every leaf is re-verified by M-V.
"""
import json
import os

import sympy as sp

from . import g5_model as GM
from .m2b_generate import INPUTS, MODEL, RAY_NAMES, X, base, mpoly_json, mu, tau
from .m2b_generate_b3 import fr

GEN = "gen43-stageB-m2b-generator-b6 0.1.0"
HERE = os.path.dirname(os.path.abspath(__file__))
A_, B_, C_, D_ = 864990921489984, 322150434645016576, 50847966392801792, 2006450564883241


def _sq(expr):
    c, fl = sp.factor_list(sp.expand(expr))
    s = sp.Integer(1)
    for f, k in fl:
        if k % 2:
            raise ValueError("not a perfect square")
        s *= f ** (k // 2)
    return c, s


def _theta_interval(val, digits=12):
    x = sp.N(val, 50)
    lo = sp.floor(x * 10 ** digits) / sp.Integer(10) ** digits
    return [fr(lo), fr(lo + sp.Rational(1, 10 ** digits))]


def zero_speed_eps2(m, t):
    """eps^2 on q = 0 for rational (mu, tau); q is the square root of a0 (generator algebra, checked by M-V)."""
    t2 = t * t
    num = (B_ * m ** 4 * (1 + t2) ** 2 - C_ * m ** 2 * t2 * t2 + 127028827428101120 * m ** 2 * t2 - C_ * m ** 2
           + D_ * t2 * t2 - 3888394943767726 * t2 + D_)
    return sp.Rational(num) / (A_ * m ** 2 * t2 * t2 - 1345541433428864 * m ** 2 * t2 + A_ * m ** 2)


def certificates_b6(input_hashes, data):
    eps = GM.eps
    ih = {k: input_hashes[k] for k in INPUTS}
    e4 = (X, mu, eps, tau)
    qj = mpoly_json(data["Qhat"], e4)
    Y = sp.Symbol("y")
    P = sp.Poly(sp.expand(data["Qhat"].subs(X ** 2, Y)), Y)
    a2, a1, a0 = [P.coeff_monomial(Y ** k) for k in (2, 1, 0)]
    c0, q = _sq(a0)
    D = sp.cancel(sp.expand(a1 ** 2 - 4 * a2 * a0) / (eps ** 2 * mu ** 2))
    cst, S = _sq(D.subs(tau, 0))
    Sj, q_j = mpoly_json(S, e4), mpoly_json(q, e4)
    certs = []
    add = lambda c: certs.append(dict(c, generator=GEN))
    with open(os.path.join(HERE, "data", "b6_tiling_plan.json"), "rb") as f:
        plan = json.loads(f.read().decode("utf-8"))
    for strip in plan:
        mlo, mhi = strip["mu"]
        E = strip["E"]
        boxes = []
        for elo, ehi, meth in strip["leaves"]:
            o = {"mode": "ray", "model": MODEL, "claimed_Qhat": qj, "claimed_q": q_j, "claimed_c0": fr(c0),
                 "d0_sign": 1, "D_method": meth, "max_depth": 6}
            if meth == "sq":
                o.update(claimed_S=Sj, claimed_c=fr(cst))
            dom = [[mlo, mhi], [elo, ehi], ["0", "1"]]
            boxes.append(dom)
            add(base(f"G5-B40-real-roots-a0sq-mu={mlo}..{mhi}-eps={elo}..{ehi}", "g5_real_roots_box_a0sq", o,
                     RAY_NAMES, ih, depends_on=["G5-B09-dispersion"], domain=dom))
        add(base(f"G5-B40-tiling-mu={mlo}..{mhi}", "tiling", {"leaves": boxes}, RAY_NAMES, ih,
                 domain=[[mlo, mhi], [fr(-sp.Rational(E)), E], ["0", "1"]], rep="QQ"))
    for m0, t0 in ((sp.Rational(1, 10), sp.Rational(9, 10)), (sp.Rational(3, 25), sp.Rational(1, 10)),
                   (sp.Rational(1, 10), sp.Rational(1, 2))):
        v = zero_speed_eps2(m0, t0)
        add(base(f"G5-B41-zero-speed-mu={fr(m0)}-tau={fr(t0)}", "g5_zero_speed_point",
                 {"mode": "ray", "model": MODEL, "claimed_Qhat": qj, "point": {"w": fr(m0 ** 2), "tau": fr(t0)},
                  "theta": {"p": [fr(-m0 ** 2 * v), "0", "1"], "interval": _theta_interval(m0 * sp.sqrt(v))},
                  "claimed_ranks": [12, 10, 10]}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"]))
    return certs
