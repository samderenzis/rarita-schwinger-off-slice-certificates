"""Univariate polynomials over Q, exact (M-V).

A polynomial is a tuple of Fractions, lowest degree first, with no trailing zeros.
The zero polynomial is the empty tuple.  Everything here is exact; no floats.

Sturm's theorem (used for root counting): for square-free p and a < b with
p(a) != 0 and p(b) != 0, the number of distinct real roots in (a, b) equals
V(a) - V(b), V = number of sign changes (zeros skipped) of the Sturm sequence.
"""
from fractions import Fraction

ZERO = ()
ONE = (Fraction(1),)


def norm(c):
    c = [Fraction(x) for x in c]
    while c and c[-1] == 0:
        c.pop()
    return tuple(c)


def deg(p):
    return len(p) - 1  # deg(0) = -1


def lc(p):
    return p[-1] if p else Fraction(0)


def add(p, q):
    n = max(len(p), len(q))
    return norm([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def neg(p):
    return tuple(-x for x in p)


def sub(p, q):
    return add(p, neg(q))


def scale(p, c):
    c = Fraction(c)
    return norm([c * x for x in p]) if c else ZERO


def mul(p, q):
    if not p or not q:
        return ZERO
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return norm(r)


def divmod_(p, q):
    if not q:
        raise ZeroDivisionError("division by zero polynomial")
    r = list(p)
    dq, lq = deg(q), q[-1]
    out = [Fraction(0)] * max(len(p) - len(q) + 1, 0)
    while len(r) - 1 >= dq and r:
        c = r[-1] / lq
        k = len(r) - 1 - dq
        out[k] = c
        for i, b in enumerate(q):
            r[k + i] -= c * b
        r = list(norm(r))
    return norm(out), norm(r)


def rem(p, q):
    return divmod_(p, q)[1]


def monic(p):
    return scale(p, 1 / p[-1]) if p else ZERO


def gcd(p, q):
    while q:
        p, q = q, rem(p, q)
    return monic(p)


def xgcd(a, b):
    """Return (g, s, t) with s*a + t*b = g = monic gcd(a, b)."""
    r0, r1 = a, b
    s0, s1 = ONE, ZERO
    t0, t1 = ZERO, ONE
    while r1:
        qt, r2 = divmod_(r0, r1)
        r0, r1 = r1, r2
        s0, s1 = s1, sub(s0, mul(qt, s1))
        t0, t1 = t1, sub(t0, mul(qt, t1))
    if not r0:
        return ZERO, ZERO, ZERO
    c = 1 / r0[-1]
    return scale(r0, c), scale(s0, c), scale(t0, c)


def deriv(p):
    return norm([i * p[i] for i in range(1, len(p))])


def ev(p, x):
    """Exact Horner evaluation at a rational x."""
    x = Fraction(x)
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def compose(p, q):
    """p(q(x))."""
    acc = ZERO
    for c in reversed(p):
        acc = add(mul(acc, q), (c,) if c else ZERO)
    return acc


def powmod(base, e, m):
    result, b = ONE, rem(base, m)
    while e:
        if e & 1:
            result = rem(mul(result, b), m)
        b = rem(mul(b, b), m)
        e >>= 1
    return result


def squarefree_part(p):
    if deg(p) <= 0:
        return monic(p)
    g = gcd(p, deriv(p))
    return monic(divmod_(p, g)[0])


def is_squarefree(p):
    return deg(p) <= 0 or deg(gcd(p, deriv(p))) == 0


def sturm_seq(p):
    seq = [p, deriv(p)]
    while seq[-1]:
        r = rem(seq[-2], seq[-1])
        if not r:
            break
        seq.append(neg(r))
    return seq


def _sign(x):
    return (x > 0) - (x < 0)


def variations(seq, x):
    signs = [_sign(ev(s, x)) for s in seq]
    signs = [s for s in signs if s]
    return sum(1 for a, b in zip(signs, signs[1:]) if a != b)


def count_roots_open(p, a, b, seq=None):
    """Number of distinct real roots of square-free p in the open interval (a, b).

    Requires a < b, p(a) != 0, p(b) != 0 (checked)."""
    a, b = Fraction(a), Fraction(b)
    if not a < b:
        raise ValueError("count_roots_open needs a < b")
    if ev(p, a) == 0 or ev(p, b) == 0:
        raise ValueError("endpoint is a root")
    if not is_squarefree(p):
        raise ValueError("Sturm count requires a square-free polynomial")
    seq = seq or sturm_seq(p)
    return variations(seq, a) - variations(seq, b)


def to_json(p):
    from ..canon import frac_to_str
    return [frac_to_str(c) for c in p]


def from_json(lst):
    from ..canon import str_to_frac
    return norm([str_to_frac(c) for c in lst])


def primitive_int(p):
    """Scale p to a primitive integer polynomial with positive leading coefficient."""
    from math import gcd as igcd, lcm
    if not p:
        return ZERO
    L = 1
    for c in p:
        L = lcm(L, c.denominator)
    ints = [int(c * L) for c in p]
    g = 0
    for c in ints:
        g = igcd(g, abs(c))
    ints = [c // g for c in ints]
    if ints[-1] < 0:
        ints = [-c for c in ints]
    return tuple(Fraction(c) for c in ints)
