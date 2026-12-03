"""gen43_sweep S-M1 read-back (pre-registration v3, section 4.3). Claude-written 2026-12-01. SymPy/Fractions only.

Recovers the coupling w actually used by a job from the job's own evidence: the evidence g(theta, tau) is matched
against the certified B20 polynomial, whose (theta^b tau^t)-coefficient is a polynomial c_bt(w) in w
(mu^a eps^b -> theta^b w^((a-b)/2)). A rational w' is accepted only if c_bt(w') equals the evidence coefficient for
EVERY monomial. Returns the unique such w', or None.
"""
from fractions import Fraction

import sympy as sp


def coeff_polys(mp):
    """Verifier MPoly (x, mu, eps, tau) -> {(b, t): {k: c}} meaning sum_k c w^k."""
    out = {}
    for e, c in mp.t.items():
        if e[0]:
            raise RuntimeError("x present")
        a, b, t = e[1], e[2], e[3]
        if (a - b) % 2 or a < b:
            raise RuntimeError("unexpected monomial")
        k = (a - b) // 2
        d = out.setdefault((b, t), {})
        d[k] = d.get(k, Fraction(0)) + Fraction(c)
    return out


def _ev(poly, w):
    return sum(c * w ** k for k, c in poly.items())


def readback_w(mp_g, ev_g):
    """mp_g: verifier MPoly of B20 g; ev_g: evidence dict {"b,t": "p/q"}. Returns (w or None, note)."""
    cp = coeff_polys(mp_g)
    ev = {tuple(int(x) for x in k.split(",")): Fraction(v) for k, v in ev_g.items()}
    keys = set(cp) | set(ev)
    W = sp.Symbol("W")
    best = None
    for key in sorted(keys, key=lambda kk: (max(cp.get(kk, {0: 0})), kk)):
        poly = cp.get(key, {})
        if max(poly, default=0) >= 1:
            best = key
            break
    if best is None:
        return None, "no w-dependent coefficient"
    poly = cp[best]
    expr = sum(sp.Rational(c.numerator, c.denominator) * W ** k for k, c in poly.items())
    target = ev.get(best, Fraction(0))
    eq = sp.Poly(expr - sp.Rational(target.numerator, target.denominator), W, domain="QQ")
    cands = [Fraction(int(sp.fraction(r)[0]), int(sp.fraction(r)[1]))
             for r in sp.roots(eq, filter="Q", multiple=False) if r.is_rational]
    ok = [w for w in cands if all(_ev(cp.get(k, {}), w) == ev.get(k, Fraction(0)) for k in keys)]
    if len(ok) == 1:
        return ok[0], f"unique match via monomial theta^{best[0]} tau^{best[1]} ({len(cands)} rational candidate(s))"
    return None, f"{len(ok)} full matches among {len(cands)} rational candidate(s)"
