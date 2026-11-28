import sympy as s
from itertools import product
I=s.I; m,L,q,x,y=s.symbols('m L q x y',real=True)
p0=s.eye(2);p1=s.Matrix([[0,1],[1,0]]);p2=s.Matrix([[0,-I],[I,0]]);p3=s.diag(1,-1);k=s.kronecker_product
G=[I*k(p3,p0),k(p1,p1),k(p1,p2),k(p1,p3),k(p2,p0)];eta=[-1,1,1,1,1];GL=[eta[a]*G[a] for a in range(5)]
c=I*s.sqrt(s.Rational(3,128))
F={(1,2):x,(2,1):-x,(3,4):y,(4,3):-y}
Fs=sum((v*G[a]*G[b] for (a,b),v in F.items()),s.zeros(4))
X=[-m*GL[a]/3+L*c*(Fs*GL[a]-GL[a]*Fs/3) for a in range(5)]
def g3(a,b,r): return s.zeros(4) if len({a,b,r})<3 else G[a]*G[b]*G[r]
Ein=-(x**2+y**2)
# (1) ChatGPT's code as written
S_gpt=Ein*G[0]/2
for (a,b),v in F.items():
    S_gpt+=G[a]*G[b]*G[0]*(I*q*v*s.eye(4)/2+(X[a]*X[b]-X[b]*X[a])/2)
S_gpt=S_gpt.applyfunc(s.expand)
# (2) the task's formula: commutator term summed over ALL a,b
S_full=Ein*G[0]/2
for a in range(5):
    for b in range(5):
        Fab=F.get((a,b),0)
        S_full+=g3(a,b,0)*(I*q*Fab/2)+g3(a,b,0)*(X[a]*X[b]-X[b]*X[a])/2
S_full=S_full.applyfunc(s.expand)
qP=L*s.sqrt(s.Rational(2,3))*m
d_gpt=s.expand(S_gpt.det()); d_full=s.expand(S_full.det())
print("ChatGPT code reproduces its own D1..D4 product:", s.expand(d_gpt - s.prod([s.expand(36*S_gpt[j,j]/I) for j in range(4)])/36**4)==0)
print("S differs between the two readings:", S_gpt!=S_full)
print("missing pieces (full - gpt), nonzero pairs a,b:")
for a in range(1,5):
    for b in range(1,5):
        if (a,b) not in F and a!=b:
            t=(g3(a,b,0)*(X[a]*X[b]-X[b]*X[a])/2).applyfunc(s.expand)
            if t!=s.zeros(4): print("  pair",(a,b),"contributes")
# key formula
b1,b2=x,y
ss=-I*b1*b2*L**2; gg=(b1**2+b2**2)*(L**2-2)/4-s.Rational(4,3)*m**2
c12=-b2*(q-qP); c34=-b1*(q-qP)
key=1
for s0,s12 in product((1,-1),repeat=2): key*=ss+I*(s0*gg+s12*c12+s0*s12*c34)
print("full reading == answer key:", s.simplify(s.expand(key)-d_full)==0)
print("ChatGPT result == answer key:", s.simplify(s.expand(key)-d_gpt)==0)
print("on Pauli slice, full reading: det =", s.factor(d_full.subs(q,qP)))
