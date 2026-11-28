"""B3 certificate generator (GENERATE role; SymPy). Claimed data only; M-V checks everything."""
from fractions import Fraction

import sympy as sp

from .. import canon
from . import g5_model as GM
from .m2b_generate import (GEN_NAMES, INPUTS, MODEL, MODEL_GENERAL, RAY_NAMES, X, base, mpoly_json, mu, tau)

GEN = "gen43-stageB-m2b-generator-b3 0.1.0"
W2 = sp.Rational(823, 47648)          # witness mu^2 = 3 m^2
PRE_GRID_TAU = [sp.Rational(0), sp.Rational(1, 10), sp.Rational(1, 5), sp.Rational(1, 2), sp.Rational(9, 10)]
PRE_GRID_EPS = [sp.Rational(-1), sp.Rational(-1, 2), sp.Rational(0), sp.Rational(1, 2), sp.Rational(1)]


def fr(v):
    v = sp.Rational(v)
    return canon.frac_to_str(Fraction(int(v.p), int(v.q)))


def gauss_vec(v):
    out = []
    for z in v:
        z = sp.nsimplify(sp.expand(z))
        re, im = sp.re(z), sp.im(z)
        out.append([fr(re), fr(im)])
    return out


def numeric_class(a2, a1, a0, e0, t0):
    """GENERATE-side root location with 50-digit floats; M-V re-decides it exactly."""
    import mpmath as mp
    mp.mp.dps = 50
    eps = GM.eps
    mw = mp.sqrt(mp.mpf(823) / 47648)
    ev = lambda p: mp.mpf(sp.N(p.subs({eps: e0, tau: t0, mu: sp.sqrt(W2)}), 60))
    A2, A1, A0 = ev(a2), ev(a1), ev(a0)
    r2 = mp.mpf(sp.N((1 + t0 ** 2) ** 2, 60))
    disc = A1 * A1 - 4 * A2 * A0
    tol = mp.mpf(10) ** -35
    if disc < -tol:
        return "complex pair (non-real x^2 roots)"
    double = abs(disc) <= tol
    sq = mp.sqrt(max(disc, 0))
    roots = [(-A1 - sq) / (2 * A2), (-A1 + sq) / (2 * A2)]
    bins = [0, 0, 0, 0, 0]
    for y in roots:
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
    return ("double root; " + cls) if double else cls


def compute_b3(data):
    eps = GM.eps
    Qh, d0 = data["Qhat"], data["d0"]
    y = sp.Symbol("y")
    P = sp.Poly(sp.expand(Qh.subs(X ** 2, y)), y)
    a2, a1, a0 = [P.coeff_monomial(y ** k) for k in (2, 1, 0)]
    r = 1 + tau ** 2
    g = sp.expand(Qh.subs(X, r))
    disc = sp.expand(a1 ** 2 - 4 * a2 * a0)
    dconst, dfac = sp.factor_list(disc)
    # d0 at mu = 0 in nu = eps*mu
    nu = sp.Symbol("nu")
    D = 0
    for (a, b), c in sp.Poly(d0, mu, eps).terms():
        assert a >= b
        D += c * mu ** (a - b) * nu ** b
    D0 = sp.expand(D.subs(mu, 0))
    cst, fl = sp.factor_list(D0)
    # restricted A for the chain (eps = 0, slice)
    return {"a": (a2, a1, a0), "g": g, "disc": (dconst, dfac), "D0": (cst, fl)}


def slice_chain(At, d0):
    eps = GM.eps
    def at(e, t0):
        p = sp.Poly(sp.expand(e.subs({eps: 0, tau: t0})), mu)
        return sum(c * W2 ** (a // 2) for (a,), c in p.terms()) if not p.is_zero else 0
    t0 = sp.Rational(1, 10)
    A = At.applyfunc(lambda e: at(e, t0)) / at(d0, t0)
    B = A - (1 + t0 ** 2) * sp.eye(12)
    K1 = sp.Matrix.hstack(*B.nullspace())
    for v in (B * B).nullspace():
        if sp.Matrix.hstack(K1, v).rank() > K1.rank():
            return B * v, v
    raise RuntimeError("no chain")


def certificates_b3(input_hashes, data, At):
    eps = GM.eps
    ih = {k: input_hashes[k] for k in INPUTS}
    b3 = compute_b3(data)
    e4 = (X, mu, eps, tau)
    qj = mpoly_json(data["Qhat"], e4)
    certs = []
    add = lambda c: certs.append(dict(c, generator=GEN))
    add(base("G5-B07z-zero-blocks", "g5_zero_blocks", {"mode": "ray", "model": MODEL,
             "zero_blocks": [[0, 4, 4, 12], [8, 12, 0, 8]]}, RAY_NAMES, ih, depends_on=["G5-B07-restricted-PK-KA"]))
    add(base("G5-B15-parity", "g5_parity", {"mode": "ray", "model": MODEL, "witness_entry": [4, 2],
             "witness_point": ["1/7", "1/3", "1/5"]}, RAY_NAMES, ih, depends_on=["G5-B07-restricted-PK-KA"]))
    add(base("G5-B16-slice-multiplicity", "g5_slice_multiplicity", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
             "witness_mu2": fr(W2), "slice_tau": "1/10", "slice_eps": "0"}, RAY_NAMES, ih,
             depends_on=["G5-B09-dispersion"]))
    add(base("G5-B17-endpoint-chart2", "g5_endpoint_chart2", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj},
             RAY_NAMES, ih, depends_on=["G5-B13-ray-chart2", "G5-B09-dispersion"]))
    add(base("G5-B18-homogeneity", "g5_homogeneity", {"mode": "general_t", "model": MODEL_GENERAL},
             GEN_NAMES + ["t"], ih))
    add(base("G5-B19-C1-square", "g5_C1square", {"mode": "general", "model": MODEL_GENERAL}, GEN_NAMES, ih))
    dconst, dfac = b3["disc"]
    dl = []
    for f, k in dfac:
        dl += [mpoly_json(f, e4)] * k
    add(base("G5-B20-crossing-poly-and-disc", "g5_crossing_poly", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
             "claimed_g": mpoly_json(b3["g"], e4), "claimed_disc_constant": fr(dconst), "claimed_disc_factors": dl},
             RAY_NAMES, ih, depends_on=["G5-B09-dispersion"]))
    cst, fl = b3["D0"]
    nu = sp.Symbol("nu")
    fl4 = []
    for f, k in fl:
        fl4 += [mpoly_json(f.as_expr().subs(nu, eps), e4)] * k          # nu sits in the eps slot after the map
    add(base("G5-B21-critical-mu0", "g5_critical", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
             "claimed_constant_mu0": fr(cst), "claimed_factors_mu0": fl4, "nu_c": fr(sp.Rational(49695209, 39214304)),
             "tau0": "1/10"}, RAY_NAMES, ih, depends_on=["G5-B09-dispersion"]))
    v1, v2 = slice_chain(At, data["d0"])
    add(base("G5-B22-jordan-slice-crossing", "g5_point_spectrum", {"mode": "ray", "model": MODEL,
             "point": {"mu2": fr(W2), "eps": "0", "tau": "1/10"}, "claimed_ranks": [12, 8, 6, 6],
             "chain": {"v1": gauss_vec(v1), "v2": gauss_vec(v2)}}, RAY_NAMES, ih,
             depends_on=["G5-B07-restricted-PK-KA"]))
    for t0 in [sp.Rational(0), sp.Rational(1, 5), sp.Rational(1, 2), sp.Rational(9, 10)]:
        add(base("G5-B23-ranks-slice-tau=" + fr(t0), "g5_point_spectrum", {"mode": "ray", "model": MODEL,
                 "point": {"mu2": fr(W2), "eps": "0", "tau": fr(t0)}, "claimed_ranks": [12, 8, 8]}, RAY_NAMES, ih,
                 depends_on=["G5-B07-restricted-PK-KA"]))
    free = {"b1": "0", "b2": "0", "m2": "823/142944"}
    m2 = sp.Rational(823, 142944)
    d0f = sp.Rational(256, 81) * m2 ** 4
    qfree = sp.expand(d0f * (X ** 2 - (1 + tau ** 2) ** 2) ** 2)
    add(base("G5-B24-free-limit-dispersion", "g5_dispersion", {"mode": "ray", "model": free,
             "claimed_Qhat": mpoly_json(qfree, e4), "claimed_dependence": {"Qhat": ["tau", "x"]}}, RAY_NAMES, ih))
    add(base("G5-B25-free-limit-ranks", "g5_point_spectrum", {"mode": "ray", "model": free,
             "point": {"mu": "0", "eps": "0", "tau": "1/10"}, "claimed_ranks": [12, 6, 6]}, RAY_NAMES, ih))
    for e0 in PRE_GRID_EPS:
        for t0 in PRE_GRID_TAU:
            a2, a1, a0 = b3["a"]
            add(base(f"G5-B26-roots-eps={fr(e0)}-tau={fr(t0)}", "g5_root_location", {"mode": "ray", "model": MODEL,
                     "claimed_Qhat": qj, "witness_mu2": fr(W2), "eps": fr(e0), "tau": fr(t0),
                     "claimed_class": numeric_class(a2, a1, a0, e0, t0)}, RAY_NAMES, ih,
                     depends_on=["G5-B09-dispersion"]))
    add(base("G5-B28-spectral-parity", "g5_spectral_parity", {"mode": "ray", "model": MODEL, "claimed_Qhat": qj,
             "claimed_even_mu": True, "claimed_even_eps": True}, RAY_NAMES, ih,
             depends_on=["G5-B09-dispersion", "G5-B15-parity"]))
    # S0 entries
    Wm = GM.G5(b1_=1, b2_=sp.Rational(1, 3))
    from .m2b_generate import to_mu
    const, facs = data["factor_list"]
    flist = [f for f, k in facs for _ in range(k)]
    cs, perm = [], []
    for k in range(4):
        im = sp.expand(to_mu(Wm.S[0][k, k]) / sp.I)
        for idx, f in enumerate(flist):
            q = sp.cancel(im / f)
            if q.free_symbols == set():
                cs.append(fr(q)); perm.append(idx); break
    add(base("G5-B27-S0-entries", "g5_S0_entries", {"mode": "ray", "model": MODEL,
             "claimed_factors": [mpoly_json(f, (mu, eps)) for f in flist], "claimed_constants": cs,
             "factor_of_entry": perm}, RAY_NAMES, ih))
    return certs
