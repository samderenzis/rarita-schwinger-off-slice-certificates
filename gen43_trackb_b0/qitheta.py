"""Exact arithmetic for B0: Gaussian-rational polynomials in theta, root isolation, factor tests, and
rigorous interval certification of nonzero claims at the selected root.  Standard library only.

Representation (package v5 section 9.B; R1):
  z = (re, im), re and im univariate polynomials over Q in theta (tuples of Fractions, lowest degree first,
  as in gen43_trackb.mv.poly).  z stands for re(theta*) + i im(theta*).  theta* is real, so complex
  conjugation is (re, -im).
  Identities are tested by exact remainders: modulo p (pre-registration 5.2) or modulo f_theta.
  NO element of Q(i)[theta]/(p) or Q(i)[theta]/(f_theta) is ever inverted here (R1).  The only division is by
  nonzero rationals (scalars) and, inside interval arithmetic, by rational intervals that exclude zero.
  Nonzero claims at theta* use interval enclosures on a rational isolating interval, refined by bisection.
"""
from fractions import Fraction

from gen43_trackb.mv import poly as UP
from gen43_trackb.mv.numth import is_rational_square

F0 = Fraction(0)
ZERO = (UP.ZERO, UP.ZERO)


class B0Error(Exception):
    """Raised with (verdict, tag, reason)."""

    def __init__(self, verdict, tag, reason):
        super().__init__(f"{tag} {reason}")
        self.verdict, self.tag, self.reason = verdict, tag, reason


# ---------------------------------------------------------------- elements of Q(i)[theta]
def z(re=(), im=()):
    return (UP.norm(re), UP.norm(im))


def zconst(c):
    """Gaussian rational (re, im) -> constant element."""
    return (UP.norm([c[0]]), UP.norm([c[1]]))


def zadd(a, b):
    return (UP.add(a[0], b[0]), UP.add(a[1], b[1]))


def zsub(a, b):
    return (UP.sub(a[0], b[0]), UP.sub(a[1], b[1]))


def zmul(a, b):
    ar, ai = a
    br, bi = b
    return (UP.sub(UP.mul(ar, br), UP.mul(ai, bi)), UP.add(UP.mul(ar, bi), UP.mul(ai, br)))


def zscale_q(a, c):
    """Multiply by a Gaussian rational constant c = (re, im)."""
    return zmul(a, zconst(c))


def zred(a, m):
    return (UP.rem(a[0], m), UP.rem(a[1], m))


def zis_zero(a):
    return not a[0] and not a[1]


def zero_mod(a, m):
    """Exact: a == 0 modulo m (both parts)."""
    return zis_zero(zred(a, m))


def zconj(a):
    return (a[0], UP.neg(a[1]))


# ---------------------------------------------------------------- matrices / vectors (lists of elements)
def mat_vec(A, v, m=None):
    out = []
    for row in A:
        s = ZERO
        for a, x in zip(row, v):
            if zis_zero(a) or zis_zero(x):
                continue
            s = zadd(s, zmul(a, x))
        out.append(zred(s, m) if m else s)
    return out


def mat_mul(A, B, m=None):
    n, k, c = len(A), len(B), len(B[0])
    out = []
    for i in range(n):
        row = []
        for j in range(c):
            s = ZERO
            for l in range(k):
                a, b = A[i][l], B[l][j]
                if zis_zero(a) or zis_zero(b):
                    continue
                s = zadd(s, zmul(a, b))
            row.append(zred(s, m) if m else s)
        out.append(row)
    return out


def mat_sub(A, B):
    return [[zsub(a, b) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def mat_scale(A, s, m=None):
    return [[(zred(zmul(a, s), m) if m else zmul(a, s)) for a in row] for row in A]


def vec_sub(a, b):
    return [zsub(x, y) for x, y in zip(a, b)]


def vec_scale(v, s, m=None):
    return [(zred(zmul(x, s), m) if m else zmul(x, s)) for x in v]


def vec_is_zero_mod(v, m):
    return all(zero_mod(x, m) for x in v)


# ---------------------------------------------------------------- polynomials over Q
def peval(p, x):
    return UP.ev(p, x)


def count_roots_closed(p, lo, hi):
    """Number of distinct real roots of p in [lo, hi] (exact Sturm).  Requires p(lo), p(hi) != 0."""
    if UP.ev(p, lo) == 0 or UP.ev(p, hi) == 0:
        raise ValueError("endpoint is a root")
    q = UP.squarefree_part(p)
    return UP.count_roots_open(q, lo, hi)


def divides(f, p):
    """Exact: f divides p over Q (f nonzero)."""
    if not f:
        return False
    _, r = UP.divmod_(p, f)
    return not r


def irreducible_over_q(f):
    """True / False / None (None = degree or shape outside the implemented tests).

    Tests (package v5 9.B.3): degree 1 irreducible; degree 2: discriminant not a rational square;
    even quartic a t^4 + b t^2 + c: reducible iff b^2 - 4ac is a rational square (split as a quadratic in t^2,
    which also covers rational roots) or rationals u != 0, s with s^2 = c/a, 2s - u^2 = b/a exist
    ((t^2 + u t + s)(t^2 - u t + s)).
    """
    f = UP.norm(f)
    d = UP.deg(f)
    if d < 1:
        return False
    if d == 1:
        return True
    if d == 2:
        c0, c1, c2 = f[0], f[1], f[2]
        return not is_rational_square(c1 * c1 - 4 * c2 * c0)
    if d == 4 and f[1] == 0 and f[3] == 0:
        a, b, c = f[4], f[2], f[0]
        if is_rational_square(b * b - 4 * a * c):
            return False
        ca = c / a
        for sgn in (1, -1):
            if not is_rational_square(ca):
                break
            s = _rsqrt(ca) * sgn
            u2 = 2 * s - b / a
            if u2 > 0 and is_rational_square(u2):
                return False
        return True
    return None


def _rsqrt(x):
    """Exact square root of a non-negative rational square."""
    x = Fraction(x)
    from math import isqrt
    n, d = isqrt(x.numerator), isqrt(x.denominator)
    if n * n != x.numerator or d * d != x.denominator:
        raise ValueError("not a rational square")
    return Fraction(n, d)


# ---------------------------------------------------------------- rigorous intervals (dyadic outward rounding)
PREC = 400   # bits of the dyadic grid used for outward rounding


def _down(x):
    """Largest multiple of 2^-PREC that is <= x (Python // floors toward -infinity, also for negatives)."""
    return Fraction((x.numerator << PREC) // x.denominator, 1 << PREC)


def _up(x):
    return -_down(-x)


class Iv:
    """Closed rational interval [lo, hi], rounded outward to a dyadic grid after products."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Fraction(lo)
        self.hi = Fraction(lo if hi is None else hi)

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __mul__(self, o):
        ps = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Iv(_down(min(ps)), _up(max(ps)))

    def has_zero(self):
        return self.lo <= 0 <= self.hi

    def recip(self):
        if self.has_zero():
            raise ZeroDivisionError("interval contains 0")
        return Iv(_down(1 / self.hi), _up(1 / self.lo))

    def mag_lo(self):
        """Lower bound of |x| on the interval."""
        if self.has_zero():
            return Fraction(0)
        return min(abs(self.lo), abs(self.hi))


def iv_poly(p, x):
    """Enclosure of p(x) for x in the interval (Horner)."""
    acc = Iv(0)
    for c in reversed(p):
        acc = acc * x + Iv(c)
    return acc


class CIv:
    """Complex interval as a rectangle (re, im)."""
    __slots__ = ("re", "im")

    def __init__(self, re, im):
        self.re, self.im = re, im

    def __add__(self, o):
        return CIv(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return CIv(self.re - o.re, self.im - o.im)

    def __mul__(self, o):
        return CIv(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def has_zero(self):
        return self.re.has_zero() and self.im.has_zero()

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def div(self, o):
        n = o.norm2()
        r = n.recip()
        num = self * CIv(o.re, -o.im)
        return CIv(num.re * r, num.im * r)

    def mag_lo(self):
        return max(self.re.mag_lo(), self.im.mag_lo())


def ciev(a, x):
    return CIv(iv_poly(a[0], x), iv_poly(a[1], x))


class Root:
    """theta* = the unique root of f in [lo, hi] (f(lo) f(hi) < 0, checked by the caller); bisection by exact signs."""

    def __init__(self, f, lo, hi):
        self.f = UP.norm(f)
        self.lo, self.hi = Fraction(lo), Fraction(hi)
        self.exact = None
        self.slo = _sign(UP.ev(self.f, self.lo))
        if self.slo == 0 or _sign(UP.ev(self.f, self.hi)) == 0 or self.slo == _sign(UP.ev(self.f, self.hi)):
            raise ValueError("f has no sign change on the interval")

    def interval(self):
        if self.exact is not None:
            return Iv(self.exact)
        return Iv(self.lo, self.hi)

    def bisect(self):
        if self.exact is not None:
            return
        mid = (self.lo + self.hi) / 2
        s = _sign(UP.ev(self.f, mid))
        if s == 0:
            self.exact = mid
        elif s == self.slo:
            self.lo = mid
        else:
            self.hi = mid


def _sign(x):
    return (x > 0) - (x < 0)


def certify_nonzero(a, f, root, max_refine):
    """Returns ("ZERO" | "NONZERO" | "UNDECIDED", refinements used).

    ZERO: a == 0 modulo f exactly (f irreducible over Q with theta* a root, so a(theta*) = 0).
    NONZERO: an interval enclosure of Re a or Im a at theta* excludes 0 (rigorous).
    """
    if zero_mod(a, f):
        return "ZERO", 0
    for k in range(max_refine + 1):
        e = ciev(a, root.interval())
        if not e.re.has_zero() or not e.im.has_zero():
            return "NONZERO", k
        root.bisect()
    return "UNDECIDED", max_refine


def det_nonzero(Mz, f, root, max_refine, min_refine=0):
    """Rigorous test that det(Mz)(theta*) != 0 for a square matrix of elements, by complex interval Gaussian
    elimination (partial pivoting on the largest lower magnitude).  Returns ("NONZERO" | "UNDECIDED", k).
    A "NONZERO" answer is a proof; "UNDECIDED" proves nothing."""
    n = len(Mz)
    for k in range(max_refine + 1):
        if k >= min_refine:
            x = root.interval()
            A = [[ciev(e, x) for e in row] for row in Mz]
            ok = True
            for c in range(n):
                piv = max(range(c, n), key=lambda r: A[r][c].mag_lo())
                if A[piv][c].mag_lo() == 0:
                    ok = False
                    break
                A[c], A[piv] = A[piv], A[c]
                for r in range(c + 1, n):
                    fct = A[r][c].div(A[c][c])
                    for j in range(c, n):
                        A[r][j] = A[r][j] - fct * A[c][j]
            if ok:
                return "NONZERO", k
        root.bisect()
    return "UNDECIDED", max_refine


# ---------------------------------------------------------------- conversions
def to_theta(gp, w, pip0=None, tau0=None):
    """GPoly in the ray ring (mu, eps, pip, tau) -> element of Q(i)[theta], theta = mu*eps, mu^2 = w.

    mu^a eps^b -> theta^b w^((a-b)/2); requires a - b even (B15 parity) - otherwise B0Error ERROR.
    pip and tau are substituted by the rational values pip0, tau0 when they occur (an occurrence without a
    value is an ERROR).
    """
    re, im = {}, {}
    for e, c in gp.t.items():
        a, b, pp, t = e
        if (a - b) % 2:
            raise B0Error("ERROR", "[SCHEMA]", "monomial with a - b odd (parity B15 violated)")
        if pp and pip0 is None:
            raise B0Error("ERROR", "[SCHEMA]", "object depends on pip but no pip value given")
        if t and tau0 is None:
            raise B0Error("ERROR", "[SCHEMA]", "object depends on tau but no tau value given")
        f = Fraction(w) ** ((a - b) // 2)
        if pp:
            f *= Fraction(pip0) ** pp
        if t:
            f *= Fraction(tau0) ** t
        re[b] = re.get(b, F0) + c[0] * f
        im[b] = im.get(b, F0) + c[1] * f
    n = max(list(re) + list(im) + [0])
    return (UP.norm([re.get(k, F0) for k in range(n + 1)]), UP.norm([im.get(k, F0) for k in range(n + 1)]))


# ---------------------------------------------------------------- JSON forms (package v5 9.H)
def q_to_str(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def q_from_str(s):
    if not isinstance(s, str):
        raise B0Error("ERROR", "[SCHEMA]", "rational must be a string")
    try:
        x = Fraction(s)
    except (ValueError, ZeroDivisionError):
        raise B0Error("ERROR", "[SCHEMA]", f"bad rational {s!r}")
    if q_to_str(x) != s:
        raise B0Error("ERROR", "[SCHEMA]", f"non-canonical rational {s!r}")
    return x


def qpoly_to_json(p):
    return [q_to_str(c) for c in UP.norm(p)]


def qpoly_from_json(lst):
    if not isinstance(lst, list):
        raise B0Error("ERROR", "[SCHEMA]", "polynomial must be a list")
    p = tuple(q_from_str(s) for s in lst)
    if p and p[-1] == 0:
        raise B0Error("ERROR", "[SCHEMA]", "polynomial has a trailing zero")
    return p


def elem_to_json(a):
    """Element -> list of [re, im] coefficient pairs, lowest degree first."""
    n = max(len(a[0]), len(a[1]))
    re = list(a[0]) + [F0] * (n - len(a[0]))
    im = list(a[1]) + [F0] * (n - len(a[1]))
    return [[q_to_str(r), q_to_str(i)] for r, i in zip(re, im)]


def elem_from_json(lst, max_len=None):
    if not isinstance(lst, list):
        raise B0Error("ERROR", "[SCHEMA]", "element must be a list of [re, im] pairs")
    re, im = [], []
    for pair in lst:
        if not (isinstance(pair, list) and len(pair) == 2):
            raise B0Error("ERROR", "[SCHEMA]", "element coefficient must be [re, im]")
        re.append(q_from_str(pair[0]))
        im.append(q_from_str(pair[1]))
    if lst and re[-1] == 0 and im[-1] == 0:
        raise B0Error("ERROR", "[SCHEMA]", "element has a trailing zero coefficient")
    if max_len is not None and len(lst) > max_len:
        raise B0Error("ERROR", "[SCHEMA]", "element is not reduced (degree >= deg p)")
    return (UP.norm(re), UP.norm(im))


def vec_to_json(v):
    return [elem_to_json(x) for x in v]


def vec_from_json(lst, n, max_len=None):
    if not (isinstance(lst, list) and len(lst) == n):
        raise B0Error("ERROR", "[SCHEMA]", f"vector must have {n} entries")
    return [elem_from_json(x, max_len) for x in lst]
