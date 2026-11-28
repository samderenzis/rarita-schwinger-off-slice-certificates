"""M-V handlers added in revision B5: exact spectra at algebraic points via AEVAL (owner-authorized 2026-11-26).

Point: mu = +sqrt(w) (w rational > 0), tau rational, and theta := mu * eps a real algebraic number given by a
polynomial p and a rational isolating interval (AEVAL, Stage A; no irreducibility assumed). Because d0*A is
invariant under (mu, eps) -> (-mu, -eps) (B15), every monomial mu^a eps^b of d0*A has a - b even, and
    mu^a eps^b = theta^b * w^((a - b)/2)        (eps = theta / sqrt(w))
so each entry is a polynomial in theta with Gaussian-rational coefficients. Complex ranks are computed exactly as
half the rank of the real 2n x 2n realification over Q(theta) (dynamic evaluation).
"""
from fractions import Fraction

from .. import canon
from . import poly as UP
from .aeval import AEval, AEvalError
from .g5_claims import G5Error, _F, _model, _restricted
from .g5_claims_b3 import _checked_qhat, _y_coeffs
from .linalg import rank_aeval


def _to_theta(p, w, t0, real_only=False):
    """GPoly (mu, eps, pip, tau) -> (re list, im list) polynomials in theta."""
    re, im = {}, {}
    for e, c in p.t.items():
        a, b, pp, t = e
        if pp:
            raise G5Error("REFUTED", "object depends on pip")
        if (a - b) % 2:
            raise G5Error("ERROR", "monomial with a - b odd (parity B15 violated)")
        f = w ** ((a - b) // 2) * t0 ** t
        re[b] = re.get(b, Fraction(0)) + c[0] * f
        im[b] = im.get(b, Fraction(0)) + c[1] * f
    n = max(list(re) + list(im) + [0])
    R = UP.norm([re.get(k, Fraction(0)) for k in range(n + 1)])
    I = UP.norm([im.get(k, Fraction(0)) for k in range(n + 1)])
    return R, I


def _mp_to_theta(p, w, t0):
    """MPoly (x, mu, eps, tau) with x absent -> polynomial in theta."""
    out = {}
    for e, c in p.t.items():
        if e[0]:
            raise G5Error("ERROR", "x present")
        a, b, t = e[1], e[2], e[3]
        if (a - b) % 2:
            raise G5Error("ERROR", "parity violated")
        out[b] = out.get(b, Fraction(0)) + c * w ** ((a - b) // 2) * t0 ** t
    n = max(list(out) + [0])
    return UP.norm([out.get(k, Fraction(0)) for k in range(n + 1)])


class _CM:
    """Complex matrices with entries (re, im) in Q[theta] reduced by the AEVAL state."""

    def __init__(self, ae):
        self.ae = ae

    def red(self, f):
        return self.ae._reduce(f)

    def mul(self, A, B):
        n, k, m = len(A), len(B), len(B[0])
        out = []
        for i in range(n):
            row = []
            for j in range(m):
                re, im = UP.norm([]), UP.norm([])
                for l in range(k):
                    ar, ai = A[i][l]
                    br, bi = B[l][j]
                    if (not ar and not ai) or (not br and not bi):
                        continue
                    re = UP.add(re, UP.sub(UP.mul(ar, br), UP.mul(ai, bi)))
                    im = UP.add(im, UP.add(UP.mul(ar, bi), UP.mul(ai, br)))
                row.append((self.red(re), self.red(im)))
            out.append(row)
        return out

    def rank(self, A):
        n, m = len(A), len(A[0])
        big = [[None] * (2 * m) for _ in range(2 * n)]
        for i in range(n):
            for j in range(m):
                re, im = A[i][j]
                big[i][j] = re
                big[i][j + m] = UP.neg(im)
                big[i + n][j] = im
                big[i + n][j + m] = re
        r2 = rank_aeval(big, self.ae)
        if r2 % 2:
            raise G5Error("ERROR", "realified rank is odd (internal)")
        return r2 // 2


def h_g5_point_spectrum_theta(c, rep):
    """Exact rank sequence at an algebraic point (see module docstring). operator:
      "A_minus_r":   ranks of (A - r)^k; with require_crossing, also certify Qhat(r) = 0 (crossing) and
                     d/dy Qhat(r) != 0 (simple root of Qhat, so alg mult of r = 4 + 1 = 5 by B09);
      "A2_minus_y0": ranks of (A^2 - y0)^k with y0 rational, after certifying Qhat = d0 (y - y0)^2 at the point."""
    M, names = _model(c)
    o = c["objects"]
    pt = o["point"]
    w, t0 = _F(pt["w"]), _F(pt["tau"])
    if w <= 0:
        raise G5Error("ERROR", "w = mu^2 must be > 0")
    th = o["theta"]
    try:
        ae = AEval([_F(z) for z in th["p"]], _F(th["interval"][0]), _F(th["interval"][1]))
    except AEvalError as e:
        raise G5Error("ERROR", f"theta: {e}")
    qh, d0m = _checked_qhat(c, M)
    a0, a1, a2 = _y_coeffs(qh)
    A0, A1, A2 = (_mp_to_theta(z, w, t0) for z in (a0, a1, a2))
    if ae.is_zero(A2):
        raise G5Error("INCONCLUSIVE", "det S0 = 0 at the point")
    r = 1 + t0 * t0
    r2 = r * r
    op = o.get("operator")
    det = {}
    if op == "A_minus_r":
        g = UP.add(UP.add(UP.scale(A2, r2 * r2), UP.scale(A1, r2)), A0)
        h = UP.add(UP.scale(A2, 2 * r2), A1)
        is_cross = ae.is_zero(g)
        simple = not ae.is_zero(h)
        det.update({"crossing": is_cross, "simple_root_of_Qhat": simple})
        if o.get("require_crossing") and not is_cross:
            return "REFUTED", "the point is not a crossing: Qhat(r) != 0", det
        if o.get("require_crossing") and not simple:
            return "REFUTED", "r is a multiple root of Qhat at the point (alg mult of r would exceed 5)", det
        shift = r
    elif op == "A2_minus_y0":
        y0 = _F(o["y0"])
        if not ae.is_zero(UP.add(A1, UP.scale(A2, 2 * y0))) or not ae.is_zero(UP.sub(A0, UP.scale(A2, y0 * y0))):
            return "REFUTED", "Qhat at the point is not d0 (y - y0)^2 with the claimed y0", {}
        shift = y0
    else:
        raise G5Error("ERROR", "operator must be A_minus_r or A2_minus_y0")
    R = _restricted(M)
    At = R["At"]
    cm = _CM(ae)
    Am = [[tuple(cm.red(z) for z in _to_theta(e, w, t0)) for e in row] for row in At]   # d0 A
    D0, D0i = _to_theta(R["d0"], w, t0)
    if D0i:
        raise G5Error("ERROR", "d0 not real")
    n = 12
    if op == "A_minus_r":
        Bm = [[(UP.sub(Am[i][j][0], UP.scale(D0, shift)) if i == j else Am[i][j][0], Am[i][j][1]) for j in range(n)] for i in range(n)]
    else:
        A2m = cm.mul(Am, Am)
        D2 = cm.red(UP.mul(D0, D0))
        Bm = [[(UP.sub(A2m[i][j][0], UP.scale(D2, shift)) if i == j else A2m[i][j][0], A2m[i][j][1]) for j in range(n)] for i in range(n)]
    rho = [n]
    Pw = Bm
    for _ in range(n + 1):
        rho.append(cm.rank(Pw))
        if rho[-1] == rho[-2]:
            break
        Pw = cm.mul(Pw, Bm)
    det["ranks"] = rho
    det["aeval_log"] = ae.log[-3:]
    if o.get("claimed_ranks") is not None and o["claimed_ranks"] != rho:
        return "REFUTED", f"rank sequence is {rho}, not the claim", det
    return "CERTIFIED", f"exact rank sequence at the algebraic point: {rho}", det


def h_g5_real_roots_box_sq(c, rep):
    """Like g5_real_roots_box, but D >= 0 is proven through the exact decomposition
        D(mu, eps, tau) = c * S(mu, eps)^2 + tau^2 * R(mu, eps, tau),   c > 0,
    with S claimed (checked: D at tau = 0 equals c S^2) and R > 0 proven on the box (Bernstein). Then
    disc_y = eps^2 mu^2 D >= 0 everywhere on the box (double roots only where eps = 0, or tau = 0 and S = 0), and with
    the signs of d0, a0, a1 both extra roots are real and positive: all 12 eigenvalues of A are real."""
    from .boxcheck import box_from_json, prove_nonneg
    from .mpoly import MPoly
    from .g5_claims_b4 import _g_from
    M, names = _model(c)
    o = c["objects"]
    qh, d0 = _checked_qhat(c, M)
    _g, (a0, a1, a2) = _g_from(qh)
    disc = a1 * a1 - a2 * a0 * 4
    em = MPoly(4, {(0, 1, 1, 0): 1})
    try:
        D = disc.exact_div(em * em)
    except ArithmeticError:
        return "REFUTED", "disc_y is not divisible by eps^2 mu^2", {}
    D0 = MPoly(4, {e: cc for e, cc in D.t.items() if e[3] == 0})
    S = MPoly.from_json(o["claimed_S"])
    cst = _F(o["claimed_c"])
    if S.n != 4 or any(e[0] or e[3] for e in S.t):
        raise G5Error("ERROR", "claimed_S must be in (x, mu, eps, tau) with x and tau absent")
    if cst <= 0:
        raise G5Error("ERROR", "claimed_c must be > 0")
    if not (D0 - S * S * cst).is_zero():
        return "REFUTED", "D at tau = 0 is not c * S^2", {}
    t2 = MPoly(4, {(0, 0, 0, 2): 1})
    try:
        R = (D - D0).exact_div(t2)
    except ArithmeticError:
        return "REFUTED", "D - D(tau = 0) is not divisible by tau^2", {}

    def three(p):
        return MPoly(3, {e[1:]: cc for e, cc in p.t.items()})
    box = box_from_json(c["domain"])
    if len(box) != 3:
        raise G5Error("ERROR", "domain is a box in (mu, eps, tau)")
    sgn = o.get("d0_sign")
    if sgn not in (1, -1):
        raise G5Error("ERROR", "d0_sign must be 1 or -1")
    depth = o.get("max_depth", 4)
    if isinstance(depth, bool) or not isinstance(depth, int) or not 0 <= depth <= 12:
        raise G5Error("ERROR", "max_depth out of range")
    res = {}
    for name, p in (("R > 0", three(R)), ("s d0 > 0", three(a2) * sgn), ("s a0 > 0", three(a0) * sgn), ("-s a1 > 0", three(a1) * (-sgn))):
        st, info = prove_nonneg(p, box, strict=True, max_depth=depth)
        res[name] = st
        if st == "REFUTED":
            return "REFUTED", f"{name} fails at a point of the box", {"status": res, "info": info}
        if st != "PROVEN":
            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth {depth}", {"status": res}
    return "CERTIFIED", ("on the whole box D = c S^2 + tau^2 R >= 0 and d0, a0, a1 have fixed signs: both extra roots are "
                         "real and positive, so all 12 eigenvalues of A are real"), {"status": res}


HANDLERS_B5 = {"g5_point_spectrum_theta": h_g5_point_spectrum_theta, "g5_real_roots_box_sq": h_g5_real_roots_box_sq}
