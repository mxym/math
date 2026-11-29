#!/usr/bin/env python3
"""Toy rational identities for known heat weights and positive small trees."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def scalar_bounds():
    point=cell=scale=0
    for x in (F(z,64) for z in range(-32,33)):
        for m in range(-20,21):
            assert m*m+2*m*x>=abs(m)*(abs(m)-1)
            if x==F(1,2) and m==-1:
                assert m*m+2*m*x==0
            point+=1
    for a in (F(j,32) for j in range(32)):
        for b in (a+F(k,32) for k in range(1,33)):
            closest=lambda u,v: min(abs(u),abs(v)) if (u>0 or v<0) else 0
            z=min(closest(a+m,b+m) for m in range(-3,3))
            assert 0<=z<=F(1,2)
            for m in (-14,-8,-5,5,8,14):
                assert closest(a+m,b+m)**2-z**2>=(abs(m)-2)**2-F(1,4)
                cell+=1
    for A,G,B in product(range(-40,41,8),repeat=3):
        alpha,gamma,b=F(2)**A,F(2)**G,F(2)**B
        s=b
        while alpha*s>1 or gamma*s*s>1:
            s/=2
        assert alpha*s<=1 and gamma*s*s<=1
        if b/s>2:
            assert alpha*s>F(1,2) or gamma*s*s>F(1,4)
        scale+=1
    return point,cell,scale


def add(u,v,q):
    return tuple((a+b)%q for a,b in zip(u,v))


def times(c,u,q):
    return tuple((c*a)%q for a in u)


def finite_contraction():
    rng=Random(412987)
    nodes=checks=0
    q=3
    for n in range(2,9):
        for _ in range(20):
            cols=tuple(tuple(rng.randrange(q) for _ in range(3)) for i in range(n))
            weights=tuple(tuple(F(rng.randrange(1,12),rng.randrange(1,12)) for _ in range(q)) for i in cols)
            zero=(0,0,0)
            def potential(I):
                S={zero}
                for i in I:
                    S={add(x,times(c,cols[i],q),q) for x in S for c in range(q)}
                return S
            def dp(I):
                nonlocal nodes
                nodes+=1
                other=tuple(i for i in range(n) if i not in I)
                H=potential(I)&potential(other)
                D=defaultdict(F)
                if len(I)==1:
                    i=I[0]
                    for c in range(q):
                        u=times(c,cols[i],q)
                        if u in H:
                            D[u]+=weights[i][c]
                    return D
                k=len(I)//2
                V,W=dp(I[:k]),dp(I[k:])
                for u,vu in V.items():
                    for v,wv in W.items():
                        s=add(u,v,q)
                        if s in H:
                            D[s]+=vu*wv
                return D
            got=dp(tuple(range(n)))[zero]
            true=F(0)
            for rs in product(range(q),repeat=n):
                s=zero
                z=F(1)
                for i,r in enumerate(rs):
                    s=add(s,times(r,cols[i],q),q)
                    z*=weights[i][r]
                if s==zero:
                    true+=z
            assert got==true and got>0
            checks+=1
    return checks,nodes


if __name__=="__main__":
    print("PASS normalized wrapped-shift and tail-scaling checks:",scalar_bounds())
    print("PASS positive supplied-interface identities:",finite_contraction())
