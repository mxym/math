#!/usr/bin/env python3
"""Compare folded Frobenius coordinates to direct b-chain sums and gauges."""
from collections import defaultdict
from functools import reduce
from math import gcd
from random import Random


def add(dic,k,c,p):
    val=(dic.get(k,0)+c)%p
    if val:
        dic[k]=val
    else:
        dic.pop(k,None)


def compare_root(u,b):
    while all(t%b==0 for t in u):
        u=tuple(t//b for t in u)
    return u


def recode(u,p,b):
    m=reduce(gcd,u)
    v=tuple(t//m for t in u)
    c=b
    nu=0
    while c%p==0:
        c//=p
        nu+=1
    a=0
    while m%p==0:
        m//=p
        a+=1
    if c==1:
        return v,m,a%nu
    h=0
    while m%c==0:
        m//=c
        h+=1
    return v,m,a-nu*h


def direct(polys,ip,p,b):
    P={}
    S={}
    for f,cs in zip(polys,ip):
        for j,c in enumerate(cs):
            if c:
                for e,z in f.items():
                    u=tuple(t*p**j for t in e)
                    add(P,u,z*c,p)
    for u,z in P.items():
        add(S,compare_root(u,b),z,p)
    return P,S


def encoded(polys,ip,p,b):
    d=0
    t=b
    while t%p==0:
        d+=1
        t//=p
    S={}
    for f,cs in zip(polys,ip):
        for u,z in f.items():
            v,s,r=recode(u,p,b)
            for j,c in enumerate(cs):
                if c:
                    add(S,(v,s,(r+j)%d if t==1 else r+j),z*c,p)
    return S


def gauge(f,p,b):
    seq={}
    for u,z in f.items():
        h=0
        while all(t%b==0 for t in u):
            h+=1
            u=tuple(t//b for t in u)
        seq.setdefault(u,{})[h]=z
    out={}
    for u,vals in seq.items():
        r=0
        for h in range(max(vals)+1):
            r=(r+vals.get(h,0))%p
            if r:
                out[tuple(z*b**h for z in u)]=r
        assert not r
    return out


def main():
    rng=Random(31671)
    matrices=relations=recovered=0
    for p,b in ((2,2),(2,3),(2,4),(2,6),(3,3),(3,6),(3,9),(5,10),(5,12),
                (7,49),(7,210),(101,505),(3,3**18*25),(2,2**17*15)):
        for _ in range(66):
            d=rng.randrange(1,5)
            s=rng.randrange(1,4)
            L=[]
            for _ in range(d):
                f={}
                for _ in range(rng.randrange(1,8)):
                    u0=tuple(rng.randrange(8) for _ in range(s))
                    if not any(u0):
                        u0=(1,)+u0[1:]
                    u=tuple(a*p**rng.randrange(5) for a in u0)
                    u=tuple(a*b**rng.randrange(4) for a in u)
                    add(f,u,rng.randrange(p),p)
                L.append(f)
            # Generic operator tuples and an independently generated
            # telescoping f - f(t^b), which has folded column zero.
            ip=[[rng.randrange(p) for _ in range(rng.randrange(1,8))] for _ in L]
            P,D=direct(L,ip,p,b)
            assert {recode(u,p,b):z for u,z in D.items()}==encoded(L,ip,p,b)
            if not D:
                relations+=1
            t=L[0]
            telescoping=t.copy()
            for u,z in t.items():
                add(telescoping,tuple(a*b for a in u),-z,p)
            J=ip[:]
            J[0]=[0]+[0]*2+[1]
            J=J[:1]
            S,D=direct([telescoping],J,p,b)
            assert not D and not encoded([telescoping],J,p,b)
            g=gauge(S,p,b)
            assert g=={tuple(a*p**3 for a in u):z for u,z in t.items()}
            back=g.copy()
            for u,z in g.items():
                add(back,tuple(a*b for a in u),-z,p)
            assert back==S
            recovered+=1
            matrices+=1
    print("Direct-chain operator panels / zero tuples / reconstructed compact gauges:",
          matrices,relations,recovered)


if __name__=="__main__":
    main()
