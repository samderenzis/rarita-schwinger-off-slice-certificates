"""C23b (2026-11-30): exact check of ChatGPT's Round-15 corollary (finding 14.3).
Claim: for real nonzero xi, ker L(xi) is P(xi)-invariant (paper: L P = C1 L, C1 = pi' sum_j xi_j Gamma^0 Gamma^j), and
    det(r I - P|_{ker L}) = (r^2 - xi.xi)^4 det S(r, xi) / det S^0,      quotient factor det(r - C1) = (r^2 - pi'^2 xi.xi)^2.
Checks (EXACT, SymPy, one engine):
  1. L P = C1 L as a matrix identity, for 2 random S^rho in M_4(Q(i)) (does the identity need GEN43's S?), and for
     GEN43's S at two parameter points.
  2. rank L(xi) = 4 at the covectors used.
  3. With an exact basis Bk of ker L (16 x 12) and P Bk = Bk T, the 12 x 12 induced matrix T has
     charpoly (r^2 - xi.xi)^4 det S(r, xi)/det S^0; the quotient factor is (r^2 - pi'^2 xi.xi)^2.
Usage: python c23b_restricted_charpoly_kerL.py <B1 repo root>
"""
import os, sys, time, random
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
import bhmap_defs as bd
from sympy.polys.matrices import DomainMatrix
t0 = time.time(); ok = True; R5 = range(5); SP = range(1, 5); r = sp.Symbol('r')
MM = sp.Matrix(16, 16, lambda i, j: bd.g3(0, i // 4 + 1, j // 4 + 1)[i % 4, j % 4]); MMi = MM.inv()
def Pform(S, xi, pip):
    S0i = S[0].inv()
    B_ = sp.Matrix(sp.BlockMatrix([[sum((xi[j - 1] * (bd.g3(i, j, k) - bd.g3(0, i, j) * S0i * S[k] + pip * bd.G[0] * bd.G[i] * bd.g3(0, j, k)) for j in SP), sp.zeros(4, 4))
                                     for k in SP] for i in SP]))
    return (MMi * B_).applyfunc(sp.expand)
def Lform(xi): return sp.Matrix(sp.BlockMatrix([[sum((xi[j - 1] * bd.g3(0, j, k) for j in SP), sp.zeros(4, 4)) for k in SP]]))
def C1(xi, pip): return pip * sum((xi[j - 1] * bd.G[0] * bd.G[j] for j in SP), sp.zeros(4, 4))
def cp(M):
    d = DomainMatrix.from_Matrix(M); c = [d.domain.to_sympy(z) for z in d.charpoly()]
    return sp.expand(sum(ci * r ** (len(c) - 1 - i) for i, ci in enumerate(c)))
def ddet(M):
    d = DomainMatrix.from_Matrix(M); return d.domain.to_sympy(d.det())
def run(S, xi, pip, label):
    P = Pform(S, xi, pip); L = Lform(xi).applyfunc(sp.expand)
    e1 = (L * P - C1(xi, pip) * L).applyfunc(sp.expand) == sp.zeros(4, 16)
    e2 = L.rank() == 4
    Bk = sp.Matrix.hstack(*L.nullspace())
    T = (Bk.pinv() * P * Bk).applyfunc(sp.nsimplify) if False else None
    # exact induced matrix: solve Bk T = P Bk (Bk has full column rank 12)
    PB = (P * Bk).applyfunc(sp.expand)
    T = (Bk.T * Bk).inv() * (Bk.T * PB)
    T = T.applyfunc(sp.simplify)
    e3a = (Bk * T - PB).applyfunc(sp.simplify) == sp.zeros(16, 12)
    xx = sum(sp.sympify(v)**2 for v in xi); nn = [r] + list(xi)
    Sn = sum((nn[p] * S[p] for p in R5), sp.zeros(4, 4))
    want = sp.expand((r**2 - xx)**4 * ddet(Sn) / ddet(S[0]))
    e3 = e3a and sp.expand(cp(T) - want) == 0
    eq = sp.expand(cp(C1(xi, pip)) - (r**2 - pip**2 * xx)**2) == 0
    print(f"  {label}: L P = C1 L: {e1}; rank L = 4: {e2}; restricted charpoly = (r^2-xi.xi)^4 det S/det S0: {e3}; "
          f"quotient (r^2-pi'^2 xi.xi)^2: {eq}", flush=True)
    return e1 and e2 and e3 and eq
random.seed(20261130)
print("1-3. random S^rho in M_4(Q(i)):")
for d in range(2):
    S = [sp.Matrix(4, 4, lambda i, j: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) + sp.I * sp.Rational(random.randint(-9, 9), random.randint(1, 5))) for _ in R5]
    ok &= run(S, [1, -2, 3, 1], sp.Rational(1, 2), f"random draw {d + 1}, xi = (1,-2,3,1), pi' = 1/2")
print("1-3. GEN43's S^rho:")
m = sp.sqrt(sp.Rational(823, 142944)); lam = 1 / sp.sqrt(2)
W = bd.Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=lam * sp.sqrt(sp.Rational(2, 3)) * m)
S = [sp.Matrix(z).applyfunc(lambda e: sp.nsimplify(sp.radsimp(sp.expand(e)))) for z in W.S]
ok &= run(S, [1, 2, 3, 5], sp.Rational(1, 2), "witness parameters (slice), xi = (1,2,3,5)")
ok &= run(S, [20, 0, 99, 0], sp.Rational(1, 2), "witness parameters (slice), xi* = (20,0,99,0)")
lam2, m2 = sp.sqrt(6) / 4, sp.Rational(1, 10)
for eps in [2, 9]:
    W2 = bd.Model(m2, lam2, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=(1 + eps) * lam2 * sp.sqrt(sp.Rational(2, 3)) * m2)
    S2 = [sp.Matrix(z).applyfunc(lambda e: sp.nsimplify(sp.radsimp(sp.expand(e)))) for z in W2.S]
    ok &= run(S2, [1, 2, 3, 5], 1, f"(m, lambda) = (1/10, sqrt6/4), eps = {eps}, pi' = 1, xi = (1,2,3,5)")
print("C23b", "PASS" if ok else "FAIL", " (%.0f s)  EXACT (SymPy, one engine)" % (time.time() - t0))
