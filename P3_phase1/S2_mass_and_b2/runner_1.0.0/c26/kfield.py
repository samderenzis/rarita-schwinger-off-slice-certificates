"""GEN43 Paper 3, stage S2: exact arithmetic in K = Q(i, sqrt3, m) (pre-registration v7, section 2.2 R5,
"Exact arithmetic in K"). Claude-written 2026-12-02.

An element is a sparse dict {k: (re, im)} with k in {0, 1, 2, 3} for the basis {1, s, MM, s*MM} (s = sqrt3, MM = m),
re and im exact rationals (python-flint fmpq). Zero test: all coordinates zero. Multiplication: as polynomials,
reduced with s^2 = 3 and MM^2 = m^2. Inversion through the tower Q(i) < Q(i, sqrt3) < K, with every denominator
checked non-zero and x * x^-1 = 1 checked after every inversion. [K : Q(i)] = 4 is checked at construction from the
square-free part of m^2 (it must be neither 1 nor 3); a lower degree is a STOP (no lower-degree branch exists).
"""
from fractions import Fraction

import flint
import sympy as sp

Q = flint.fmpq
Q0, Q1 = Q(0), Q(1)
S_SYM, MM_SYM = sp.symbols("s MM")


class KStop(Exception):
    """A registered STOP condition inside K arithmetic."""


def q_of(x):
    if isinstance(x, Q):
        return x
    x = Fraction(x)
    return Q(x.numerator, x.denominator)


def squarefree_part(r):
    """Signed square-free part of a non-zero rational r (exact integer factorisation of numerator * denominator)."""
    r = Fraction(r)
    n = r.numerator * r.denominator
    sf = 1
    for p, e in sp.factorint(abs(n)).items():
        if e % 2:
            sf *= p
    return sf if n > 0 else -sf


class KF:
    def __init__(self, m2):
        self.m2f = Fraction(m2)
        if self.m2f <= 0:
            raise KStop("m^2 must be positive")
        self.sf = squarefree_part(self.m2f)
        if self.sf in (1, 3):
            raise KStop(f"[K : Q(i)] < 4: the square-free part of m^2 is {self.sf} (STOP; no lower-degree branch)")
        self.m2 = q_of(self.m2f)
        self.n_inversions = 0

    # ---------------------------------------------------------------- construction
    def zero(self):
        return {}

    def one(self):
        return {0: (Q1, Q0)}

    def gauss(self, re, im=0):
        re, im = q_of(re), q_of(im)
        return {} if (re == 0 and im == 0) else {0: (re, im)}

    def basis(self, k):
        return {k: (Q1, Q0)}

    # ---------------------------------------------------------------- ring operations
    @staticmethod
    def iszero(a):
        return not any((v[0] != 0 or v[1] != 0) for v in a.values())

    @staticmethod
    def _clean(a):
        return {k: v for k, v in a.items() if v[0] != 0 or v[1] != 0}

    def add(self, a, b):
        out = dict(a)
        for k, (br, bi) in b.items():
            if k in out:
                ar, ai = out[k]
                out[k] = (ar + br, ai + bi)
            else:
                out[k] = (br, bi)
        return self._clean(out)

    def neg(self, a):
        return {k: (-r, -i) for k, (r, i) in a.items()}

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def eq(self, a, b):
        return self.iszero(self.sub(a, b))

    def mul(self, a, b):
        if not a or not b:
            return {}
        out = {}
        m2 = self.m2
        for ka, (ar, ai) in a.items():
            pa, qa = ka & 1, ka >> 1
            for kb, (br, bi) in b.items():
                pb, qb = kb & 1, kb >> 1
                re, im = ar * br - ai * bi, ar * bi + ai * br
                p, qq = pa + pb, qa + qb
                f = Q1
                if p == 2:
                    f = f * 3
                    p = 0
                if qq == 2:
                    f = f * m2
                    qq = 0
                k = p + 2 * qq
                if f != 1:
                    re, im = re * f, im * f
                if k in out:
                    o = out[k]
                    out[k] = (o[0] + re, o[1] + im)
                else:
                    out[k] = (re, im)
        return self._clean(out)

    def scale_q(self, a, r):
        r = q_of(r)
        if r == 0:
            return {}
        return {k: (v[0] * r, v[1] * r) for k, v in a.items()}

    # ---------------------------------------------------------------- inversion (tower)
    @staticmethod
    def _ginv(u):
        d = u[0] * u[0] + u[1] * u[1]
        if d == 0:
            raise KStop("inversion of zero in Q(i)")
        return (u[0] / d, -u[1] / d)

    @staticmethod
    def _gmul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def _q3_mul(self, x, y):
        """Q(i, sqrt3) elements as (u, v) = u + v s, u and v Gaussian pairs."""
        u = self._gmul(x[0], y[0])
        t = self._gmul(x[1], y[1])
        u = (u[0] + 3 * t[0], u[1] + 3 * t[1])
        a = self._gmul(x[0], y[1])
        b = self._gmul(x[1], y[0])
        return (u, (a[0] + b[0], a[1] + b[1]))

    def _q3_inv(self, x):
        u, v = x
        if u == (Q0, Q0) and v == (Q0, Q0):
            raise KStop("inversion of zero in Q(i, sqrt3)")
        uu = self._gmul(u, u)
        vv = self._gmul(v, v)
        den = (uu[0] - 3 * vv[0], uu[1] - 3 * vv[1])          # u^2 - 3 v^2
        if den == (Q0, Q0):
            raise KStop("zero norm u^2 - 3 v^2 for a non-zero element: the quadratic extension Q(i, sqrt3) is invalid "
                        "for this inversion step")
        di = self._ginv(den)
        return (self._gmul(u, di), self._gmul((-v[0], -v[1]), di))

    def inv(self, x):
        if self.iszero(x):
            raise KStop("inversion of zero in K")
        z = (Q0, Q0)
        a = (x.get(0, z), x.get(1, z))                        # a + b MM, a = x0 + x1 s, b = x2 + x3 s
        b = (x.get(2, z), x.get(3, z))
        aa = self._q3_mul(a, a)
        bb = self._q3_mul(b, b)
        m2 = self.m2
        N = ((aa[0][0] - m2 * bb[0][0], aa[0][1] - m2 * bb[0][1]), (aa[1][0] - m2 * bb[1][0], aa[1][1] - m2 * bb[1][1]))
        if N[0] == (Q0, Q0) and N[1] == (Q0, Q0):
            raise KStop("zero norm a^2 - m^2 b^2 for a non-zero element: the quadratic extension K / Q(i, sqrt3) is "
                        "invalid for this inversion step")
        Ni = self._q3_inv(N)
        ra = self._q3_mul(a, Ni)
        rb = self._q3_mul((( -b[0][0], -b[0][1]), (-b[1][0], -b[1][1])), Ni)
        out = self._clean({0: ra[0], 1: ra[1], 2: rb[0], 3: rb[1]})
        if not self.eq(self.mul(x, out), self.one()):
            raise KStop("x * x^-1 != 1 after inversion")
        self.n_inversions += 1
        return out

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    # ---------------------------------------------------------------- conversion
    def from_sympy(self, expr):
        """A polynomial in s, MM over Q(i) (exact) -> element; any other symbol or radical is a STOP."""
        e = sp.expand(expr)
        if e == 0:
            return {}
        extra = e.free_symbols - {S_SYM, MM_SYM}
        if extra:
            raise KStop(f"symbol(s) {sorted(map(str, extra))} left over in a K coefficient")
        try:
            P = sp.Poly(e, S_SYM, MM_SYM)
        except sp.PolynomialError as ex:
            raise KStop(f"not a polynomial in s, MM: {ex}")
        out = {}
        for (a, b), cf in P.terms():
            re, im = sp.expand(cf).as_real_imag()
            if not (re.is_Rational and im.is_Rational):
                raise KStop(f"coefficient is not a Gaussian rational (a radical is left over): {cf}")
            el = {((a % 2) + 2 * (b % 2)): (Q(int(re.p), int(re.q)), Q(int(im.p), int(im.q)))}
            f = Fraction(3) ** (a // 2) * self.m2f ** (b // 2)
            out = self.add(out, self.scale_q(el, f))
        return out

    def from_gauss_pair(self, re, im):
        return self.gauss(re, im)

    def to_json(self, a):
        names = ["1", "s", "m", "s*m"]
        return {names[k]: [str(v[0]), str(v[1])] for k, v in sorted(a.items())}

    def is_gaussian(self, a):
        return all(k == 0 for k in a)

    # ---------------------------------------------------------------- matrices
    def mat_mul(self, A, B):
        n, m, p = len(A), len(B), len(B[0])
        out = []
        for i in range(n):
            Ai = A[i]
            row = []
            for j in range(p):
                acc = {}
                for k in range(m):
                    if Ai[k] and B[k][j]:
                        acc = self.add(acc, self.mul(Ai[k], B[k][j]))
                row.append(acc)
            out.append(row)
        return out

    def rank(self, A):
        """Exact rank by Gaussian elimination; pivots are chosen only if non-zero by the zero test."""
        A = [list(r) for r in A]
        m, n = len(A), len(A[0])
        r = 0
        for col in range(n):
            p = next((i for i in range(r, m) if not self.iszero(A[i][col])), None)
            if p is None:
                continue
            A[r], A[p] = A[p], A[r]
            iv = self.inv(A[r][col])
            A[r] = [self.mul(x, iv) for x in A[r]]
            for i in range(m):
                if i != r and not self.iszero(A[i][col]):
                    f = A[i][col]
                    A[i] = [self.sub(x, self.mul(f, y)) for x, y in zip(A[i], A[r])]
            r += 1
            if r == m:
                break
        return r

    def nullspace(self, A):
        """Basis of {v : A v = 0} (columns), from the reduced row echelon form."""
        A = [list(r) for r in A]
        m, n = len(A), len(A[0])
        piv = []
        r = 0
        for col in range(n):
            p = next((i for i in range(r, m) if not self.iszero(A[i][col])), None)
            if p is None:
                continue
            A[r], A[p] = A[p], A[r]
            iv = self.inv(A[r][col])
            A[r] = [self.mul(x, iv) for x in A[r]]
            for i in range(m):
                if i != r and not self.iszero(A[i][col]):
                    f = A[i][col]
                    A[i] = [self.sub(x, self.mul(f, y)) for x, y in zip(A[i], A[r])]
            piv.append(col)
            r += 1
        free = [c for c in range(n) if c not in piv]
        basis = []
        for fcol in free:
            v = [{} for _ in range(n)]
            v[fcol] = self.one()
            for i, pc in enumerate(piv):
                v[pc] = self.neg(A[i][fcol])
            basis.append(v)
        return [[basis[j][i] for j in range(len(basis))] for i in range(n)]      # n x len(free)

    def inverse(self, A):
        n = len(A)
        M = [list(A[i]) + [self.one() if i == j else {} for j in range(n)] for i in range(n)]
        for col in range(n):
            p = next((i for i in range(col, n) if not self.iszero(M[i][col])), None)
            if p is None:
                raise KStop("matrix not invertible")
            M[col], M[p] = M[p], M[col]
            iv = self.inv(M[col][col])
            M[col] = [self.mul(x, iv) for x in M[col]]
            for i in range(n):
                if i != col and not self.iszero(M[i][col]):
                    f = M[i][col]
                    M[i] = [self.sub(x, self.mul(f, y)) for x, y in zip(M[i], M[col])]
        Inv = [row[n:] for row in M]
        I = self.mat_mul(A, Inv)
        if not all(self.eq(I[i][j], self.one() if i == j else {}) for i in range(n) for j in range(n)):
            raise KStop("A A^-1 != I")
        return Inv

    def det_cofactor(self, A):
        """Division-free determinant (Laplace expansion), for small matrices (S^0 is 4 x 4)."""
        n = len(A)
        if n == 1:
            return A[0][0]
        if n == 2:
            return self.sub(self.mul(A[0][0], A[1][1]), self.mul(A[0][1], A[1][0]))
        acc = {}
        for j in range(n):
            if self.iszero(A[0][j]):
                continue
            minor = [row[:j] + row[j + 1:] for row in A[1:]]
            t = self.mul(A[0][j], self.det_cofactor(minor))
            acc = self.add(acc, t) if j % 2 == 0 else self.sub(acc, t)
        return acc

    def adjugate(self, A):
        n = len(A)
        adj = [[None] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                minor = [row[:i] + row[i + 1:] for k, row in enumerate(A) if k != j]
                c = self.det_cofactor(minor)
                adj[i][j] = c if (i + j) % 2 == 0 else self.neg(c)
        return adj

    def charpoly(self, A):
        """Coefficients p_0..p_n of det(y I - A), by the division-free Berkowitz algorithm."""
        n = len(A)
        # Berkowitz: vector C of length k+1 for leading principal submatrix of size k
        C = [self.one(), self.neg(A[0][0])]                     # for 1x1: y - a11 (coefficients high->low)
        for k in range(1, n):
            # A_k (k x k leading block), R = A[k][0:k], Ccol = A[0:k][k], a = A[k][k]
            R = A[k][:k]
            Ccol = [A[i][k] for i in range(k)]
            a = A[k][k]
            Ak = [row[:k] for row in A[:k]]
            # Toeplitz column: t_0 = 1, t_1 = -a, t_{j+1} = -R A_k^{j-1} Ccol for j >= 1
            t = [self.one(), self.neg(a)]
            v = Ccol
            for j in range(k):
                s = {}
                for i in range(k):
                    if R[i] and v[i]:
                        s = self.add(s, self.mul(R[i], v[i]))
                t.append(self.neg(s))
                if j < k - 1:
                    v = [self._dot(Ak[i], v) for i in range(k)]
            # new C = T * C, T lower-triangular Toeplitz (k+2) x (k+1) with first column t
            newC = []
            for i in range(k + 2):
                acc = {}
                for j in range(min(i, k) + 1):
                    if i - j < len(t) and C[j]:
                        acc = self.add(acc, self.mul(t[i - j], C[j]))
                newC.append(acc)
            C = newC
        return list(reversed(C))                                # low -> high

    def _dot(self, r, v):
        s = {}
        for x, y in zip(r, v):
            if x and y:
                s = self.add(s, self.mul(x, y))
        return s


def kpoly_eval(F, coeffs, x):
    """Horner: sum coeffs[k] x^k, coeffs K elements (low -> high), x rational."""
    x = q_of(x)
    acc = {}
    for c in reversed(coeffs):
        acc = F.add(F.scale_q(acc, x), c)
    return acc


def self_test(F):
    """Fixed known cases, run before any grid point (v7, section 2.2 R5)."""
    out = {}
    s, MM, I = S_SYM, MM_SYM, sp.I
    lam = s / sp.sqrt(6)
    c1 = I * sp.sqrt(sp.Rational(3, 128))
    lc = sp.expand(lam * c1)
    out["lam_c1_is_i_s_over_16"] = sp.expand(lc - I * s / 16) == 0
    lcK = F.from_sympy(lc)
    out["(lam c1)^2 = -3/256"] = F.eq(F.mul(lcK, lcK), F.gauss(Fraction(-3, 256)))
    out["(lam c1)^-1 = -16 i s / 3"] = F.eq(F.inv(lcK), F.from_sympy(-16 * I * s / 3))
    out["s * s = 3"] = F.eq(F.mul(F.basis(1), F.basis(1)), F.gauss(3))
    out["MM * MM = m^2"] = F.eq(F.mul(F.basis(2), F.basis(2)), F.gauss(F.m2f))
    x = F.from_sympy(2 + 3 * s - I * MM + Fraction(5, 7) * s * MM)
    out["x * x^-1 = 1 (mixed element)"] = F.eq(F.mul(x, F.inv(x)), F.one())
    try:
        F.inv({})
        out["inverse of 0 refused"] = False
    except KStop:
        out["inverse of 0 refused"] = True
    try:
        F.from_sympy(sp.sqrt(6) * s)
        out["sqrt6 left over refused"] = False
    except KStop:
        out["sqrt6 left over refused"] = True
    try:
        F.from_sympy(sp.sqrt(2))
        out["sqrt2 refused"] = False
    except KStop:
        out["sqrt2 refused"] = True
    # charpoly against SymPy on a fixed 5x5 Gaussian-rational matrix
    import random
    rng = random.Random(7)
    A = [[sp.Rational(rng.randint(-5, 5), rng.randint(1, 4)) + I * rng.randint(-2, 2) for _ in range(5)] for _ in range(5)]
    cp = sp.Matrix(A).charpoly(sp.Symbol("y")).all_coeffs()
    mine = F.charpoly([[F.from_sympy(e) for e in row] for row in A])
    out["charpoly (Berkowitz) = SymPy on a fixed 5x5"] = all(F.eq(mine[k], F.from_sympy(c)) for k, c in enumerate(reversed(cp)))
    Am = [[F.from_sympy(e) for e in row] for row in A]
    out["det (cofactor) = SymPy"] = F.eq(F.det_cofactor(Am), F.from_sympy(sp.Matrix(A).det()))
    Ai = F.inverse(Am)
    out["matrix inverse checked"] = Ai is not None
    out["pass"] = all(v for k, v in out.items())
    return out
