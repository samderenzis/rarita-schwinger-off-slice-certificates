"""GEN43 Paper 3, stage S3: the c-parametrised model (Claude-written 2026-12-01, under pre-registration v9,
GEN43_P3_S3_PREREGISTRATION_2026-12-01_1732.md; owner acceptance 2026-12-01 17:34 CT).

The frozen sources are never edited:
  - gen43_trackb/mv/g5.py        (E2: Model.__init__ builds X with Fraction(-1, 3));
  - B6_audit_q_free/bhmap_defs.py (E1: Model.__init__ builds X and Y with "/ 3").
This file holds COPIES of those two constructors with the coefficient c as an exact parameter:
  X_A(c) = -(m/3) Gamma_A + lam c1 (Fs Gamma_A + c Gamma_A Fs)
  Y_A(c) = -(m/3) Gamma_A + lam c1 (Gamma_A Fs + c Fs Gamma_A)      (accepted only if it equals the derived Yhat(c))
At c = -1/3 both copies must reproduce the frozen objects entry by entry (S3-0b item 1).

install(c) makes the parametrised models the ones the (unchanged) C26/S1 pipeline sees, in this process only:
  - E2: the verifier's model cache g5._MODELS is pre-populated with ModelC(c) under the witness key, so
        g5.model("ray", 1, 1/3, m2) returns it;
  - E1: bhmap_defs.Model is replaced in the imported module object by the class E1C bound to c.
No file is changed. Every job runs in its own process, so one process sees exactly one c (read back, P-M5).
"""
from fractions import Fraction

import sympy as sp

C_ACTIVE = None
M2 = Fraction(823, 142944)


def _frac(c):
    if isinstance(c, float):
        raise TypeError("c must be exact (Fraction or int), not float")          # P-M4
    c = Fraction(c)
    return c


# ============================================================================ E2-c (copy of g5.Model.__init__)

def make_model_c(c, _mutant=None):
    """E2-c: g5.Model in ray mode with X_A(c). The body below is a copy of g5.Model.__init__ (frozen), with the one
    coefficient Fraction(-1, 3) replaced by c. _mutant is used only by the planted bugs P-M1 .. P-M3."""
    from gen43_trackb.mv import g5 as G
    from gen43_trackb.mv.gpoly import (F0, GPoly, det_cofactor, madd, mconst, mmul, mscale)
    c = _frac(c)
    if _mutant == "P-M1":
        c = Fraction(-1, 3)                       # planted: c ignored (the frozen value left in)
    if _mutant == "P-M2":
        c = -c                                    # planted: sign of c flipped

    class ModelC(G.Model):
        def __init__(self):                       # copy of g5.Model.__init__ for mode "ray"
            mode, b1, b2, m2 = "ray", 1, Fraction(1, 3), M2
            self.mode = mode
            self.b1, self.b2 = Fraction(b1), Fraction(b2)
            self.m2 = Fraction(m2)
            self.vars = G.RAY_VARS
            base = G._BASE_RAY
            self.base = base
            n = len(base)
            self.n = n
            V = {name: GPoly.var(n, i) for i, name in enumerate(base)}
            self.V = V
            m, lt, eps = V["m"], V["lt"], V["eps"]
            one = GPoly.const(n, 1)
            F = [[Fraction(0)] * 5 for _ in range(5)]
            F[1][2], F[2][1], F[3][4], F[4][3] = self.b1, -self.b1, self.b2, -self.b2
            Fs = G.Z4
            for a in range(5):
                for b in range(5):
                    if F[a][b]:
                        Fs = G._cadd(Fs, G._cs(G._cm(G.GAMMA[a], G.GAMMA[b]), G._c(F[a][b])))
            Gl = [G._cs(G.GAMMA[a], G._c(G.ETA[a])) for a in range(5)]
            lamc1 = lt.scale(Fraction(1, 16)).scale(G.I1)
            X = []
            for a in range(5):
                if _mutant == "P-M3":             # planted: c multiplies the wrong term
                    W = G._cadd(G._cs(G._cm(Fs, Gl[a]), G._c(c)), G._cm(Gl[a], Fs))
                else:                             # S3: Fs Gamma_A + c Gamma_A Fs
                    W = G._cadd(G._cm(Fs, Gl[a]), G._cs(G._cm(Gl[a], Fs), G._c(c)))
                Xa = madd(mscale(mconst(n, Gl[a]), m.scale(Fraction(-1, 3))), mscale(mconst(n, W), lamc1))
                X.append(Xa)
            self.X_c = X
            q = (one + eps) * lt * m
            q = q.scale(Fraction(1, 3))
            self.q = q
            Ein = [-(self.b1 ** 2 + self.b2 ** 2), -self.b2 ** 2, -self.b2 ** 2, -self.b1 ** 2, -self.b1 ** 2]
            S = []
            for r in range(5):
                Sr = mconst(n, G._cs(G.GAMMA[r], G._c(Fraction(Ein[r], 2))))
                iq2 = q.scale(G.I1).scale(Fraction(1, 2))
                for a in range(5):
                    for b in range(5):
                        G3 = G.g3c(a, b, r)
                        if G3 is G.Z4:
                            continue
                        if F[a][b]:
                            Sr = madd(Sr, mscale(mconst(n, G3), iq2.scale(F[a][b])))
                        comm = madd(mmul(X[a], X[b]), mmul(X[b], X[a]), (Fraction(-1), F0))
                        Sr = madd(Sr, mscale(mmul(mconst(n, G3), comm), Fraction(1, 2)))
                S.append(Sr)
            self.S_base = S
            self.MM = G.MM_const()
            self.MMinv = G.const_inverse(self.MM)
            d0 = det_cofactor(S[0])
            adj = [[None] * 4 for _ in range(4)]
            for i in range(4):
                for j in range(4):
                    minor = [row[:i] + row[i + 1:] for k, row in enumerate(S[0]) if k != j]
                    cc = det_cofactor(minor)
                    adj[i][j] = cc if (i + j) % 2 == 0 else -cc
            self.d0_base = d0
            self.adj_base = adj
            self._mu_cache = {}
            self.c_param = c

    return ModelC()


def frozen_X_E2():
    """The frozen verifier's X_A, rebuilt by running the frozen constructor itself (no copy)."""
    from gen43_trackb.mv import g5 as G
    M = G.Model("ray", 1, Fraction(1, 3), M2)
    return M


# ============================================================================ E1-c (copy of bhmap_defs.Model.__init__)

def make_E1C(c, yform="proposed", _mutant=None):
    """E1-c: a subclass of the frozen bhmap_defs.Model whose constructor is a copy of the frozen one with c.
    yform: "proposed" -> Y_A = -(m/3)Gamma_A + lam c1 (Gamma_A Fs + c Fs Gamma_A);
           a list of 5 sympy 4x4 matrices -> that Yhat (used once the derivation has fixed it)."""
    import bhmap_defs as bd
    from sympy import I, Rational as Q, sqrt, zeros
    if isinstance(c, sp.Symbol):
        cs = c                                                    # symbolic c (the Yhat derivation, S3 v9 2.1)
    else:
        cs = sp.Rational(_frac(c).numerator, _frac(c).denominator)
    G, eta, Z, R5 = bd.G, bd.eta, bd.Z, bd.R5
    th1, th2 = bd.th1, bd.th2
    g3 = bd.g3

    class E1C(bd.FROZEN_MODEL if hasattr(bd, "FROZEN_MODEL") else bd.Model):
        C_PARAM = cs

        def __init__(self, m, lam, b1, b2, pip, q=None):          # copy of bhmap_defs.Model.__init__ with c
            self.m, self.lam, self.b1, self.b2, self.pip = m, lam, b1, b2, pip
            self.c1 = I * sqrt(Q(3, 128)); self.q = lam * sqrt(Q(2, 3)) * m if q is None else q
            F = zeros(5, 5); F[1, 2], F[2, 1], F[3, 4], F[4, 3] = b1, -b1, b2, -b2
            self.F = F
            Fs = sum((F[a, b] * G[a] * G[b] for a in R5 for b in R5), Z)
            Gl = [eta[a] * G[a] for a in R5]
            c1 = self.c1
            self.X = [-(m / 3) * Gl[a] + lam * c1 * (Fs * Gl[a] + cs * Gl[a] * Fs) for a in R5]
            if yform == "proposed":
                if _mutant == "P-M7":                                 # planted: c on the wrong term of Y
                    self.Y = [-(m / 3) * Gl[a] + lam * c1 * (cs * Gl[a] * Fs + Fs * Gl[a]) for a in R5]
                else:
                    self.Y = [-(m / 3) * Gl[a] + lam * c1 * (Gl[a] * Fs + cs * Fs * Gl[a]) for a in R5]
            else:
                self.Y = list(yform)
            om = [[[0] * 5 for _ in R5] for _ in R5]
            om[1][2][2] = -b1 * sp.cot(th1); om[2][1][2] = b1 * sp.cot(th1)
            om[3][4][4] = -b2 * sp.cot(th2); om[4][3][4] = b2 * sp.cot(th2)
            self.om = om
            self.Om = [sum((Q(1, 4) * eta[A] * om[A][B][C] * G[A] * G[B] for A in R5 for B in R5), Z) for C in R5]
            self.Ag = [0, 0, -sp.cot(th1), 0, -sp.cot(th2)]
            self.Ein = [-(b1**2 + b2**2), -b2**2, -b2**2, -b1**2, -b1**2]
            self.S = [(Q(1, 2) * self.Ein[r] * G[r]
                       + sum(((I * self.q / 2) * g3(a, b, r) * F[a, b]
                              + Q(1, 2) * g3(a, b, r) * (self.X[a] * self.X[b] - self.X[b] * self.X[a])
                              for a in R5 for b in R5), Z)).applyfunc(lambda x: sp.radsimp(sp.expand(x))) for r in R5]
            self.Mmat = sp.Matrix(16, 16, lambda i, j: g3(i // 4 + 1, 0, j // 4 + 1)[i % 4, j % 4])
            self.MMmat = -self.Mmat

    return E1C


# ============================================================================ install

def install(c, _mutant=None):
    """Make the parametrised models the ones the unchanged pipeline sees (this process only)."""
    global C_ACTIVE
    c = _frac(c)
    import bhmap_defs as bd
    from gen43_trackb.mv import g5 as G
    if not hasattr(bd, "FROZEN_MODEL"):
        bd.FROZEN_MODEL = bd.Model
    bd.Model = make_E1C(c, _mutant=_mutant if _mutant in ("P-M7",) else None)
    key = ("ray", Fraction(1), Fraction(1, 3), M2)
    G._MODELS[key] = make_model_c(c, _mutant=_mutant if _mutant in ("P-M1", "P-M2", "P-M3") else None)
    C_ACTIVE = c
    return c
