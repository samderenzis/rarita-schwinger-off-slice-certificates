# Pre-registration support (parameter-free; no frozen point): exact failure witness for RC-M2 on the L identity.
# L(xi) depends only on the Gamma matrices and xi (B01/B02). Check L(-xi) Shat2 - S2 L(xi) at xi = (0,0,1,0), with
# S2 = Gamma^1 Gamma^2, Shat2 = (-I4) (x) S2; and the same residual for the true S_pi (expected zero).
import sys
sys.path.insert(0,"/home/claude/work/Stage2_b2eq1/stage0")
from n_sandbox import n_ring as R, n_derive as D
Mo=D.Model("N"); s9,Sdiv=Mo.S9(); Sy=D.Symbol(Mo,Sdiv); cg=Sy.cg
G=Sy.Gc
def run(S,label):
    z=cg.zero()
    Sh=[[z]*16 for _ in range(16)]
    for b in range(4):
        for i in range(4):
            for j in range(4): Sh[4*b+i][4*b+j]=-S[i][j]
    mp={n:cg.var(n) for n in cg.names}
    for k,v in (("x1",0),("x2",0),("x3",1),("x4",0)): mp[k]=cg.const(v)
    mneg=dict(mp); mneg["x3"]=cg.const(-1)
    L=[[R.transfer(x,cg,mp) for x in r] for r in Sy.L]; Ln=[[R.transfer(x,cg,mneg) for x in r] for r in Sy.L]
    res=R.msub(R.mmul(Ln,Sh),R.mmul(S,L))
    nz=[(i,j,res[i][j]) for i in range(4) for j in range(16) if not res[i][j].is_zero()]
    print(label,"nonzero residual entries:",len(nz),"first:",nz[0] if nz else None)
S2=R.mmul(G[1],G[2]); Spi=R.mmul(R.mmul(G[1],G[2]),R.mmul(G[3],G[4]))
run(S2,"RC-M2 (Gamma1 Gamma2)"); run(Spi,"S_pi (control)")
