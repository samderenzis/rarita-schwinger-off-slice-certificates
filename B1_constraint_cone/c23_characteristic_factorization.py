"""C23 (2026-11-29): a factorization theorem for the characteristic polynomial of GEN43's reduced principal symbol.

THEOREM (proof below; checks in this script).  Let S^0..S^4 be ANY constant 4x4 complex matrices with det S^0 != 0, let
pi' be any number, and let P(xi) be the paper's reduced principal symbol
    P(xi) = M^{-1} [ sum_j xi_j ( Gamma^{ijk} - Gamma^{0ij} (S^0)^{-1} S^k + pi' Gamma^0 Gamma^i Gamma^{0jk} ) ]_{ik},
M = [Gamma^{0ik}].  Then, with n = (r, xi) and S(n) = n_rho S^rho,
    det(r I_16 - P(xi)) = (r^2 - pi'^2 |xi|^2)^2 (r^2 - |xi|^2)^4 det S(r, xi) / det S^0 .
So the spectrum of P(xi) is: the light cone (x4 per sign), the pi'-dependent pair r = +-pi'|xi| (x2 each), and the four
roots r of det S(r, xi) = 0.  Nothing about the background enters except through S^rho.

PROOF (linear algebra).  Write A^{rho sigma}(n) = n_nu Gamma^{rho nu sigma} (the parameter-free RS principal symbol).
 (a) A(n) annihilates psi_sigma = n_sigma chi, and n_rho A^{rho sigma}(n) = 0 (antisymmetry of Gamma^{rho nu sigma}).
 (b) det [A^{ak}(n)]_{a,k=1..4} = 81 n0^8 (n0^2 - |xi|^2)^4   (16 x 16, exact symbolic check, item 1).
 (c) Let N(n) be the 20 x 20 matrix with block rows A^{a sigma}(n) (a = 1..4) and S^sigma.  Change variables
     psi_0 = n0 chi, psi_k = n_k chi + psi'_k (Jacobian n0^4).  By (a) the chi-columns of the A-rows vanish and the
     chi-columns of the S-row are S(n), so det N(n) = +- det S(n) det A^{ak}(n) / n0^4 = +-81 n0^4 (n0^2-|xi|^2)^4 det S(n).
 (d) Schur complement on the S-row: det N(n) = det S^0 . det A_red(n), A_red = A^{ak} - A^{a0} (S^0)^{-1} S^k.
 (e) The pi' term: by (a), the R^0 row satisfies A^{0 sigma} = -(1/n0) sum_a n_a A^{a sigma}; so the pi'-modified
     symbol is (I + pi' E(n)) A_red(n), and det(I + pi'E) = det(I_4 - (pi'/n0) sum_i xi_i Gamma^0 Gamma^i)
     = (1 - pi'^2 |xi|^2 / n0^2)^2, because (sum_i xi_i Gamma^0 Gamma^i)^2 = |xi|^2 I.
 (f) A_red(n) is affine in n0 with n0-coefficient -M (paper's M up to sign); so det(r - P) = c det((I+pi'E)A_red)(r, xi)
     and the constant c is fixed by the leading coefficient.  Combining (b)-(f) gives the theorem.
 Steps (c)-(f) are one-line algebra; (b) is the only computation.  Sign conventions (n0 = +r vs -r) are fixed by item 4.

CHECKS (EXACT, SymPy, one engine):
  1. (a) and (b) with fully symbolic n = (n0..n4).
  2. (e): det(I_4 - t sum_i xi_i Gamma^0 Gamma^i) = (1 - t^2 |xi|^2)^2, symbolic t, xi.
  3. The theorem for RANDOM S^rho with entries in Q(i) (3 draws), random pi', generic rational xi, symbolic r.
  4. The theorem for GEN43's own S^rho (bhmap_defs, q = (1+eps) lambda sqrt(2/3) m) at a second parameter point with
     entries in Q(i) (m = 1/10, lambda = sqrt6/4), eps in {0, -1/2, 1/3, 2, 9, 40}, pi' in {1/2, 1, 3/10}, 2 covectors.
  5. On the Pauli slice at the witness parameters, symbolic xi = (x, 0, y, 0): exact (reproduces C22 item 1).
COROLLARIES (each follows from the theorem; evidence = the theorem's):
  - C20: an eigenvalue on the light cone r = |xi| is also a root of det S iff det S(|xi|, xi) = 0, i.e. det S(k) = 0
    on the null covector k: the B20 crossing condition (C20 identity) is the meeting of the two cones.
  - Hyperbolicity: P(xi) has only real eigenvalues iff every root r of det S(r, xi) is real.
  - B26 (roots outside the light cone) = timelike zeros of det S.
 NOT a corollary: the Jordan structure (eigenvectors / ker L) -- the theorem is about the characteristic polynomial only.
Frozen CONVENTIONS: characteristic speeds are not signal speeds.  AI work only; no human review.
Usage: python c23_characteristic_factorization.py <B1 repo root>
"""
import os, sys, time, random
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
import bhmap_defs as bd
from sympy.polys.matrices import DomainMatrix
t0 = time.time(); ok = True; R5 = range(5); SP = range(1, 5)
n = sp.symbols('n0:5'); r = sp.Symbol('r')
def A(rho, sig, nn): return sum((nn[nu] * bd.g3(rho, nu, sig) for nu in R5), sp.zeros(4, 4))
def ddet(M):
    d = DomainMatrix.from_Matrix(M); return d.domain.to_sympy(d.det())
# 1
Ak = sp.Matrix(sp.BlockMatrix([[A(a, k, n) for k in SP] for a in SP]))
dA = sp.expand(ddet(Ak)); xi2 = sum(n[i]**2 for i in SP)
e1a = all(sum((A(p, s, n) * n[s] for s in R5), sp.zeros(4, 4)).expand() == sp.zeros(4, 4) for p in R5)
e1b = all(sum((n[p] * A(p, s, n) for p in R5), sp.zeros(4, 4)).expand() == sp.zeros(4, 4) for s in R5)
e1c = sp.expand(dA - 81 * n[0]**8 * (n[0]**2 - xi2)**4) == 0
print("1. A(n) n = 0:", e1a, "; n.A(n) = 0:", e1b, "; det A^{ak}(n) = 81 n0^8 (n0^2-|xi|^2)^4:", e1c); ok &= e1a and e1b and e1c
# 2
t = sp.Symbol('t'); X = sum((n[i] * bd.G[0] * bd.G[i] for i in SP), sp.zeros(4, 4))
e2 = sp.expand((X * X - xi2 * sp.eye(4))) == sp.zeros(4, 4) and sp.expand(ddet(sp.eye(4) - t * X) - (1 - t**2 * xi2)**2) == 0
print("2. (sum xi_i G^0 G^i)^2 = |xi|^2 I and det(I - t X) = (1 - t^2|xi|^2)^2:", e2); ok &= e2
# P from the paper's formula, for arbitrary S
MM = sp.Matrix(16, 16, lambda i, j: bd.g3(0, i // 4 + 1, j // 4 + 1)[i % 4, j % 4]); MMi = MM.inv()
def Pform(S, xi, pip):
    S0i = S[0].inv()
    B_ = sp.Matrix(sp.BlockMatrix([[sum(((xi[j - 1] * (bd.g3(i, j, k) - bd.g3(0, i, j) * S0i * S[k] + pip * bd.G[0] * bd.G[i] * bd.g3(0, j, k))) for j in SP), sp.zeros(4, 4))
                                     for k in SP] for i in SP]))
    return (MMi * B_).applyfunc(sp.expand)
def charpoly(M):
    d = DomainMatrix.from_Matrix(M); c = [d.domain.to_sympy(z) for z in d.charpoly()]
    return sp.expand(sum(ci * r ** (len(c) - 1 - i) for i, ci in enumerate(c)))
def rhs(S, xi, pip):
    nn = [r] + list(xi); Sn = sum((nn[p] * S[p] for p in R5), sp.zeros(4, 4)); x2 = sum(sp.sympify(v)**2 for v in xi)
    return sp.expand((r**2 - pip**2 * x2)**2 * (r**2 - x2)**4 * ddet(Sn) / ddet(S[0]))
def check(S, xi, pip):
    return sp.expand(charpoly(Pform(S, xi, pip)) - rhs(S, xi, pip)) == 0
# 3 random S
random.seed(20261129); good3 = True
for draw in range(3):
    S = [sp.Matrix(4, 4, lambda i, j: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) + sp.I * sp.Rational(random.randint(-9, 9), random.randint(1, 5))) for _ in R5]
    xi = [sp.Rational(random.randint(-7, 7), random.randint(1, 4)) for _ in SP]; pip = sp.Rational(random.randint(-5, 5), random.randint(1, 4))
    good3 &= check(S, xi, pip)
print("3. theorem for 3 random S^rho in M_4(Q(i)), random pi', generic xi (symbolic r):", good3, flush=True); ok &= good3
# 4 GEN43's S off the slice.  At the witness m, lambda the off-slice entries lie in Q(i, sqrt c) and exact charpolys are
#   slow, so the theorem is checked at a second GEN43 parameter point whose entries are in Q(i):
#   lambda = sqrt(6)/4 (so lambda c1 = 3i/32), m = 1/10, b1 = 1, b2 = 1/3, q = (1+eps) lambda sqrt(2/3) m (rational).
m = sp.sqrt(sp.Rational(823, 142944)); lam = 1 / sp.sqrt(2); good4 = True; cnt = 0
lam2, m2 = sp.sqrt(6) / 4, sp.Rational(1, 10)
for eps in [0, sp.Rational(-1, 2), sp.Rational(1, 3), 2, 9, 40]:
    Wm = bd.Model(m2, lam2, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=(1 + eps) * lam2 * sp.sqrt(sp.Rational(2, 3)) * m2)
    S = [sp.Matrix(z).applyfunc(lambda e: sp.nsimplify(sp.radsimp(sp.expand(e)))) for z in Wm.S]
    assert all(e.is_rational or (sp.re(e).is_rational and sp.im(e).is_rational) for M_ in S for e in M_)
    for pip in [sp.Rational(1, 2), 1, sp.Rational(3, 10)]:
        for xi in ([1, 2, 3, 5], [sp.Rational(1, 7), -1, 1, sp.Rational(2, 3)]):
            good4 &= check(S, xi, pip); cnt += 1
print("4. theorem for GEN43's S^rho at (m, lambda) = (1/10, sqrt6/4), eps in {0,-1/2,1/3,2,9,40}, pi' in {1/2,1,3/10}, 2 covectors (%d cases, %.0f s):" % (cnt, time.time() - t0), good4, flush=True); ok &= good4
# 5 symbolic on the slice
x, y = sp.symbols('x y')
Wm = bd.Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=lam * sp.sqrt(sp.Rational(2, 3)) * m)
S = [sp.Matrix(z).applyfunc(lambda e: sp.radsimp(sp.expand(e))) for z in Wm.S]
e5 = check(S, [x, 0, y, 0], sp.Rational(1, 2))
print("5. theorem on the slice, symbolic xi = (x, 0, y, 0), pi' = 1/2:", e5); ok &= e5
print("C23", "PASS" if ok else "FAIL", " (%.0f s)  EXACT (SymPy, one engine); the theorem itself rests on the proof in the docstring" % (time.time() - t0))
