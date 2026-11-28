"""M2-B certificate generator (GENERATE role; needs SymPy 1.14).

Produces the claimed data only: factorizations, Qhat, zero blocks, a det S0 example box, claimed variable
dependence. M-V rebuilds every G-5 object itself and checks each claim; nothing here is proof authority.
"""
from fractions import Fraction

import sympy as sp

from .. import canon
from . import g5_model as GM

GEN = "gen43-stageB-m2b-generator 0.7.0"
MODEL = {"b1": "1", "b2": "1/3", "m2": "823/142944"}
MODEL_GENERAL = {"b1": "1", "b2": "1/3"}
RAY_NAMES = ["mu", "eps", "pip", "tau"]
GEN_NAMES = ["m", "lt", "eps", "pip", "xi1", "xi2", "xi3", "xi4"]
REPARAM = ("lt = sqrt(6)*lam; ray mode: mu = lt*m = sqrt(6)*m*lam at fixed m^2; q = (1+eps)*lt*m/3; "
           "xi' = (2tau, 0, 1-tau^2, 0) = (1-tau^2)(s, 0, 1, 0), s = 2tau/(1-tau^2)")
BRANCH = "lam=+sqrt(lam2) > 0 <=> mu > 0"
INPUTS_FROZEN_VALUES = ["rarita-schwinger-off-slice/audit/JORDAN_STRUCTURE_COMPLETE.md"]
INPUTS = ["rarita-schwinger-off-slice/scripts/rs_model.py", "rarita-schwinger-off-slice/audit/RESTRICTED_SYMBOL_PROOF.md"]

mu, tau, X = sp.symbols("mu tau x")
M2 = sp.Rational(823, 142944)


def to_mu(e):
    e = sp.expand(e)
    if e == 0:
        return e
    p = sp.Poly(e, GM.m, GM.lt)
    out = 0
    for (a, b), c in p.terms():
        assert (a - b) % 2 == 0
        out += c * M2 ** ((a - b) // 2) * mu ** b
    return sp.expand(out)


def mpoly_json(expr, gens):
    expr = sp.expand(expr)
    if expr == 0:
        return {"nvars": len(gens), "terms": []}
    p = sp.Poly(expr, *gens)
    terms = []
    for mono, c in p.terms():
        c = sp.Rational(c)
        terms.append([list(mono), canon.frac_to_str(Fraction(int(c.p), int(c.q)))])
    return {"nvars": len(gens), "terms": sorted(terms)}


def base(cid, ctype, objects, names, input_hashes, depends_on=None, domain=None, rep="QQI"):
    c = {"schema_version": "gen43-cert/1", "claim_id": cid, "claim_type": ctype, "system": "G-5",
         "variables": {"names": names, "branch": BRANCH, "reparametrization": REPARAM},
         "coefficient_representation": {"type": rep}, "objects": objects,
         "depends_on": depends_on or [], "input_hashes": input_hashes, "generator": GEN,
         "verdict_generator": "CERTIFIED"}
    if domain is not None:
        c["domain"] = domain
    return c


def compute():
    """Exact data from the SymPy transcription."""
    W = GM.G5(b1_=1, b2_=sp.Rational(1, 3), pip_=sp.Rational(1, 2))
    d0 = to_mu(W.d0)
    v = (2 * tau, 0, 1 - tau ** 2, 0)
    B = W.Bnum(v).applyfunc(to_mu)
    L = W.L(v)
    L1 = L[:, 0:4]
    dl = (1 - tau ** 2) ** 2
    Kh = sp.Matrix.vstack(-(L1 * L[:, 4:16]).applyfunc(sp.expand), dl * sp.eye(12))
    N = (W.MM.inv() * B * Kh).applyfunc(sp.expand)
    At = N[4:16, :].applyfunc(lambda z: sp.cancel(z / dl))
    blk = At[4:8, 4:8]
    cp = sp.expand((X * d0 * sp.eye(4) - blk).det(method="berkowitz"))
    Qhat = sp.expand(sp.cancel(cp / d0 ** 3))
    fac = sp.factor_list(d0)
    eta = sp.Symbol("eta")
    w = sp.Rational(3 * 823, 142944)
    acc = 0
    for (a, b), cf in sp.Poly(d0, mu, GM.eps).terms():
        assert a >= b and (a - b) % 2 == 0
        acc += cf * w ** ((a - b) // 2) * (eta / 11912) ** b
    kappa = sp.cancel(sp.expand(acc) / ((4 * eta ** 2 - 27625 ** 2) * (16 * eta ** 2 - 63361 ** 2)))
    assert kappa.free_symbols == set()
    return {"d0": d0, "factor_list": fac, "Qhat": Qhat, "frozen_M_constant": sp.Rational(1) / kappa, "At": At}


def certificates(input_hashes, data=None):
    data = data or compute()
    ih = {k: input_hashes[k] for k in INPUTS}
    certs = []
    eps = GM.eps
    certs.append(base("G5-B00-clifford", "g5_clifford", {"mode": "general", "model": MODEL_GENERAL, "claimed_det_M": "81"},
                      GEN_NAMES, ih))
    certs.append(base("G5-B01-LLdag-general", "g5_LLdag", {"mode": "general", "model": MODEL_GENERAL, "claimed_factor": "3",
                                                           "claimed_dependence": {"L": ["xi1", "xi2", "xi3", "xi4"]}},
                      GEN_NAMES, ih))
    certs.append(base("G5-B02-LLdag-ray", "g5_LLdag", {"mode": "ray", "model": MODEL, "claimed_factor": "3",
                                                       "claimed_dependence": {"L": ["tau"]}}, RAY_NAMES, ih))
    certs.append(base("G5-B03-reduction-LP-C1L", "g5_reduction",
                      {"mode": "general", "model": MODEL_GENERAL,
                       "claimed_dependence": {"L": ["xi1", "xi2", "xi3", "xi4"], "C1": ["pip", "xi1", "xi2", "xi3", "xi4"],
                                              "d0P": ["eps", "lt", "m", "pip", "xi1", "xi2", "xi3", "xi4"]}},
                      GEN_NAMES, ih))
    const, facs = data["factor_list"]
    flist = []
    for f, k in facs:
        flist += [mpoly_json(f, (mu, eps))] * k
    det_obj = {"mode": "ray", "model": MODEL, "claimed_diagonal_S0": True,
               "claimed_constant": canon.frac_to_str(Fraction(int(sp.Rational(const).p), int(sp.Rational(const).q))),
               "claimed_factors": flist, "claimed_dependence": {"S0": ["eps", "mu"], "detS0": ["eps", "mu"]}}
    certs.append(base("G5-B04-detS0-factorization", "g5_detS0", det_obj, RAY_NAMES, ih))
    # example box around the witness mu_w = sqrt(823/47648) ~ 0.13143, |eps| <= 8
    box = [["13/100", "133/1000"], ["-8", "8"]]
    ctr = {mu: sp.Rational(1315, 10000), eps: 0}
    signs = [">0" if f.subs(ctr) > 0 else "<0" for f, k in facs for _ in range(k)]
    certs.append(base("G5-B05-detS0-nonzero-example-box", "g5_detS0_box",
                      dict(det_obj, factor_signs=signs, max_depth=6), RAY_NAMES, ih,
                      depends_on=["G5-B04-detS0-factorization"], domain=box))
    one = sp.Integer(1)
    certs.append(base("G5-B06-kernel-chart", "g5_ray_chart",
                      {"mode": "ray", "model": MODEL,
                       "claimed_delta_factors": [mpoly_json(1 - tau, (mu, eps, sp.Symbol("pip"), tau))] * 2
                       + [mpoly_json(1 + tau, (mu, eps, sp.Symbol("pip"), tau))] * 2,
                       "claimed_dependence": {"K": ["tau"], "delta": ["tau"], "L": ["tau"]}}, RAY_NAMES, ih,
                      depends_on=["G5-B02-LLdag-ray"]))
    certs.append(base("G5-B07-restricted-PK-KA", "g5_restricted",
                      {"mode": "ray", "model": MODEL, "zero_blocks": [[0, 4, 4, 12], [8, 12, 0, 8]],
                       "claimed_parity": {"invariant_mu_eps_flip": True, "has_odd_mu_terms": True},
                       "claimed_dependence": {"d0A": ["eps", "mu", "tau"], "d0": ["eps", "mu"],
                                              "d0P_numerator": ["eps", "mu", "pip", "tau"]}}, RAY_NAMES, ih,
                      depends_on=["G5-B06-kernel-chart", "G5-B03-reduction-LP-C1L"]))
    certs.append(base("G5-B08-R8-rank-bound", "g5_R8", {"mode": "ray", "model": MODEL}, RAY_NAMES, ih,
                      depends_on=["G5-B07-restricted-PK-KA", "G5-B07z-zero-blocks"]))
    certs.append(base("G5-B09-dispersion", "g5_dispersion",
                      {"mode": "ray", "model": MODEL, "claimed_Qhat": mpoly_json(data["Qhat"], (X, mu, eps, tau)),
                       "claimed_dependence": {"Qhat": ["eps", "mu", "tau", "x"]}}, RAY_NAMES, ih,
                      depends_on=["G5-B07-restricted-PK-KA"]))
    e4 = (X, mu, eps, tau)
    lcw = sp.expand(data["d0"].subs(mu ** 2, sp.Symbol("W")).subs(sp.Symbol("W"), 3 * M2))
    f1 = 9803576 * eps ** 2 - 763140625
    f2 = 39214304 * eps ** 2 - 4014616321
    kc = sp.cancel(lcw / (f1 * f2))
    assert kc.free_symbols == set()
    ih2 = dict(ih)
    for k in INPUTS_FROZEN_VALUES:
        ih2[k] = input_hashes[k]
    certs.append(base("G5-B10-frozen-consistency", "g5_frozen_consistency",
                      {"mode": "ray", "model": MODEL, "witness_mu2": canon.frac_to_str(Fraction(3 * 823, 142944)),
                       "frozen_lc_factors": [mpoly_json(f1, e4), mpoly_json(f2, e4)],
                       "claimed_constant": canon.frac_to_str(Fraction(int(sp.Rational(kc).p), int(sp.Rational(kc).q))),
                       "claimed_Qhat": mpoly_json(data["Qhat"], e4), "slice_tau": "1/10", "slice_eps": "0",
                       "frozen_sources": {"lc_x(Q)": "audit/RESTRICTED_SYMBOL_PROOF.md R6",
                                          "slice alg 6 at tau = 1/10": "audit/JORDAN_STRUCTURE_COMPLETE.md"}},
                      RAY_NAMES, ih2, depends_on=["G5-B09-dispersion"]))
    fm = "rarita-schwinger-off-slice/data/m2_extended_certificate.json"
    ih3 = dict(ih)
    ih3[fm] = input_hashes[fm]
    kc = data["frozen_M_constant"]
    certs.append(base("G5-B11-frozen-matrix", "g5_frozen_matrix",
                      {"mode": "ray", "model": MODEL, "witness_mu2": canon.frac_to_str(Fraction(3 * 823, 142944)),
                       "eta_per_eps_mu": "11912", "pip": "1/2", "frozen_file": fm,
                       "claimed_constant": [canon.frac_to_str(Fraction(int(kc.p), int(kc.q))), "0"]},
                      RAY_NAMES, ih3, depends_on=["G5-B07-restricted-PK-KA"]))
    # ---- B2: off-ray coverage ----
    certs.append(base("G5-B12-general-charts", "g5_general_charts",
                      {"mode": "general", "model": MODEL_GENERAL, "pivots": [0, 1, 2, 3], "cover": [0, 1],
                       "claimed_dependence": {"K_%d" % k: ["xi1", "xi2", "xi3", "xi4"] for k in range(4)}},
                      GEN_NAMES, ih))
    pipS = sp.Symbol("pip")
    certs.append(base("G5-B13-ray-chart2", "g5_ray_chart2",
                      {"mode": "ray", "model": MODEL,
                       "claimed_delta_factors": [mpoly_json(1 + tau ** 2, (mu, eps, pipS, tau))] * 2,
                       "claimed_dependence": {"K_2": ["tau"]}}, RAY_NAMES, ih,
                      depends_on=["G5-B12-general-charts"]))
    certs.append(base("G5-B14-rotation-equivariance", "g5_rotation",
                      {"mode": "general_t", "model": MODEL_GENERAL, "planes": [[0, 1], [2, 3]], "spinor_sign": "-"},
                      GEN_NAMES + ["t"], ih))
    from .m2b_generate_b3 import certificates_b3
    certs += certificates_b3(input_hashes, data, data["At"])
    from .m2b_generate_b4 import certificates_b4
    certs += certificates_b4(input_hashes, data)
    from .m2b_generate_b5 import certificates_b5
    certs += certificates_b5(input_hashes, data)
    from .m2b_generate_b6 import certificates_b6
    certs += certificates_b6(input_hashes, data)
    return certs
