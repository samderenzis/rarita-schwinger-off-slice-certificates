"""Numerical g-factor of the (Pauli-coupled) Rarita-Schwinger equation R^rho = Gamma^{rho nu sigma}(D_nu + X_nu) psi_sigma = 0
in FLAT D-dim Minkowski space with a weak constant magnetic field F_12 = B, using a Landau-level basis.
Energies: E^2 - m^2 = qB (2n + 1 - g s) at linear order in qB; we print v = (E^2 - m^2)/(qB) for the lowest levels."""
import numpy as np, itertools, sys
from scipy.linalg import eig

def clifford(D):
    s0=np.eye(2); s1=np.array([[0,1],[1,0]]); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1])
    k=np.kron
    if D==5: G=[1j*k(s3,s0),k(s1,s1),k(s1,s2),k(s1,s3),k(s2,s0)]          # the paper's representation
    elif D==4: G=[1j*k(s1,s0),k(s2,s1),k(s2,s2),k(s2,s3)]
    eta=np.diag([-1]+[1]*(D-1))
    for a in range(D):
        for b in range(D):
            assert np.allclose(G[a]@G[b]+G[b]@G[a], 2*eta[a,b]*np.eye(4))
    return G, eta

def g3(G,a,b,c): return G[a]@G[b]@G[c] if len({a,b,c})==3 else np.zeros((4,4))

def spectrum(D, m, q, B, lam, c1, N=60, spin=1.5):
    G,eta=clifford(D); Gl=[eta[a,a]*G[a] for a in range(D)]
    Fs=B*(G[1]@G[2]-G[2]@G[1])                       # F_AB Gamma^A Gamma^B with F_12 = -F_21 = B
    if spin==1.5:
        X=[-(m/(D-2))*Gl[a]+lam*c1*(Fs@Gl[a]-Gl[a]@Fs/(D-2)) for a in range(D)]
    nb=N+1; a=np.diag(np.sqrt(np.arange(1,nb)),1); ad=a.T; I=np.eye(nb)
    w=np.sqrt(q*B/2)
    pi1=w*(a+ad); pi2=1j*w*(a-ad)                    # [pi1,pi2] = -i q B
    Dop=[None, 1j*pi1, 1j*pi2]+[np.zeros((nb,nb))]*(D-3)   # D_j = i pi_j ; D_0 handled via E
    if spin==0.5:   # Dirac check: (Gamma^nu D_nu + m) psi = 0
        M0=sum(np.kron(G[j],Dop[j]) for j in (1,2))+np.kron(m*np.eye(4),I)
        M1=np.kron(G[0],I)*(-1j)
    else:
        n=4*nb
        M0=np.zeros((D*n,D*n),complex); M1=np.zeros((D*n,D*n),complex)
        for r in range(D):
            for nu in range(D):
                for s in range(D):
                    T=g3(G,r,nu,s)
                    if not T.any(): continue
                    blk=np.kron(T@X[nu],I)
                    if nu==0: M1[r*n:(r+1)*n,s*n:(s+1)*n]+=np.kron(T,I)*(-1j)
                    elif Dop[nu] is not None: blk=blk+np.kron(T,Dop[nu])
                    M0[r*n:(r+1)*n,s*n:(s+1)*n]+=blk
    # (M0 + E M1) c = 0  -> generalized eigenproblem M0 c = E (-M1) c
    ev=eig(M0,-M1,right=False)
    ev=ev[np.isfinite(ev)]
    return ev

def lowest_v(D,m,q,B,lam,c1,spin,N=60,count=14):
    ev=spectrum(D,m,q,B,lam,c1,N,spin)
    pos=ev[(abs(ev.imag)<1e-6)&(ev.real>0)].real
    v=np.sort((pos**2-m**2)/(q*B))
    v=v[v<6]
    # cluster
    out=[]
    for x in v:
        if not out or abs(x-out[-1][0])>1e-3: out.append([x,1])
        else: out[-1][1]+=1
    return [(round(x,4),k) for x,k in out][:count]

if __name__=="__main__":
    m=1.0; q=1.0; B=1e-4
    print("Dirac D=4 (expect g=2: v = 0, 2, 4 ...):", lowest_v(4,m,q,B,0,0,0.5))
    print("RS minimal D=4 (literature: g = 2/3):", lowest_v(4,m,q,B,0,0,1.5))
    print("RS minimal D=5:", lowest_v(5,m,q,B,0,0,1.5))
