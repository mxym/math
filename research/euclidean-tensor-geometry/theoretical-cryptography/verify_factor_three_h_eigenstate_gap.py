#!/usr/bin/env python3
"""Exact replay of the three-H spectral gap and its reversible clock."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

@dataclass(frozen=True)
class K:
    a:F=F(0)
    b:F=F(0)
    @staticmethod
    def c(x):return x if isinstance(x,K) else K(F(x))
    def __neg__(x):return K(-x.a,-x.b)
    def __add__(x,y):
        y=K.c(y)
        return K(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __sub__(x,y):return x+-K.c(y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        y=K.c(y)
        return K(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=K.c(y)
        d=y.a*y.a-2*y.b*y.b
        return x*K(y.a/d,-y.b/d)
    def __rtruediv__(x,y):return K.c(y)/x
    def sign(x):
        if x.a==0:return (x.b>0)-(x.b<0)
        if x.b==0 or x.a*x.b>0:return (x.a>0)-(x.a<0)
        return ((x.a>0)-(x.a<0))*(1 if x.a*x.a>2*x.b*x.b else -1)
    def __bool__(x):return bool(x.a or x.b)
    def __eq__(x,y):
        y=K.c(y)
        return x.a==y.a and x.b==y.b

s=K(F(0),F(1))
h=(2+s)/4;l=(2-s)/4;g=s/4
ONE=[[K.c(1),K()],[K(),K.c(1)]]
H=(h,h);L=(l,l);D=(l,h)
def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return A[0][0]+A[1][1]
def power(A,j):
    if j<0:
        A=[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]];j=-j
    ans=ONE
    while j:
        if j&1:ans=mul(A,ans)
        A=mul(A,A);j>>=1
    return ans
def trace_cells(w):
    ans=ONE
    for p,q in w:
        A=[[-g*g/(p*q),F(1,2)/p],
           [-F(1,2)/q,(F(1,4)-p*q)/(g*g)]]
        ans=mul(A,ans)
    return tr(ans)
def cyclicJ(w):
    n=len(w)
    def pp(a,b):
        return a if a==b else g  # sqrt(a*b)
    C=[[K() for _ in w] for _ in w]
    for i,(p,q) in enumerate(w):
        C[i][i]+=pp(p,q)
        j=(i+1)%n
        C[i][j]+=pp(1-p,1-w[j][1])
    return mul(C,list(zip(*C)))
def traces_jacobi(J,t):
    n=len(J);ans=ONE;w=[J[i][(i+1)%n] for i in range(n)]
    for i in range(n):
        ans=mul([[(t-J[i][i])/w[i],-w[i-1]/w[i]],[K.c(1),K()]],ans)
    return tr(ans),prod(w)
def shift(J,t):
    return [[K.c(x)-(t if i==j else 0) for j,x in enumerate(row)] for i,row in enumerate(J)]
def lead_inertia(M):
    M=[row[:] for row in M]
    p=z=n=0;d=K.c(1)
    while M:
        z0=len(M)
        i=next((i for i in range(z0) if M[i][i]),None)
        if i is None:
            ij=next(((i,j) for i in range(z0) for j in range(i+1,z0) if M[i][j]),None)
            if ij is None:
                return (p,n,z0),K()
            i,j=ij
            # Replace e_i by e_i+e_j before pivoting (congruence det 1).
            for k in range(z0):M[i][k]+=M[j][k]
            for k in range(z0):M[k][i]+=M[k][j]
        M[0],M[i]=M[i],M[0]
        for row in M:row[0],row[i]=row[i],row[0]
        a=M[0][0];d*=a
        if a.sign()>0:p+=1
        else:n+=1
        c=[M[0][j]/a for j in range(1,z0)]
        M=[[M[i][j]-M[i][0]*c[j-1] for j in range(1,z0)] for i in range(1,z0)]
    return (p,n,z),d

R=Random(5824)
spectra=0
for m in (3,5,7,9,11):
    marks=[()]+[(i,) for i in range(m)]+list(combinations(range(m),2))
    for q in marks:
        w=[x for j in range(m) for x in ((H,L,D) if j in q else (H,L))]
        J=cyclicJ(w);nn=len(w)
        assert all(J[i][i]==({H:h,L:l,D:F(1,4)}[x]) for i,x in enumerate(w))
        nb=m+(len(q)==2)
        P,det=lead_inertia(shift(J,F(1,4)))
        assert P==(nb,nn-nb,0)
        P,_=lead_inertia(shift(J,F(3,4)))
        assert P==(m,nn-m,0)
        a=trace_cells(w);b,pr=traces_jacobi(J,F(1,4))
        assert a==b
        assert (-1)**nn*det==pr*(a-2)
        if len(q)==1:assert a==0
        if len(q)==2:assert (a-2).sign()>0
        spectra+=1
for m in (2,4,6):
    J=cyclicJ([H,L]*m+[D])
    assert lead_inertia(shift(J,F(1,4)))[0][0]==m+1
    assert lead_inertia(shift(J,F(3,4)))[0][0]==m

# Direct three-H path expansion. A pair encoding maps a raw leg number
# to its computational direction; with chosen selector it is bijective.
def physical(w):
    n=len(w)
    m=2*n
    def encode(raw,sel):
        i,side=divmod(raw,2)
        if side and sel:
            i=(i+1)%n
        x=w[i][sel]
        return 2*i+(side^(x==l))
    def decode(a,sel):
        i,d=divmod(a,2)
        x=w[i][sel]
        side=d^(x==l)
        if side and sel:i=(i-1)%n
        return 2*i+side
    A=[[0]*m for _ in range(m)]
    for bit in (0,1):
        assert len({encode(r,bit) for r in range(m)})==m
        for r in range(m):
            v=encode(r,bit)
            assert decode(v,bit)==r
            a,d=divmod(v,2)
            for e in (0,1):
                u=decode(2*a+e,bit)
                A[u][r]+=(-1 if e and d else 1)
    J=mul(list(zip(*A)),A)
    return [[F(x,8) for x in row] for row in J]
gates=0
for m in (3,5,7):
    for marks in ((),(0,),(1,),(0,1),(0,m-1)):
        w=[x for j in range(m) for x in ((H,L,D) if j in marks else (H,L))]
        X=physical(w)
        for t in (F(1,4),F(3,4)):
            B=lead_inertia(shift(cyclicJ(w),t))[0]
            A=lead_inertia(shift(X,t))[0]
            assert A==tuple(2*x for x in B)
        gates+=1

# Inverse-addressing and active vs parked D slots across randomly labeled
# forward/backward reversible computations.
clocks=0
spines=0
for _ in range(36):
    T=R.randint(1,8);m=2*(T+1)+1;W=R.randint(1,9)
    steps=[]
    for j in range(T):
        a=list(range(W));R.shuffle(a);steps.append(a)
    acc={i for i in range(W) if R.randrange(2)}
    start=R.randrange(W)
    labels=[(e,t,z) for e in (0,1) for t in range(T+1) for z in range(W)]+[(2,0,z) for z in range(W)]
    def nxt(x):
        e,t,z=x
        if e==2:return 0,0,z
        if e==0:
            return (0,t+1,steps[t][z]) if t<T else (1,t,z)
        return (1,t-1,steps[t-1].index(z)) if t else (2,0,z)
    def prev(x):
        e,t,z=x
        if e==2:return 1,0,z
        if e==0:
            return (0,t-1,steps[t-1].index(z)) if t else (2,0,z)
        return (1,t+1,steps[t][z]) if t<T else (0,t,z)
    def mark(x):
        e,t,z=x
        return e==0 and ((t==0 and z==start) or (t==T and z in acc))
    def site(x):
        b,d=x
        if d==0:return b,1
        if d==1 and mark(b):return b,2
        if d==2 and not mark(b):return x
        return nxt(b),0
    def presite(x):
        b,d=x
        if d==0:
            a=prev(b)
            return a,2 if mark(a) else 1
        if d==1:return b,0
        return (b,1) if mark(b) else x
    for b in labels:
        assert prev(nxt(b))==b and nxt(prev(b))==b
        for d in range(3):
            x=b,d
            assert presite(site(x))==x and site(presite(x))==x
    yes=0
    for z in range(W):
        x=(0,0,z),0
        cur=site(x);word=[H]
        while cur!=x:
            b,j=cur
            word.append((H,L,D)[j])
            cur=site(cur)
        assert len(word)==2*m+word.count(D) and word.count(D)<=2
        f=z
        for S in steps:f=S[f]
        assert (word.count(D)==2)==(z==start and f in acc)
        yes+=word.count(D)==2
        spines+=1
    assert yes<=1
    clocks+=1
print("PASS",spectra,"exact lower/upper spectra;",gates,
      "direct three-H operators;",clocks,"addressed clocks,",spines,"spines")
