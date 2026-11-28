"""Independent transcription of the G-5 principal-symbol objects (GENERATE role only; uses SymPy).

Transcribed by reading the frozen definitions as text:
  rarita-schwinger-off-slice/scripts/rs_model.py   (Gamma, F, X, S^rho, M, P = Psym, L = Lsym)
  rarita-schwinger-off-slice/audit/RESTRICTED_SYMBOL_PROOF.md  (C1 = pi' sum_a xi_a Gamma^0 Gamma^a)
No frozen code is imported or executed. A transcription shared with the frozen code is a shared-input caveat:
an error in the frozen definitions would be reproduced here, not detected.

Exact reparametrization (recorded in every certificate):
  lt := sqrt(6) * lam          so  lam * c1 = i * lt / 16   (c1 = i sqrt(3/128) = i sqrt(6)/16)
                               and q = (1 + eps) * lam * sqrt(2/3) * m = (1 + eps) * lt * m / 3.
  lam^2 = lt^2 / 6.  Branch: lam = +sqrt(lam^2) > 0  <=>  lt > 0.
All entries then lie in Q(i)[m, lt, eps, xi1..xi4, pip, b1, b2].  M-V has no complex type, so every
complex identity is checked as two rational identities (real and imaginary parts), and every complex
rank via the real 2n x 2n realification.
"""
import sympy as sp
from sympy import I, Rational as Q, Matrix, zeros, eye
from sympy import kronecker_product as kr

m, lt, eps, pip, b1, b2 = sp.symbols("m lt eps pip b1 b2")
xi = sp.symbols("xi1 xi2 xi3 xi4")
x = sp.Symbol("x")

s0 = eye(2); s1 = Matrix([[0, 1], [1, 0]]); s2 = Matrix([[0, -I], [I, 0]]); s3 = Matrix([[1, 0], [0, -1]])
G = [I * kr(s3, s0), kr(s1, s1), kr(s1, s2), kr(s1, s3), kr(s2, s0)]
ETA = [-1, 1, 1, 1, 1]
Z4 = zeros(4, 4)
R5 = range(5)
SP = (1, 2, 3, 4)


def g3(a, b, c):
    return Z4 if len({a, b, c}) < 3 else G[a] * G[b] * G[c]


def blk(f, nr, nc):
    M = zeros(4 * nr, 4 * nc)
    for (i, j), B in f.items():
        M[4 * i:4 * i + 4, 4 * j:4 * j + 4] = B
    return M


def ex(M):
    return M.applyfunc(sp.expand)


class G5:
    """Objects for given (m, lt, eps, b1, b2, pip); defaults are the symbols."""

    def __init__(self, m_=m, lt_=lt, eps_=eps, b1_=b1, b2_=b2, pip_=pip):
        self.m, self.lt, self.eps, self.b1, self.b2, self.pip = m_, lt_, eps_, b1_, b2_, pip_
        lam_c1 = I * lt_ / 16
        q = (1 + eps_) * lt_ * m_ / 3
        self.q = q
        F = zeros(5, 5); F[1, 2], F[2, 1], F[3, 4], F[4, 3] = b1_, -b1_, b2_, -b2_
        Fs = sum((F[a, b] * G[a] * G[b] for a in R5 for b in R5), Z4)
        Gl = [ETA[a] * G[a] for a in R5]
        X = [ex(-(m_ / 3) * Gl[a] + lam_c1 * (Fs * Gl[a] - Gl[a] * Fs / 3)) for a in R5]
        Ein = [-(b1_ ** 2 + b2_ ** 2), -b2_ ** 2, -b2_ ** 2, -b1_ ** 2, -b1_ ** 2]
        self.S = [ex(Q(1, 2) * Ein[r] * G[r]
                     + sum(((I * q / 2) * g3(a, b, r) * F[a, b]
                            + Q(1, 2) * g3(a, b, r) * (X[a] * X[b] - X[b] * X[a]) for a in R5 for b in R5), Z4))
                  for r in R5]
        self.MM = Matrix(16, 16, lambda i, j: -g3(i // 4 + 1, 0, j // 4 + 1)[i % 4, j % 4])  # paper M = Gamma^{0ak}
        self.d0 = sp.expand(self.S[0].det(method="berkowitz"))
        self.adjS0 = ex(self.S[0].adjugate(method="berkowitz"))

    def Bnum(self, v):
        """d0 * M * P(v): polynomial (S^0 inverse replaced by its adjugate)."""
        pi = self.pip
        return ex(blk({(i - 1, k - 1): sum((v[j - 1] * (self.d0 * g3(i, j, k) - g3(0, i, j) * self.adjS0 * self.S[k]
                                                        + self.d0 * pi * G[0] * G[i] * g3(0, j, k)) for j in SP), Z4)
                       for i in SP for k in SP}, 4, 4))

    def P(self, v):
        return ex(self.MM.inv()) * self.Bnum(v) / self.d0

    @staticmethod
    def L(v):
        return ex(blk({(0, k - 1): sum((v[j - 1] * g3(0, j, k) for j in SP), Z4) for k in SP}, 1, 4))

    def C1(self, v):
        return ex(self.pip * sum((v[a - 1] * G[0] * G[a] for a in SP), Z4))
