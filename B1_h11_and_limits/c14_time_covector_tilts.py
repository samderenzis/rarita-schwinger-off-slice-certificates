# GEN43 check C14 (NUMERICAL; Claude-written 2026-11-29 19:30 CT). SymPy + mpmath.
"""C14: at the four off-slice points and the paper's witness (60 digits):
 1. |L M^{-1} E| (expected ~0: the closure C = 0 of C13, numerically at the off-slice points);
 2. admissibility of each tilt: the smallest singular value of N(omega') = K(a) - B (20 x 16) is reported; a value
    far from 0 means full column rank (omega' is a non-characteristic, admissible time covector);
 3. the C9 singular-value exponents of N(k* + delta omega') for 6 random tilted time covectors
    omega' = (-1, a), a uniform in [-0.3, 0.3]^4 (seed 7): exponent 2 persists for every tilt tested.
NUMERICAL corroboration of C13 part 2 away from the witness; same psi_0-elimination caveat.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, ".."))
import os, sys, random
sys.path.insert(0, HERE); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "B6_audit_q_free")); sys.path.insert(0, os.path.join(ROOT, "B1_persistence_checks"))
import mpmath as mp
import c10_pencil_along_curves as c10
import persist_common as pc
mp.mp.dps=60
f=c10.build()
mu=mp.sqrt(mp.mpf(823)/47648)
def mats(eps,xi):
    mm=mp.sqrt(mp.mpf(823)/142944); ll=1/mp.sqrt(2); qq=(1+eps)*ll*mp.sqrt(mp.mpf(2)/3)*mm
    return [mp.matrix(x.tolist()) for x in f(mm,ll,qq,*xi)]
def Kmat(E,L):
    K=mp.matrix(20,16)
    for a in range(16):
        for b in range(16): K[a,b]=E[a,b]
    for a in range(4):
        for b in range(16): K[16+a,b]=L[a,b]
    return K
def Bmat(M):
    B=mp.matrix(20,16)
    for a in range(16):
        for b in range(16): B[a,b]=M[a,b]
    return B
pts=[]
for fp in pc.b36_files():
    P=pc.load_point(fp); P["ae"].refine(pc.Fraction(1,10**55)); iv=P["ae"].interval()
    th=(mp.mpf(iv.lo.numerator)/iv.lo.denominator+mp.mpf(iv.hi.numerator)/iv.hi.denominator)/2
    pts.append((P["name"][:40], th/mu, mp.mpf(P["tau"].numerator)/P["tau"].denominator))
pts.append(("paper witness", mp.mpf(0), mp.mpf(1)/10))
random.seed(7)
tilts=[[mp.mpf(random.uniform(-0.3,0.3)) for _ in range(4)] for _ in range(6)]
for name,eps,tau in pts:
    xi=[2*tau,0,1-tau*tau,0]; r=1+tau*tau
    E,M,L=mats(eps,xi)
    clos=mp.norm(L*mp.inverse(M)*E)
    K=Kmat(E,L); B=Bmat(M)
    exps=[]; adm=[]
    for a in tilts:
        Ea,_,La=mats(eps,a)
        Ka=Kmat(Ea,La)
        adm.append(float(min(abs(z) for z in mp.svd_c(Ka-B,compute_uv=False))))
        rows=[]
        for d in (mp.mpf(10)**-6, mp.mpf(10)**-8):
            N=K-(r+d)*B+d*Ka
            rows.append(sorted(abs(z) for z in mp.svd_c(N,compute_uv=False)))
        exps.append([round(float(mp.log(rows[0][j]/rows[1][j])/mp.log(100)),2) for j in range(4)])
    print(f"{name:40s} |L M^-1 E| = {mp.nstr(clos,3)}  tilted-omega exponents (6 random tilts): {exps}")
    print(f"    admissibility: smallest singular value of N(omega') per tilt: {[round(x,4) for x in adm]}  (all > 0: {all(x > 1e-6 for x in adm)})")
