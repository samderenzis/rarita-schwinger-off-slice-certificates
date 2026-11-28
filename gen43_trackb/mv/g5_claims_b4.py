"""M-V handlers added in revision B4 (deep exploration promotions, owner-authorized 2026-11-26 21:03 CT).

Exact arithmetic only; Qhat is always re-verified against M-V's own middle block before use.
"""
from fractions import Fraction

from .. import canon
from . import poly as UP
from .boxcheck import box_from_json, prove_nonneg
from .g5_claims import G5Error, _F, _model
from .g5_claims_b3 import _checked_qhat, _y_coeffs
from .mpoly import MPoly


def _g_from(qh):
    a0, a1, a2 = _y_coeffs(qh)
    t = MPoly.var(4, 3)
    r2 = (MPoly.const(4, 1) + t * t) * (MPoly.const(4, 1) + t * t)
    return a2 * r2 * r2 + a1 * r2 + a0, (a0, a1, a2)


def _univariate(p, mu2=None, eps=None, eps2_var=False, tau=None, mu2_var=False):
    """Specialize an MPoly in (x, mu, eps, tau) (x absent) to a univariate list in v, exactly.
    Exactly one of eps2_var / mu2_var makes v = eps^2 or v = mu^2; the other variables are fixed."""
    out = {}
    for e, c in p.t.items():
        if e[0]:
            raise G5Error("ERROR", "x present")
        a, b, t = e[1], e[2], e[3]
        if a % 2 or b % 2:
            raise G5Error("ERROR", "odd power of mu or eps; parity needed for the reduction")
        f = c * Fraction(tau) ** t
        if mu2_var:
            k = a // 2
            f *= Fraction(eps) ** b
        else:
            k = b // 2
            f *= Fraction(mu2) ** (a // 2)
        out[k] = out.get(k, Fraction(0)) + f
    n = max(out) if out else 0
    return UP.norm([out.get(i, Fraction(0)) for i in range(n + 1)])


def _poly_list(obj):
    return UP.norm([_F(z) for z in obj])


def h_g5_threshold(c, rep):
    """At the witness mu^2 = w and tau = t0: G(v) := g(mu_w, eps, t0) with v = eps^2 is divisible by the claimed
    quadratic q(v) (frozen threshold); the claimed rational interval isolates exactly one root of q, and q has exactly
    that root there (Sturm)."""
    M, names = _model(c)
    o = c["objects"]
    qh, _d = _checked_qhat(c, M)
    g, _ = _g_from(qh)
    G = _univariate(g, mu2=_F(o["witness_mu2"]), tau=_F(o["tau"]), eps2_var=True)
    q = _poly_list(o["claimed_quadratic_in_v"])
    if UP.deg(q) != 2:
        raise G5Error("ERROR", "claimed quadratic must have degree 2")
    if UP.rem(G, q) != UP.norm([]):
        return "REFUTED", "g(mu_w, eps, tau0) is not divisible by the claimed quadratic in v = eps^2", {}
    a, b = _F(o["isolating_interval_v"][0]), _F(o["isolating_interval_v"][1])
    if not 0 < a < b:
        raise G5Error("ERROR", "isolating interval must satisfy 0 < a < b")
    if UP.ev(q, a) == 0 or UP.ev(q, b) == 0 or UP.count_roots_open(q, a, b) != 1:
        return "REFUTED", "the interval does not isolate exactly one root of the quadratic", {}
    return "CERTIFIED", ("g(mu_w, eps, tau0) is divisible by the frozen threshold quadratic in v = eps^2, and the "
                         "claimed interval isolates its threshold root"), {"degree_G": UP.deg(G)}


def h_g5_slice_window(c, rep):
    """On the slice (eps = 0): p_t0(v) := g(mu, 0, t0) with v = mu^2 for t0 in {0, 1}; its distinct positive real roots
    are exactly the claimed ones, each isolated by its claimed interval (Sturm on the square-free part). These are the
    lam^2-values (lam^2 = v / (6 m^2)) where the slice crossing reaches tau = 0 or tau = 1."""
    M, names = _model(c)
    o = c["objects"]
    qh, _d = _checked_qhat(c, M)
    g, _ = _g_from(qh)
    out = {}
    for key in ("tau0", "tau1"):
        t0 = 0 if key == "tau0" else 1
        p = _univariate(g, eps=0, tau=t0, mu2_var=True)
        sf = UP.squarefree_part(p)
        ivs = o["claimed_roots"][key]
        # Cauchy bound for positive roots
        lcv = abs(UP.lc(sf))
        B = 1 + max(abs(z) for z in sf[:-1]) / lcv if len(sf) > 1 else Fraction(1)
        total = UP.count_roots_open(sf, Fraction(0), B)
        if UP.ev(sf, 0) == 0:
            raise G5Error("INCONCLUSIVE", "root at v = 0")
        if total != len(ivs):
            return "REFUTED", f"{key}: {total} distinct positive roots, claim lists {len(ivs)}", {}
        lam = []
        for lo, hi in ivs:
            lo, hi = _F(lo), _F(hi)
            if not 0 < lo < hi or UP.ev(sf, lo) == 0 or UP.ev(sf, hi) == 0 or UP.count_roots_open(sf, lo, hi) != 1:
                return "REFUTED", f"{key}: interval [{lo}, {hi}] does not isolate exactly one root", {}
            lam.append([canon.frac_to_str(lo / (6 * M.m2)), canon.frac_to_str(hi / (6 * M.m2))])
        out[key] = lam
    return "CERTIFIED", ("slice window: the positive roots of g(mu, 0, 0) and g(mu, 0, 1) in v = mu^2 are exactly the "
                         "claimed isolated ones"), {"lam2_enclosures": out}


def h_g5_real_roots_box(c, rep):
    """On a box in (mu, eps, tau): disc_y = eps^2 mu^2 D with D > 0, s * d0 > 0, s * a0 > 0 and s * a1 < 0
    (s = claimed sign of d0), all by Bernstein. Hence both extra roots y are real and positive on the whole box,
    so all 12 eigenvalues of A are real there (x = +-r, +-sqrt(y))."""
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    _g, (a0, a1, a2) = _g_from(qh)
    disc = a1 * a1 - a2 * a0 * 4
    em = MPoly(4, {(0, 1, 1, 0): 1})                   # eps*mu
    try:
        D = disc.exact_div(em * em)
    except ArithmeticError:
        return "REFUTED", "disc_y is not divisible by eps^2 mu^2", {}

    def three(p):
        return MPoly(3, {e[1:]: cc for e, cc in p.t.items()})
    box = box_from_json(c["domain"])
    if len(box) != 3:
        raise G5Error("ERROR", "domain is a box in (mu, eps, tau)")
    s = o.get("d0_sign")
    if s not in (1, -1):
        raise G5Error("ERROR", "d0_sign must be 1 or -1")
    depth = o.get("max_depth", 4)
    if isinstance(depth, bool) or not isinstance(depth, int) or not 0 <= depth <= 12:
        raise G5Error("ERROR", "max_depth out of range")
    checks = [("D > 0", three(D)), ("s d0 > 0", three(a2) * s), ("s a0 > 0", three(a0) * s), ("-s a1 > 0", three(a1) * (-s))]
    res = {}
    for name, p in checks:
        st, info = prove_nonneg(p, box, strict=True, max_depth=depth)
        res[name] = st
        if st == "REFUTED":
            return "REFUTED", f"{name} fails at a point of the box", {"status": res, "info": info}
        if st != "PROVEN":
            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth {depth}", {"status": res}
    return "CERTIFIED", ("on the whole box both extra roots y = x^2 are real and positive (D > 0, signs of d0, a0, a1 "
                         "fixed): all 12 eigenvalues of A are real"), {"status": res}


def _rank_seq(B, n):
    from .gpoly import const_mul, const_rank, F0
    rho = [n]
    P = [[((Fraction(1) if i == j else F0), F0) for j in range(n)] for i in range(n)]
    for _ in range(n + 1):
        P = const_mul(P, B)
        rho.append(const_rank(P))
        if rho[-1] == rho[-2]:
            break
    return rho


def h_g5_double_root_nature(c, rep):
    """S6': at an exact slice point (eps = 0, mu^2 rational, tau rational): Qhat = d0 (y - y0)^2 with the claimed
    rational y0 (double root), and the rank sequence of (A^2 - y0 I)^k equals the claim. (12, 8, 8) means the
    eigenvalue pair +-sqrt(y0) of A is semisimple."""
    from .g5_claims_b3 import _point_A
    from .gpoly import const_mul, F0
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    pt = o["point"]
    if _F(pt["eps"]) != 0 or "mu2" not in pt:
        raise G5Error("ERROR", "slice point: eps = 0 and mu2 given")
    w, t0, y0 = _F(pt["mu2"]), _F(pt["tau"]), _F(o["y0"])
    a0, a1, a2 = _y_coeffs(qh)

    def at(p):
        s_ = Fraction(0)
        for e, cc in p.t.items():
            if e[2]:
                continue
            if e[1] % 2:
                raise G5Error("ERROR", "odd mu at eps = 0")
            s_ += cc * w ** (e[1] // 2) * t0 ** e[3]
        return s_
    A0, A1, A2 = at(a0), at(a1), at(a2)
    if A2 == 0 or A1 != -2 * A2 * y0 or A0 != A2 * y0 * y0:
        return "REFUTED", "Qhat at the point is not d0 (y - y0)^2 with the claimed y0", {}
    A, r = _point_A(c, M)
    n = 12
    A2m = const_mul(A, A)
    B = [[(A2m[i][j][0] - (y0 if i == j else 0), A2m[i][j][1]) for j in range(n)] for i in range(n)]
    rho = _rank_seq(B, n)
    if o.get("claimed_ranks") is not None and o["claimed_ranks"] != rho:
        return "REFUTED", f"rank sequence of (A^2 - y0)^k is {rho}, not the claim", {"ranks": rho}
    return "CERTIFIED", f"Qhat = d0 (y - y0)^2 at the point and rank sequence of (A^2 - y0)^k = {rho}", {"ranks": rho}


def h_g5_point_spectrum_P(c, rep):
    """S7: at an exact point (eps = 0 with mu^2 rational, or rational mu and eps) and a rational pip: rank sequence of
    (P - r I16)^k for the full 16 x 16 symbol (constraint modes included)."""
    from .gpoly import gpoly_eval, mconst, mmul, F0
    M, names = _model(c)
    o = c["objects"]
    pt = o["point"]
    t0, e0, pv = _F(pt["tau"]), _F(pt["eps"]), _F(o["pip"])
    v = M.covector()
    N = M.mat_to_ray(mmul(mconst(M.n, M.MMinv), M.Bnum(v)))        # d0 P in (mu, eps, pip, tau)
    d0 = M.to_ray(M.d0_base)
    if "mu" in pt:
        m0 = _F(pt["mu"])
        ev = lambda p: gpoly_eval(p, [m0, e0, pv, t0])
    else:
        if e0 != 0:
            raise G5Error("ERROR", "mu2 needs eps = 0")
        w = _F(pt["mu2"])

        def ev(p):
            re = im = Fraction(0)
            for e, cc in p.t.items():
                if e[1]:
                    continue
                if e[0] % 2:
                    raise G5Error("ERROR", "odd mu at eps = 0")
                f = w ** (e[0] // 2) * pv ** e[2] * t0 ** e[3]
                re += cc[0] * f
                im += cc[1] * f
            return (re, im)
    dv = ev(d0)
    if dv == (F0, F0) or dv[1] != 0:
        raise G5Error("INCONCLUSIVE", "det S0 = 0 or not real at the point")
    r = 1 + t0 * t0
    n = 16
    B = []
    for i in range(n):
        row = []
        for j in range(n):
            z = ev(N[i][j])
            row.append((z[0] / dv[0] - (r if i == j else 0), z[1] / dv[0]))
        B.append(row)
    rho = _rank_seq(B, n)
    if o.get("claimed_ranks") is not None and o["claimed_ranks"] != rho:
        return "REFUTED", f"rank sequence of (P - r)^k is {rho}, not the claim", {"ranks": rho}
    return "CERTIFIED", f"full symbol: rank sequence of (P - r)^k = {rho} (geometric multiplicity {n - rho[1]})", {"ranks": rho}


HANDLERS_B4 = {
    "g5_double_root_nature": h_g5_double_root_nature,
    "g5_point_spectrum_P": h_g5_point_spectrum_P,
    "g5_threshold": h_g5_threshold,
    "g5_slice_window": h_g5_slice_window,
    "g5_real_roots_box": h_g5_real_roots_box,
}
