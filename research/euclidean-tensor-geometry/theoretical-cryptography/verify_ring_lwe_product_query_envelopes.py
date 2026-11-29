#!/usr/bin/env python3
"""Exact synthetic comparisons for the supplied Fourier envelope theorem.
Requires Python 3 and SymPy. This checks finite identities, not asymptotic bounds.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
from sympy import Poly, Symbol

rng=Random(108051)


def scalar_tables(q, ell):
    roots=[F(1,5),F(2,5),F(3,5),F(4,5)]
    lam=[roots[i]**2 for i in range(2*ell)]
    beta=[[F(1)]+[L]*(q-1) for L in lam]
    tilt=[[F(1)]+[roots[i]]*(q-1) for i in range(2*ell)]
    return beta,tilt


def run(q,ell):
    R=list(product(range(q),repeat=2))
    coords=list(product(R,repeat=ell))
    ij={v:i for i,v in enumerate(R)}
    RR=range(len(R))
    def add(a,b):
        return ((a[0]+b[0])%q,(a[1]+b[1])%q)
    def mul(a,b):
        return ((a[0]*b[0]-a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)
    def star(a):
        return (a[0],-a[1]%q)
    mult=[tuple(ij[mul(a,b)] for b in R) for a in R]
    sm=[tuple(ij[add(a,b)] for b in R) for a in R]
    an=[ij[star(a)] for a in R]
    idx=[tuple(ij[a] for a in C) for C in coords]
    O=ij[0,0]
    beta,tilt=scalar_tables(q,ell)
    W,WT,wix=[],[],[]
    for v in coords:
        x=sum(v,())
        wi=prod(B[i] for B,i in zip(beta,x))
        wti=prod(B[i] for B,i in zip(tilt,x))
        W.append(wi)
        WT.append(wti)
        assert wi==wti*wti
        wix.append(x)
    Wi,Wti=defaultdict(F),defaultdict(F)
    for ix,v in enumerate(idx):
        I={O}
        for g in v:
            I={sm[a][b] for a in I for b in mult[g]}
        Wi[len(I)]+=W[ix]
        Wti[len(I)]+=WT[ix]
    U=sum(W)/len(R); Ut=sum(WT)/len(R)
    mu=sum(v/n for n,v in Wi.items())-1
    mut=sum(v/n for n,v in Wti.items())-1
    wp=sum(v/n for n,v in Wi.items() if 1<n<len(R))
    wpt=sum(v/n for n,v in Wti.items() if 1<n<len(R))
    cut=F(1,3)
    bad=[v<cut for v in WT]
    tails=sum(w for w,b in zip(WT,bad) if b)/sum(WT)
    S=St=E=F(0)
    testcount=0
    # Nonnegative tables with this elementary Fourier spectrum.
    def scores(Ws):
        return [[sum(B)]+[1-B[1]]*(q-1) for B in Ws]
    ws,wst=scores(beta),scores(tilt)
    for A in idx:
        m=[mult[a] for a in A]
        Astar=[mult[an[a]] for a in A]
        f=ft=ftail=F(0)
        for ix,u in enumerate(idx):
            v=O
            for s,j in zip(Astar,u):
                v=sm[v][s[j]]
            if v==O:
                f+=W[ix];ft+=WT[ix]
                if bad[ix]:ftail+=WT[ix]
        # The aligned template attains the envelope exactly.
        assert f==sum(prod(j[t] for j,t in zip(ws,sum((R[s[i]] for s in m),()))) for i in RR)/len(R)
        assert ft==sum(prod(j[t] for j,t in zip(wst,sum((R[s[i]] for s in m),()))) for i in RR)/len(R)
        assert f-1>=cut*(Ut-1-ftail)
        assert f>=U and ft>=Ut
        S+=f-1; St+=ft-1; E+=abs(f-1-U)
        for shift in (wix[rng.randrange(len(wix))],(0,)*(2*ell)):
            v=sum(prod(B[(z-b)%q] for B,z,b in
                       zip(ws,sum((R[s[i]] for s in m),()),shift)) for i in RR)/len(R)
            assert abs(v-1)<=f-1
            testcount+=1
    assert S/len(idx)==mu and St/len(idx)==mut
    assert E/len(idx)<=wp+2*max(F(0),U-cut*Ut)+2*cut*(1+Ut*tails+wpt)
    return len(idx),testcount


def blocks():
    x=Symbol("x")
    count=terms=0
    for q in (3,5,7):
        n0=8 if q==7 else 4
        n=2*n0
        fs=[p for p,e in Poly(x**n0+1,x,modulus=q).factor_list()[1]]
        for target in fs:
            assert Poly(target.as_expr().subs(x,x*x),x,modulus=q).is_irreducible
            g=Poly(x**n0+1,x,modulus=q).exquo(target)
            glue=Poly(g.as_expr().subs(x,x*x),x,modulus=q)
            d0=n0-g.degree()
            if not 0<d0<n0:continue
            d=2*d0
            # A homogeneous floor is not assumed; each scalar value may vary.
            beta=[[F(1)]+[F(rng.randrange(1,8),8) for _ in range(q-1)] for j in range(n)]
            def vec(p,m):
                D=dict(p.terms())
                return tuple(int(D.get((i,),0))%q for i in range(m))
            def ideal(f,d,m):
                return [vec(f*Poly.from_list(list(co),x,modulus=q),m)
                        for co in product(range(q),repeat=d)]
            I=ideal(glue,d,n)
            I0=ideal(g,d0,n0)
            ZA=sum(prod(B[v] for B,v in zip(beta,u)) for u in I)
            ZB=prod(sum(prod(beta[2*i+j][v] for i,v in enumerate(u)) for u in I0)
                    for j in (0,1))
            assert ZA==ZB
            for j in range(n):
                coords=[(i+j)%n for i in range(d)]
                assert len({tuple(u[i] for i in coords) for u in I})==q**d
                assert ZA<prod(sum(beta[i]) for i in coords)
            count+=1
            terms+=len(I)
    return count,terms


def hard():
    c=0
    for q in (3,5,7,11):
        total=0
        for a,b,d,e in product(range(q),repeat=4):
            total+=sum((a*r+b*s)%q==(d*r+e*s)%q==0 for r,s in product(range(q),repeat=2))
        assert F(total,q**4)==2-F(1,q*q)
        c+=1
    return c


if __name__=="__main__":
    print("PASS mixture Fourier identity/tilt / ideal blocks / hard kernel =",
          [run(q,2) for q in (3,5)],blocks(),hard())
