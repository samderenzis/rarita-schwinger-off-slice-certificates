"""Small exact number theory for M-V: square parts, primality, rational squares, sqrt bounds."""
from fractions import Fraction
from math import isqrt

TRIAL_LIMIT = 10 ** 7  # trial division bound; beyond it results are INCONCLUSIVE


class Inconclusive(Exception):
    pass


def square_decomposition(n):
    """n = k^2 * d with d square-free, for a positive integer n (trial division)."""
    if n <= 0:
        raise ValueError("positive integer required")
    k, d, m, p = 1, 1, n, 2
    while p * p <= m:
        if p > TRIAL_LIMIT:
            raise Inconclusive("integer too large to factor by trial division")
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        k *= p ** (e // 2)
        if e % 2:
            d *= p
        p += 1 if p == 2 else 2
    d *= m  # remaining m is 1 or a prime
    return k, d


def is_squarefree_int(d):
    k, _ = square_decomposition(d)
    return k == 1


def is_rational_square(x):
    x = Fraction(x)
    if x < 0:
        return False
    n, q = x.numerator, x.denominator
    return isqrt(n) ** 2 == n and isqrt(q) ** 2 == q


def is_prime(n):
    """Deterministic Miller-Rabin, valid for n < 3.3e24 (bases = first 13 primes)."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if n % p == 0:
            return n == p
    if n >= 3317044064679887385961981:
        raise Inconclusive("prime too large for the deterministic test")
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def divisors(n):
    n = abs(n)
    if n == 0:
        raise ValueError
    if n > TRIAL_LIMIT ** 2:
        raise Inconclusive("integer too large for divisor enumeration")
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]


def sqrt_int_enclosure(d, bits):
    """Rational lo <= sqrt(d) <= hi with hi - lo <= 2^-bits (d positive integer)."""
    s = 1 << bits
    r = isqrt(d * s * s)
    lo = Fraction(r, s)
    hi = lo if r * r == d * s * s else Fraction(r + 1, s)
    return lo, hi
