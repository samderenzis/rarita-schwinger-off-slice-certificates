"""B6 claim handlers (M-V, exact).

g5_real_roots_box_a0sq: like g5_real_roots_box / g5_real_roots_box_sq, but the constant term of Qhat in y is
    checked to be an exact perfect square, a0 = c0 * q^2 with c0 > 0 (one global polynomial identity), instead of
    proving a0 > 0 on the box. With d0 > 0, D >= 0 and a1 < 0 the two extra roots satisfy y1 + y2 = -a1/d0 > 0,
    y1 y2 = a0/d0 >= 0 and are real, so both are >= 0: all 12 eigenvalues of A are real (x = 0 allowed where q = 0).
    D is handled either directly (D > 0 by Bernstein, "plain") or through D(tau = 0) = c S^2 and R > 0 ("sq").

g5_zero_speed_point: at an algebraic point (theta = mu*eps, as in B5), certify a0 = 0 (so y = 0 is a root of Qhat),
    a1 != 0 (simple root in y, so x = 0 has algebraic multiplicity 2) and d0 != 0, then the exact ranks of A^k.
"""
from fractions import Fraction

from . import poly as UP
from .aeval import AEval, AEvalError
from .g5_claims import G5Error, _F, _model, _restricted
from .g5_claims_b3 import _checked_qhat, _y_coeffs
from .g5_claims_b5 import _CM, _mp_to_theta, _to_theta


def _three(p):
    from .mpoly import MPoly
    return MPoly(3, {e[1:]: cc for e, cc in p.t.items()})


def h_g5_real_roots_box_a0sq(c, rep):
    from .boxcheck import box_from_json, prove_nonneg
    from .mpoly import MPoly
    from .g5_claims_b4 import _g_from
    M, names = _model(c)
    o = c["objects"]
    qh, _d0 = _checked_qhat(c, M)
    _g, (a0, a1, a2) = _g_from(qh)
    q = MPoly.from_json(o["claimed_q"])
    c0 = _F(o["claimed_c0"])
    if q.n != 4 or any(e[0] for e in q.t):
        raise G5Error("ERROR", "claimed_q must be in (x, mu, eps, tau) with x absent")
    if c0 <= 0:
        raise G5Error("ERROR", "claimed_c0 must be > 0")
    if not (a0 - q * q * c0).is_zero():
        return "REFUTED", "a0 is not c0 * q^2", {}
    if type(o.get("d0_sign")) is not int or o.get("d0_sign") != 1:   # B6.6 (P2-6): True / 1.0 are not accepted
        raise G5Error("ERROR", "d0_sign must be 1 (a0 >= 0 needs d0 > 0)")
    disc = a1 * a1 - a2 * a0 * 4
    em = MPoly(4, {(0, 1, 1, 0): 1})
    try:
        D = disc.exact_div(em * em)
    except ArithmeticError:
        return "REFUTED", "disc_y is not divisible by eps^2 mu^2", {}
    meth = o.get("D_method")
    if meth == "plain":
        dchecks = [("D > 0", _three(D))]
    elif meth == "sq":
        S = MPoly.from_json(o["claimed_S"])
        cst = _F(o["claimed_c"])
        if S.n != 4 or any(e[0] or e[3] for e in S.t):
            raise G5Error("ERROR", "claimed_S must be in (x, mu, eps, tau) with x and tau absent")
        if cst <= 0:
            raise G5Error("ERROR", "claimed_c must be > 0")
        D0 = MPoly(4, {e: cc for e, cc in D.t.items() if e[3] == 0})
        if not (D0 - S * S * cst).is_zero():
            return "REFUTED", "D at tau = 0 is not c * S^2", {}
        try:
            R = (D - D0).exact_div(MPoly(4, {(0, 0, 0, 2): 1}))
        except ArithmeticError:
            return "REFUTED", "D - D(tau = 0) is not divisible by tau^2", {}
        dchecks = [("R > 0", _three(R))]
    else:
        raise G5Error("ERROR", "D_method must be plain or sq")
    box = box_from_json(c["domain"])
    if len(box) != 3:
        raise G5Error("ERROR", "domain is a box in (mu, eps, tau)")
    depth = o.get("max_depth", 4)
    if isinstance(depth, bool) or not isinstance(depth, int) or not 0 <= depth <= 12:
        raise G5Error("ERROR", "max_depth out of range")
    res = {}
    for name, p in dchecks + [("d0 > 0", _three(a2)), ("-a1 > 0", _three(a1) * (-1))]:
        st, info = prove_nonneg(p, box, strict=True, max_depth=depth)
        res[name] = st
        if st == "REFUTED":
            return "REFUTED", f"{name} fails at a point of the box", {"status": res, "info": info}
        if st != "PROVEN":
            return "INCONCLUSIVE", f"{name} not proven on the whole box at max_depth {depth}", {"status": res}
    return "CERTIFIED", ("on the whole box a0 = c0 q^2 >= 0, D >= 0, d0 > 0 and a1 < 0: both extra roots y are real "
                         "and >= 0, so all 12 eigenvalues of A are real (x = 0 where q = 0)"), {"status": res}


def _power_ranks(cm, Am, n):
    """Rank sequence [n, rank A, rank A^2, ...] up to the first repeat (B6.4: split out so it can be unit-tested on
    planted Jordan matrices; behaviour unchanged)."""
    if len(Am) != n or any(len(row) != n for row in Am):   # B6.6 (P2-8)
        raise G5Error("ERROR", f"rank sequence needs an {n} x {n} matrix")
    rho = [n]
    Pw = Am
    for _ in range(n + 1):
        rho.append(cm.rank(Pw))
        if rho[-1] == rho[-2]:
            break
        Pw = cm.mul(Pw, Am)
    return rho


def h_g5_zero_speed_point(c, rep):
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
    qh, _d = _checked_qhat(c, M)
    a0, a1, a2 = _y_coeffs(qh)
    A0, A1, A2 = (_mp_to_theta(z, w, t0) for z in (a0, a1, a2))
    if ae.is_zero(A2):
        raise G5Error("INCONCLUSIVE", "det S0 = 0 at the point")
    if not ae.is_zero(A0):
        return "REFUTED", "a0 != 0 at the point: x = 0 is not a characteristic root", {}
    if ae.is_zero(A1):
        return "REFUTED", "a1 = 0 too: y = 0 is a multiple root of Qhat", {}
    R = _restricted(M)
    cm = _CM(ae)
    Am = [[tuple(cm.red(z) for z in _to_theta(e, w, t0)) for e in row] for row in R["At"]]   # d0 A
    rho = _power_ranks(cm, Am, 12)
    det = {"ranks": rho}
    if o.get("claimed_ranks") is not None and o["claimed_ranks"] != rho:
        return "REFUTED", f"rank sequence of A^k is {rho}, not the claim", det
    return "CERTIFIED", f"x = 0 is a characteristic root of algebraic multiplicity 2; ranks of A^k: {rho}", det


HANDLERS_B6 = {"g5_real_roots_box_a0sq": h_g5_real_roots_box_a0sq, "g5_zero_speed_point": h_g5_zero_speed_point}
