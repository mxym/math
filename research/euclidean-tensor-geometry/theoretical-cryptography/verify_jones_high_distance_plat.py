#!/usr/bin/env python3
"""Exact local polynomial and full-word checks for the high-distance plat map."""
from itertools import groupby
from random import Random

# Arithmetic in Z[A]/(A^4+A^3+A^2+A+1).
Z=(0,0,0,0)
I=(1,0,0,0)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def neg(x):
    return tuple(-a for a in x)


def mon(e):
    e%=5
    return tuple(int(e==j) for j in range(4)) if e<4 else (-1,)*4


def mul(x,y):
    z=[0]*5
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z[(i+j)%5]+=a*b
    return tuple(a-z[4] for a in z[:4])


D=neg(add(mon(2),mon(-2)))
one=(I,Z)
sig=(mon(-1),mon(1))
siginv=(mon(1),mon(-1))


def tlmul(x,y):
    a,b=x
    c,e=y
    return mul(a,c), add(add(mul(a,e),mul(b,c)),mul(D,mul(b,e)))


def tlpow(x,n):
    z=one
    for _ in range(n): z=tlmul(z,x)
    return z


assert tlmul(sig,siginv)==one
assert tlpow(sig,10)==tlpow(siginv,10)==one
assert tlpow(sig,9)==siginv and tlpow(sig,11)==sig
assert tlpow(siginv,9)==sig and tlpow(siginv,11)==siginv
print("exact Jones generator period in both signs")


def inverse(w):
    return tuple(-a for a in reversed(w))


def permutation(N,w):
    p=list(range(N))
    for x in w:
        i=abs(x)-1
        p[i],p[i+1]=p[i+1],p[i]
    return p


def orient(N,w):
    p=permutation(N,w)
    top=[(i,i+1) for i in range(0,N,2)]
    caps=top+[(p[i],p[i+1]) for i in range(0,N,2)]
    s={0:1}
    while len(s)<N:
        before=len(s)
        for i,j in caps:
            if i in s: s[j]=-s[i]
            elif j in s: s[i]=-s[j]
        assert len(s)>before, "plat is not connected"
    assert all(s[i]==-s[j] for i,j in caps)
    return s


def writhe(N,w):
    s=orient(N,w)
    a=[s[i] for i in range(N)]
    out=0
    for x in w:
        j=abs(x)-1
        out+=(1 if x>0 else -1)*a[j]*a[j+1]
        a[j],a[j+1]=a[j+1],a[j]
    return out


def fishnet(m,w):
    R=4*m*(m-2)+1
    assert R%2==1 and 2*len(w)<=R-1
    rows=[]
    for r in range(1,R+1):
        active=w[(r-1)//2] if (r-1)//2<len(w) else 0
        inds=range(2,2*m,2) if r%2 else range(1,2*m,2)
        rows.append(tuple((j,(10 if j%2==0 else -10)+(
            (1 if active>0 else -1) if abs(active)==j else 0))
                          for j in inds))
    return rows


def expand(rows):
    return tuple(j if u>0 else -j for row in rows for j,u in row for _ in range(abs(u)))


def decode(w):
    out=[]
    for j,g in groupby(w, key=abs):
        e=sum(1 if a>0 else -1 for a in g)%10
        assert e in (0,1,9)
        if e: out.append(j if e==1 else -j)
    return tuple(out)


def alternating(N,w):
    labels=list(range(N))
    crossings=[[] for _ in range(N)]
    for x in w:
        j=abs(x)-1
        p,q=labels[j:j+2]
        crossings[p].append(x>0)
        crossings[q].append(x<0)
        labels[j:j+2]=[q,p]
    assert all(crossings)
    assert all(x!=y for c in crossings for x,y in zip(c,c[1:]))
    for i in range(0,N,2):
        assert crossings[i][0]!=crossings[i+1][0]  # top cap
        assert crossings[labels[i]][-1]!=crossings[labels[i+1]][-1]  # bottom cap


rng=Random(811)
for m in (6,8,14,22):
    N=2*m
    knot=tuple(range(2,N,2))
    kmax=(2*m*(m-2)-m-3)//8
    for k in sorted({0,min(4,kmax),min(13,kmax)}):
        x=tuple(rng.choice((-1,1))*rng.randrange(1,N) for _ in range(k))
        y=tuple(rng.choice((-1,1))*rng.randrange(1,N) for _ in range(k))
        # Conjugated squares are pure; their signs still exhibit both residues.
        # Retain additional nontrivial cancelling pairs to check word order,
        # not merely the represented operator.
        z=x+y+inverse(y)+inverse(x)
        w=x+(2,2)+inverse(x)+y+(-3,-3)+inverse(y)+z+knot
        rows=fishnet(m,w)
        R=len(rows)
        assert (R+2*(m-2))//(2*(m-2))==2*m+1  # ceil((R+1)/(2(m-2)))
        assert all(abs(a) in (9,10,11) for row in rows for _,a in row)
        W=expand(rows)
        assert decode(W)==w
        assert permutation(N,W)==permutation(N,w)
        assert orient(N,W)==orient(N,w)
        assert (writhe(N,W)-writhe(N,w))%10==0
        alternating(N,W)
print("exact word recovery, connectivity, alternating caps and writhe residues")
