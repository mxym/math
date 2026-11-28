#!/usr/bin/env python3
"""Exact binary checks for affine masks and backwards cubic kernel slices."""
from fractions import Fraction as F
from itertools import combinations,product,permutations
from random import Random

if not __debug__:
    raise RuntimeError("run in normal mode")
def par(x):return x.bit_count()&1
def dense(n,G,x):
    v=[0]*(1<<n);v[x]=1
    for g,a,b in G:
        r=1<<a
        if g=="H":
            v=[v[y&~r]+(-1 if y&r else 1)*v[y|r] for y in range(1<<n)]
        elif g=="X":v=[v[y^r] for y in range(1<<n)]
        elif g=="Z":v=[(-1 if y&r else 1)*v[y] for y in range(1<<n)]
        else:v=[v[y^((1<<b) if y&r else 0)] for y in range(1<<n)]
    return v
def gram(M):
    return [[sum(a*b for a,b in zip(row,col)) for col in M] for row in M]
def mm(A,B):
    BT=list(zip(*B))
    return [[sum(a*b for a,b in zip(u,v)) for v in BT] for u in A]
def pd(A):
    A=[list(map(F,row)) for row in A]
    while A:
        d=len(A)
        if any(A[i][i]<0 or (A[i][i]==0 and any(A[i])) for i in range(d)):return False
        u=next((i for i in range(d) if A[i][i]>0),None)
        if u is None:return True
        rest=[i for i in range(d) if i!=u]
        A=[[A[i][j]-A[i][u]*A[u][j]/A[u][u] for j in rest] for i in rest]
    return True
def tagrows(K,n,tests):
    d=1<<n
    res={}
    for x in range(d):
        for y in range(d):
            if K[x][y]==0:continue
            a=sum(par(t&(x|(y<<n)))<<i for i,t in enumerate(tests))
            if a not in res:res[a]=[[0]*d for _ in range(d)]
            res[a][x][y]=K[x][y]
    assert all(K[x][y]==sum(M[x][y] for M in res.values()) for x in range(d) for y in range(d))
    return res
def normcheck(R,scale):
    d=len(R)
    G=gram(R)
    T=[[((scale if i==j else 0)-G[i][j]) for j in range(d)] for i in range(d)]
    assert pd(T)
    return G
def stabilizer_spectrum(G,scale):
    T=mm(G,G); s=sum(G[i][i] for i in range(len(G)))
    q=sum(T[i][i] for i in range(len(G)))
    assert q>0 and s>0
    assert all(s*T[i][j]==q*G[i][j] for i in range(len(G)) for j in range(len(G)))
    r=F(s*s,q)
    assert r.denominator==1 and r.numerator&(r.numerator-1)==0
    assert F(q,s*scale)<=1

rng=Random(122841)
arbitrary=stab=displaces=norm1=0
for trial in range(40):
    n=2+trial%3;d=1<<n
    gates=[(rng.choice(("H","X","Z","CX")),*rng.sample(range(n),2)) for _ in range(17)]
    if trial%4==0:gates=[("H",i,(i+1)%n) for i in range(n)]
    V=[dense(n,gates,x) for x in range(d)]
    h=sum(g=="H" for g,x,y in gates); c=1<<h
    G=gram(V)
    assert all(G[i][j]==(c if i==j else 0) for i in range(d) for j in range(d))
    # Every cubic term touches input wire 0; arbitrary lower terms permitted.
    terms=[1|sum(1<<u for u in v) for v in combinations(range(1,n),2) if rng.randrange(2)]
    terms += [sum(1<<u for u in v) for w in (0,1,2) for v in combinations(range(n),w) if rng.randrange(2)]
    F1=[sum(x&m==m for m in terms)&1 for x in range(d)]
    K=[[V[x][y]*(-1)**(F1[x]^F1[y]) for y in range(d)] for x in range(d)]
    assert gram(K)==G
    forms=[rng.randrange(1,1<<(2*n)) for _ in range(1+trial%3)]
    for R in tagrows(K,n,forms).values():
        normcheck(R,c)
        arbitrary+=1
    for t,R in tagrows(K,n,[1,1<<n]).items():
        stabilizer_spectrum(normcheck(R,c),c)
        stab+=1
    forms=[(1<<i)|(1<<(i+n)) for i in range(n)]
    for t,R in tagrows(K,n,forms).items():
        stabilizer_spectrum(normcheck(R,c),c)
        for x in range(d):
            y=x^t
            if R[x][y]:
                assert R[x][y]==V[x][y]*(-1)**(F1[x]^F1[x^t])
        displaces+=1

# A Clifford H on the first wire followed by CX maps |11> to the singlet.
B=[dense(2,[("H",0,1),("CX",0,1)],x) for x in range(4)]
assert B[3]==[0,-1,1,0]
for y in range(4):
    for x in range(4):
        d=sum((-1 if z==3 else 1)*B[z][x]*B[z][y] for z in range(4))
        assert d==2*int(y==((x>>1)|((x&1)<<1)))

def spans(L):
    vals=[0]
    for a in L:vals+=[b^a for b in vals]
    return vals
def planes(n,d):
    for piv in combinations(range(n),d):
        choices=[spans(1<<j for j in range(a+1,n) if j not in piv) for a in piv]
        for vals in product(*choices):yield [v^(1<<a) for v,a in zip(vals,piv)]
def omega(U,n):
    val=0
    for i in range(0,n,3):
        val^=sum(((U[0]>>(i+p[0]))&(U[1]>>(i+p[1]))&(U[2]>>(i+p[2]))&1)
                 for p in permutations((0,1,2)))&1
    return val
ext=[]
for n in (3,6):
    best=0
    for d in range(n+1):
        for U in planes(n,d):
            if any(omega(S,n) for S in combinations(U,3)):continue
            k=n-d
            for a in spans(U):assert sum(bool(a&(7<<i)) for i in range(0,n,3))<=k
            assert 7*k>=n
            best=max(best,d)
    ext.append(best)
assert ext==[2,4]
assert arbitrary>120 and stab>80 and displaces>200
print("PASS",arbitrary,"exact affine contractions;",stab,"two-sided control slices;",
      displaces,"displacement slices; SWAP conjugation; largest small exterior-null dimensions",ext)
