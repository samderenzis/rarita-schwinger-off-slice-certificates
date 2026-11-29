# GEN43 H11 audit, 2026-11-29 (exploratory; Claude-run): CHECK 5 of the paper with q free, as in
# ../B6_audit_q_free/check_5q_b36.py, but at another covector. Uses the q-free bhmap_defs.py in ../B6_audit_q_free.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "B6_audit_q_free"))
"""CHECK 5: at the witness, the principal symbol of the curved eliminated operator K' (psi_0 = W Phi) at y0 equals
i * Psym(xi*), with Psym exactly as in witness_min.py. Plane wave Phi = c exp(i Lam k.y), c in C^16 symbolic,
k = E(y0)^{-T} xi* = (20/99, 0, 3, 0)."""
import sympy as sp
from sympy import I, Rational as Q, Matrix
from bhmap_defs import witness_model, SP, zeros, th1, ph1, th2, ph2, no_float
W = witness_model(); Lam = sp.Symbol('Lam', real=True)
S0i = W.S[0].inv(); Wm = [-S0i*W.S[k] for k in SP]
cs = sp.symbols('c0:16'); x1,x2,x3,x4 = sp.symbols('x1:5', real=True); XI=[x1,x2,x3,x4]; kk = [x1, x2, 3*x3, 3*x4]   # symbolic covector xi, k = E(y0)^{-T} xi
ph = sp.exp(I*Lam*(kk[0]*th1+kk[1]*ph1+kk[2]*th2+kk[3]*ph2))
Phi = [Matrix(cs[4*j:4*j+4])*ph for j in range(4)]
psi = [sum((Wm[k-1]*Phi[k-1] for k in SP), zeros(4, 1))] + Phi
Kp = (-W.g_of(W.R(psi))/ph).applyfunc(sp.expand)       # K'Phi / phase (Phi static: K'Phi = -g)
y0 = {th1: sp.pi/2, ph1: 0, th2: sp.pi/2, ph2: 0}
lead = Kp.applyfunc(lambda x: x.coeff(Lam, 1).subs(y0))
P = W.Psym(XI)
print("no Float atoms:", no_float(lead, P)); print('symbolic covector xi =', XI)
print("degree in Lam <= 1:", all(sp.degree(x, Lam) <= 1 for x in Kp))
D = lead - I*P*Matrix(cs)
print("expand-only zero test:", all(sp.expand(x) == 0 for x in D))
print("cancel zero test (GEN43 B6 audit, q free):", all(sp.cancel(sp.together(x)) == 0 for x in D))
import random
qv = [sp.Rational(random.Random(7+i).randint(-50, 50), 7) for i in range(3)] + [sp.sqrt(sp.Rational(2,3))*sp.sqrt(sp.Rational(823,142944))*sp.sqrt(sp.Rational(1,2))]
for v in qv:
    print("  substituted q =", v, ":", all(sp.simplify(x.subs(W.q, v)) == 0 for x in D))
