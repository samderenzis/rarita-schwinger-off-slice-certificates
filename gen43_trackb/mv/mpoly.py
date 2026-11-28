"""Multivariate polynomials over Q, exact (M-V).

An MPoly has a fixed number of variables n and a dict {exponent tuple: Fraction}
with no zero coefficients.  JSON form: {"nvars": n, "terms": [[[e1..en], "p/q"], ...]}
sorted by exponent tuple, so it is canonical.
"""
from fractions import Fraction
from math import comb

from .interval import Iv


class MPoly:
    __slots__ = ("n", "t")

    def __init__(self, n, terms=None):
        self.n = n
        self.t = {}
        for e, c in (terms or {}).items():
            c = Fraction(c)
            if c:
                e = tuple(int(x) for x in e)
                if len(e) != n or any(x < 0 for x in e):
                    raise ValueError(f"bad exponent {e} for {n} variables")
                self.t[e] = self.t.get(e, Fraction(0)) + c
                if self.t[e] == 0:
                    del self.t[e]

    @staticmethod
    def const(n, c):
        return MPoly(n, {(0,) * n: c})

    @staticmethod
    def var(n, i):
        e = [0] * n
        e[i] = 1
        return MPoly(n, {tuple(e): 1})

    def is_zero(self):
        return not self.t

    def __eq__(self, o):
        return isinstance(o, MPoly) and self.n == o.n and self.t == o.t

    def __add__(self, o):
        o = o if isinstance(o, MPoly) else MPoly.const(self.n, o)
        r = dict(self.t)
        for e, c in o.t.items():
            r[e] = r.get(e, Fraction(0)) + c
        return MPoly(self.n, r)

    __radd__ = __add__

    def __neg__(self):
        return MPoly(self.n, {e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        o = o if isinstance(o, MPoly) else MPoly.const(self.n, o)
        return self + (-o)

    def __rsub__(self, o):
        return MPoly.const(self.n, o) - self

    def __mul__(self, o):
        if not isinstance(o, MPoly):
            o = Fraction(o)
            return MPoly(self.n, {e: c * o for e, c in self.t.items()})
        r = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                r[e] = r.get(e, Fraction(0)) + c1 * c2
        return MPoly(self.n, r)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = MPoly.const(self.n, 1)
        for _ in range(k):
            r = r * self
        return r

    def degrees(self):
        d = [0] * self.n
        for e in self.t:
            for i, x in enumerate(e):
                d[i] = max(d[i], x)
        return d

    def deriv(self, i):
        r = {}
        for e, c in self.t.items():
            if e[i]:
                f = list(e)
                f[i] -= 1
                r[tuple(f)] = c * e[i]
        return MPoly(self.n, r)

    def ev(self, pt):
        pt = [Fraction(x) for x in pt]
        acc = Fraction(0)
        for e, c in self.t.items():
            term = c
            for x, k in zip(pt, e):
                if k:
                    term *= x ** k
            acc += term
        return acc

    def ev_iv(self, box):
        """Natural interval extension over a box (list of Iv): encloses the range."""
        acc = Iv(0)
        for e, c in self.t.items():
            term = Iv(c)
            for iv, k in zip(box, e):
                if k:
                    term = term * (iv ** k)
            acc = acc + term
        return acc

    def depends_on(self, i):
        return any(e[i] for e in self.t)

    def affine_sub(self, box):
        """Substitute x_i = a_i + w_i * t_i (box [a_i, a_i + w_i]); returns poly in t."""
        r = MPoly.const(self.n, 0)
        lin = []
        for i, iv in enumerate(box):
            lin.append(MPoly.const(self.n, iv.lo) + MPoly.var(self.n, i) * (iv.hi - iv.lo))
        cache = {}
        for e, c in self.t.items():
            term = MPoly.const(self.n, c)
            for i, k in enumerate(e):
                if k:
                    key = (i, k)
                    if key not in cache:
                        cache[key] = lin[i] ** k
                    term = term * cache[key]
            r = r + term
        return r

    def exact_div(self, d):
        """Exact quotient self / d (raises if the division leaves a remainder).

        Multivariate division with lex order; used by Bareiss, where divisibility holds."""
        if d.is_zero():
            raise ZeroDivisionError
        q = MPoly(self.n)
        r = MPoly(self.n, dict(self.t))
        lt_d = max(d.t)
        cd = d.t[lt_d]
        while not r.is_zero():
            lt_r = max(r.t)
            if any(a < b for a, b in zip(lt_r, lt_d)):
                raise ArithmeticError("non-exact multivariate division")
            e = tuple(a - b for a, b in zip(lt_r, lt_d))
            mono = MPoly(self.n, {e: r.t[lt_r] / cd})
            q = q + mono
            r = r - mono * d
        return q

    def to_json(self):
        from ..canon import frac_to_str
        return {"nvars": self.n, "terms": [[list(e), frac_to_str(c)] for e, c in sorted(self.t.items())]}

    @staticmethod
    def from_json(obj):
        from ..canon import str_to_frac
        n = obj["nvars"]
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:  # R1 D8
            raise ValueError("nvars must be a non-negative integer")
        if not isinstance(obj["terms"], list):
            raise ValueError("terms must be a list")
        terms = {}
        for e, c in obj["terms"]:
            if not isinstance(e, list) or any(isinstance(x, bool) or not isinstance(x, int) for x in e):
                raise ValueError("exponents must be integers")  # R1 D8
            e = tuple(e)
            if e in terms:
                raise ValueError("duplicate exponent in polynomial JSON")
            terms[e] = str_to_frac(c)
        return MPoly(n, terms)


def bernstein_coeffs(p, box):
    """Tensor-product Bernstein coefficients of p over a rational box.

    Range enclosure: min(b) <= p(x) <= max(b) for all x in the box (Garloff).
    Returns dict {multi-index I: b_I} with 0 <= I <= degree."""
    q = p.affine_sub(box)  # polynomial on the unit box [0,1]^n
    degs = [max(d, 0) for d in p.degrees()]
    n = p.n
    # b_I = sum_{J <= I} prod_k C(I_k, J_k) / C(N_k, J_k) * a_J
    out = {}
    idx = [()]
    for k in range(n):
        idx = [i + (v,) for i in idx for v in range(degs[k] + 1)]
    for I in idx:
        s = Fraction(0)
        for J, a in q.t.items():
            if all(j <= i for j, i in zip(J, I)):
                w = Fraction(1)
                for k in range(n):
                    w *= Fraction(comb(I[k], J[k]), comb(degs[k], J[k]))
                s += w * a
        out[I] = s
    return out, degs


def corner_values(p, box):
    """Exact values at all box corners (these equal the corner Bernstein coefficients)."""
    pts = [()]
    for iv in box:
        pts = [q + (x,) for q in pts for x in (iv.lo, iv.hi)]
    return [(pt, p.ev(pt)) for pt in pts]
