"""Irreducibility certificates for CFIELD (§4A field-level claims), checked by M-V.

Accepted kinds:
  lowdeg      deg q <= 3 and q has no rational root (rational-root theorem).
  modular     primes l_1..l_k; for each, q mod l is square-free with the leading
              coefficient nonzero mod l; M-V recomputes the distinct-degree factorization
              over F_l; the sets of degrees a factor over Q could have (subset sums of the
              F_l factor degrees) intersect only in {0, deg q}.
  biquadratic q = x^4 - 2(a+b)x^2 + (a-b)^2 with a, b, ab non-squares in Q, so
              [Q(sqrt a, sqrt b):Q] = 4 and q (the minimal polynomial of sqrt a + sqrt b and
              of all its conjugates) is irreducible.
Product verification of a factorization is never accepted as irreducibility evidence.
"""
from fractions import Fraction

from . import poly as P
from .numth import Inconclusive, divisors, is_prime, is_rational_square


def _int_coeffs(q):
    pq = P.primitive_int(q)
    return [int(c) for c in pq]


# ---------------- F_p polynomial arithmetic (int lists, low degree first) ----------------
def _fp_norm(a, p):
    a = [x % p for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def _fp_divmod(a, b, p):
    a = a[:]
    inv = pow(b[-1], p - 2, p)
    q = [0] * max(len(a) - len(b) + 1, 0)
    while len(a) >= len(b) and a:
        c = a[-1] * inv % p
        k = len(a) - len(b)
        q[k] = c
        for i, bi in enumerate(b):
            a[k + i] = (a[k + i] - c * bi) % p
        a = _fp_norm(a, p)
    return _fp_norm(q, p), a


def _fp_mul(a, b, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return _fp_norm(r, p)


def _fp_gcd(a, b, p):
    while b:
        a, b = b, _fp_divmod(a, b, p)[1]
    if not a:
        return a
    inv = pow(a[-1], p - 2, p)
    return [x * inv % p for x in a]


def _fp_powmod(base, e, m, p):
    result, b = [1], _fp_divmod(base, m, p)[1]
    while e:
        if e & 1:
            result = _fp_divmod(_fp_mul(result, b, p), m, p)[1]
        b = _fp_divmod(_fp_mul(b, b, p), m, p)[1]
        e >>= 1
    return result


def _fp_deriv(a, p):
    return _fp_norm([i * a[i] for i in range(1, len(a))], p)


def _fp_sub(a, b, p):
    n = max(len(a), len(b))
    return _fp_norm([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)], p)


def ddf_degrees(intq, p):
    """Degree multiset of the irreducible factors of q mod p (q square-free mod p)."""
    f = _fp_norm(intq, p)
    inv = pow(f[-1], p - 2, p)
    f = [x * inv % p for x in f]
    degrees = []
    h = [0, 1]
    i = 1
    while len(f) - 1 >= 2 * i:
        h = _fp_powmod(h, p, f, p)
        g = _fp_gcd(f, _fp_sub(h, [0, 1], p), p)
        dg = len(g) - 1
        if dg > 0:
            degrees += [i] * (dg // i)
            f = _fp_divmod(f, g, p)[0]
            h = _fp_divmod(h, f, p)[1]
        i += 1
    if len(f) - 1 > 0:
        degrees.append(len(f) - 1)
    return degrees


def subset_sums(ds):
    s = {0}
    for d in ds:
        s |= {x + d for x in s}
    return s


# ---------------- certificate checks ----------------
def check(q, cert):
    """Return (verdict, detail). verdict in {"CERTIFIED", "REFUTED", "INCONCLUSIVE", "ERROR"}."""
    q = P.norm(q)
    n = P.deg(q)
    if n < 1:
        return "ERROR", "polynomial of degree < 1"
    kind = cert.get("kind")
    try:
        if kind == "lowdeg":
            return _check_lowdeg(q, n)
        if kind == "modular":
            return _check_modular(q, n, cert.get("primes", []))
        if kind == "biquadratic":
            return _check_biquadratic(q, cert)
    except Inconclusive as e:
        return "INCONCLUSIVE", str(e)
    return "INCONCLUSIVE", f"no accepted irreducibility certificate (kind={kind!r}); field-level claim OPEN"


def _check_lowdeg(q, n):
    if n > 3:
        return "ERROR", "lowdeg certificate needs degree <= 3"
    if n == 1:
        return "CERTIFIED", "degree 1"
    c = _int_coeffs(q)
    if c[0] == 0:
        return "REFUTED", "x divides q"
    for r in divisors(c[0]):
        for s in divisors(c[-1]):
            for sg in (1, -1):
                if P.ev(q, Fraction(sg * r, s)) == 0:
                    return "REFUTED", f"rational root {sg * r}/{s}"
    return "CERTIFIED", "degree <= 3 with no rational root"


def _check_modular(q, n, primes):
    c = _int_coeffs(q)
    allowed = set(range(n + 1))
    used = []
    if not isinstance(primes, list):
        return "ERROR", "primes must be a list"
    for l in primes:
        if isinstance(l, bool) or not isinstance(l, int):  # R1: strict integers only
            return "ERROR", f"prime {l!r} is not an integer"
        if not is_prime(l):
            return "ERROR", f"{l} is not prime"
        if c[-1] % l == 0:
            return "ERROR", f"leading coefficient divisible by {l}"
        f = _fp_norm(c, l)
        if len(_fp_gcd(f, _fp_deriv(f, l), l)) - 1 > 0:
            return "ERROR", f"q not square-free mod {l}"
        ds = ddf_degrees(c, l)
        used.append({"prime": l, "factor_degrees": sorted(ds)})
        allowed &= subset_sums(ds)
    if not used:
        return "INCONCLUSIVE", "no primes supplied"
    if allowed == {0, n}:
        return "CERTIFIED", {"primes": used}
    return "INCONCLUSIVE", {"primes": used, "possible_factor_degrees": sorted(allowed - {0, n})}


def _check_biquadratic(q, cert):
    from ..canon import str_to_frac
    a, b = str_to_frac(cert["a"]), str_to_frac(cert["b"])
    expect = P.norm([(a - b) ** 2, 0, -2 * (a + b), 0, 1])
    if P.monic(q) != expect:
        return "ERROR", "q is not x^4 - 2(a+b)x^2 + (a-b)^2"
    for name, v in (("a", a), ("b", b), ("ab", a * b)):
        if is_rational_square(v):
            return "INCONCLUSIVE", f"{name} is a rational square; degree-4 argument does not apply"
    return "CERTIFIED", "a, b, ab non-squares in Q: [Q(sqrt a, sqrt b):Q] = 4"
