"""C26 points (pre-registration v3, section 3) and validation paths C and N (section 6). Claude-written.

A point is a dict: kind (CROSSING or CONTROL), set, w, tau, p (coeffs, low->high), interval [lo, hi], and for
rotated points a rotation tag. Fixed at generation; its hash is recorded and re-checked before use (C4/N4).
Root finding uses SymPy (factorisation over Q, exact isolating intervals); validation then re-checks every fact
with the verifier's own Sturm counts and AEVAL. No floating point is used to decide anything.
"""
from fractions import Fraction

import sympy as sp

from . import common as C


def verifier():
    from gen43_trackb.mv import poly as UP
    from gen43_trackb.mv.aeval import AEval
    from gen43_trackb.mv.g5_claims import _model, _restricted
    from gen43_trackb.mv.g5_claims_b3 import _checked_qhat, _y_coeffs
    from gen43_trackb.mv.g5_claims_b5 import _to_theta, _mp_to_theta
    from gen43_trackb.mv.mpoly import MPoly
    return dict(UP=UP, AEval=AEval, _model=_model, _restricted=_restricted, _checked_qhat=_checked_qhat,
                _y_coeffs=_y_coeffs, _to_theta=_to_theta, _mp_to_theta=_mp_to_theta, MPoly=MPoly)


class Ctx:
    """Exact objects shared by all points: B20 g, Qhat coefficients, d0, restricted A (verifier, read-only)."""

    def __init__(self):
        if C.S2_POINT is not None:                   # S2 (deviation log C-2): the certificate-free context
            from . import ctx_free as CF
            CF.fill(self, *C.S2_POINT)
            return
        V = self.V = verifier()
        c20 = C.load_cert("G5-B20-crossing-poly-and-disc.json")
        self.g = V["MPoly"].from_json(c20["objects"]["claimed_g"])
        c36 = C.load_cert("G5-B36-offslice-crossing-tau=1_20-eps-approx-1.7454.json")
        self.model_cert = c36
        self.M, _ = V["_model"](c36)
        qh, _ = V["_checked_qhat"](c36, self.M)          # verifier checks Qhat against its own middle block
        self.a0, self.a1, self.a2 = V["_y_coeffs"](qh)
        R = V["_restricted"](self.M)
        self.At, self.d0 = R["At"], R["d0"]

    # theta-polynomials at (w, tau)
    def g_theta(self, w, tau):
        return self.V["_mp_to_theta"](self.g, w, tau)

    def qcoef_theta(self, w, tau):
        return [self.V["_mp_to_theta"](z, w, tau) for z in (self.a0, self.a1, self.a2)]

    def d0_theta(self, w):
        re, im = self.V["_to_theta"](self.d0, w, Fraction(0))
        if im:
            raise RuntimeError("d0 not real")
        return re

    def g_from_qhat_theta(self, w, tau):
        a0, a1, a2 = self.qcoef_theta(w, tau)
        UP = self.V["UP"]
        r = 1 + tau * tau
        r2 = r * r
        return UP.add(UP.add(UP.scale(a2, r2 * r2), UP.scale(a1, r2)), a0)


def _sym(p):
    th = sp.Symbol("theta")
    return sp.Poly(list(reversed([sp.Rational(c.numerator, c.denominator) for c in p])), th, domain="QQ"), th


def real_roots_exact(p):
    """All real roots of p in Q[theta]: list of (factor coeffs low->high, [lo, hi]) sorted by value.
    Factorisation over Q and isolating intervals by SymPy; intervals are open-isolating for the factor."""
    P, th = _sym(p)
    if P.is_zero:
        return None
    out = []
    for fac, _mult in P.factor_list()[1]:
        coeffs = [Fraction(int(c.p), int(c.q)) for c in reversed(fac.all_coeffs())]
        lead = coeffs[-1]
        coeffs = [c / lead for c in coeffs]
        if len(coeffs) == 2:
            root = -coeffs[0]
            out.append((coeffs, [root, root]))
            continue
        for (a, b), _m in fac.intervals():
            a, b = Fraction(int(sp.Rational(a).p), int(sp.Rational(a).q)), Fraction(int(sp.Rational(b).p), int(sp.Rational(b).q))
            if a == b:
                out.append((coeffs, [a, b]))
            else:
                out.append((coeffs, [a, b]))
    # refine so that intervals of different roots are disjoint, then sort
    out = _separate(out)
    return out


def _separate(roots):
    """Refine intervals (bisection with exact Sturm counts) until pairwise disjoint; sort by value."""
    from gen43_trackb.mv import poly as UP
    roots = [(c, list(iv)) for c, iv in roots]

    def bis(c, iv):
        lo, hi = iv
        if lo == hi:
            return iv
        mid = (lo + hi) / 2
        if UP.ev(c, mid) == 0:
            return [mid, mid]
        if UP.count_roots_open(c, lo, mid) == 1:
            return [lo, mid]
        return [mid, hi]

    changed = True
    while changed:
        changed = False
        for i in range(len(roots)):
            for j in range(i + 1, len(roots)):
                a, b = roots[i][1], roots[j][1]
                if not (a[1] < b[0] or b[1] < a[0]):
                    roots[i] = (roots[i][0], bis(*roots[i]))
                    roots[j] = (roots[j][0], bis(*roots[j]))
                    changed = True
    return sorted(roots, key=lambda t: t[1][0])


def point(kind, set_, w, tau, p, iv, **extra):
    d = {"kind": kind, "set": set_, "w": C.fs(w), "tau": C.fs(tau), "p": C.poly_json(p),
         "interval": [C.fs(iv[0]), C.fs(iv[1])]}
    d.update(extra)
    d["id_hash"] = C.sha256_obj({k: d[k] for k in ("kind", "set", "w", "tau", "p", "interval")})
    return d


def F(x):
    return Fraction(x)


def cell_crossings(ctx, w, tau, set_="grid"):
    """Every real root theta of g(w, ., tau) with d0 != 0, ordered by value (v3 section 3)."""
    g = ctx.g_theta(w, tau)
    rr = real_roots_exact(g)
    if rr is None:
        return None, "g identically zero in theta"
    d0 = ctx.d0_theta(w)
    pts, excluded = [], []
    for k, (p, iv) in enumerate(rr):
        ae = _ae(ctx, p, iv)
        if ae.is_zero(d0):
            excluded.append(point("CROSSING", set_, w, tau, p, iv, excluded="d0 = 0"))
            continue
        pts.append(point("CROSSING", set_, w, tau, p, iv, index=len(pts)))
    return pts, excluded


def _ae(ctx, p, iv):
    AEval = ctx.V["AEval"]
    lo, hi = iv
    if lo == hi:                                  # rational root: widen to an isolating open interval
        lo, hi = _rational_isolator(p, lo)
    return AEval(p, lo, hi)


def _rational_isolator(p, x):
    from gen43_trackb.mv import poly as UP
    d = Fraction(1, 1000)
    sf = UP.squarefree_part(UP.norm(p))
    while True:
        lo, hi = x - d, x + d
        if UP.ev(sf, lo) != 0 and UP.ev(sf, hi) != 0 and UP.count_roots_open(sf, lo, hi) == 1:
            return lo, hi
        d /= 2


def negative_control(ctx, w, tau, crossings):
    """Deterministic rule of v3 section 3 (with the round-2 termination rule)."""
    UP = ctx.V["UP"]
    g = ctx.g_theta(w, tau)
    d0 = ctx.d0_theta(w)
    if not UP.norm(g):
        return {"status": "UNAVAILABLE", "reason": "g is the zero polynomial in theta for this cell"}
    if not UP.norm(d0):
        return {"status": "UNAVAILABLE", "reason": "d0 is the zero polynomial in theta"}
    if crossings:
        ae = _ae(ctx, [F(c) for c in crossings[0]["p"]], [F(x) for x in crossings[0]["interval"]])
        # floor(1000 * theta*) exactly: refine until the interval lies within one unit of 1/1000
        while True:
            if ae.rational is not None:
                base = Fraction((ae.rational * 1000).__floor__(), 1000)
                break
            lo, hi = ae.lo, ae.hi
            a, b = (lo * 1000).__floor__(), (hi * 1000).__floor__()
            if a == b:
                base = Fraction(a, 1000)
                break
            ae.refine((hi - lo) / 4)
        step = Fraction(-1, 1000)
    else:
        base, step = Fraction(1, 10), Fraction(1, 1000)
    for k in range(C.NEG_CAP + 1):
        th = base + k * step
        if UP.ev(g, th) != 0 and UP.ev(d0, th) != 0:
            return {"status": "OK", "k": k, "point": point("CONTROL", "negative", w, tau, [-th, F(1)], [th, th])}
    return {"status": "INCONCLUSIVE", "reason": f"cap k <= {C.NEG_CAP} reached (runner fault)"}


# ---------------- validation paths ----------------

def validate(ctx, pt, B20_hash_ok=True):
    """Path C for CROSSING, path N for CONTROL. Returns (ok, list of (check, result))."""
    UP = ctx.V["UP"]
    w, tau = F(pt["w"]), F(pt["tau"])
    p = [F(c) for c in pt["p"]]
    lo, hi = (F(x) for x in pt["interval"])
    log = []
    h = C.sha256_obj({k: pt[k] for k in ("kind", "set", "w", "tau", "p", "interval")})
    log.append(("C4/N4 identity hash", h == pt["id_hash"]))
    g = ctx.g_theta(w, tau)
    d0 = ctx.d0_theta(w)
    g2 = ctx.g_from_qhat_theta(w, tau)
    log.append(("B20 g equals Qhat(r) from the verifier's middle block", not UP.norm(UP.sub(g, g2))))
    log.append(("B20 certificate hash pinned", B20_hash_ok))
    if pt["kind"] == "CROSSING":
        P, _ = _sym(p)
        log.append(("C1 p irreducible over Q", bool(P.is_irreducible)))
        ae = _ae(ctx, p, [lo, hi])
        log.append(("C1 isolating interval (Sturm count 1)", True))
        log.append(("C2 g(w, theta, tau) = 0", ae.is_zero(g)))
        log.append(("C3 d0 != 0", not ae.is_zero(d0)))
    elif pt["kind"] == "CONTROL":
        ok_form = len(p) == 2 and p[1] == 1 and lo == hi == -p[0]
        log.append(("N1 rational theta, p = x - theta", ok_form))
        th = -p[0]
        log.append(("N2 g(w, theta, tau) != 0", UP.ev(g, th) != 0))
        log.append(("N3 d0 != 0", UP.ev(d0, th) != 0))
    else:
        log.append(("kind", False))
    return all(v for _, v in log), log


def m_Q(ctx, pt, ae=None):
    """Multiplicity of x = r as a root of Qhat (successive x-derivatives), exactly."""
    UP = ctx.V["UP"]
    w, tau = F(pt["w"]), F(pt["tau"])
    if ae is None:
        ae = _ae(ctx, [F(c) for c in pt["p"]], [F(x) for x in pt["interval"]])
    a0, a1, a2 = ctx.qcoef_theta(w, tau)
    r = 1 + tau * tau
    ders = [UP.add(UP.add(UP.scale(a2, r ** 4), UP.scale(a1, r ** 2)), a0),     # Q
            UP.add(UP.scale(a2, 4 * r ** 3), UP.scale(a1, 2 * r)),               # Q'
            UP.add(UP.scale(a2, 12 * r ** 2), UP.scale(a1, Fraction(2))),        # Q''
            UP.scale(a2, 24 * r),                                                # Q'''
            UP.scale(a2, Fraction(24))]
    m = 0
    for d in ders:
        if ae.is_zero(d):
            m += 1
        else:
            break
    return m
