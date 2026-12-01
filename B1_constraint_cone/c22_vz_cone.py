"""C22 (2026-11-29): the secondary-constraint cone det S(n) = 0 is a sheet of the characteristic cone of the reduced
system; on the Pauli slice it contains timelike covectors (real roots outside the light cone).
EXACT (SymPy, one engine) unless marked NUM.  AI work only; no human review.

Paper model at the witness parameters (m^2 = 823/142944, lambda = 1/sqrt 2, b1 = 1, b2 = 1/3, pi' = 1/2), reduced
principal symbol P(xi) (paper eq. for P; bhmap_defs.Model.Psym), constraint symbol L(xi), S^rho from the divergence
identity.  Plane waves exp(i(xi.x - r t)): characteristic speed = r/|xi|; light cone r^2 = |xi|^2 (eta = diag(-1,1,1,1,1)).

  1. EXACT, xi = (x, 0, y, 0) with symbolic x, y:
       charpoly_P(r) = (r^2 - |xi|^2)^4 (4 r^2 - |xi|^2)^2 Q(r, x, y)^2,   Q = 1750347625 r^2 - 349353481 x^2 - 1807525225 y^2
       det S(n0, x, 0, y, 0) = Q(n0, x, y)^2 / 132101812606622109696.
     So the zero set of det S(n) (the secondary-constraint cone) is one sheet of the characteristic cone of P.
  2. EXACT at 6 rational xi with all four components used: Q(r, xi)^2 divides charpoly_P, Q built from a = xi1^2+xi2^2,
     b = xi3^2+xi4^2 (checks the SO(2) x SO(2) reduction used in 1).
  3. EXACT: speed on the Q-sheet  v^2(f) = (349353481 f + 1807525225 (1 - f)) / 1750347625,  f = a/|xi|^2.
     v > 1 (root outside the light cone)  iff  f < 57177600/1458171744 = (20/101)^2.  Max v = sqrt(1807525225/1750347625) = 1.0162020 (xi in S^2(3) plane).
     The boundary f = (20/101)^2 is exactly the paper's witness direction: there the Q-sheet touches the light cone.
  4. EXACT at a rational covector with a root outside the light cone (rational point of the conic Q = 0, found from the witness point
     (r, x, y) = (101, 20, 99) by a rational line): ker(P - r) has the expected dimension, it lies in ker L (so these are
     constraint-satisfying, i.e. physical, modes), and P - r is semisimple there (rank (P-r) = rank (P-r)^2).
  5. EXACT at the witness covector xi* = (20, 0, 99, 0): charpoly has (r - 101)^6 (light-cone root and Q root coincide),
     and rank (P-101) != rank (P-101)^2 (the Jordan chain of the paper).
  6. NUM, off the slice (q = (1+eps) lambda sqrt(2/3) m, eps in {-1/2, 1/3, 2, 5}, 3 covectors each): every root n0 of
     det S(n0, xi) is an eigenvalue of P(xi) to < 1e-12; the double sheet splits into two real sheets.
Conventions: the frozen CONVENTIONS say principal-symbol characteristic speeds are not signal speeds, so "outside the
light cone" here is a root-location statement only.  Roots outside the light cone were already found in B26 (near
tau = 0 on ray 1); what C22 adds is their identification with the zero set of det S(n).
Interpretation (HYP, not proved here): in the Velo-Zwanziger / DPW / KMNS literature, characteristic covectors that come
from the secondary-constraint coefficient and are timelike are read as acausal propagation.  We make no signal-speed or
causality claim.  The paper's obstruction is the Jordan chain at the tangency point (item 5), a different statement.
Usage: python c22_vz_cone.py <paper repo scripts dir> <B1 repo root>
"""
import sys, time
SCR = sys.argv[1] if len(sys.argv) > 1 else "."; ROOT = sys.argv[2] if len(sys.argv) > 2 else "."
import os
sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp, numpy as np
import bhmap_defs as bd
from sympy.polys.matrices import DomainMatrix
t0 = time.time(); ok = True
r, x, y, n0 = sp.symbols('r x y n0')
A, B, C = 1750347625, 349353481, 1807525225
W = bd.witness_model()
assert W.q.free_symbols, "B6 q-free copy: witness_model has symbolic q"
q0 = W.lam * sp.sqrt(sp.Rational(2, 3)) * W.m
W = bd.Model(sp.sqrt(sp.Rational(823, 142944)), 1 / sp.sqrt(2), 1, sp.Rational(1, 3), sp.Rational(1, 2), q=q0)
def charpoly(M):
    d = DomainMatrix.from_Matrix(M); c = [d.domain.to_sympy(z) for z in d.charpoly()]
    return sp.expand(sum(ci * r ** (len(c) - 1 - i) for i, ci in enumerate(c)))
# 1
P = W.Psym([x, 0, y, 0]).applyfunc(lambda e: sp.expand(sp.radsimp(e)))
cp = charpoly(P)
want = sp.expand((r**2 - x**2 - y**2)**4 * (4*r**2 - x**2 - y**2)**2 * (A*r**2 - B*x**2 - C*y**2)**2 / (16 * A**2))
S = [sp.Matrix(s) for s in W.S]
dS = sp.factor(sp.expand((n0 * S[0] + x * S[1] + y * S[3]).det()))
e1a = sp.expand(cp - want) == 0
e1b = sp.expand(dS - (A*n0**2 - B*x**2 - C*y**2)**2 / 132101812606622109696) == 0
print("1. charpoly_P(x,0,y,0) = (r^2-|xi|^2)^4 (4r^2-|xi|^2)^2 Q^2/(16 A^2) :", e1a)
print("   det S(n0,x,0,y,0) = Q(n0,x,y)^2/132101812606622109696           :", e1b, "  [factored:", dS, "]"); ok &= e1a and e1b
# 2
good = True
for xi in ([1, 2, 3, 5], [sp.Rational(1, 7), 0, 1, sp.Rational(2, 3)], [2, -1, 1, 1], [0, 3, 0, 4], [5, 1, 1, 2], [1, 1, 7, -3]):
    a = sp.Rational(xi[0])**2 + sp.Rational(xi[1])**2; b = sp.Rational(xi[2])**2 + sp.Rational(xi[3])**2
    c2 = sp.Poly(charpoly(W.Psym(xi).applyfunc(lambda e: sp.nsimplify(sp.expand(e)))), r)
    qq, rem = sp.div(c2, sp.Poly(A*r**2 - B*a - C*b, r)); _, rem2 = sp.div(qq, sp.Poly(A*r**2 - B*a - C*b, r))
    good &= rem.is_zero and rem2.is_zero
print("2. Q(r; a, b)^2 divides charpoly_P at 6 generic rational xi:", good); ok &= good
# 3
f = sp.Symbol('f'); v2 = (B*f + C*(1 - f)) / A
fstar = sp.solve(sp.Eq(v2, 1), f)[0]
e3 = fstar == sp.Rational(400, 10201)
print("3. v^2(f) =", v2, "; v = 1 at f =", fstar, "= (20/101)^2:", e3, "; v_max =", sp.N(sp.sqrt(sp.Rational(C, A)), 10)); ok &= e3
# 4: rational point on A r^2 = B x^2 + C y^2: second intersection of the conic with the line through the witness
#    point (r, x, y) = (101, 20, 99) in direction (dr, dx, dy) = (-1/55, -1, 0); scaled to integers.
d = 781514024
R, X, Y = sp.Integer(78625503507), sp.Integer(-1277429955), sp.Integer(99 * d)
assert A * R**2 == B * X**2 + C * Y**2

spd = R / sp.sqrt(X**2 + Y**2)
print("4. rational covector with a root outside the light cone: xi = (%s, 0, %s, 0), r = %s, r/|xi| = %s (> 1: %s)" % (X, Y, R, sp.N(spd, 10), spd > 1))
Pp = W.Psym([X, 0, Y, 0]).applyfunc(lambda e: sp.nsimplify(sp.expand(e))); Lp = W.Lsym([X, 0, Y, 0]).applyfunc(lambda e: sp.nsimplify(sp.expand(e)))
N1 = DomainMatrix.from_Matrix(Pp - R * sp.eye(16)); rk1 = N1.convert_to(sp.QQ_I).rank(); rk2 = (N1 * N1).convert_to(sp.QQ_I).rank()
K = (Pp - R * sp.eye(16)).nullspace()
inL = all(sp.simplify(Lp * v_) == sp.zeros(4, 1) for v_ in K)
e4 = spd > 1 and rk1 == rk2 == 14 and inL and len(K) == 2
print("   dim ker(P - r) =", 16 - rk1, " semisimple (rank(P-r) = rank(P-r)^2):", rk1 == rk2, " ker(P-r) in ker L:", inL); ok &= e4
# 5
Pw = W.Psym([20, 0, 99, 0]).applyfunc(lambda e: sp.nsimplify(sp.expand(e)))
cw = sp.factor_list(charpoly(Pw))
N = DomainMatrix.from_Matrix(Pw - 101 * sp.eye(16)).convert_to(sp.QQ_I)
mult = dict((sp.expand(fa), mu) for fa, mu in cw[1]).get(sp.expand(r - 101), 0)
e5 = mult == 6 and N.rank() != (N * N).rank()
print("5. witness xi* = (20,0,99,0): multiplicity of r = 101:", mult, "; rank(P-101) =", N.rank(), ", rank(P-101)^2 =", (N*N).rank(), "(Jordan):", e5); ok &= e5
# 6 NUM
m = sp.sqrt(sp.Rational(823, 142944)); lam = 1 / sp.sqrt(2); worst = 0
nonreal = {}
for e in [sp.Rational(-1, 2), sp.Rational(1, 3), 2, 5, 9, 12]:
    We = bd.Model(m, lam, 1, sp.Rational(1, 3), sp.Rational(1, 2), q=(1 + e) * lam * sp.sqrt(sp.Rational(2, 3)) * m)
    Se = [sp.Matrix(z) for z in We.S]
    for xi in ([0, 0, 1, 0], [sp.Rational(1, 5), 0, 1, 0], [1, 2, 3, 5]):
        ev = np.linalg.eigvals(np.array(sp.N(We.Psym(xi), 25).tolist(), dtype=complex))
        d = sp.Poly(sp.expand((n0 * Se[0] + sum((xi[i] * Se[i + 1] for i in range(4)), sp.zeros(4, 4))).det()).evalf(30), n0)
        for z in d.nroots(n=25):
            worst = max(worst, min(abs(ev - complex(z))))
            if abs(sp.im(z)) > 1e-8: nonreal[str(e)] = True
e6 = worst < 1e-12
print("6. NUM off-slice (eps = -1/2, 1/3, 2, 5, 9, 12): max distance from roots of det S(n0, xi) to eigenvalues of P(xi): %.1e" % worst)
print("   eps values (of the 6) at which some root n0 of det S(n0, xi) is non-real at one of the 3 covectors:", sorted(nonreal, key=float)); ok &= e6
# 7 NUM: independence of pi' (the constraint-cone roots on ker L should not depend on pi')
worst7 = 0
for pp in [sp.Rational(0), sp.Rational(3, 10), sp.Integer(1), sp.Integer(2)]:
    Wp = bd.Model(sp.sqrt(sp.Rational(823, 142944)), 1 / sp.sqrt(2), 1, sp.Rational(1, 3), pp, q=q0)
    for xi in ([0, 0, 1, 0], [1, 2, 3, 5]):
        a = sum(sp.Integer(v_)**2 for v_ in xi[:2]); b = sum(sp.Integer(v_)**2 for v_ in xi[2:])
        rq = float(sp.sqrt(sp.Rational(B * a + C * b, A)))
        ev = np.linalg.eigvals(np.array(sp.N(Wp.Psym(xi), 25).tolist(), dtype=complex))
        worst7 = max(worst7, min(abs(ev - rq)), min(abs(ev + rq)))
print("7. NUM pi' in {0, 3/10, 1, 2}: max distance from +-sqrt((B a + C b)/A) to eigenvalues of P: %.1e" % worst7); ok &= worst7 < 1e-10
print("C22", "PASS" if ok else "FAIL", " (%.0f s)  EXACT (SymPy, one engine); item 6 NUM" % (time.time() - t0))
