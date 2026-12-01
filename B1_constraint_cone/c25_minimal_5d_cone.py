"""C25 (2026-11-29): GEN43's background with the Pauli term switched off (lambda = 0, minimal coupling), symbolic
m, q, b1, b2: the curved 5-D analogue of the Velo-Zwanziger / KMNS threshold (C24 is the flat 4-D one).
EXACT (SymPy, one engine).  AI work only; no human review.
  1. det S^0 (n = dt), symbolic m, q, b1, b2, factored.
  2. The same with the Einstein-tensor term (1/2) G^rho_sigma Gamma^sigma removed from S^0.
  3. Reading: without the curvature term the zeros are q |b1 +- b2| = (4/3) m^2 -- the d = 5 counterpart of the
     flat 4-D q B = (3/2) m^2 (both equal ((d-1)/(d-2)) m^2; the general-d formula is a pattern from two cases, HYP).
     With it, m^2 is replaced by m^2 + (3/8)(b1^2 + b2^2) = m^2 + (3/8) G_00: the curvature term in S^rho shifts the
     threshold, qualitatively as in KMNS (2026), where the Einstein-Maxwell stress tensor compensates the field term.
     No quantitative match to KMNS is claimed: this background is not Einstein-Maxwell and the field is external.
Usage: python c25_minimal_5d_cone.py <B1 repo root>
"""
import os, sys, time
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
import bhmap_defs as bd
t0 = time.time(); ok = True
m, q, b1, b2 = sp.symbols('m q b1 b2', positive=True)
W = bd.Model(m, 0, b1, b2, sp.Rational(1, 2), q=q)
S0 = sp.Matrix(W.S[0]).applyfunc(sp.expand)
S0g = (S0 - sp.Rational(1, 2) * W.Ein[0] * bd.G[0]).applyfunc(sp.expand)
d0 = sp.factor(S0.det(method='berkowitz')); d0g = sp.factor(S0g.det(method='berkowitz'))
print("1. lambda = 0: det S^0 =", d0)
print("2. without the Einstein-tensor term: det S^0 =", d0g)
M2 = sp.Symbol('M2')
want_g = sp.expand((9 * q**2 * (b1 + b2)**2 - 16 * m**4) * (9 * q**2 * (b1 - b2)**2 - 16 * m**4) / 81)
want = sp.expand(want_g.subs(m**4, (m**2 + sp.Rational(3, 8) * (b1**2 + b2**2))**2))
e2 = sp.expand(d0g - want_g) == 0
e1 = sp.expand(d0 - want) == 0
print("3. without G: det S^0 = (9q^2(b1+b2)^2 - 16m^4)(9q^2(b1-b2)^2 - 16m^4)/81, zeros q|b1 +- b2| = (4/3)m^2:", e2)
print("   with G: the same with m^2 -> m^2 + (3/8)(b1^2+b2^2):", e1); ok &= e1 and e2
print("C25", "PASS" if ok else "FAIL", " (%.0f s)  EXACT (SymPy, one engine)" % (time.time() - t0))
