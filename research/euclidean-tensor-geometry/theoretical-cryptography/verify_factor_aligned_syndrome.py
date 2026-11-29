#!/usr/bin/env python3
"""Exact aligned Bell Fourier terms, sign frustration, and small-bias replay."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
from verify_factor_uniform_bell_readout import (
    ZERO,E,cj,plus,mul,dots,weights,act,sign,
)
from verify_factor_product_magic_width import rr
from verify_factor_hidden_cubic_separator import Field
from verify_factor_redundant_magic_checks import comm,single,mul as pmul


def walsh(vals):
    d=len(vals)
    return [sum((1-2*dots(h,x))*y for x,y in enumerate(vals))/d for h in range(d)]


def ref(m,f,z,k):
    c,phase=0,2*k
    phase_of=(0,0,2,None)
    for j in range(m):
        u=(f>>(2*j))&3
        if not u:
            v=1
        else:
            v=next(v for v in range(3) if v^u!=3)
            phase+=phase_of[v]-phase_of[v^u]
        c|=v<<(2*j)
    return c,(phase+4*dots(z,c))%8


def chosen(rng):
    checks,nonzero,nonuniform=0,0,0
    for m in range(1,5):
        D,W=weights(m)
        for _ in range(35):
            d=rng.randrange(m+1)
            while True:
                A=[rng.randrange(1<<(2*m)) for i in range(d)]
                if rr(A)==d: break
            f=rng.choice([x for x in range(1<<(2*m)) if act(A,x)==0])
            z=rng.randrange(1<<(2*m))
            k=((f&z).bit_count()+2*rng.randrange(2))%4
            c,s=ref(m,f,z,k)
            bs=act(A,c)
            assert W[c]>0 and W[c^f]>0
            F0=[mul(mul(u,cj(D[x^f])),E[(2*k+4*dots(z,x))%8]) for x,u in enumerate(D)]
            P=[0]*(1<<d)
            N=[ZERO]*(1<<d)
            for x,w in enumerate(W):
                t=act(A,x)
                P[t]+=w
                N[t]=plus((N[t],F0[x]))
            nonuniform+=len(set(P))>1
            G=[]
            for h in range(1<<d):
                p=plus(mul(y,E[4*dots(act(A,x),h)]) for x,y in enumerate(F0))
                assert p[2]==0 and p[3]==-p[1]
                p=mul(p,E[(4*dots(h,bs)-s)%8])
                assert p[2]==0 and p[3]==-p[1] and sign(p[0],p[1])>=0
                G.append(p)
            n=mul(N[bs],E[(-s)%8])
            assert plus(G)==tuple((1<<d)*i for i in n) and sign(n[0],n[1])>=0
            if N[bs]!=ZERO:
                nonzero+=1
                assert s in (0,4) and sign(n[0],n[1])>0 and P[bs]>0
            checks+=1
    return checks,nonzero,nonuniform


def mermin():
    gs=[(0,7,0),(6,7,2),(5,7,2)]
    H=[(x|(3<<(3+2*i)),z,k) for i,(x,z,k) in enumerate(gs)]
    O=(0,((1<<9)-1)^7,0)
    assert all(not comm(h,O) for h in H)
    G=[(0,0,0)]
    for h in H: G += [pmul(h,p) for p in G]
    assert all(single(9,h,0,0)==(0,0) for h in G[1:])
    qs=[single(9,pmul(O,h),0,0) for h in G]
    assert qs==[(4,0),(0,-1),(0,-1),(0,0),(0,-1),(0,0),(0,0),(0,1)]
    assert not any(all(sgn==0 or sgn==(-1)**dots(y,h)
                       for h,(x,z) in enumerate(qs) for sgn in (sign(x,z),))
                   for y in range(8))
    vals=[tuple(sum(((-1)**dots(b,h))*q[i] for h,q in enumerate(qs))
                for i in (0,1)) for b in range(8)]
    assert set(vals)=={(4,-2),(4,2)}  # normalized denominator is 32
    assert all(sign(a,b)>0 for a,b in vals)


def small_bias(d):
    Fld=Field(6)
    def tr(x):
        a=0
        for _ in range(6):
            a^=x
            x=Fld.mul(x,x)
        assert a in (0,1)
        return a
    ts=[tr(x) for x in range(64)]
    samples=[]
    for t in range(64):
        for u in range(64):
            y,v=0,u
            for j in range(d):
                y|=ts[v]<<j
                v=Fld.mul(v,t)
            samples.append(y)
    bias=max(abs(sum((-1)**dots(h,b) for b in samples))/F(len(samples))
             for h in range(1,1<<d))
    assert bias<=F(d-1,64)
    return samples,bias


def majority(k,x):
    return sum((2*(i>k//2)-1)*comb(k,i)*((1+x)/2)**i*((1-x)/2)**(k-i)
               for i in range(k+1))


def check_estimate(d=6):
    S,eps=small_bias(d)
    for orient in (1,-1):
        for typ in range(2):
            base=[orient*(F(1,3)*(1-2*(b==0)) if not typ
                          else F(1,2)*((-1)**((b&1)*(b>>1&1))))
                  for b in range(1<<d)]
            c=walsh(base)
            tau=F(1,24)
            large=[(h,v) for h,v in enumerate(c) if abs(v)>=tau]
            V=[sum(v*((-1)**dots(h,b)) for h,v in large) for b in range(1<<d)]
            if not typ: assert V[0]*base[0]<0
            C=[sign(q.numerator,0)*orient for q in base]
            X=[v*s for v,s in zip(V,C)]
            av=sum(X)/len(X)
            est=sum(X[b] for b in S)/len(S)
            assert abs(est-av)<=eps*sum(map(abs,walsh(X)))
            assert est*orient>0
            for v in set(base):
                assert abs(majority(99,v)-sign(v.numerator,0))<F(1,30)


def main():
    a,b,c=chosen(Random(252))
    mermin()
    check_estimate()
    print(f"PASS {a} exact alignments ({b} nonzero; {c} nonuniform), "
          "tagged Mermin phase obstruction, deterministic small-bias replay")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
