"""Polynomials over Q(i) in n variables, exact (M-V, Stage B).

A GPoly is a dict {exponent tuple: (re, im)} with Fraction parts and no zero coefficients.
Used only to build G-5 objects inside M-V and to check identities; the real and imaginary
parts are returned as MPoly objects for the existing Q-polynomial machinery.
"""
from fractions import Fraction

from .mpoly import MPoly

F0 = Fraction(0)


def gq(re, im=0):
    return (Fraction(re), Fraction(im))


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gconj(a):
    return (a[0], -a[1])


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    if n == 0:
        raise ZeroDivisionError("inverse of 0 in Q(i)")
    return (a[0] / n, -a[1] / n)


class GPoly:
    __slots__ = ("n", "t")

    def __init__(self, n, t=None):
        self.n = n
        self.t = {}
        if t:
            for e, c in t.items():
                c = (Fraction(c[0]), Fraction(c[1]))
                if c[0] or c[1]:
                    if len(e) != n:
                        raise ValueError("exponent length")
                    self.t[tuple(e)] = c

    @staticmethod
    def const(n, c):
        c = c if isinstance(c, tuple) else (Fraction(c), F0)
        return GPoly(n, {(0,) * n: c})

    @staticmethod
    def var(n, i):
        e = [0] * n
        e[i] = 1
        return GPoly(n, {tuple(e): (Fraction(1), F0)})

    def is_zero(self):
        return not self.t

    def copy(self):
        g = GPoly(self.n)
        g.t = dict(self.t)
        return g

    def iadd(self, o, scale=None):
        """self += scale * o (scale a Gaussian rational or None); in place."""
        t = self.t
        for e, c in o.t.items():
            if scale is not None:
                c = gmul(scale, c)
            if e in t:
                s = gadd(t[e], c)
                if s[0] or s[1]:
                    t[e] = s
                else:
                    del t[e]
            elif c[0] or c[1]:
                t[e] = c
        return self

    def __add__(self, o):
        return self.copy().iadd(o)

    def __sub__(self, o):
        return self.copy().iadd(o, (Fraction(-1), F0))

    def __neg__(self):
        return GPoly(self.n, {e: (-c[0], -c[1]) for e, c in self.t.items()})

    def scale(self, s):
        s = s if isinstance(s, tuple) else (Fraction(s), F0)
        return GPoly(self.n, {e: gmul(s, c) for e, c in self.t.items()})

    def __mul__(self, o):
        if not isinstance(o, GPoly):
            return self.scale(o)
        r = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                p = gmul(c1, c2)
                if e in r:
                    r[e] = gadd(r[e], p)
                else:
                    r[e] = p
        return GPoly(self.n, r)

    def __pow__(self, k):
        r = GPoly.const(self.n, 1)
        for _ in range(k):
            r = r * self
        return r

    def conj(self):
        return GPoly(self.n, {e: gconj(c) for e, c in self.t.items()})

    def re(self):
        return MPoly(self.n, {e: c[0] for e, c in self.t.items() if c[0]})

    def im(self):
        return MPoly(self.n, {e: c[1] for e, c in self.t.items() if c[1]})

    @staticmethod
    def from_mpoly(p):
        return GPoly(p.n, {e: (c, F0) for e, c in p.t.items()})

    def vars_used(self):
        return sorted({i for e in self.t for i, k in enumerate(e) if k})

    def degrees(self):
        d = [0] * self.n
        for e in self.t:
            for i, k in enumerate(e):
                d[i] = max(d[i], k)
        return d

    def remap(self, n_new, fn):
        """fn(e, c) -> (new exponent tuple, new coefficient) ; accumulates collisions."""
        out = GPoly(n_new)
        for e, c in self.t.items():
            e2, c2 = fn(e, c)
            out.iadd(GPoly(n_new, {e2: c2}))
        return out


# ---------- matrices of GPoly (lists of lists) ----------
def mzero(n, r, c):
    return [[GPoly(n) for _ in range(c)] for _ in range(r)]


def mconst(n, M):
    return [[GPoly.const(n, x) for x in row] for row in M]


def mmul(A, B):
    n = A[0][0].n
    r, k, c = len(A), len(B), len(B[0])
    if len(A[0]) != k:
        raise ValueError("shape")
    out = mzero(n, r, c)
    for i in range(r):
        for l in range(k):
            a = A[i][l]
            if a.is_zero():
                continue
            for j in range(c):
                b = B[l][j]
                if not b.is_zero():
                    out[i][j].iadd(a * b)
    return out


def madd(A, B, s=None):
    return [[a.copy().iadd(b, s) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def mscale(A, p):
    return [[(x * p if isinstance(p, GPoly) else x.scale(p)) for x in row] for row in A]


def mis_zero(A):
    return all(x.is_zero() for row in A for x in row)


def det_cofactor(M):
    """Exact determinant by Laplace expansion (used for n <= 4 only)."""
    n = len(M)
    if n == 1:
        return M[0][0].copy()
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    acc = GPoly(M[0][0].n)
    for j in range(n):
        if M[0][j].is_zero():
            continue
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = M[0][j] * det_cofactor(minor)
        acc.iadd(term, None if j % 2 == 0 else (Fraction(-1), F0))
    return acc


def const_inverse(M):
    """Exact inverse of a constant matrix over Q(i) (Gauss-Jordan); M is a list of Gaussian tuples."""
    n = len(M)
    A = [list(row) + [(Fraction(int(i == j)), F0) for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != (F0, F0)), None)
        if piv is None:
            raise ZeroDivisionError("singular matrix")
        A[col], A[piv] = A[piv], A[col]
        inv = ginv(A[col][col])
        A[col] = [gmul(inv, x) for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != (F0, F0):
                f = A[r][col]
                A[r] = [gadd(x, gmul((-f[0], -f[1]), y)) for x, y in zip(A[r], A[col])]
    return [row[n:] for row in A]


def const_det(M):
    """Exact determinant of a constant matrix over Q(i) (Gaussian elimination)."""
    n = len(M)
    A = [list(r) for r in M]
    d = (Fraction(1), F0)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != (F0, F0)), None)
        if piv is None:
            return (F0, F0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            d = (-d[0], -d[1])
        d = gmul(d, A[col][col])
        inv = ginv(A[col][col])
        for r in range(col + 1, n):
            if A[r][col] != (F0, F0):
                f = gmul(A[r][col], inv)
                A[r] = [gadd(x, gmul((-f[0], -f[1]), y)) for x, y in zip(A[r], A[col])]
    return d


def const_rank(M):
    """Exact rank of a constant matrix over Q(i) (Gaussian elimination). B3."""
    A = [list(r) for r in M]
    nr = len(A)
    nc = len(A[0]) if nr else 0
    rank = 0
    row = 0
    for col in range(nc):
        piv = next((r for r in range(row, nr) if A[r][col] != (F0, F0)), None)
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv = ginv(A[row][col])
        for r in range(row + 1, nr):
            if A[r][col] != (F0, F0):
                f = gmul(A[r][col], inv)
                A[r] = [gadd(x, gmul((-f[0], -f[1]), y)) for x, y in zip(A[r], A[row])]
        row += 1
        rank += 1
        if row == nr:
            break
    return rank


def const_mul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    out = []
    for i in range(n):
        rowo = []
        for j in range(m):
            s = (F0, F0)
            for l in range(k):
                if A[i][l] != (F0, F0) and B[l][j] != (F0, F0):
                    p = gmul(A[i][l], B[l][j])
                    s = (s[0] + p[0], s[1] + p[1])
            rowo.append(s)
        out.append(rowo)
    return out


def gpoly_eval(p, pt):
    """Evaluate a GPoly at an exact rational point (list of Fractions, None = variable must be absent)."""
    re = Fraction(0)
    im = Fraction(0)
    for e, c in p.t.items():
        f = Fraction(1)
        for x, k in zip(pt, e):
            if k:
                if x is None:
                    raise ValueError("variable present but not assigned")
                f *= Fraction(x) ** k
        re += c[0] * f
        im += c[1] * f
    return (re, im)
