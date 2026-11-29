#!/usr/bin/env python3
"""Finite checks of the entropy-profile proof for fully supplied toy laws."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
from random import Random

rand=Random(841291)
DELTA=F(2,3)


def setup(q,n):
    R=list(product(range(q),repeat=n))
    O=(0,)*n
    def minus(a,b):
        return tuple((x-y)%q for x,y in zip(a,b))
    def mul(a,b):
        return tuple(sum(a[i]*b[(j-i)%n]*(1 if i<=j else -1)
                         for i in range(n))%q for j in range(n))
    I={a:frozenset(mul(a,b) for b in R) for a in R}
    V={I[a] for a in R}
    for a in R:
        h=defaultdict(int)
        for b in R:
            h[mul(a,b)]+=1
        assert set(h)==I[a] and set(h.values())=={len(R)//len(I[a])}
    return R,O,minus,mul,I,V


def scenario(q,n):
    R,O,minus,mul,I,V=setup(q,n)
    Z=list(product(R,R))
    proper=[J for J in V if len(J)<len(R)]
    M=len(R)
    for _ in range(3):
        wd=[[rand.randint(1,25) if rand.random()<.12 else rand.randint(1,3)
             for i in range(q)] for j in range(2*n)]
        W={}
        for x in Z:
            w=1
            for j,a in enumerate(x[0]+x[1]):
                w*=wd[j][a]
            W[x]=w
        den=sum(W.values())
        r={};s={};m={}
        TI={}
        for J in proper:
            cls={a:min(minus(a,b) for b in J) for a in R}
            sums=defaultdict(int)
            for x,w in W.items():
                sums[cls[x[0]],cls[x[1]]]+=w
            TI[J]={x:F(M//len(J)*sums[cls[x[0]],cls[x[1]]],den) for x in Z}
        for x,w in W.items():
            own=F(M*w,den)
            assert own==TI[frozenset({O})][x]
            good=all(J==frozenset({O}) or TI[J][x]<=DELTA for J in proper)
            (r if good and own<DELTA else
             s if good and own>1/DELTA else m)[x]=w
        rmas=F(sum(r.values()),den)
        L2=F(0);contam=0.; highgap=0.
        obs={x:0 for x in Z}
        for b in R:
            Q=defaultdict(int);lo=defaultdict(int);hi=defaultdict(int);mid=defaultdict(int)
            h={x:minus(x[1],mul(b,x[0])) for x in Z}
            for x in Z:
                z=h[x]; Q[z]+=W[x]
                lo[z]+=r.get(x,0); hi[z]+=s.get(x,0); mid[z]+=m.get(x,0)
            assert sum(hi[z]>0 for z in R)<=M*DELTA
            for x in Z:
                obs[x]+=Q[h[x]]
            L2+=sum((F(M*lo[z],den)-rmas)**2 for z in R)/(M*M)
            for z in R:
                if lo[z]:
                    contam+=float(F(lo[z],den*M))*log(Q[z]/lo[z])
            for x,w in s.items():
                highgap+=float(F(w,den*M))*log(Q[h[x]]/w)
        assert L2<=len(proper)*DELTA
        assert highgap>=-1e-13
        assert highgap <= float(DELTA*(1+len(proper)*DELTA)) + 1e-13
        assert contam>=-1e-13
        assert contam <= (float(F(sum(m.values()),den))+
                          2*sqrt(float(DELTA+sqrt(float(L2*DELTA)))))+1e-13
        for x in Z:
            if all(J==frozenset({O}) or TI[J][x]<=DELTA for J in proper):
                assert F(obs[x],den)<=F(M*W[x],den)+1+len(proper)*DELTA
    return len(Z)*len(R)*3


def correction():
    # Strict distinction between mixing conditional masses before and after h.
    p=(F(1,10),F(2,5),F(9,10))
    h=lambda x:float(x)*log(float(x))
    v=sum(map(h,p))/len(p)-h(sum(p)/len(p))
    assert .125<v<.126
    rng=Random(4356)
    num=0
    for _ in range(40):
        # An exact score-grid convolution agrees with independent enumeration;
        # rounding changes stop-loss by at most the sum of rounding errors.
        vals=[F(rng.randint(1,43),13) for _ in range(4)]
        weights=[F(i,10) for i in range(1,5)]
        nx=rng.randint(2,5)
        cut=F(rng.randint(10,100),10)
        rounded=[round(7*x) for x in vals]
        conv={0:F(1)}
        for j in range(nx):
            t=defaultdict(F)
            for a,w in zip(rounded,weights):
                for b,v in conv.items():
                    t[a+b]+=w*v
            conv=dict(t)
        via=sum(w*max(F(0),cut-F(a,7)) for a,w in conv.items())
        raw=F(0);discrete=F(0)
        for idx in product(range(len(vals)),repeat=nx):
            w=F(1)
            for i in idx:
                w*=weights[i]
            raw+=w*max(F(0),cut-sum(vals[i] for i in idx))
            discrete+=w*max(F(0),cut-F(sum(rounded[i] for i in idx),7))
        assert via==discrete and abs(via-raw)<=F(nx,14)
        num+=1
    return num


if __name__=="__main__":
    counts=sum(scenario(q,n) for q,n in [(3,1),(5,1),(9,1),(3,2),(5,2)])
    print(f"PASS conditional fiber comparisons={counts}; score convolutions={correction()}")
