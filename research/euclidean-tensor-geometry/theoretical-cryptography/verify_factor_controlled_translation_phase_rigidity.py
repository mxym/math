#!/usr/bin/env python3
"""Exact finite checks for FactorControlledTranslationPhaseRigidity.md."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def norm(c):
    return c[0]*c[0]+c[1]*c[1]


def contrast_cases():
    rng=Random(171)
    count=0
    for p,n in ((2,4),(3,2),(5,2)):
        G=list(product(range(p),repeat=n))
        M=len(G)
        for _ in range(7):
            v={x:(rng.randint(-4,4),rng.randint(-4,4)) for x in G}
            w=sum(norm(t) for t in v.values())
            for x,a in product(G,repeat=2):
                y=tuple((u+t)%p for u,t in zip(x,a))
                u0,u1=v[x]
                v0,v1=v[y]
                xp=F(norm((u0+v0,u1+v1)),4*w)
                xm=F(norm((u0-v0,u1-v1)),4*w)
                yp=F(norm((u0+v1,u1-v0)),4*w)
                ym=F(norm((u0-v1,u1+v0)),4*w)
                assert xp+xm == yp+ym == F(norm(v[x])+norm(v[y]),2*w)
                assert M*(xp-xm) == F(M*(u0*v0+u1*v1),w)
                assert M*(yp-ym) == F(M*(u0*v1-u1*v0),w)
                count+=1
    vals=[F(i,j) for i in range(12) for j in range(1,9)]
    for r,s in product(vals,repeat=2):
        assert abs(r*s-1) <= abs(r*r-1)+abs(s*s-1)
    return count,len(vals)**2


def group(p,n):
    vs=list(product(range(p),repeat=n))
    idx={v:i for i,v in enumerate(vs)}
    plus=[[idx[tuple((u+v)%p for u,v in zip(x,y))] for y in vs] for x in vs]
    minus=[idx[tuple(-u%p for u in x)] for x in vs]
    return vs,plus,minus


def derivative_table(f, directions, plus, p):
    h=tuple(f)
    for a in directions:
        h=tuple((h[y]-h[x])%p for x,y in enumerate(plus[a]))
    return h


def cube_counts(f,m,plus,weights,p):
    J=len(f)
    T=0
    S=0
    W=0
    for us in product(range(J),repeat=m):
        hits=sum(x!=0 for x in derivative_table(f,us,plus,p))
        T+=hits
        S=max(S,hits)
        w=1
        for u in us:
            w*=weights[u]
        W+=w*hits
    return T,S,W


def replacement_cases():
    rng=Random(117)
    compared=0
    identities=0
    for p,n,d in ((2,2,1),(2,3,2),(2,3,3),(3,1,1),(3,2,2),(3,2,3)):
        G,plus,minus=group(p,n)
        J=len(G)
        m=d+1
        weights=[3]*J
        weights[0]+=J
        for _ in range(8):
            f=tuple(rng.randrange(p) for x in G)
            T,S,W=cube_counts(f,m,plus,weights,p)
            assert F(S,J) <= 2**m*F(T,J**(m+1))
            assert F(W,J*(4*J)**m) >= F(3,4)**m*F(T,J**(m+1))
            compared+=1
            for _ in range(9):
                v=tuple(rng.randrange(J) for _ in range(m))
                u=tuple(rng.randrange(J) for _ in range(m))
                x=rng.randrange(J)
                dx=x
                for va in v:
                    dx=plus[dx][minus[va]]
                rhs=0
                for bits in product((0,1),repeat=m):
                    w=tuple(plus[va][ua] if b else va for b,va,ua in zip(bits,v,u))
                    zz=derivative_table(f,w,plus,p)[dx]
                    rhs+=(-1 if (m-sum(bits))%2 else 1)*zz
                assert derivative_table(f,u,plus,p)[x] == rhs%p
                identities+=1
    return compared,identities


def monomial(alpha,x,p):
    v=1
    for a,u in zip(alpha,x):
        v=v*pow(u,a,p)%p
    return v


def top_derivatives():
    rng=Random(201)
    total=0
    rejected=0
    for p,n in ((2,3),(3,2),(5,2)):
        G,plus,minus=group(p,n)
        J=len(G)
        by_pt={x:i for i,x in enumerate(G)}
        standard=[by_pt[tuple(int(i==j) for j in range(n))] for i in range(n)]
        for d in range(n*(p-1)):
            alphas=[a for a in G if sum(a)==d+1]
            assert len(alphas)<=comb(n+d,d+1)
            for _ in range(12):
                cs={a:rng.randrange(p) for a in G}
                if _%3==0:
                    cs={a:(v if sum(a)<=d else 0) for a,v in cs.items()}
                f=tuple(sum(c*monomial(a,x,p) for a,c in cs.items())%p for x in G)
                high=any(c and sum(a)>d for a,c in cs.items())
                tests=0
                for a in alphas:
                    ds=tuple(e for k,e in zip(a,standard) for _ in range(k))
                    tests+=sum(x!=0 for x in derivative_table(f,ds,plus,p))
                assert bool(tests) == high
                total+=1
                rejected+=int(high)
    return total,rejected


if __name__ == "__main__":
    print("EXACT joint contrasts/radius comparisons",*contrast_cases())
    print("EXACT group cube families/randomization identities",*replacement_cases())
    print("EXACT reduced polynomials/high-degree flat rejections",*top_derivatives())
    print("PASS")
