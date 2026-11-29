#!/usr/bin/env python3
"""Two-atom exact transport chart, with variable labelled masses."""
from fractions import Fraction as Q
from random import Random

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))
def cost(X,p,proj=None):
    out=[]
    for a in range(2):
        for b in range(2,4):
            z=diff(X[a],X[b])
            out.append((sum(map(abs,z)) if proj is None else abs(dot(z,proj)))**p)
    return out
def plans(a,b):
    return [(t,a-t,b-t,1-a-b+t) for t in (max(0,a+b-1),min(a,b))]
def choice(c,a,b):
    A=plans(a,b)
    return min(range(len(A)),key=lambda i:dot(c,A[i]))
def opt(c,a,b):
    A=plans(a,b)
    return min(dot(c,G) for G in A)
def avg(pts,coe):
    return [tuple(sum(t*x[i][j] for t,x in zip(coe,pts)) for j in range(2)) for i in range(4)]
def pairgeo(X):
    return [c for a in range(2) for b in range(2,4)
              for c in diff(X[a],X[b])+tuple(dot(diff(X[a],X[b]),v) for v in dirs)]
def signs(geom):
    return all(not (min(q)<0<max(q)) for q in zip(*(pairgeo(x) for x in geom)))

dirs=((1,0),(0,1),(1,1))
masspanels=certs=compat=0
rng=Random(912731)
for _ in range(80):
    A=(Q(rng.randrange(-30,-14)),Q(rng.randrange(-30,-14)))
    B=(Q(rng.randrange(14,30)),Q(rng.randrange(14,30)))
    Z0=[A,B,A,B]
    Z1=[tuple(t+Q(rng.randrange(-3,4),5) for t in a) for a in (A,B)]
    Z1=Z1+Z1
    Z2=[tuple(t+Q(rng.randrange(1,4),7) for t in a) for a in (A,B,A,B)]
    geom=(Z0,Z1,Z2)
    assert signs(geom)
    weights=((Q(rng.randrange(1,6),20),)*2,(Q(2,20),Q(7,20)))
    # Both weight vertices lie in a<=b and a+b<=1. On this chart
    # both basic 2x2 transportation vertices vary linearly.
    lam=[Q(2,5),Q(3,5)]
    kap=[Q(1,5),Q(1,4),Q(11,20)]
    X=avg(geom,kap)
    w=tuple(sum(t*a[j] for a,t in zip(weights,lam)) for j in range(2))
    for p in (1,2,3):
        cc=[cost(X,p,v) for v in dirs]
        bets=[choice(c,*w) for c in cc]
        def f(wl,g):
            return sum(dot(cost(g,p,v),plans(*wl)[b]) for v,b in zip(dirs,bets))
        S=sum(opt(c,*w) for c in cc)
        assert f(w,X)==S
        grid=[[f(wl,g) for g in geom] for wl in weights]
        s=sum(lam[l]*kap[i]**p*grid[l][i] for l in range(2) for i in range(3))
        assert S>=s
        P=[]
        ratio=Q(0)
        for l,wl in enumerate(weights):
            inds=[i for i,fli in enumerate(grid[l]) if not fli]
            X0=avg([geom[i] for i in inds],[Q(1,len(inds))]*len(inds)) if inds else X
            plan=plans(*wl)[choice(cost(X0,p),*wl)]
            P.append(plan)
            for i,g in enumerate(geom):
                v=dot(cost(g,p),plan)
                if i in inds:
                    assert v==0
                    compat+=1
                else:
                    ratio=max(ratio,v/grid[l][i])
                certs+=1
        G=tuple(sum(t*p0[i] for t,p0 in zip(lam,P)) for i in range(4))
        assert opt(cost(X,p),*w)<=dot(cost(X,p),G)<=3**(p-1)*ratio*s
        masspanels+=1
print(f"Atomic transport charts / extreme costs / common-plan zero checks: {masspanels} / {certs} / {compat}")
