"""GEN43 g-factor of the paper's Pauli coupling (NUMERICAL; Claude-written 2026-11-29). numpy + scipy.
Flat 5-D Minkowski, weak constant field F_12 = B, Landau-level basis (n = 0..N). For each positive-energy level,
v = (E^2 - m^2)/(qB), and the expectations <n>, jL = <(S12 + S34)/2>, jR = <(S12 - S34)/2> (vector + spinor parts).
Model of the Zeeman pattern:  v = 2n + 1 - (gL jL + gR jR).  Validation: 4-D Dirac (g = 2), 4-D minimal RS (g = 2/3,
the textbook value), 5-D Dirac (g = 2 for the active chirality)."""
import numpy as np
from gfit import build, fit
from gfactor import clifford
from scipy.linalg import eig
c1 = 1j*np.sqrt(3/128)

def states5(lam, N=40, B=1e-4):
    D=5; M0,M1,S12op,Nop=build(D,1,1,B,lam,c1,N,1.5)
    G,_=clifford(5); nb=N+1; I=np.eye(nb)
    V=np.zeros((D,D),complex); V[3,4]=1j; V[4,3]=-1j
    S34op=np.kron(V,np.kron(np.eye(4),I))+np.kron(np.eye(D),np.kron((1j/4)*(G[3]@G[4]-G[4]@G[3]),I))
    ev,vr=eig(M0,-M1); out=[]
    for k in range(len(ev)):
        e=ev[k]
        if not np.isfinite(e) or abs(e.imag)>1e-6 or e.real<=0: continue
        v=(e.real**2-1)/B
        if v>2.6: continue
        c=vr[:,k]/np.linalg.norm(vr[:,k])
        n=(c.conj()@Nop@c).real; s12=(c.conj()@S12op@c).real; s34=(c.conj()@S34op@c).real
        jL,jR=(s12+s34)/2,(s12-s34)/2
        if n < N/3 and abs(n-round(n))<1e-3 and abs(jL-round(2*jL)/2)<1e-3 and abs(jR-round(2*jR)/2)<1e-3:
            out.append((v,round(n),round(2*jL)/2,round(2*jR)/2))
    return out

def gLR(lam):
    st=states5(lam)
    A=np.array([[s[2],s[3]] for s in st]); y=np.array([2*s[1]+1-s[0] for s in st])
    g,_,_,_=np.linalg.lstsq(A,y,rcond=None)
    return g, float(np.max(abs(A@g-y))), len(st)

if __name__=="__main__":
    print("validation, 4-D Dirac g =", sorted({r[3] for r in fit(4,1,1,1e-4,0,0,0.5) if r[1]<20}))
    print("validation, 4-D minimal RS g =", sorted({round(r[3],3) for r in fit(4,1,1,1e-4,0,0,1.5,N=40) if r[1]<20}), "(textbook 2/3)")
    for lam in [0.0, 0.5, 1.0, np.sqrt(2/3), np.sqrt(1.5), 1.5]:
        (gl,gr),res,k=gLR(lam)
        tag="  <- Pauli slice (q = lam sqrt(2/3) m)" if abs(lam-np.sqrt(1.5))<1e-9 else ""
        print(f"lam*m/q = {lam:.6f}: gL = {gl:.4f}, gR = {gr:.4f} (sqrt(6)*lam*m/q = {np.sqrt(6)*lam:.4f}); fit residual {res:.1e}, {k} clean states{tag}")
