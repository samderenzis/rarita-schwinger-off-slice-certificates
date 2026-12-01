# GEN43 check C8 (exploratory; Claude-written 2026-11-29). SymPy only.
"""C8: at lambda = 0 (no Pauli term) the constraint coefficients S^rho of the paper reduce to the standard minimally
coupled form found in the literature, e.g. Krawczyk-Meissner-Nicolai-Sikorski 2026 (arXiv:2606.17139), eqs (10)-(12):
    2i D_mu E^mu = gamma_mu G^{mu nu} psi_nu + i q F_{mu nu} gamma^{mu nu rho} psi_rho + 3 m^2 gamma^mu psi_mu   (D = 4),
i.e. (dividing by 2)  S^rho = 1/2 G^rho_sigma Gamma^sigma + (i q / 2) Gamma^{AB rho} F_AB + c_D m^2 Gamma^rho, c_4 = 3/2.
For a mass term normalised as in the paper, X_A = -(m/(D-2)) Gamma_A, the expected coefficient is
c_D = (D-1)/(D-2): c_4 = 3/2 (their value), c_5 = 4/3 (ours).  This script checks, exactly:
  (1) in the paper's 5-D model with lambda = 0 and m, q, b1, b2 symbolic: S^rho - 1/2 G Gamma - (iq/2) Gamma F = c m^2 Gamma^rho
      for every rho, and reports c;
  (2) the same Clifford computation in D = 4 with the same conventions (mostly-plus signature), reporting c_4;
  (3) the Pauli (lambda) part of S^rho is absent at lambda = 0 and present otherwise (control).
Signature and gamma-matrix conventions differ between papers, so the SIGN of c is convention-dependent; the check
is that |c_D| = (D-1)/(D-2), and that the G and F terms have the same form as the literature's.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "B6_audit_q_free"))
import sympy as sp
from sympy import I, Rational as Q, Matrix, eye, zeros, kronecker_product as kr
from bhmap_defs import Model, G, g3, R5

m, b1, b2, q, lam = sp.symbols('m b1 b2 q lam', positive=True)
W = Model(m, 0, b1, b2, Q(1, 2), q=q)
ok1, cs = True, set()
for r in R5:
    rest = W.S[r] - Q(1, 2) * W.Ein[r] * G[r] - sum(((I * q / 2) * g3(a, b, r) * W.F[a, b] for a in R5 for b in R5), zeros(4, 4))
    rest = rest.applyfunc(sp.expand)
    c = sp.simplify((rest * G[r]).trace() / (G[r] * G[r]).trace() / m**2)
    cs.add(c)
    ok1 &= (rest - c * m**2 * G[r]).applyfunc(sp.expand) == zeros(4, 4)
print("(1) 5-D model, lambda = 0: S^rho - 1/2 G Gamma - (iq/2) Gamma F = c m^2 Gamma^rho for every rho:", ok1, " c =", cs)

# (2) D = 4, same conventions: Gamma^0 anti-Hermitian (mostly-plus), X_A = -(m/2) Gamma_A
s0 = eye(2); s1 = Matrix([[0, 1], [1, 0]]); s2 = Matrix([[0, -I], [I, 0]]); s3 = Matrix([[1, 0], [0, -1]])
G4 = [I * kr(s1, s0), kr(s2, s1), kr(s2, s2), kr(s2, s3)]
eta4 = [-1, 1, 1, 1]
assert all((G4[a] * G4[b] + G4[b] * G4[a]) == 2 * eta4[a] * (1 if a == b else 0) * eye(4) for a in range(4) for b in range(4))
def g3_4(a, b, c): return zeros(4, 4) if len({a, b, c}) < 3 else G4[a] * G4[b] * G4[c]
X4 = [-(m / 2) * eta4[a] * G4[a] for a in range(4)]
c4s = set()
for r in range(4):
    mass = sum((Q(1, 2) * g3_4(a, b, r) * (X4[a] * X4[b] - X4[b] * X4[a]) for a in range(4) for b in range(4)), zeros(4, 4))
    c4 = sp.simplify((mass * G4[r]).trace() / (G4[r] * G4[r]).trace() / m**2)
    c4s.add(c4)
    assert (mass - c4 * m**2 * G4[r]).applyfunc(sp.expand) == zeros(4, 4)
print("(2) D = 4, same conventions: mass part = c4 m^2 Gamma^rho with c4 =", c4s, " (literature: 3/2 with its signs)")
want = {5: Q(4, 3), 4: Q(3, 2)}
print("    |c5| = 4/3:", {abs(x) for x in cs} == {want[5]}, "  |c4| = 3/2:", {abs(x) for x in c4s} == {want[4]})

# (3) control: the Pauli part is present when lambda != 0
W2 = Model(m, lam, b1, b2, Q(1, 2), q=q)
diff = [(W2.S[r] - W.S[r]).applyfunc(sp.expand) for r in R5]
print("(3) control: S^rho changes when lambda != 0 (Pauli terms present):", any(d != zeros(4, 4) for d in diff),
      "; and vanishes at lambda = 0:", all(d.subs(lam, 0).applyfunc(sp.expand) == zeros(4, 4) for d in diff))
