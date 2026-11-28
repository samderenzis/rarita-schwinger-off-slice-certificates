"""M-V: exact construction of the G-5 principal-symbol objects (Stage B).

M-V builds every G-5 object itself from the definitions below; certificates never supply P, S, L, K or A.
This is a second transcription (Fraction arithmetic), separate from the SymPy generator
(gen43_trackb/stageb/g5_model.py). Both were written from the same frozen text, so they share
its inputs: agreement between them is code consistency, not independent confirmation.

Source definitions (read as text from the M0-verified off-slice bundle):
  scripts/rs_model.py: Gamma^A; F_AB; Fslash; X_A; S^rho; M = Gamma^{0ak} (code MMmat); Psym; Lsym.
  audit/RESTRICTED_SYMBOL_PROOF.md: C1(xi) = pi' sum_a xi_a Gamma^0 Gamma^a.

Exact reparametrization (no approximation):
  lt = sqrt(6) lam, so lam*c1 = i lt/16 with c1 = i sqrt(3/128), and q = (1 + eps) lt m / 3.
  Ray mode, at fixed m^2: mu = lt*m (= sqrt(6) m lam), so lt^2 = mu^2/m^2, eps*lt*m = eps*mu and lt*m = mu;
  every monomial m^a lt^b must have a - b even (checked) and maps to (m^2)^((a-b)/2) mu^b.
  Branch lam > 0 <=> lt > 0 <=> mu > 0 (m > 0).
Homogeneous ray: xi' = (2 tau, 0, 1 - tau^2, 0) = (1 - tau^2) * (s, 0, 1, 0), s = 2tau/(1 - tau^2),
  |xi'| = 1 + tau^2. P and L are homogeneous of degree 1 in xi, so every statement on xi' transfers
  to (s, 0, 1, 0) by the nonzero factor 1 - tau^2 (|tau| != 1).

Modes:
  "general": variables (m, lt, eps, pip, xi1, xi2, xi3, xi4)
  "ray":     variables (mu, eps, pip, tau), m^2 fixed (declared in the certificate).
"""
from fractions import Fraction
from itertools import combinations

from .gpoly import (F0, GPoly, const_det, const_inverse, det_cofactor, gmul, madd, mconst, mis_zero, mmul,
                    mscale, mzero)

ONE = (Fraction(1), F0)
I1 = (F0, Fraction(1))

GENERAL_VARS = ["m", "lt", "eps", "pip", "xi1", "xi2", "xi3", "xi4"]
GENERAL_T_VARS = GENERAL_VARS + ["t"]   # B2: rotation parameter t = tan(theta/2)
RAY_VARS = ["mu", "eps", "pip", "tau"]
_BASE_RAY = ["m", "lt", "eps", "pip", "tau"]   # construction ring for ray mode, before the mu map


def _c(x):
    return (Fraction(x), F0)


def _kr(A, B):
    return [[gmul(A[i][j], B[k][l]) for j in range(2) for l in range(2)] for i in range(2) for k in range(2)]


def _cm(A, B):
    n = len(A)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            s = (F0, F0)
            for k in range(n):
                p = gmul(A[i][k], B[k][j])
                s = (s[0] + p[0], s[1] + p[1])
            row.append(s)
        out.append(row)
    return out


def _cs(A, s):
    return [[gmul(s, x) for x in r] for r in A]


def _cadd(A, B):
    return [[(a[0] + b[0], a[1] + b[1]) for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


S0m = [[ONE, (F0, F0)], [(F0, F0), ONE]]
S1m = [[(F0, F0), ONE], [ONE, (F0, F0)]]
S2m = [[(F0, F0), (F0, Fraction(-1))], [I1, (F0, F0)]]
S3m = [[ONE, (F0, F0)], [(F0, F0), (Fraction(-1), F0)]]
GAMMA = [_cs(_kr(S3m, S0m), I1), _kr(S1m, S1m), _kr(S1m, S2m), _kr(S1m, S3m), _kr(S2m, S0m)]
ETA = [-1, 1, 1, 1, 1]
Z4 = [[(F0, F0)] * 4 for _ in range(4)]
ID4 = [[ONE if i == j else (F0, F0) for j in range(4)] for i in range(4)]


def g3c(a, b, c):
    """Gamma^{abc} (unit weight; = Gamma^a Gamma^b Gamma^c for distinct indices, else 0). Constant."""
    if len({a, b, c}) < 3:
        return Z4
    return _cm(_cm(GAMMA[a], GAMMA[b]), GAMMA[c])


def clifford_ok():
    """{Gamma^a, Gamma^b} = 2 eta^{ab} I (checked exactly)."""
    for a in range(5):
        for b in range(5):
            ac = _cadd(_cm(GAMMA[a], GAMMA[b]), _cm(GAMMA[b], GAMMA[a]))
            want = _cs(ID4, _c(2 * ETA[a])) if a == b else Z4
            if ac != want:
                return False
    return True


def MM_const():
    """Paper M = Gamma^{0ak} (16 x 16 constant); code Mmat = -M."""
    return [[g3c(0, i // 4 + 1, j // 4 + 1)[i % 4][j % 4] for j in range(16)] for i in range(16)]


def MM_code_def():
    """Direct transcription of rs_model: MMmat = -Mmat, Mmat[i][j] = Gamma^{a0k}, a = i//4+1, k = j//4+1."""
    return [[(-g3c(i // 4 + 1, 0, j // 4 + 1)[i % 4][j % 4][0], -g3c(i // 4 + 1, 0, j // 4 + 1)[i % 4][j % 4][1])
             for j in range(16)] for i in range(16)]


class Model:
    """G-5 objects in an exact polynomial ring over Q(i)."""

    def __init__(self, mode, b1, b2, m2=None):
        self.mode = mode
        self.b1, self.b2 = Fraction(b1), Fraction(b2)
        if mode == "general":
            self.vars = GENERAL_VARS
            base = GENERAL_VARS
        elif mode == "general_t":
            self.vars = GENERAL_T_VARS
            base = GENERAL_T_VARS
        elif mode == "ray":
            if m2 is None or Fraction(m2) <= 0:
                raise ValueError("ray mode needs m2 > 0")
            self.m2 = Fraction(m2)
            self.vars = RAY_VARS
            base = _BASE_RAY
        else:
            raise ValueError("unknown mode")
        self.base = base
        n = len(base)
        self.n = n
        V = {name: GPoly.var(n, i) for i, name in enumerate(base)}
        self.V = V
        m, lt, eps = V["m"], V["lt"], V["eps"]
        one = GPoly.const(n, 1)
        # F_AB (frame, lower indices), Fslash, Gamma_A
        F = [[Fraction(0)] * 5 for _ in range(5)]
        F[1][2], F[2][1], F[3][4], F[4][3] = self.b1, -self.b1, self.b2, -self.b2
        Fs = Z4
        for a in range(5):
            for b in range(5):
                if F[a][b]:
                    Fs = _cadd(Fs, _cs(_cm(GAMMA[a], GAMMA[b]), _c(F[a][b])))
        Gl = [_cs(GAMMA[a], _c(ETA[a])) for a in range(5)]
        # X_A = -(m/3) Gamma_A + lam c1 (Fs Gamma_A - Gamma_A Fs / 3),  lam c1 = i lt / 16
        lamc1 = lt.scale(Fraction(1, 16)).scale(I1)
        X = []
        for a in range(5):
            W = _cadd(_cm(Fs, Gl[a]), _cs(_cm(Gl[a], Fs), _c(Fraction(-1, 3))))
            Xa = madd(mscale(mconst(n, Gl[a]), m.scale(Fraction(-1, 3))), mscale(mconst(n, W), lamc1))
            X.append(Xa)
        q = (one + eps) * lt * m
        q = q.scale(Fraction(1, 3))
        self.q = q
        Ein = [-(self.b1 ** 2 + self.b2 ** 2), -self.b2 ** 2, -self.b2 ** 2, -self.b1 ** 2, -self.b1 ** 2]
        S = []
        for r in range(5):
            Sr = mconst(n, _cs(GAMMA[r], _c(Fraction(Ein[r], 2))))
            iq2 = q.scale(I1).scale(Fraction(1, 2))
            for a in range(5):
                for b in range(5):
                    G3 = g3c(a, b, r)
                    if G3 is Z4:
                        continue
                    if F[a][b]:
                        Sr = madd(Sr, mscale(mconst(n, G3), iq2.scale(F[a][b])))
                    comm = madd(mmul(X[a], X[b]), mmul(X[b], X[a]), (Fraction(-1), F0))
                    Sr = madd(Sr, mscale(mmul(mconst(n, G3), comm), Fraction(1, 2)))
            S.append(Sr)
        self.S_base = S
        self.MM = MM_const()
        self.MMinv = const_inverse(self.MM)
        d0 = det_cofactor(S[0])
        adj = [[None] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(4):
                minor = [row[:i] + row[i + 1:] for k, row in enumerate(S[0]) if k != j]
                c = det_cofactor(minor)
                adj[i][j] = c if (i + j) % 2 == 0 else -c
        self.d0_base = d0
        self.adj_base = adj
        self._mu_cache = {}

    # ---------- ring maps ----------
    def to_ray(self, p):
        """Map a base-ring GPoly (m, lt, eps, pip, tau) to (mu, eps, pip, tau); exact, parity checked."""
        if self.mode != "ray":
            return p
        m2 = self.m2

        def fn(e, c):
            a, b = e[0], e[1]
            if (a - b) % 2:
                raise ArithmeticError("monomial m^%d lt^%d is not expressible in mu at fixed m^2" % (a, b))
            f = m2 ** ((a - b) // 2)
            return (b, e[2], e[3], e[4]), (c[0] * f, c[1] * f)
        return p.remap(4, fn)

    def mat_to_ray(self, M):
        return [[self.to_ray(x) for x in row] for row in M]

    def covector(self):
        """General: (xi1..xi4). Ray: xi' = (2 tau, 0, 1 - tau^2, 0) in the base ring."""
        n = self.n
        if self.mode in ("general", "general_t"):
            return [self.V["xi%d" % k] for k in (1, 2, 3, 4)]
        t = self.V["tau"]
        return [t.scale(2), GPoly(n), GPoly.const(n, 1) - t * t, GPoly(n)]

    def L(self, v):
        n = self.n
        Lm = mzero(n, 4, 16)
        for k in (1, 2, 3, 4):
            for j in (1, 2, 3, 4):
                G3 = g3c(0, j, k)
                if G3 is Z4 or v[j - 1].is_zero():
                    continue
                for a in range(4):
                    for b in range(4):
                        if G3[a][b] != (F0, F0):
                            Lm[a][4 * (k - 1) + b].iadd(v[j - 1], G3[a][b])
        return Lm

    def C1(self, v):
        n = self.n
        pip = self.V["pip"]
        C = mzero(n, 4, 4)
        for a in (1, 2, 3, 4):
            G2 = _cm(GAMMA[0], GAMMA[a])
            pv = pip * v[a - 1]
            for i in range(4):
                for j in range(4):
                    if G2[i][j] != (F0, F0):
                        C[i][j].iadd(pv, G2[i][j])
        return C

    def Bnum(self, v):
        """d0 * M * P(v), polynomial: blocks (i,k) = sum_j v_j [d0 G^{ijk} - G^{0ij} adj(S0) S^k + d0 pip G0 G^i G^{0jk}]."""
        n = self.n
        d0, adj, S, pip = self.d0_base, self.adj_base, self.S_base, self.V["pip"]
        B = mzero(n, 16, 16)
        for i in (1, 2, 3, 4):
            for k in (1, 2, 3, 4):
                blk = mzero(n, 4, 4)
                adjSk = mmul(adj, S[k])
                for j in (1, 2, 3, 4):
                    if v[j - 1].is_zero():
                        continue
                    t1 = mscale(mconst(n, g3c(i, j, k)), d0)
                    g0ij = g3c(0, i, j)
                    t2 = mmul(mconst(n, g0ij), adjSk) if g0ij is not Z4 else mzero(n, 4, 4)
                    g0jk = g3c(0, j, k)
                    t3 = mscale(mconst(n, _cm(_cm(GAMMA[0], GAMMA[i]), g0jk)), d0 * pip) if g0jk is not Z4 else mzero(n, 4, 4)
                    term = madd(madd(t1, t2, (Fraction(-1), F0)), t3)
                    blk = madd(blk, mscale(term, v[j - 1]))
                for a in range(4):
                    for b in range(4):
                        B[4 * (i - 1) + a][4 * (k - 1) + b] = blk[a][b]
        return B


_MODELS = {}


def model(mode, b1, b2, m2=None):
    key = (mode, Fraction(b1), Fraction(b2), None if m2 is None else Fraction(m2))
    if key not in _MODELS:
        _MODELS[key] = Model(mode, b1, b2, m2)
    return _MODELS[key]


def minors(M, k):
    """All k x k minors (row set, col set, value) of a small GPoly matrix."""
    n_r, n_c = len(M), len(M[0])
    for R in combinations(range(n_r), k):
        for C in combinations(range(n_c), k):
            yield R, C, det_cofactor([[M[i][j] for j in C] for i in R])


def chart(L, k, n):
    """Kernel chart pivoting on vector block k (0..3): K_k has rows of block k equal to -L_k * L_rest and the other
    12 rows equal to delta_k I12 (in their natural order); requires L_k^2 = delta_k I4, checked by the caller."""
    Lk = [row[4 * k:4 * k + 4] for row in L]
    rest_cols = [c for c in range(16) if not 4 * k <= c < 4 * k + 4]
    Lrest = [[row[c] for c in rest_cols] for row in L]
    LkLk = mmul(Lk, Lk)
    delta = LkLk[0][0].copy()
    top = mscale(mmul(Lk, Lrest), Fraction(-1))
    K = mzero(n, 16, 12)
    for col in range(12):
        for r in range(4):
            K[4 * k + r][col] = top[r][col]
        K[rest_cols[col]][col] = delta.copy()
    return K, Lk, LkLk, delta, rest_cols


__all__ = ["Model", "model", "clifford_ok", "MM_const", "MM_code_def", "const_det", "minors", "chart",
           "GENERAL_VARS", "GENERAL_T_VARS", "RAY_VARS"]
