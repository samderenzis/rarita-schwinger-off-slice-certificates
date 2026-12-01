# GEN43 check C4, 2026-11-29 (exploratory; Claude-written): CHECK 5 of the paper with lambda, q AND the covector
# symbolic (m, b1, b2, pip at the witness values, or all symbolic with --all). Extends check_5q_symxi.py, which had
# lambda fixed at the witness. Uses the q-free bhmap_defs.py in ../B6_audit_q_free (unchanged).
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "B6_audit_q_free"))
"""CHECK 5: at the witness, the principal symbol of the curved eliminated operator K' (psi_0 = W Phi) at y0 equals
i * Psym(xi*), with Psym exactly as in witness_min.py. Plane wave Phi = c exp(i Lam k.y), c in C^16 symbolic,
k = E(y0)^{-T} xi.  Here xi, lambda and q are symbols."""
import sympy as sp
from sympy import I, Rational as Q, Matrix
import sys
from bhmap_defs import Model, SP, zeros, th1, ph1, th2, ph2, no_float
lam_s = sp.Symbol('lam', positive=True); q_s = sp.Symbol('q', real=True)
if "--all" in sys.argv:
    m_s, b1_s, b2_s, pip_s = sp.symbols('m b1 b2 pip', positive=True)
    W = Model(m_s, lam_s, b1_s, b2_s, pip_s, q=q_s); print("mode: m, lambda, q, b1, b2, pip, covector ALL symbolic")
else:
    W = Model(sp.sqrt(Q(823, 142944)), lam_s, 1, Q(1, 3), Q(1, 2), q=q_s); print("mode: lambda, q, covector symbolic; m, b1, b2, pip at witness")
Lam = sp.Symbol('Lam', real=True)
S0i = W.S[0].inv(); Wm = [-S0i*W.S[k] for k in SP]
cs = sp.symbols('c0:16'); x1,x2,x3,x4 = sp.symbols('x1:5', real=True); XI=[x1,x2,x3,x4]; kk = [x1/W.b1, x2/W.b1, x3/W.b2, x4/W.b2]   # k = E(y0)^{-T} xi (sin th_i = 1 at y0)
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
print("cancel zero test (C4: lambda, q, covector symbolic):", all(sp.cancel(sp.together(x)) == 0 for x in D))
import random
rng = random.Random(20261129)
for _ in range(3):
    sub = {lam_s: sp.Rational(rng.randint(1, 40), 17), q_s: sp.Rational(rng.randint(-60, 60), 13)}
    for x in XI: sub[x] = sp.Rational(rng.randint(-30, 30), 11)
    print("  substituted", {str(k): str(v) for k, v in sub.items() if k in (lam_s, q_s)}, ":",
          all(sp.cancel(sp.together(x.subs(sub))) == 0 for x in D))
# negative control: the same test against the symbol of a model with a DIFFERENT charge (q + 1) must fail
Wc = Model(W.m, W.lam, W.b1, W.b2, W.pip, q=q_s + 1)
Dc = lead - I*Wc.Psym(XI)*Matrix(cs)
print("negative control (symbol with q+1 must NOT match):", not all(sp.cancel(sp.together(x)) == 0 for x in Dc))
