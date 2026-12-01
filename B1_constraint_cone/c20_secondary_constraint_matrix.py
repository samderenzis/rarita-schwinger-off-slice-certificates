# GEN43 C20 (Claude-written 2026-11-29 22:00 CT). SymPy (+ mpmath). Uses the SymPy model bhmap_defs and the certified
# crossing polynomial g (persist_common.b20_g).  EXACT (one engine).
"""C20: GEN43's own analogue of DPW's critical matrix, and its exact relation to the crossing set.

The paper's divergence identity (section 3; check_3) gives the EXACT algebraic secondary constraint
    (D + Yhat)_A R^A[psi] = S^rho psi_rho ,   S^rho constant 4 x 4 frame matrices,  no derivatives of psi.
For a covector n put S(n) := n_rho S^rho.  For n = dt, S(dt) = S^0 and the paper eliminates psi_0 iff det S^0 != 0.
det S(n) = 0 is the GEN43 analogue of DPW's det R = 0 (DPW hep-th/0003011 eq. 36): the secondary constraint fails to fix
the n-component of psi.  This script (paper's m^2 = 823/142944, b1 = 1, b2 = 1/3):
  1. det S^0 and its real zeros in eps (lambda = 1/sqrt 2);
  2. det S(n) for timelike covectors with n0 = 1 (a fixed-time-component parameterisation, NOT unit normalised) at eps = 0
     (a perfect square) and its double zero on the null cone;
  3. THE IDENTITY: with k(tau) = (1 + tau^2, 2 tau, 0, 1 - tau^2, 0) -- the null characteristic covector of the ray,
     time component r = 1 + tau^2 = |xi'(tau)| -- det S(k(tau)) equals the certified crossing polynomial
     g(mu, eps, tau) (mu = sqrt6 lambda m), identically in symbolic lambda, eps, tau;
  4. control: at a non-characteristic covector (time component 2r) the ratio is printed and its tau-derivative is
     shown to be not identically zero;
  5. second construction of S^rho: the exact verifier gen43_trackb.mv.g5 (general mode) builds S^rho directly from the
     paper's formula  S^rho = (1/2) G^rho_sigma Gamma^sigma + (iq/2) Gamma^{AB rho} F_AB + Gamma^{AB rho}(nabla_A X)_B
     + (1/2) Gamma^{AB rho}[X_A, X_B]  (paper section 3; nabla X = 0 on this background), in its own arithmetic;
     det S_verifier(k(tau)) is compared with g the same way.  This makes the S side code-path independent of
     bhmap_defs; g is still the B20 polynomial in both comparisons.
Null-covector caveat (round-10 review): for null k the split psi = k chi + psi_perp needs an auxiliary l with l.k = 1;
singular S(k) means the coefficient of chi has a kernel, i.e. chi is not uniquely determined in that split -- not that
the constraint system is inconsistent.
Scope: m, b1, b2 at the paper's values (g is certified there); lambda, eps, tau symbolic.  With m symbolic the ratio is
not 1 (g's coefficients fix m), so the identity is claimed only at the paper's m.
Interpretation (that crossings are where the DPW-type secondary-constraint degeneracy meets the characteristic cone)
is a reading, not a theorem: HYP.
"""
import os, sys, time
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
for p in (ROOT, os.path.join(ROOT, "B6_audit_q_free"), os.path.join(ROOT, "B1_persistence_checks")):
    sys.path.insert(0, p)
import sympy as sp
from bhmap_defs import Model
import persist_common as pc
t0 = time.time()
eps, tau = sp.symbols('epsilon tau'); lam = sp.Symbol('lambda', positive=True); n = sp.symbols('n0:5', real=True)
m = sp.sqrt(sp.Rational(823, 142944))
def Smats(lmb):
    q = (1 + eps) * lmb * sp.sqrt(sp.Rational(2, 3)) * m
    return [sp.Matrix(x) for x in Model(m, lmb, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q).S]
Sw = Smats(1 / sp.sqrt(2))
d0 = sp.factor(sp.expand(Sw[0].det()))
print("1. det S^0 =", d0)
print("   real zeros in eps:", [sp.N(r, 8) for r in sp.Poly(sp.numer(sp.together(d0)), eps).nroots(n=30) if abs(sp.im(r)) < 1e-20])
a, b = sp.symbols('a b', nonnegative=True)
dn = sp.expand(sum((n[r] * Sw[r] for r in range(5)), sp.zeros(4, 4)).det())
Q1 = sp.expand(dn.subs({n[0]: 1, n[1]: sp.sqrt(a), n[2]: 0, n[3]: sp.sqrt(b), n[4]: 0}))
print("2. eps = 0, timelike covectors n = (1, n1..n4) [n0 = 1, not unit-normalised], a = n1^2+n2^2, b = n3^2+n4^2:  det S(n) =", sp.factor(Q1.subs(eps, 0)))
print("   on the null cone a + b = 1:", sp.factor(Q1.subs(eps, 0).subs(b, 1 - a)), "  (double zero at a = 400/10201 = (20/101)^2, the paper's witness direction)")
S = Smats(lam)
k = [1 + tau ** 2, 2 * tau, 0, 1 - tau ** 2, 0]
DS = sp.expand(sum((k[r] * S[r] for r in range(5)), sp.zeros(4, 4)).det())
mu = sp.sqrt(6) * lam * m
gm = pc.b20_g(); G = 0
for e_, c_ in gm.t.items():
    if e_[0]: continue
    G += sp.Rational(c_.numerator, c_.denominator) * mu ** e_[1] * eps ** e_[2] * tau ** e_[3]
G = sp.expand(G)
ratio = sp.simplify(sp.together(DS / G))
print("3. IDENTITY  det S(k(tau)) / g(mu, eps, tau)  =", ratio, "  (symbolic lambda, eps, tau)")
kc = [2 * (1 + tau ** 2), 2 * tau, 0, 1 - tau ** 2, 0]
DSc = sp.expand(sum((kc[r] * S[r] for r in range(5)), sp.zeros(4, 4)).det())
rc = sp.simplify(sp.together(DSc / G))
drc = sp.simplify(sp.diff(rc, tau))
print("4. control (time component 2r, not characteristic): ratio =", sp.factor(rc))
print("   d/dtau of the control ratio identically zero?", drc == 0)
# 5. verifier construction of S^rho
from fractions import Fraction
from gen43_trackb.mv.g5 import model as vmodel
Vm = vmodel("general", 1, Fraction(1, 3))
mS, ltS, eS, pS = sp.symbols('m lt eps pip'); xS = sp.symbols('xi1:5')
SYM = [mS, ltS, eS, pS] + list(xS)
def to_sp(gp):
    return sp.expand(sum((sp.Rational(c[0].numerator, c[0].denominator) + sp.I * sp.Rational(c[1].numerator, c[1].denominator))
                         * sp.Mul(*[s_ ** e for s_, e in zip(SYM, ex)]) for ex, c in gp.t.items()))
SV = [sp.Matrix(4, 4, lambda i, j: to_sp(Vm.S_base[r][i][j])) for r in range(5)]
used = set().union(*[sp.sympify(x).free_symbols for M_ in SV for x in M_])
print("5. verifier S^rho variables:", sorted(str(u) for u in used))
subsV = {mS: m, ltS: sp.sqrt(6) * lam, eS: eps}
DSV = sp.expand(sum((k[r] * SV[r] for r in range(5)), sp.zeros(4, 4)).det().subs(subsV))
ratioV = sp.simplify(sp.together(DSV / G))
print("   det S_verifier(k(tau)) / g =", ratioV)
ok = ratio == 1 and drc != 0 and ratioV == 1
print(f"C20 {'PASS' if ok else 'FAIL'}  ({time.time()-t0:.0f} s)  EXACT (SymPy, one engine)")
