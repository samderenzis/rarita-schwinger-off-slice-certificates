"""C21 (2026-11-29): answers ChatGPT Round 11 review, items 1-3 and 5c.  EXACT (SymPy, one engine).

  1. Gamma matrices: bhmap_defs.G (SymPy) == gen43_trackb.mv.g5.GAMMA (Fraction/Gaussian), entry by entry.
  2. Einstein tensor: G^rho_sigma for R x S^2(1/b1) x S^2(1/b2) is computed here from the Ricci tensor
     (orthonormal frame, eta = diag(-1,1,1,1,1)) and compared with Ein in BOTH codes.  Ein is the MIXED tensor G^rho_rho.
  3. nabla X = 0: (nabla_C X)_B = e_C(X_B) - omega^A_B(e_C) X_A + [Omega_C, X_B] is computed with the full
     Levi-Civita frame connection and the spinor connection of bhmap_defs, symbolic m, lam, b1, b2, on the chart.
     Every one of the 25 matrices is zero.  (The U(1) part iqA_C acts as a scalar and drops out of the commutator.)
  4. X_0 terms: the commutator sum in both codes runs over a, b = 0..4.  As a sensitivity test, S^rho is rebuilt with
     the a = 0 or b = 0 terms removed; it differs from S^rho, so their inclusion matters.
  5. Entry by entry: the 5 x 16 entries of S^rho from bhmap_defs and from the verifier's S_base agree identically in
     (m, lambda, eps), with lt = sqrt(6) lambda.  (Round 11 compared only determinants.)
Usage: python c21_S_entrywise_and_nablaX.py <repo root>
"""
import os, sys, time
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
for p in (ROOT, os.path.join(ROOT, "B6_audit_q_free"), os.path.join(ROOT, "B1_persistence_checks")):
    sys.path.insert(0, p)
import sympy as sp
from fractions import Fraction
import bhmap_defs as bd
from gen43_trackb.mv import g5
t0 = time.time(); ok = True
def gz(c): return sp.Rational(c[0].numerator, c[0].denominator) + sp.I * sp.Rational(c[1].numerator, c[1].denominator)
# 1
same = all(sp.simplify(bd.G[r] - sp.Matrix(4, 4, lambda i, j: gz(g5.GAMMA[r][i][j]))) == sp.zeros(4, 4) for r in range(5))
print("1. Gamma^A identical in both codes:", same, "  Clifford (verifier):", g5.clifford_ok()); ok &= same
# 2
b1, b2 = sp.symbols('b1 b2', positive=True); eta = [-1, 1, 1, 1, 1]
Ric = [0, b1**2, b1**2, b2**2, b2**2]; Rs = sum(eta[A] * Ric[A] for A in range(5))
Glow = [Ric[A] - eta[A] * Rs / 2 for A in range(5)]          # G_AA
Gmix = [sp.expand(eta[A] * Glow[A]) for A in range(5)]        # G^A_A
Mb = bd.Model(*sp.symbols('m lam', positive=True), b1, b2, sp.Rational(1, 2))
Ein_bd = [sp.expand(x) for x in Mb.Ein]
Ein_v = [-(b1**2 + b2**2), -b2**2, -b2**2, -b1**2, -b1**2]   # transcribed from g5.Model.__init__
print("2. G_AA  =", Glow); print("   G^A_A =", Gmix)
e2 = Gmix == Ein_bd == Ein_v
print("   bhmap_defs Ein == verifier Ein == G^A_A (mixed):", e2, "  (G_00 has the opposite sign, so Ein is not G_AB)"); ok &= e2
# 3
M = bd.symbolic_model(); R5 = range(5)
bad = 0
for C in R5:
    for B in R5:
        N = M.em(C, M.X[B]) - sum((M.om[A][B][C] * M.X[A] for A in R5), sp.zeros(4, 4)) + M.Om[C] * M.X[B] - M.X[B] * M.Om[C]
        if not all(bd.vanishes_on_chart(x) for x in N): bad += 1
print("3. (nabla_C X)_B with full frame + spin connection: nonzero matrices =", bad, "of 25"); ok &= bad == 0
# 4 and 5
m, lam, eps = sp.symbols('m lambda epsilon', positive=True)
q = (1 + eps) * lam * sp.sqrt(sp.Rational(2, 3)) * m
Mq = bd.Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q)
X, F = Mq.X, Mq.F
def S_no0(r):
    s = sp.Rational(1, 2) * Mq.Ein[r] * bd.G[r]
    for a in R5:
        for b in R5:
            s += (sp.I * q / 2) * bd.g3(a, b, r) * F[a, b]
            if a and b: s += sp.Rational(1, 2) * bd.g3(a, b, r) * (X[a] * X[b] - X[b] * X[a])
    return s.applyfunc(lambda x: sp.radsimp(sp.expand(x)))
diff0 = [r for r in R5 if sp.simplify(S_no0(r) - sp.Matrix(Mq.S[r])) != sp.zeros(4, 4)]
print("4. S^rho changes when X_0 commutator terms are dropped, for rho in", diff0); ok &= len(diff0) > 0
Vm = g5.model("general", 1, Fraction(1, 3))
mS, ltS, eS, pS = sp.symbols('m lt eps pip'); xS = sp.symbols('xi1:5'); SYM = [mS, ltS, eS, pS] + list(xS)
def to_sp(gp): return sp.expand(sum(gz(c) * sp.Mul(*[s_ ** e for s_, e in zip(SYM, ex)]) for ex, c in gp.t.items()))
sub = {mS: m, ltS: sp.sqrt(6) * lam, eS: eps}
nd = 0
for r in R5:
    for i in range(4):
        for j in range(4):
            if sp.simplify(sp.expand(to_sp(Vm.S_base[r][i][j]).subs(sub)) - sp.Matrix(Mq.S[r])[i, j]) != 0: nd += 1
print("5. S^rho entries differing between bhmap_defs and verifier S_base:", nd, "of 80  (symbolic m, lambda, eps)"); ok &= nd == 0
print("C21", "PASS" if ok else "FAIL", " (%.0f s)  EXACT (SymPy, one engine)" % (time.time() - t0))
