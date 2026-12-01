# GEN43 check C13 (EXACT in Q(i); Claude-written 2026-11-29 19:30 CT). SymPy only.
"""C13: two exact invariants of the 20 x 16 constrained pencil at the paper's witness (eps = 0, xi* = (20/99,0,1,0)).
 1. Kronecker structure: L M^{-1} E = C L with C = 0 exactly, and rank L = 4.  Hence y(z)^T = [a^T L M^{-1}, z a^T]
    are left null vectors of degree 1 of K - zB, there are none of degree 0 (B = [M;0], M invertible, rank L = 4),
    so the left minimal indices are (1,1,1,1); B has full column rank, so there are no right minimal indices and no
    infinite eigenvalues; the regular part has size 16 - 4 = 12 (the 12 x 12 restricted symbol).  The Jordan
    structure of the regular part is a strict-equivalence invariant of the pencil itself.
 2. Time-covector independence (within this eliminated system): for a SYMBOLIC covector omega = (w0, w1..w4),
    Abalos's matrix L7(omega) = U^H N(omega) W, with U, W the left/right kernels of N(k*) = T(r), has every 3 x 3
    minor identically zero, so dim ker L7(omega) >= 2 for EVERY omega.  Abalos's necessary condition therefore fails
    at k* for every admissible time covector of this system, not only for dt.
Caveat: the system is the one obtained after the algebraic elimination of psi_0 (which uses the dt-split); a
formulation that keeps psi_0, or is built from a different split before elimination, is not covered.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
import sys, time
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free"))
import sympy as sp
from bhmap_defs import Model, g3, SP
def blk16(fn):
    Mx=sp.zeros(16,16)
    for i in SP:
        for k in SP: Mx[4*(i-1):4*i,4*(k-1):4*k]=fn(i,k)
    return Mx
t=time.time()
m=sp.sqrt(sp.Rational(823,142944)); lam=1/sp.sqrt(2); q=lam*sp.sqrt(sp.Rational(2,3))*m
S=Model(m,lam,1,sp.Rational(1,3),sp.Rational(1,2),q=q)
xi=[sp.Rational(20,99),0,1,0]
S0i=S.S[0].inv()
simp=lambda A: A.applyfunc(lambda x: sp.nsimplify(sp.expand(sp.simplify(x))))
E=simp(blk16(lambda i,k: sum((xi[j-1]*(g3(i,j,k)-g3(0,i,j)*S0i*S.S[k]) for j in SP), sp.zeros(4,4))))
M=simp(sp.Matrix(S.MMmat)); L=simp(sp.Matrix(S.Lsym(xi)))
X=simp(L*M.inv()*E)
print("rank L", L.rank(), " rank [L; L M^-1 E]", L.col_join(X).rank())
# closure matrix C with L M^-1 E = C L
C=sp.Matrix(4,4,lambda i,j: sp.Symbol(f"c{i}{j}"))
sol=sp.solve(list(X - C*L), list(C), dict=True)
print("closure solvable:", bool(sol)); 
if sol: Cs=C.subs(sol[0]); print("C =", Cs)
print(time.time()-t)
# exact time-covector test at the witness
r=sp.Rational(101,99)
K=E.col_join(L); B=M.col_join(sp.zeros(4,16)); T=K-r*B
W=sp.Matrix.hstack(*T.nullspace()); U=sp.Matrix.hstack(*T.H.nullspace())
w0,w1,w2,w3,w4=sp.symbols('w0:5')
def Kof(v):
    Ev=simp(blk16(lambda i,k: sum((v[j-1]*(g3(i,j,k)-g3(0,i,j)*S0i*S.S[k]) for j in SP), sp.zeros(4,4))))
    return Ev.col_join(simp(sp.Matrix(S.Lsym(v))))
Ns=[ -B ] + [Kof([1 if j==a else 0 for j in range(4)]) for a in range(4)]
L7s=[simp(U.H*Na*W) for Na in Ns]
L7w=sp.zeros(L7s[0].rows,L7s[0].cols)
for c,Lm in zip((w0,w1,w2,w3,w4),L7s): L7w+=c*Lm
L7w=L7w.applyfunc(sp.expand)
from itertools import combinations
nz3=0
for rr in combinations(range(L7w.rows),3):
    for cc in combinations(range(L7w.cols),3):
        if sp.expand(L7w.extract(list(rr),list(cc)).det())!=0: nz3+=1
nz2=0
for rr in combinations(range(L7w.rows),2):
    for cc in combinations(range(L7w.cols),2):
        if sp.expand(L7w.extract(list(rr),list(cc)).det())!=0: nz2+=1; break
    if nz2: break
print("L7(omega) generic: nonzero 3x3 minors:", nz3, "; some nonzero 2x2 minor:", bool(nz2))
print("=> dim ker L7(omega) >= 2 for EVERY omega" if nz3==0 else "rank 3 for generic omega")
print(time.time()-t)
