"""Exact rational interval arithmetic (M-V).

Endpoints are Fractions, so no rounding occurs: every operation returns the exact
hull of the true range of the operation on its arguments (for +, -, *, integer powers).
"""
from fractions import Fraction


class Iv:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        lo = Fraction(lo)
        hi = lo if hi is None else Fraction(hi)
        if lo > hi:
            raise ValueError(f"empty interval [{lo}, {hi}]")
        self.lo, self.hi = lo, hi

    def __repr__(self):
        return f"[{self.lo}, {self.hi}]"

    def __eq__(self, o):
        return isinstance(o, Iv) and self.lo == o.lo and self.hi == o.hi

    def __hash__(self):
        return hash((self.lo, self.hi))

    @staticmethod
    def of(x):
        return x if isinstance(x, Iv) else Iv(x)

    def __add__(self, o):
        o = Iv.of(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-Iv.of(o))

    def __rsub__(self, o):
        return Iv.of(o) - self

    def __mul__(self, o):
        o = Iv.of(o)
        ps = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Iv(min(ps), max(ps))

    __rmul__ = __mul__

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("only non-negative integer powers")
        if n == 0:
            return Iv(1)
        a, b = self.lo ** n, self.hi ** n
        if n % 2 == 1:
            return Iv(a, b)
        if self.lo >= 0:
            return Iv(a, b)
        if self.hi <= 0:
            return Iv(b, a)
        return Iv(0, max(a, b))

    def mag(self):
        return max(abs(self.lo), abs(self.hi))

    def contains(self, x):
        return self.lo <= x <= self.hi

    def subset(self, o):
        return o.lo <= self.lo and self.hi <= o.hi

    def subset_interior(self, o):
        return o.lo < self.lo and self.hi < o.hi

    def excludes_zero(self):
        return self.lo > 0 or self.hi < 0

    def sign(self):
        """+1 / -1 if the interval is strictly one-signed, else 0 (undetermined)."""
        return 1 if self.lo > 0 else (-1 if self.hi < 0 else 0)

    def mid(self):
        return (self.lo + self.hi) / 2

    def width(self):
        return self.hi - self.lo


def hull(a, b):
    return Iv(min(a.lo, b.lo), max(a.hi, b.hi))


def upoly_eval(p, iv):
    """Enclosure of a univariate polynomial (tuple of Fractions) over an interval.

    Uses the power-sum form with exact interval powers, which encloses the range."""
    acc = Iv(0)
    for k, c in enumerate(p):
        if c:
            acc = acc + (iv ** k) * c
    return acc


def mat_vec(M, v):
    """Interval matrix (list of rows of Iv or Fraction) times interval vector."""
    out = []
    for row in M:
        acc = Iv(0)
        for a, b in zip(row, v):
            acc = acc + Iv.of(a) * Iv.of(b)
        out.append(acc)
    return out


def mat_mat(A, B):
    n, m, k = len(A), len(B), len(B[0])
    return [[sum((Iv.of(A[i][t]) * Iv.of(B[t][j]) for t in range(m)), Iv(0)) for j in range(k)] for i in range(n)]
