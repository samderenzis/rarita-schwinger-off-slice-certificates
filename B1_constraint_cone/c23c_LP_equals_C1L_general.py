"""C23c (2026-11-30): the invariance identity L(xi) P(xi) = C1(xi) L(xi) for ARBITRARY constant S^rho (det S^0 != 0).
Answers ChatGPT round-16 finding B2.  EXACT-GEN (SymPy, symbolic xi1..xi4 and pi').
Write P = M^{-1} [ B0(xi) - A0(xi) (S^0)^{-1} [S^1 .. S^4] + pi' E(xi) ], where (block rows i, block columns k)
    B0_{ik} = sum_j xi_j Gamma^{ijk},  A0_i = sum_j xi_j Gamma^{0ij} (a 16 x 4 column),  E_{ik} = Gamma^0 Gamma^i sum_j xi_j Gamma^{0jk}.
S enters P only through the term -M^{-1} A0 (S^0)^{-1} [S^k].  Hence L P = C1 L holds for every S iff
    (I)  L M^{-1} A0 = 0          (4 x 4, the only place S could enter), and
    (II) L M^{-1} (B0 + pi' E) = C1 L   (S-free),
both identities in xi and pi'.  Both are checked here with symbolic xi and pi'.  This upgrades C23b's observation (two
random S) to a statement for all constant S^rho, so the constrained-subspace corollary holds wherever C23 does.
Usage: python c23c_LP_equals_C1L_general.py <B1 repo root>
"""
import os, sys, time
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
import bhmap_defs as bd
t0 = time.time(); SP = range(1, 5)
xi = sp.symbols('xi1:5'); pip = sp.Symbol('pip')
MM = sp.Matrix(16, 16, lambda i, j: bd.g3(0, i // 4 + 1, j // 4 + 1)[i % 4, j % 4]); MMi = MM.inv()
Z = sp.zeros(4, 4)
B0 = sp.Matrix(sp.BlockMatrix([[sum((xi[j - 1] * bd.g3(i, j, k) for j in SP), Z) for k in SP] for i in SP]))
A0 = sp.Matrix.vstack(*[sum((xi[j - 1] * bd.g3(0, i, j) for j in SP), Z) for i in SP])
E = sp.Matrix(sp.BlockMatrix([[bd.G[0] * bd.G[i] * sum((xi[j - 1] * bd.g3(0, j, k) for j in SP), Z) for k in SP] for i in SP]))
L = sp.Matrix(sp.BlockMatrix([[sum((xi[j - 1] * bd.g3(0, j, k) for j in SP), Z) for k in SP]]))
C1 = pip * sum((xi[j - 1] * bd.G[0] * bd.G[j] for j in SP), Z)
LMi = (L * MMi).applyfunc(sp.expand)
I1 = (LMi * A0).applyfunc(sp.expand) == sp.zeros(4, 4)
I2 = (LMi * (B0 + pip * E) - C1 * L).applyfunc(sp.expand) == sp.zeros(4, 16)
# sanity: the decomposition reproduces bhmap_defs' P for a random-ish S at a rational xi
import random; random.seed(7)
S = [sp.Matrix(4, 4, lambda a, b: sp.Rational(random.randint(-5, 5), random.randint(1, 3)) + sp.I * random.randint(-3, 3)) for _ in range(5)]
xr = {xi[0]: 1, xi[1]: -2, xi[2]: 3, xi[3]: 1}
Pdec = MMi * (B0 - A0 * S[0].inv() * sp.Matrix.hstack(*S[1:]) + sp.Rational(1, 2) * E)
Wfake = bd.Model(sp.Integer(1), sp.Integer(0), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=0); Wfake.S = S
same = (Pdec.subs(xr) - Wfake.Psym([1, -2, 3, 1])).applyfunc(sp.simplify) == sp.zeros(16, 16)
print("(I)  L M^-1 A0 = 0, symbolic xi:", I1)
print("(II) L M^-1 (B0 + pi' E) = C1 L, symbolic xi, pi':", I2)
print("decomposition of P matches bhmap_defs.Psym (random S, xi = (1,-2,3,1)):", same)
print("C23c", "PASS" if (I1 and I2 and same) else "FAIL", " (%.0f s)  EXACT-GEN (SymPy, one engine)" % (time.time() - t0))
