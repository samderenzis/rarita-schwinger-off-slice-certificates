"""Exact fields used by C26 (Claude-written).

* QQI    : Q(i), elements (re, im) of Fractions. Used by the synthetic Jordan tests.
* AEField: E2. Q(i)[theta]/(p) read through the verifier's AEVAL state (gen43_trackb.mv, read-only). Elements are
           pairs (re, im) of verifier polynomials (lists of Fractions) in theta. Zero test: BOTH parts zero.
* FlintField: E1. Q(i)[theta]/(p) with p irreducible over Q, arithmetic by python-flint fmpq_poly (a different
           library from the verifier's). Zero test: BOTH parts reduce to 0 mod p.
All fields use the plain product; nothing conjugates.
"""
from fractions import Fraction


class QQI:
    name = "Q(i)"

    def zero(self):
        return (Fraction(0), Fraction(0))

    def one(self):
        return (Fraction(1), Fraction(0))

    def make(self, re, im=0):
        return (Fraction(re), Fraction(im))

    def add(self, a, b):
        return (a[0] + b[0], a[1] + b[1])

    def sub(self, a, b):
        return (a[0] - b[0], a[1] - b[1])

    def neg(self, a):
        return (-a[0], -a[1])

    def mul(self, a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def inv(self, a):
        n = a[0] * a[0] + a[1] * a[1]
        if n == 0:
            raise ZeroDivisionError
        return (a[0] / n, -a[1] / n)

    def iszero(self, a):
        return a[0] == 0 and a[1] == 0

    iszero_fast = iszero

    def canon(self, a):
        return a

    def to_float(self, a):
        return complex(float(a[0]), float(a[1]))


class AEField:
    """E2 field over the verifier's AEVAL state ae (dynamic evaluation)."""
    name = "AEVAL Q(i)[theta]/(p)"

    def __init__(self, ae, UP):
        self.ae, self.P = ae, UP

    def red(self, f):
        return self.ae._reduce(self.P.norm(f))

    def zero(self):
        return ([], [])

    def one(self):
        return ([Fraction(1)], [])

    def make(self, re, im=None):
        return (self.red(re), self.red(im or []))

    def add(self, a, b):
        return (self.P.add(a[0], b[0]), self.P.add(a[1], b[1]))

    def sub(self, a, b):
        return (self.P.sub(a[0], b[0]), self.P.sub(a[1], b[1]))

    def neg(self, a):
        return (self.P.neg(a[0]), self.P.neg(a[1]))

    def mul(self, a, b):
        P = self.P
        return (self.red(P.sub(P.mul(a[0], b[0]), P.mul(a[1], b[1]))),
                self.red(P.add(P.mul(a[0], b[1]), P.mul(a[1], b[0]))))

    def inv(self, a):
        P = self.P
        n = self.red(P.add(P.mul(a[0], a[0]), P.mul(a[1], a[1])))
        ni = self.ae.inverse(n)
        return (self.red(P.mul(a[0], ni)), self.red(P.neg(P.mul(a[1], ni))))

    def iszero(self, a):
        return self.ae.is_zero(a[0]) and self.ae.is_zero(a[1])

    def iszero_fast(self, a):
        return not a[0] and not a[1]

    def canon(self, a):
        return (self.red(a[0]), self.red(a[1]))


class FlintField:
    """E1 field: Q(i)[theta]/(p), p irreducible over Q, python-flint arithmetic."""
    name = "flint Q(i)[theta]/(p)"

    def __init__(self, p_coeffs):
        import flint
        self.flint = flint
        self.p = flint.fmpq_poly([flint.fmpq(Fraction(c).numerator, Fraction(c).denominator) for c in p_coeffs])
        self.Z = flint.fmpq_poly([])
        self.O = flint.fmpq_poly([1])

    def poly(self, coeffs):
        f = self.flint
        return f.fmpq_poly([f.fmpq(Fraction(c).numerator, Fraction(c).denominator) for c in coeffs]) % self.p

    def zero(self):
        return (self.Z, self.Z)

    def one(self):
        return (self.O, self.Z)

    def make(self, re, im=None):
        return (self.poly(re), self.poly(im or []))

    def add(self, a, b):
        return (a[0] + b[0], a[1] + b[1])

    def sub(self, a, b):
        return (a[0] - b[0], a[1] - b[1])

    def neg(self, a):
        return (-a[0], -a[1])

    def mul(self, a, b):
        p = self.p
        return ((a[0] * b[0] - a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)

    def inv(self, a):
        p = self.p
        n = (a[0] * a[0] + a[1] * a[1]) % p
        if n.is_zero():
            raise ZeroDivisionError
        g, s, _ = n.xgcd(p)
        if g.degree() != 0:
            raise ArithmeticError("p not irreducible (nontrivial gcd)")
        ni = (s * (1 / g.coeffs()[0])) % p
        return ((a[0] * ni) % p, (-a[1] * ni) % p)

    def iszero(self, a):
        p = self.p
        return (a[0] % p).is_zero() and (a[1] % p).is_zero()

    def iszero_fast(self, a):
        return a[0].is_zero() and a[1].is_zero()

    def canon(self, a):
        return (a[0] % self.p, a[1] % self.p)


class SympyField:
    """E1 fallback when python-flint is unavailable: Q(i)[theta]/(p) with SymPy Poly arithmetic over QQ
    (still a different library from the verifier's poly.py). Same interface and semantics as FlintField."""
    name = "sympy Q(i)[theta]/(p)"

    def __init__(self, p_coeffs):
        import sympy as sp
        self.sp = sp
        self.x = sp.Symbol("theta")
        self.p = sp.Poly([sp.Rational(Fraction(c).numerator, Fraction(c).denominator) for c in reversed(p_coeffs)],
                         self.x, domain="QQ")
        self.Z = sp.Poly(0, self.x, domain="QQ")
        self.O = sp.Poly(1, self.x, domain="QQ")

    def poly(self, coeffs):
        sp = self.sp
        if not coeffs:
            return self.Z
        return sp.Poly([sp.Rational(Fraction(c).numerator, Fraction(c).denominator) for c in reversed(coeffs)],
                       self.x, domain="QQ").rem(self.p)

    def zero(self):
        return (self.Z, self.Z)

    def one(self):
        return (self.O, self.Z)

    def make(self, re, im=None):
        return (self.poly(re), self.poly(im or []))

    def add(self, a, b):
        return (a[0] + b[0], a[1] + b[1])

    def sub(self, a, b):
        return (a[0] - b[0], a[1] - b[1])

    def neg(self, a):
        return (-a[0], -a[1])

    def mul(self, a, b):
        p = self.p
        return ((a[0] * b[0] - a[1] * b[1]).rem(p), (a[0] * b[1] + a[1] * b[0]).rem(p))

    def inv(self, a):
        p = self.p
        n = (a[0] * a[0] + a[1] * a[1]).rem(p)
        if n.is_zero:
            raise ZeroDivisionError
        s, t, g = n.gcdex(p)
        if g.degree() != 0:
            raise ArithmeticError("p not irreducible (nontrivial gcd)")
        ni = (s * (1 / g.LC())).rem(p)
        return ((a[0] * ni).rem(p), (-a[1] * ni).rem(p))

    def iszero(self, a):
        return a[0].rem(self.p).is_zero and a[1].rem(self.p).is_zero

    def iszero_fast(self, a):
        return a[0].is_zero and a[1].is_zero

    def canon(self, a):
        return (a[0].rem(self.p), a[1].rem(self.p))


def e1_field(p_coeffs):
    """FlintField if python-flint is importable (and C26_NO_FLINT is not set), else SympyField."""
    import os
    if not os.environ.get("C26_NO_FLINT"):
        try:
            import flint  # noqa: F401
            return FlintField(p_coeffs)
        except ImportError:
            pass
    return SympyField(p_coeffs)
