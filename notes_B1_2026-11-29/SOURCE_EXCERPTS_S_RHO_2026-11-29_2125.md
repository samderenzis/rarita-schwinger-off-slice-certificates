# Source excerpts for the S^rho construction (verbatim, unmodified)

## gen43_trackb/mv/g5.py  (SHA-256 4c4fbf0ba37bc6d920daa5a7a369e569602a58b4f45da696f276937c15c1a442)
### lines 72-101: Gamma matrices, eta, Gamma^{abc}, Clifford check
```python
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
```
### lines 136-172: Model.__init__ — F_AB, F-slash, X_A, q, Ein, S^rho (commutator loop a, b over range(5), includes 0)
```python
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
```

## paper repo scripts/bhmap_defs.py  (SHA-256 3d0fcd3c3a0ed88aef4ec33e1a014d1621e744621541ca0b2ded5ed6dd446bc0), lines 31-78: the SymPy model incl. full frame and spin connection used by check_3
```python
    def __init__(self, m, lam, b1, b2, pip):
        self.m, self.lam, self.b1, self.b2, self.pip = m, lam, b1, b2, pip
        self.c1 = I * sqrt(Q(3, 128)); self.q = lam * sqrt(Q(2, 3)) * m           # Pauli slice
        F = zeros(5, 5); F[1, 2], F[2, 1], F[3, 4], F[4, 3] = b1, -b1, b2, -b2      # F_AB (frame), lower indices
        self.F = F
        Fs = sum((F[a, b] * G[a] * G[b] for a in R5 for b in R5), Z)                 # F-slash
        Gl = [eta[a] * G[a] for a in R5]                                             # Gamma_A
        c1 = self.c1
        self.X = [-(m / 3) * Gl[a] + lam * c1 * (Fs * Gl[a] - Gl[a] * Fs / 3) for a in R5]
        self.Y = [-(m / 3) * Gl[a] + lam * c1 * (Gl[a] * Fs - Fs * Gl[a] / 3) for a in R5]
        # Levi-Civita frame connection om[A][B][C] = omega^A_B(e_C); only nonzero components listed
        om = [[[0] * 5 for _ in R5] for _ in R5]
        om[1][2][2] = -b1 * sp.cot(th1); om[2][1][2] = b1 * sp.cot(th1)
        om[3][4][4] = -b2 * sp.cot(th2); om[4][3][4] = b2 * sp.cot(th2)
        self.om = om
        self.Om = [sum((Q(1, 4) * eta[A] * om[A][B][C] * G[A] * G[B] for A in R5 for B in R5), Z) for C in R5]
        self.Ag = [0, 0, -sp.cot(th1), 0, -sp.cot(th2)]                               # A_C frame components (b_i r_i = 1)
        self.Ein = [-(b1**2 + b2**2), -b2**2, -b2**2, -b1**2, -b1**2]                 # G^rho_rho (mixed, diagonal)
        self.S = [(Q(1, 2) * self.Ein[r] * G[r]
                   + sum(((I * self.q / 2) * g3(a, b, r) * F[a, b]
                          + Q(1, 2) * g3(a, b, r) * (self.X[a] * self.X[b] - self.X[b] * self.X[a])
                          for a in R5 for b in R5), Z)).applyfunc(lambda x: sp.radsimp(sp.expand(x))) for r in R5]
        self.Mmat = Matrix(16, 16, lambda i, j: g3(i // 4 + 1, 0, j // 4 + 1)[i % 4, j % 4])   # M^{ak} = Gamma^{a0k}
        self.MMmat = -self.Mmat                                                                # MM^{ak} = Gamma^{0ak}

    # frame vector fields e_0..e_4 acting on scalar functions
    def e(self, B, f):
        b1, b2 = self.b1, self.b2
        return [sp.diff(f, t), b1 * sp.diff(f, th1), b1 / sp.sin(th1) * sp.diff(f, ph1),
                b2 * sp.diff(f, th2), b2 / sp.sin(th2) * sp.diff(f, ph2)][B]

    def em(self, B, Mx):
        return Mx.applyfunc(lambda f: self.e(B, f))

    def D(self, psi, B, C):
        """(D_B psi)_C = e_B(psi_C) - omega^A_C(e_B) psi_A + (Omega_B + i q A_B + X_B) psi_C."""
        return (self.em(B, psi[C]) - sum((self.om[A][C][B] * psi[A] for A in R5), zeros(4, 1))
                + (self.Om[B] + I * self.q * self.Ag[B] * E4 + self.X[B]) * psi[C])

    def R(self, psi):
        """R^rho = Gamma^{rho nu sigma} (D_nu psi)_sigma, rho = 0..4."""
        return [sum((g3(r, n, s) * self.D(psi, n, s) for n in R5 for s in R5), zeros(4, 1)) for r in R5]

    def div(self, V):
        """(D+Yhat)_A V^A = e_A(V^A) + omega^A_B(e_A) V^B + (Omega_A + i q A_A + Yhat_A) V^A."""
        return (sum((self.em(A, V[A]) for A in R5), zeros(4, 1))
                + sum((self.om[A][B][A] * V[B] for A in R5 for B in R5), zeros(4, 1))
                + sum(((self.Om[A] + I * self.q * self.Ag[A] * E4 + self.Y[A]) * V[A] for A in R5), zeros(4, 1)))
```

## paper repo scripts/check_3_divergence_identity.py  (SHA-256 1cbd75bcadaa8d6d398ca922355a3aa6c2c1cee67bc0bbad28f2c5ec3b75f836), complete
```python
"""CHECK 3 (DI): (D+Yhat)_A R^A[psi] = S^rho psi_rho on Model E, for ARBITRARY component functions psi (20 undefined
functions of (t,y)) and SYMBOLIC m, lam, b1, b2. Exact; zero test on the chart V' (see bhmap_defs.vanishes_on_chart)."""
import sympy as sp
from bhmap_defs import symbolic_model, generic_psi, R5, zeros, vanishes_on_chart, no_float, report
M = symbolic_model(); psi = generic_psi(); R = M.R(psi)
res = M.div(R) - sum((M.S[r]*psi[r] for r in R5), zeros(4, 1))
print("no Float atoms:", no_float(*M.S, *M.X, *M.Y, *M.Om))
print("DI on Model E (arbitrary psi, symbolic parameters):", all(vanishes_on_chart(x) for x in res))
report()
```

Note: check_3 computes (D+Yhat)_A R^A[psi] with the FULL covariant derivative (Levi-Civita frame connection om, spinor connection Om, U(1) potential Ag) for arbitrary psi and symbolic m, lam, b1, b2, and finds it equal to S^rho psi_rho with S^rho built WITHOUT a nabla X term. C21 item 3 checks nabla X = 0 directly.
