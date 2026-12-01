"""C24 (2026-11-29): in-house 4-D flat-space benchmark of the secondary-constraint determinant (closes the B6 open item
"in-house 4-D benchmark", review Q4).  EXACT (SymPy, one engine).  AI work only; no human review.

Same construction as the paper's divergence-identity formula (paper sec. 3.3), restricted to flat 4-D space:
    S^rho = (iq/2) Gamma^{AB rho} F_AB + (1/2) Gamma^{AB rho} [X_A, X_B],  X_A = -(m/2) Gamma_A   (minimal coupling,
    no Pauli term, G = 0, nabla X = 0), with Gamma^0..Gamma^3 = the first four of the paper's 5-D gamma matrices
    (they satisfy the 4-D Clifford algebra with eta = diag(-1,1,1,1)); X_A = -(m/(d-2)) Gamma_A gives the mass term
    -m Gamma^{rho sigma} psi_sigma in d = 4 as -(m/3) Gamma_A does in d = 5.
  1. The 4-D divergence identity itself, (D_A) R^A[psi] = S^rho psi_rho, on flat space with constant F, for an
     arbitrary psi (20 symbolic functions -> here 16), symbolic m, q, F_AB  (so S^rho is the right object in 4-D).
  2. det S(n) for a general constant F (6 symbolic components) and symbolic n.
  3. Comparison with Velo-Zwanziger (1969): their characteristic determinant for the minimally coupled field has the
     factor  n^2 + (2q/(3m^2))^2 (F~ n)^2, with F~ the dual field.  Checked here as an exact identity.
  4. Critical field: for a pure magnetic field B (F_12 = B) and n = dt, det S^0 = 0 iff B^2 = (3 m^2 / (2q))^2,
     the threshold quoted by DPW (2000), KMNS (2026, flat limit) and, as 2eH/3m^2 = 1, Seetharaman et al. (1975).
Usage: python c24_4d_vz_benchmark.py <B1 repo root>
"""
import os, sys, time, itertools
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
import bhmap_defs as bd
t0 = time.time(); ok = True; R4 = range(4)
G = bd.G[:4]; eta = [-1, 1, 1, 1]
cl = all(sp.expand(G[a] * G[b] + G[b] * G[a] - (2 * eta[a] if a == b else 0) * sp.eye(4)) == sp.zeros(4, 4) for a in R4 for b in R4)
def g3(a, b, c): return G[a] * G[b] * G[c] if len({a, b, c}) == 3 else sp.zeros(4, 4)
m, q = sp.symbols('m q', positive=True)
f = sp.symbols('f01 f02 f03 f12 f13 f23', real=True)
F = sp.zeros(4, 4); idx = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
for (a, b), v in zip(idx, f): F[a, b], F[b, a] = v, -v
Gl = [eta[a] * G[a] for a in R4]; X = [-(m / 2) * Gl[a] for a in R4]
S = [(sum(((sp.I * q / 2) * g3(a, b, r) * F[a, b] + sp.Rational(1, 2) * g3(a, b, r) * (X[a] * X[b] - X[b] * X[a]) for a in R4 for b in R4), sp.zeros(4, 4))).applyfunc(sp.expand) for r in R4]
print("0. 4-D Clifford for Gamma^0..3:", cl, flush=True); ok &= cl
# 1 divergence identity, flat, constant F, gauge A_B = -(1/2) F_BC x^C
xs = sp.symbols('x0:4'); Ag = [sum((-sp.Rational(1, 2) * F[B, C] * xs[C] for C in R4), 0) for B in R4]
psi = [sp.Matrix([sp.Function('p%d%d' % (s, al))(*xs) for al in range(4)]) for s in R4]
def frame_d(B, v): return sp.diff(v, xs[B])   # frame derivative e_B = d/dx^B (flat, orthonormal)
Dpsi = [[frame_d(B, psi[C]) + (sp.I * q * Ag[B] * sp.eye(4) + X[B]) * psi[C] for C in R4] for B in R4]
Rr = [sum((g3(r, nu, s) * Dpsi[nu][s] for nu in R4 for s in R4), sp.zeros(4, 1)) for r in R4]
Y = [-(m / 2) * Gl[a] for a in R4]   # hat Y_A for minimal coupling (no Pauli term): Y = X here
div = sum((frame_d(A_, Rr[A_]) + (sp.I * q * Ag[A_] * sp.eye(4) + Y[A_]) * Rr[A_] for A_ in R4), sp.zeros(4, 1))
res = (div - sum((S[r] * psi[r] for r in R4), sp.zeros(4, 1))).applyfunc(sp.expand)
e1 = res == sp.zeros(4, 1)
print("1. flat 4-D divergence identity (D + Y)_A R^A = S^rho psi_rho for arbitrary psi, symbolic m, q, F:", e1, " %.0f s" % (time.time() - t0), flush=True)
ok &= e1
# 2, 3
n = sp.symbols('n0:4')
Sn = sum((n[r] * S[r] for r in R4), sp.zeros(4, 4))
dS = sp.expand(Sn.det(method='berkowitz'))
print("2. det S(n) computed (%d terms)  %.0f s" % (len(dS.args), time.time() - t0), flush=True)
# dual: F~^{mu nu} = (1/2) eps^{mu nu a b} F_ab ; (F~ n)^mu = F~^{mu nu} n_nu ; square with eta
eps4 = lambda *ix: sp.LeviCivita(*ix)
Fu = sp.Matrix(4, 4, lambda a, b: eta[a] * eta[b] * F[a, b])
Fd = sp.Matrix(4, 4, lambda mu, nu: sp.Rational(1, 2) * sum(eps4(mu, nu, a, b) * F[a, b] for a in R4 for b in R4))
Fdn = [sum(Fd[mu, nu] * n[nu] for nu in R4) for mu in R4]
Fdn2 = sp.expand(sum(eta[mu] * Fdn[mu]**2 for mu in R4))
n2 = sum(eta[a] * n[a]**2 for a in R4)
VZ = n2 + (2 * q / (3 * m**2))**2 * Fdn2
inner = sp.expand(9 * m**4 * VZ)            # = 9 m^4 n^2 + 4 q^2 (F~ n)^2
e3 = sp.expand(dS - inner**2 / 16) == 0
print("3. det S(n) = (1/16) [9 m^4 (n^2 + (2q/(3m^2))^2 (F~ n)^2)]^2  exactly, for general constant F:", e3,
      "  (F~^{mu nu} = (1/2) eps^{mu nu a b} F_ab, eps^{0123} = +1, squares taken with eta)", flush=True); ok &= e3
# 4
B = sp.Symbol('B', positive=True)
sub = {f[0]: 0, f[1]: 0, f[2]: 0, f[3]: B, f[4]: 0, f[5]: 0}
d0 = sp.factor(S[0].subs(sub).det())
sol = sp.solve(sp.Eq(d0, 0), B)
e4 = sol == [3 * m**2 / (2 * q)]
print("4. pure magnetic B = F_12, n = dt: det S^0 =", d0, "; zero at B =", sol, "= 3m^2/(2q):", e4); ok &= e4
print("C24", "PASS" if ok else "FAIL", " (%.0f s)  EXACT (SymPy, one engine)" % (time.time() - t0))
