# GEN43 C19 (Claude-written 2026-11-29 21:30 CT). SymPy only.  EXACT.
"""C19: (1) C17 with a SYMBOLIC coefficient c in  X_A ⊃ lambda c1 (Fslash Gamma_A + c Gamma_A Fslash)  (the paper has
c = -1/3): solve for l1..l5 as functions of c and test DPW's conditions symbolically.
(2) The sign bookkeeping for matching GEN43's field equation to DPW's: the identity Gamma^{rho nu sigma} Gamma_nu =
-(D-2) Gamma^{rho sigma} in the paper's 5D representation, the resulting mass terms, and the implied DPW mass parameter.
GEN43:  Gamma^{rho nu sigma}(d_nu + i q A_nu + X_nu) psi_sigma = 0,  X ⊃ -(m/3) Gamma  ->  mass term  +m Gamma^{rho sigma}.
DPW (eq. 1, 4D):  E.O.M. of L = -psibar g^{mnr} calD_n psi_r - (ie/M) psibar calF psi, calD = D + (M/2) gamma:
   g^{mnr}(d_n + i e A_n) psi_r + (M/2) g^{mnr} g_n psi_r + (ie/M) calF^{m n} psi_n = 0,  and in 4D
   g^{mnr} g_n = -2 g^{mr}, so the mass term is  -M g^{mr}.
Matching kinetic and charge terms (same metric signature, same Clifford normalisation, e = q) forces -M = +m, i.e.
M = -m, and then (ie/M) calF = P gives  l_DPW = -(m/q) lambda sqrt(3/128) l_GEN43 = -(3/16) l_GEN43/(1+eps).
Whether a field redefinition maps this to DPW's M > 0 is dimension-specific (in 4D, psi -> gamma5 psi flips the mass
sign; in 5D the product of all five gammas is proportional to the identity, so that trick is not available).  So the
overall sign of l_DPW is convention-dependent and is reported as such."""
import sympy as sp
from itertools import product
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]]); one = sp.eye(2)
kr = sp.kronecker_product
G = [sp.I * kr(s3, one), kr(s1, s1), kr(s1, s2), kr(s1, s3), kr(s2, one)]
eta = sp.diag(-1, 1, 1, 1, 1); Gl = [eta[a, a] * G[a] for a in range(5)]; I4 = sp.eye(4)
def G3(a, b, c):
    if len({a, b, c}) < 3: return sp.zeros(4, 4)
    perms = [((a, b, c), 1), ((b, c, a), 1), ((c, a, b), 1), ((b, a, c), -1), ((a, c, b), -1), ((c, b, a), -1)]
    return sum((sg * G[x] * G[y] * G[z] for (x, y, z), sg in perms), sp.zeros(4, 4)) / 6
def G2(a, b):
    return sp.zeros(4, 4) if a == b else (G[a] * G[b] - G[b] * G[a]) / 2
# (2) identity check
ok = all((sum((G3(r, n, s) * Gl[n] for n in range(5)), sp.zeros(4, 4)) + 3 * G2(r, s)).applyfunc(sp.expand) == sp.zeros(4, 4)
         for r in range(5) for s in range(5))
print("(2) Gamma^{rho nu sigma} Gamma_nu = -(D-2) Gamma^{rho sigma} with D = 5, all rho, sigma:", ok)
print("    GEN43 mass term: Gamma^{rho nu sigma}(-(m/3)Gamma_nu) = +m Gamma^{rho sigma};  DPW (4D): -M gamma^{mu rho}  ->  M = -m")
lam, eps, m = sp.symbols('lambda epsilon m', positive=True)
q = (1 + eps) * lam * sp.sqrt(sp.Rational(2, 3)) * m
fac = sp.simplify(-(m / q) * lam * sp.sqrt(sp.Rational(3, 128)))
print("    l_DPW = (", fac, ") * l_GEN43   [naive matching, M = -m]")
# (1) symbolic coefficient
c = sp.Symbol('c')
f = sp.symbols('f01 f02 f03 f04 f12 f13 f14 f23 f24 f34')
Fl = sp.zeros(5, 5); k = 0
for a in range(5):
    for b in range(a + 1, 5):
        Fl[a, b] = f[k]; Fl[b, a] = -f[k]; k += 1
Fu = eta * Fl * eta
Fs = sum((Fl[a, b] * G[a] * G[b] for a in range(5) for b in range(5)), sp.zeros(4, 4))
P = lambda r, s: sum((G3(r, n, s) * (Fs * Gl[n] + c * Gl[n] * Fs) for n in range(5)), sp.zeros(4, 4))
B = [lambda r, s: Fu[r, s] * I4, lambda r, s: eta[r, s] * Fs,
     lambda r, s: sum((Fu[r, a] * Gl[a] * G[s] + G[r] * Gl[a] * Fu[a, s] for a in range(5)), sp.zeros(4, 4)),
     lambda r, s: G[r] * Fs * G[s],
     lambda r, s: sp.I * sum((Fu[r, a] * Gl[a] * G[s] - G[r] * Gl[a] * Fu[a, s] for a in range(5)), sp.zeros(4, 4))]
l = sp.symbols('l1:6'); eqs = []
for r, s in product(range(5), repeat=2):
    D = (P(r, s) - sum((l[i] * B[i](r, s) for i in range(5)), sp.zeros(4, 4))).applyfunc(sp.expand)
    for x in D:
        eqs += sp.Poly(x, *f).coeffs()
sol = sp.solve(eqs, l, dict=True)[0]
L = [sp.factor(sol[li]) for li in l]
print("(1) symbolic c:  (l1..l5) =", L)
print("    l2 + l4 =", sp.simplify(L[1] + L[3]), ";  l3 + 2 l4 =", sp.simplify(L[2] + 2 * L[3]), "  (identically zero in c?)")
print("    l5 = 0  <=>  c =", sp.solve(sp.Eq(L[4], 0), c))
print("    at c = -1/3:", [x.subs(c, sp.Rational(-1, 3)) for x in L])
