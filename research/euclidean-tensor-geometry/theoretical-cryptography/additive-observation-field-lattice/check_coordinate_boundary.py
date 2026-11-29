#!/usr/bin/env python3
"""Direct determinant and modular image checks for the two selection boundaries."""
from itertools import combinations,permutations,product
from random import Random

def det_poly(M,p):
    r=len(M)
    out={}
    for sigma in permutations(range(r)):
        sg=(-1)**sum(sigma[i]>sigma[j] for j in range(r) for i in range(j))
        t={0:sg}
        for i,j in enumerate(sigma):
            u={}
            for a,c in t.items():
                for b,d in M[i][j].items():
                    u[a+b]=u.get(a+b,0)+c*d
            t={a:c%p for a,c in u.items() if c%p}
            if not t: break
        for a,c in t.items():
            out[a]=(out.get(a,0)+c)%p
    return {a:c for a,c in out.items() if c}

def free_columns(E):
    col=[]
    for i,j,k in E:
        a=[{}, {}, {}, {i+1:1,j+3:1}]
        a[k]={0:1}
        col.append(a)
    col.append([{}, {}, {0:1}, {}])
    col.append([{}, {}, {0:1}, {5:1}])
    col.append([{0:1},{0:1},{0:1},{d:1 for d in range(5)}])
    return col

def divexact(a,b):
    u=0
    while a.bit_length()>=b.bit_length():
        k=a.bit_length()-b.bit_length()
        a^=b<<k
        u^=1<<k
    assert not a
    return u

def maskmul(x,y):
    z=0
    while x:
        if x&1: z^=y
        x>>=1
        y<<=1
    return z

def rank(words):
    piv={}
    for v in words:
        while v:
            h=v.bit_length()
            if h not in piv:
                piv[h]=v
                break
            v^=piv[h]
    return len(piv)

def shift(v,n,r):
    o=0
    unit=(1<<n)-1
    for i in range(r):
        u=v&unit
        v>>=n
        u=((u<<1)&unit)|(u>>(n-1))
        o|=u<<(i*n)
    return o

def apply(v,h,n,r):
    o=0
    while h:
        if h&1: o^=v
        v=shift(v,n,r)
        h>>=1
    return o

def shifts(V,n,r):
    for v in V:
        for i in range(n):
            yield v
            v=shift(v,n,r)

def pure_columns(E,n):
    h=(1<<n)|1
    f=(0b11,0b1011,0b1101)
    u=[divexact(h,v) for v in f]
    return [sum(u[k]<<((2*k+v)*n) for k,v in enumerate(e)) for e in E]

def comparison_3dm():
    edges=list(product((0,1),repeat=3))
    valid=yes=checked=0
    for w in range(1<<len(edges)):
        E=[e for k,e in enumerate(edges) if (w>>k)&1]
        if not all({e[k] for e in E}=={0,1} for k in range(3)): continue
        valid+=1
        m=sum(all(x!=y for x,y in zip(a,b)) for a,b in combinations(E,2))
        yes+=bool(m)
        B=free_columns(E)
        for p in (2,3,5):
            gen=0
            for sel in combinations(B,4):
                D=det_poly(list(zip(*sel)),p)
                gen+=set(D)=={0}
                checked+=1
            assert gen==m
        for n in (7,14):
            X=pure_columns(E,n)
            total=rank(shifts(X,n,6))
            assert total==14
            count=sum(rank(shifts(sel,n,6))==total for sel in combinations(X,2))
            assert count==m
    return valid,yes,checked,2*valid

def repeated_primary(rng):
    n=14
    h=(1<<n)|1
    f=(0b11,0b1011)
    pivots=64
    tests=0
    for _ in range(pivots):
        X=[]
        for g in f:
            length=2*(g.bit_length()-1)
            u=divexact(h,maskmul(g,g))
            X.append([maskmul(u,rng.randrange(1<<length))
                    |(maskmul(u,rng.randrange(1<<length))<<n) for _ in range(6)])
        fulls=[rank(shifts(V,n,2)) for V in X]
        low=[list(shifts([apply(v,g,n,2) for v in V],n,2)) for V,g in zip(X,f)]
        for w in range(1<<6):
            J=[[V[j] for j in range(6) if (w>>j)&1] for V in X]
            actual=[]
            quotient=[]
            for j in range(2):
                words=list(shifts(J[j],n,2))
                actual.append(rank(words)==fulls[j])
                quotient.append(rank(words+low[j])==fulls[j])
            assert actual==quotient
            tests+=1
    return pivots,tests

if __name__=='__main__':
    print('Complete balanced 3DM panels / feasible / free determinants / pure panels:',
          *comparison_3dm())
    print('Repeated-primary module panels / subset projections:',
          *repeated_primary(Random(15299023)))
