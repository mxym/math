#!/usr/bin/env python3
"""Exact certificate for cubic phase axis mixtures and independent entangled blocks."""
from itertools import combinations, product
from random import Random
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("run without -O")

def p(x): return x.bit_count()&1
def rank(R):
    D={}
    for r in R:
        while r:
            j=r.bit_length()-1
            if j not in D:
                D[j]=r
                break
            r^=D[j]
    return len(D)
def app(R,v):
    return sum(p(a&v)<<j for j,a in enumerate(R))
def value(M,x):
    return sum((x&m)==m for m in M)&1
def brow(M,n,d):
    B=[0]*n
    for m in M:
        a,b,c=[i for i in range(n) if m>>i&1]
        for i,j,k in ((a,b,c),(b,a,c),(c,a,b)):
            if d>>i&1: B[j]^=1<<k; B[k]^=1<<j
    return B
def wedge(n,d,w):
    return sum(((d>>i&1)*(w>>j&1)^(w>>i&1)*(d>>j&1))<<k
               for k,(i,j) in enumerate(combinations(range(n),2)))

def system(n,M):
    f=[value(M,x) for x in range(1<<n)]
    for d in range(1,1<<n):
        B=brow(M,n,d)
        for v in range(1,d):
            if not app(B,v):
                yield wedge(n,d,v),f[d]^f[v]^f[d^v]

def witness(n,M):
    P={}
    for x,y in system(n,M):
        while x:
            k=x.bit_length()-1
            if k not in P:
                P[k]=(x,y); break
            a,b=P[k]; x^=a;y^=b
        else:
            if y:return None
    v=0
    for i in sorted(P):
        a,b=P[i]
        if p(a&v)^b: v|=1<<i
    assert all(p(x&v)==y for x,y in system(n,M))
    return v
def singleA(n,u):
    A=[0]*n
    for i,(a,b) in enumerate(combinations(range(n),2)):
        if u>>i&1: A[a]^=1<<b; A[b]^=1<<a
    return A

enumerated=checks=0
for n in range(1,6):
    mm=[sum(1<<i for i in B) for B in combinations(range(n),3)]
    for j in range(1<<len(mm)):
        M=[m for i,m in enumerate(mm) if j>>i&1]
        A=witness(n,M)
        assert A is not None
        if j%(1+len(mm)*9)==0:
            r=1<<n
            for d in range(r):
                q=[value(M,x)^value(M,x^d) for x in range(r)]
                b=brow(M,n,d)
                hist=[0]*r
                for u in range(r):
                    v=app(singleA(n,A),d)^app(b,u)
                    assert app(b,u)==app(brow(M,n,u),d)
                    hist[v]+=1
                for e in range(r):
                    total=sum((-1)**(q[x]^p(x&e)) for x in range(r))
                    assert total**2==r*hist[e]
                    checks+=1
        enumerated+=1

M=[35,13,41,50,28]
obs=[(8,2),(16,1),(19,9),(32,4),(33,21),(40,6),(41,23)]
b=0; rhs=0
for d,v in obs:
    assert app(brow(M,6,d),v)==0
    b^=wedge(6,d,v)
    rhs^=value(M,d)^value(M,v)^value(M,d^v)
assert (b,rhs)==(0,1) and witness(6,M) is None

# Every nontrivial single-qubit symplectic cut of the CCZ block has purity <= 7/8.
def s(x,y,n):
    m=(1<<n)-1
    return p(((x&m)&(y>>n))^((y&m)&(x>>n)))
def chi_c(x):
    d,e=x&7,x>>3
    return F(sum((-1)**(value([7],a)^value([7],a^d)^p(a&e)) for a in range(8))**2,64)
maxcut=F(0)
for v,w in combinations(range(1,64),2):
    if s(v,w,3):
        cut=(1+chi_c(v)+chi_c(w)+chi_c(v^w))/2
        maxcut=max(cut,maxcut)
assert maxcut==F(3,4)
assert rank([x for x in range(64) if chi_c(x)>0])==6

# Exact stochastic-rank identity for a product of nonlocal CCZ input blocks.
# A local x + z binary labeling is scattered to the general x+z labeling.
def spread(x,offset,N,n):
    return ((x&((1<<n)-1))<<offset)|((x>>n)<<(N+offset))
def L_ccz(u):
    B=brow([7],3,u)
    return [1<<i|(app(B,1<<i)<<3) for i in range(3)]
N=6
Ls=[[spread(a,0,N,3) for a in L_ccz(u)] + [spread(a,3,N,3) for a in L_ccz(v)]
    for u,v in product(range(8),repeat=2)]
def moves(v,g):
    x,z=v&63,v>>6
    for kind,a,b in g:
        if kind==0:
            if ((x^z)>>a)&1: x^=1<<a;z^=1<<a
        elif kind==1:
            z^=(x>>a&1)<<a
        else:
            x^=(x>>a&1)<<b;z^=(z>>b&1)<<a
    return x|(z<<6)

R=Random(20261130)
chis=[chi_c((i&7)|(((i>>6)&7)<<3))*chi_c(((i>>3)&7)|(((i>>9)&7)<<3))
     for i in range(1<<12)]
cut_count=0
for j in range(32):
    g=[(R.randrange(3),*R.sample(range(N),2)) for _ in range(1+j%23)]
    U=[moves(i,g) for i in range(1<<12)]
    inv={x:i for i,x in enumerate(U)}
    assert len(inv)==1<<12
    S=sum(1<<i for i in R.sample(range(N),1+j%5))
    mask=S|(S<<N)
    actual=sum(chis[i] for i,y in enumerate(U) if not y&~mask)/2**S.bit_count()
    allpur=0
    for L in Ls:
        P=[inv[U[l]&mask] for l in L]
        M=[sum(s(v,w,N)<<i for i,w in enumerate(P)) for v in L]
        r=rank(M)
        assert r%2==0
        allpur+=F(1,2**(r//2))
    assert actual==allpur/64
    cut_count+=1
print("PASS",enumerated,"low-degree cubic affine witnesses,",checks,
      "exact characteristic entries,",len(obs),"inconsistent commuting-pair certificates,",
      cut_count,"entangled-block cut laws, CCZ max local purity",maxcut)
