# GEN43 C18 (Claude-written 2026-11-29 21:10 CT). SymPy only.  EXACT.
"""C18: closes the round-7 J2 gap (ChatGPT round 7, finding 3).
 1. L(xi) does not depend on the charge offset eps (exact comparison of symbolic eps with eps = 0).
 2. rank L(xi) = 4 for every real spatial covector xi != 0: J2's minor (x2^2+x3^2+x4^2)^2 covers xi with (x2,x3,x4) != 0,
    and on the remaining axis xi = (x1, 0, 0, 0), x1 != 0, rank L = 4 directly.
Note: xi = (x1..x4) are the four SPATIAL covector components on S^2(1) x S^2(3); the excluded set of J2's minor is a
spatial axis, not the time direction (the time component is the eigenvalue z of the pencil)."""
import os, sys
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
from bhmap_defs import Model
x = sp.symbols('x1:5'); e = sp.Symbol('eps'); x1 = x[0]
m = sp.sqrt(sp.Rational(823, 142944)); lam = 1 / sp.sqrt(2)
def Lof(eps):
    q = (1 + eps) * lam * sp.sqrt(sp.Rational(2, 3)) * m
    return sp.Matrix(Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q).Lsym(list(x)))
Le, L0 = Lof(e), Lof(sp.Integer(0))
dep = any(sp.simplify(a - b) != 0 for a, b in zip(Le, L0))
print("1. L depends on eps:", dep, "  free symbols:", sorted(str(s) for s in set().union(*[sp.sympify(z).free_symbols for z in Le])))
Lax = Le.subs({x[1]: 0, x[2]: 0, x[3]: 0})
minors = [sp.factor(Lax[:, list(c)].det()) for c in [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 4, 5), (0, 4, 8, 12)]]
nz = [mm for mm in minors if mm != 0]
print("2. on the axis xi = (x1,0,0,0): rank L at x1 = 1:", Lax.subs(x1, 1).rank(), "; a nonzero 4x4 minor there:", nz[0] if nz else "none found in the tested set")
print("C18", "PASS" if (not dep and Lax.subs(x1, 1).rank() == 4) else "FAIL")
