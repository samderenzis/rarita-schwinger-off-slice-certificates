"""Exact linear algebra for M-V: rank and determinant over Q, rank over AEVAL,
Bareiss determinant of polynomial matrices, and the inverse-norm test."""
from fractions import Fraction

from . import poly as P
from .interval import Iv
from .mpoly import MPoly


def det_q(M):
    A = [[Fraction(x) for x in row] for row in M]
    n = len(A)
    d = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f:
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return d


def rank_q(M):
    A = [[Fraction(x) for x in row] for row in M]
    rows, cols = len(A), (len(A[0]) if A else 0)
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
    return r


def rank_aeval(M, ae):
    """Rank over Q(theta) via dynamic evaluation: every pivot test is an exact zero test."""
    A = [[P.norm(x) for x in row] for row in M]
    rows, cols = len(A), (len(A[0]) if A else 0)
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if not ae.is_zero(A[i][c])), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = ae.inverse(A[r][c])
        for i in range(rows):
            if i != r and not ae.is_zero(A[i][c]):
                f = ae.mul(A[i][c], inv)
                A[i] = [P.sub(a, ae.mul(f, b)) for a, b in zip(A[i], A[r])]
        r += 1
    return r


def det_bareiss(M):
    """Fraction-free (Bareiss) determinant of a square matrix of MPoly; exact divisions."""
    n = len(M)
    if n == 0:
        raise ValueError("empty matrix")
    nv = M[0][0].n
    A = [[x for x in row] for row in M]
    sign = 1
    prev = MPoly.const(nv, 1)
    for k in range(n - 1):
        if A[k][k].is_zero():
            sw = next((i for i in range(k + 1, n) if not A[i][k].is_zero()), None)
            if sw is None:
                return MPoly.const(nv, 0)
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]).exact_div(prev)
        prev = A[k][k]
    return A[n - 1][n - 1] * sign


def inverse_norm_bound(R, B, box):
    """Exact rational upper bound on max_x ||I - R B(x)||_inf over the box (interval eval)."""
    n = len(B)
    Bi = [[B[i][j].ev_iv(box) for j in range(n)] for i in range(n)]
    worst = Fraction(0)
    for i in range(n):
        s = Fraction(0)
        for j in range(n):
            acc = Iv(1 if i == j else 0)
            for t in range(n):
                acc = acc - Iv(Fraction(R[i][t])) * Bi[t][j]
            s += acc.mag()
        worst = max(worst, s)
    return worst
