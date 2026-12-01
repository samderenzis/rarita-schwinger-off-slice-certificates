# GEN43 C17 (Claude-written 2026-11-29 21:00 CT). SymPy only.  EXACT symbolic decomposition.
"""C17: map GEN43's non-minimal coupling onto the Deser-Pascalutsa-Waldron (DPW) basis, lifted to 5 dimensions.

GEN43 (paper section 2): R^rho = Gamma^{rho nu sigma} (D_nu psi)_sigma with D = nabla + X,
    X_A = -(m/3) Gamma_A + lambda c1 (Fslash Gamma_A - (1/3) Gamma_A Fslash),  c1 = i sqrt(3/128),  Fslash = F_AB G^A G^B.
So the non-derivative part of R^rho is  Gamma^{rho nu sigma} X_nu psi_sigma = mass term + Pauli term P^{rho sigma} psi_sigma,
    P^{rho sigma} = lambda c1 Gamma^{rho nu sigma} (Fslash Gamma_nu - (1/3) Gamma_nu Fslash).
DPW (hep-th/0003011, eqs. 1-2, 4D):  L = -psibar gamma^{mu nu rho} cal-D_nu psi_rho - (i e/m) psibar_mu calF^{mu nu} psi_nu,
    calF^{mu nu} = l1 F^{mu nu} + l2 eta^{mu nu} Fhat + l3 (F^{mu a} gamma_a gamma^nu + gamma^mu gamma_a F^{a nu})
                 + l4 gamma^mu Fhat gamma^nu + i l5 (F^{mu a} gamma_a gamma^nu - gamma^mu gamma_a F^{a nu}),   Fhat = F_ab g^a g^b
    (read from the operator form psibar_mu calF^{mu nu} psi_nu of their eq. 2; sign conventions for the l3/l5 pieces are
     the natural operator reading and are flagged as an assumption).
    DPW degree-of-freedom conditions (eq. 6): l2 + l4 = 0, l3 + 2 l4 = 0.  g = 2/3 - (4/3)(l1 + 2 l2) (eq. 22, 4D).
Test: is P^{rho sigma} (for a generic antisymmetric F, 5D Clifford algebra of the paper) a linear combination of the five
DPW structures lifted to 5D?  If so, solve for l1..l5 (in units of the GEN43 coefficient lambda c1) and test DPW's
conditions.  --control replaces the paper's -1/3 by -1/2 (result: DPW's conditions still hold, but l5 = -i; see C19
for the general symbolic coefficient).
On the Pauli slice the DPW-normalised couplings are l_DPW = (m/q) lambda sqrt(3/128) l_GEN43 (overall sign convention not
checked), i.e. (3/16)(l_GEN43)/(1+eps) with q = (1+eps) lambda sqrt(2/3) m.  If not, report the residual: GEN43's coupling then lies outside DPW's family even before the dimension,
background and curvature differences are considered.
"""
import sympy as sp
from itertools import product
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]]); s3 = sp.Matrix([[1, 0], [0, -1]]); one = sp.eye(2)
kr = sp.kronecker_product
G = [sp.I * kr(s3, one), kr(s1, s1), kr(s1, s2), kr(s1, s3), kr(s2, one)]     # paper's Gamma^A (upper index)
eta = sp.diag(-1, 1, 1, 1, 1)
Gl = [eta[a, a] * G[a] for a in range(5)]                                         # Gamma_A
I4 = sp.eye(4)
def G3(a, b, c):
    if len({a, b, c}) < 3: return sp.zeros(4, 4)
    perms = [((a, b, c), 1), ((b, c, a), 1), ((c, a, b), 1), ((b, a, c), -1), ((a, c, b), -1), ((c, b, a), -1)]
    return sum((sg * G[x] * G[y] * G[z] for (x, y, z), sg in perms), sp.zeros(4, 4)) / 6
f = sp.symbols('f01 f02 f03 f04 f12 f13 f14 f23 f24 f34')
Fl = sp.zeros(5, 5); k = 0
for a in range(5):
    for b in range(a + 1, 5):
        Fl[a, b] = f[k]; Fl[b, a] = -f[k]; k += 1                                  # F_ab (lower)
Fu = eta * Fl * eta                                                                # F^ab
Fs = sum((Fl[a, b] * G[a] * G[b] for a in range(5) for b in range(5)), sp.zeros(4, 4))
import sys
COEF = sp.Rational(-1, 3) if '--control' not in sys.argv else sp.Rational(-1, 2)
def P(r, s):
    return sum((G3(r, n, s) * (Fs * Gl[n] + COEF * Gl[n] * Fs) for n in range(5)), sp.zeros(4, 4))
def b1(r, s): return Fu[r, s] * I4
def b2(r, s): return eta[r, s] * Fs                       # eta^{rs} = eta_{rs} for diag(+-1)
def b3(r, s): return sum((Fu[r, a] * Gl[a] * G[s] + G[r] * Gl[a] * Fu[a, s] for a in range(5)), sp.zeros(4, 4))
def b4(r, s): return G[r] * Fs * G[s]
def b5(r, s): return sp.I * sum((Fu[r, a] * Gl[a] * G[s] - G[r] * Gl[a] * Fu[a, s] for a in range(5)), sp.zeros(4, 4))
B = [b1, b2, b3, b4, b5]
l = sp.symbols('l1:6')
eqs = []
for r, s in product(range(5), repeat=2):
    D = (P(r, s) - sum((l[i] * B[i](r, s) for i in range(5)), sp.zeros(4, 4))).applyfunc(sp.expand)
    for x in D:
        eqs += sp.Poly(x, *f).coeffs()
sol = sp.solve(eqs, l, dict=True)
print(f"coefficient of Gamma_A Fslash in X_A: {COEF}" + (" (CONTROL: deliberately wrong)" if "--control" in sys.argv else " (the paper's value)"))
print("GEN43 Pauli operator P^{rho sigma} = sum_i l_i b_i^{rho sigma} (5D lift of the DPW basis), in units of lambda*c1:")
if not sol:
    # least-squares style report: rank test
    A = sp.Matrix([[sp.expand(e).coeff(li) for li in l] for e in eqs]); bvec = sp.Matrix([-sp.expand(e).subs({li: 0 for li in l}) for e in eqs])
    print("  NO exact solution: rank[A] =", A.rank(), " rank[A|b] =", A.row_join(bvec).rank(),
          " -> GEN43's coupling is NOT in the span of the five DPW structures (in 5D)")
else:
    for k_, v in sol[0].items(): print(f"  {k_} = {v}")
    free = [li for li in l if li not in sol[0]]
    print("  free parameters (structures linearly dependent in 5D):", free)
    s0 = {li: 0 for li in free}
    L = [sp.nsimplify(sol[0].get(li, li)).subs(s0) for li in l]
    print("  one representative:", dict(zip([str(x) for x in l], L)))
    print("  DPW condition l2 + l4 = 0:", sp.simplify(L[1] + L[3]) == 0, "   l3 + 2 l4 = 0:", sp.simplify(L[2] + 2 * L[3]) == 0)
