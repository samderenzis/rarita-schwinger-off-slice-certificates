import numpy as np
from scipy.linalg import eig
from gfactor import clifford
D=5; G,eta=clifford(5); N=40; nb=N+1; a=np.diag(np.sqrt(np.arange(1,nb)),1); ad=a.T; I=np.eye(nb)
B=1e-4; q=1; m=1; w=np.sqrt(q*B/2); pi1=w*(a+ad); pi2=1j*w*(a-ad)
for X0 in (-m, m):   # 5-D Dirac (Gamma^nu D_nu + X0) psi = 0, both mass signs
    M0=np.kron(G[1],1j*pi1)+np.kron(G[2],1j*pi2)+X0*np.kron(np.eye(4),I); M1=-1j*np.kron(G[0],I)
    S12=np.kron((1j/4)*(G[1]@G[2]-G[2]@G[1]),I); S34=np.kron((1j/4)*(G[3]@G[4]-G[4]@G[3]),I); Nop=np.kron(np.eye(4),np.diag(np.arange(nb)))
    ev,vr=eig(M0,-M1); out=[]
    for k in range(len(ev)):
        e=ev[k]
        if not np.isfinite(e) or abs(e.imag)>1e-6 or e.real<=0: continue
        v=(e.real**2-1)/B
        if v>3.2: continue
        c=vr[:,k]/np.linalg.norm(vr[:,k]); s12=(c.conj()@S12@c).real; s34=(c.conj()@S34@c).real; n=(c.conj()@Nop@c).real
        if n>N/3: continue
        out.append((round(v,3),round(n,2),round((s12+s34)/2,2),round((s12-s34)/2,2)))
    print("5-D Dirac, mass sign",X0,": (v, n, jL, jR):",sorted(out))
