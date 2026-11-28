"""QSQRT: certified quadratic field Q(sqrt d), canonical radicand d (square-free integer, d > 1).

Normalization of a rational radicand rho = u/v > 0 (lowest terms):
    sqrt(rho) = sqrt(u v) / v,  u v = k^2 d,  so  sqrt(rho) = (k / v) * sqrt(d).
If d == 1, rho is a rational square and the value is rational (QQ), never QSQRT.
"""
from fractions import Fraction

from .interval import Iv
from .numth import is_squarefree_int, sqrt_int_enclosure, square_decomposition


class QSqrtError(ValueError):
    pass


def check_canonical(d):
    if not isinstance(d, int) or isinstance(d, bool):
        raise QSqrtError("QSQRT radicand must be an integer")
    if d <= 1:
        raise QSqrtError("QSQRT radicand must be > 1 (d = 1 gives Q, degree one)")
    if not is_squarefree_int(d):
        raise QSqrtError("QSQRT radicand must be square-free")
    return d


def normalize(rho):
    """Return ("QQ", value) or ("QSQRT", d, factor) with sqrt(rho) = factor * sqrt(d)."""
    rho = Fraction(rho)
    if rho <= 0:
        raise QSqrtError("radicand must be > 0")
    u, v = rho.numerator, rho.denominator
    k, d = square_decomposition(u * v)
    factor = Fraction(k, v)
    if d == 1:
        return ("QQ", factor)
    return ("QSQRT", d, factor)


def sign(a, b, d):
    """Exact sign of a + b sqrt(d), d canonical (sqrt d irrational)."""
    a, b = Fraction(a), Fraction(b)
    check_canonical(d)
    if a == 0 and b == 0:
        return 0
    sa, sb = (a > 0) - (a < 0), (b > 0) - (b < 0)
    if sa == 0:
        return sb
    if sb == 0 or sa == sb:
        return sa
    t = a * a - b * b * d  # nonzero because sqrt(d) is irrational
    return sa * ((t > 0) - (t < 0))


def enclose(a, b, d, bits=64):
    lo, hi = sqrt_int_enclosure(d, bits)
    return Iv(a) + Iv(lo, hi) * Iv(b)
