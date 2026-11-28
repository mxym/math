#!/usr/bin/env python3
"""Finite exact checks for heterogeneous-bias concentration and trace clipping."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")
R=Random(87143)

def parity(x):
    return x.bit_count()%2

def construct(b,k):
    a=[1-v*v/2 for v in b]
    rank=1<<k
    acc=[F(1)]*rank
    prev=(rank-1)*prod((1+x)/2 for x in a)
    gs=[]
    for j,v in enumerate(a):
        tail=prod((1+x)/2 for x in a[j+1:])
        poss=[sum(acc[u]*(v if parity(u&g) else 1) for u in range(1,rank))
              for g in range(rank)]
        assert sum(poss)*tail/rank==prev
        g=min(range(rank),key=poss.__getitem__)
        prev=poss[g]*tail
        gs.append(g)
        acc=[x*(v if parity(u&g) else 1) for u,x in enumerate(acc)]
    assert prev==sum(acc[1:])
    words=[sum((1<<j)*parity(u&g) for j,g in enumerate(gs)) for u in range(rank)]
    phi=sum(prod(a[j] for j in range(len(a)) if (w>>j)&1) for w in words[1:])
    assert phi==prev
    if phi<1:
        assert len(set(words))==rank
    return words,phi

def scores(b):
    a=[(v.denominator+v.numerator,v.denominator-v.numerator) for v in b]
    D=prod(2*v.denominator for v in b)
    return [prod(a[j][(s>>j)&1] for j in range(len(b))) for s in range(1<<len(b))],D

small=0
ties=0
for j in range(65):
    n=R.randint(5,10)
    b=[R.choice([F(0),F(1),F(3,5),F(-4,5),F(-1,1),F(7,9)]) for _ in range(n)]
    w,phi=construct(b,R.choice([1,2,3]))
    p,D=scores(b)
    assert sum(p)==D
    if len(set(w))!=len(w):
        assert phi>=1
        continue
    visited=set();win=set()
    perm={}
    for h in range(len(p)):
        if h in visited:continue
        co=[h^x for x in w]
        visited.update(co)
        hbest=min(co,key=lambda j:(-p[j],j))
        ties+=sum(p[hbest]==p[y] for y in co)>1
        win.add(hbest)
        for u,x in enumerate(co):
            perm[x]=x^hbest^h
            assert ((perm[x]==h)==(x==hbest))
    assert sorted(perm.values())==list(range(len(p)))
    err=F(D-sum(p[j] for j in win),D)
    assert err<=phi
    for d in w[1:]:
        a=prod(1-v*v/2 for j,v in enumerate(b) if d>>j&1)
        wrong=F(sum(p[x] for x in range(len(p)) if p[x^d]>=p[x]),D)
        assert wrong<=a
    small+=1

big=0
for k in range(1,6):
    for _ in range(2):
        # Blocks satisfying the theorem, without exponential enumeration of x.
        b=[];s=F(0)
        while s<8*k:
            u=R.choice([F(3,5),F(-4,7),F(7,9),F(0),F(1),F(-1)])
            b.append(u);s+=u*u
        w,phi=construct(b,k)
        assert 8*k<=s<8*k+1
        assert len(set(w))==1<<k and phi<=F(1,1<<k)
        big+=1

# Exact Q(i,sqrt(2)) arithmetic for the actual two-dimensional circuit.
def pair(a=0,b=0):return F(a),F(b)
def aa(x,y):return x[0]+y[0],x[1]+y[1]
def nn(x):return -x[0],-x[1]
def mm(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def cc(a=0,b=0,c=0,d=0):return pair(a,b),pair(c,d)
def ca(x,y):return aa(x[0],y[0]),aa(x[1],y[1])
def cj(x):return x[0],nn(x[1])
def cm(x,y):
    a,b=x;c,d=y
    return aa(mm(a,c),nn(mm(b,d))),aa(mm(a,d),mm(b,c))
def mat(a,b,c,d):return ((a,b),(c,d))
def mul(a,b):
    return tuple(tuple(ca(cm(a[i][0],b[0][j]),cm(a[i][1],b[1][j])) for j in range(2)) for i in range(2))
def adj(a):
    return tuple(tuple(cj(a[j][i]) for j in range(2)) for i in range(2))
def conjugate(q,a):return mul(mul(q,a),adj(q))
zero=cc();one=cc(1);ii=cc(c=1)
I=mat(one,zero,zero,one)
minus=mat(cc(-1),zero,zero,cc(-1))
Z=mat(ii,zero,zero,cc(c=-1))
X=mat(zero,ii,ii,zero)
h=cc(b=F(1,2))
H=mat(h,h,h,cc(b=F(-1,2)))
T=mat(one,zero,zero,cc(b=F(1,2),d=F(1,2)))
TH=mul(T,H)
Y=conjugate(TH,Z)
assert conjugate(H,Z)==X
def comm(a,b):return mul(mul(mul(a,b),adj(a)),adj(b))
assert comm(X,Y)==Z
assert mul(Z,Z)==minus

def tree(depth):
    if not depth or R.randrange(5)==0:return (0,R.randrange(4))
    if R.randrange(4)==0:return (1,tree(depth-1))
    return (2,tree(depth-1),tree(depth-1))
def evaluate(f,x):
    if f[0]==0:
        b=(x>>f[1])&1
        return b,Z if b else I
    a,U=evaluate(f[1],x)
    if f[0]==1:return 1-a,mul(Z,adj(U))
    b,V=evaluate(f[2],x)
    return a&b,comm(conjugate(H,U),conjugate(TH,V))
ncomm=0
for _ in range(40):
    f=tree(4)
    for x in range(16):
        b,U=evaluate(f,x)
        assert U==(Z if b else I)
        assert mul(U,U)==(minus if b else I)
        assert conjugate(H,U)==(X if b else I)
        ncomm+=1

# Certified trace identity with bounded but otherwise arbitrary traceless
# diagonals; direct signed sums in a few cases.
ntrace=0
for h in range(90):
    n=R.randint(1,6)
    b=[F(R.randint(-12,12),12) for _ in range(n)]
    raw,den=scores(b)
    U=1<<n
    likelihoods=[F(v*U,den) for v in raw]
    K=prod(1+x*x for x in b)
    assert sum(l*l for l in likelihoods)/U==K
    z=[F(R.randint(-3,3),9) for _ in range(U)]
    avg=sum(z)/U
    z=[v-avg for v in z]
    assert sum(z)==0 and max(map(abs,z))<=1
    eps=R.choice([F(2,3),F(1,2),F(1,3),F(1,8)])
    M=(4*K/eps).__ceil__()
    grid=1
    while grid<4*M/eps:grid*=2
    clipped=[min(a,M) for a in likelihoods]
    threshold=[(grid*a/M).__floor__() if isinstance(a,F) else grid for a in clipped]
    if h<4:
        for t in threshold:
            assert sum(1 if r<t else -1 for r in range(grid))==2*t-grid
    unclip=sum(a*v for a,v in zip(likelihoods,z))/U
    cap=sum(a*v for a,v in zip(clipped,z))/U
    est=F(M,2)*sum(F(2*t-grid,grid)*v for t,v in zip(threshold,z))/U
    assert abs(unclip-cap)<=K/M<=eps/4
    assert abs(cap-est)<=F(M,grid)<=eps/4
    assert abs(unclip-est)<=eps/2
    ntrace+=1

print("PASS",small,"whole-coset exact sweeps (ties",ties,");",big,
      "full-block derandomizations;",ncomm,"predicate matrices;",ntrace,"weighted traces")
