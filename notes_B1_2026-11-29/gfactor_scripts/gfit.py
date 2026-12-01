import numpy as np
from scipy.linalg import eig
from gfactor import clifford, g3

def build(D,m,q,B,lam,c1,N,spin):
    G,eta=clifford(D); Gl=[eta[a,a]*G[a] for a in range(D)]
    Fs=B*(G[1]@G[2]-G[2]@G[1])
    nb=N+1; a=np.diag(np.sqrt(np.arange(1,nb)),1); ad=a.T; I=np.eye(nb)
    w=np.sqrt(q*B/2); pi1=w*(a+ad); pi2=1j*w*(a-ad)
    Dop=[None,1j*pi1,1j*pi2]+[np.zeros((nb,nb))]*(D-3)
    S12=(1j/4)*(G[1]@G[2]-G[2]@G[1])
    Nn=np.diag(np.arange(nb)).astype(complex)
    if spin==0.5:
        M0=sum(np.kron(G[j],Dop[j]) for j in (1,2))+np.kron(m*np.eye(4),I); M1=-1j*np.kron(G[0],I)
        Sop=np.kron(S12,I); Nop=np.kron(np.eye(4),Nn); return M0,M1,Sop,Nop
    X=[-(m/(D-2))*Gl[k]+lam*c1*(Fs@Gl[k]-Gl[k]@Fs/(D-2)) for k in range(D)]
    n=4*nb; M0=np.zeros((D*n,D*n),complex); M1=np.zeros_like(M0)
    for r in range(D):
        for nu in range(D):
            for s in range(D):
                T=g3(G,r,nu,s)
                if not T.any(): continue
                blk=np.kron(T@X[nu],I)
                if nu==0: M1[r*n:(r+1)*n,s*n:(s+1)*n]+=-1j*np.kron(T,I)
                else: blk=blk+np.kron(T,Dop[nu])
                M0[r*n:(r+1)*n,s*n:(s+1)*n]+=blk
    V=np.zeros((D,D),complex); V[1,2]=1j; V[2,1]=-1j          # vector generator (J12)_{ab}
    Sop=np.kron(V,np.kron(np.eye(4),I))+np.kron(np.eye(D),np.kron(S12,I))
    Nop=np.kron(np.eye(D),np.kron(np.eye(4),Nn))
    return M0,M1,Sop,Nop

def fit(D,m,q,B,lam,c1,spin,N=50,vmax=3.2,sign=1):
    M0,M1,Sop,Nop=build(D,m,q,B,lam,c1,N,spin)
    ev,vr=eig(M0,-M1)
    rows=[]
    for k in range(len(ev)):
        e=ev[k]
        if not np.isfinite(e) or abs(e.imag)>1e-6 or e.real<=0: continue
        v=(e.real**2-m**2)/(q*B)
        if v>vmax: continue
        c=vr[:,k]; c=c/np.linalg.norm(c)
        nbar=(c.conj()@Nop@c).real; sbar=sign*(c.conj()@Sop@c).real
        g=(2*nbar+1-v)/sbar if abs(sbar)>0.05 else float('nan')
        rows.append((round(v,4),round(nbar,3),round(sbar,3),round(g,4)))
    return sorted(rows)
if __name__=="__main__":
    import sys
    print("Dirac D=4:", fit(4,1,1,1e-4,0,0,0.5))
