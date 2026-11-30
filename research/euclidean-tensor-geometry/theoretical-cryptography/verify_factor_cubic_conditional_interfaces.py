#!/usr/bin/env python3
"""Signed interface contraction of arbitrary cubic phases with affine support."""
from collections import defaultdict
from fractions import Fraction
from math import isqrt
from itertools import combinations
from random import Random
from verify_factor_aligned_cubic_inventory import gauss, solve, span
from verify_factor_echo_quadratic_aggregation import exact_circuit, path_echo
from verify_factor_fibre_displacements import affine_coordinates
from verify_factor_signed_multi_orbit import comp, echelon, ev, fold, indices, pow2
from verify_factor_regular_echo_stress import exact_radical

if not __debug__:
    raise RuntimeError("Run without -O.")

def cw(f,S,T):
    E={}
    vals={}
    for p in f:
        a,b=p&S,p&T
        if a and b:
            if b not in vals:
                vals[b]=1<<len(vals)
            E[a]=E.get(a,0)^vals[b]
    return len(echelon(E.values()))

def raw_steer(n,f):
    T=(1<<n)-1
    S=0
    order=[]
    while T:
        b=min((1<<i for i in indices(T)),key=lambda v:(cw(f,S|v,T^v),v))
        T^=b
        S|=b
        order.append(b)
    return order

class Cut:
    def __init__(self,n,f,S,A,p):
        self.S=S
        self.T=T=((1<<n)-1)^S
        self.p=p
        self.A=A
        self.n=n
        self.cross=[(m&S,m&T) for m in f if m&S and m&T]
        self.internal=[m for m in f if m and m&S==m]
        self.ext={}
        self.Arows=[sum((a>>i&1)<<j for j,a in enumerate(A)) for i in range(p)]
        self.Tonly=[(1<<i,0) for i in indices(S)]
        self.Sonly=[(1<<i,0) for i in indices(T)]
        self.rank=cw(f,S,T)
    def section(self,e):
        if e not in self.ext:
            s=solve(self.n,self.Tonly+[(row,(e>>j)&1) for j,row in enumerate(self.Arows)])
            if s is None:
                self.ext[e]=None
            else:
                self.ext[e]=s[0],s[1],affine_coordinates(self.n,s[0],s[1])
        return self.ext[e]
    def label(self,x):
        b=set()
        for u,v in self.cross:
            if u&x==u:
                b.symmetric_difference_update([v])
        if not self.p:
            return (0,frozenset(b)),0
        e=fold(self.A,x)
        s=self.section(e)
        if s is None:
            return None
        out=comp(b,s[2])
        return (e,frozenset(out-{0})),int(0 in out)
    def gauge_rank(self):
        if not self.p:
            return self.rank
        B=0
        Simg=set(fold(self.A,x) for x in span([1<<i for i in indices(self.S)]))
        for e in Simg:
            sec=self.section(e)
            if sec is None:
                continue
            u,V=solve(self.n,self.Sonly+[(row,(e>>j)&1) for j,row in enumerate(self.Arows)])
            v,W,_=sec
            f=comp({a|b for a,b in self.cross},affine_coordinates(self.n,u^v,V+W))
            low=(1<<len(V))-1
            q=cw(f,low,((1<<(len(V)+len(W)))-1)^low)
            B+=1<<q
        return B
    def leaf(self):
        out={}
        for x in span([1<<i for i in indices(self.S)]):
            k=self.label(x)
            if k is not None:
                key,g=k
                v=1-2*(ev(self.internal,x)^g)
                old,_,_=out.get(key,(0,x,g))
                out[key]=(old+v,x,g)
        return {k:c for k,c in out.items() if c[0]}

def merge(f,P,U,V,left,right):
    e=[m for m in f if m&P.S==m and m&U.S and m&V.S]
    out={}
    for a,pu,gu in left.values():
        for b,pv,gv in right.values():
            x=pu^pv
            q=P.label(x)
            if q is None:
                continue
            k,g=q
            sign=1-2*(ev(e,x)^g^gu^gv)
            old,_,_=out.get(k,(0,x,g))
            out[k]=(old+sign*a*b,x,g)
    return {k:c for k,c in out.items() if c[0]}

def sweep(n,f,A,p,order,cap):
    full=(1<<n)-1
    U=Cut(n,f,0,A,p)
    left={(0,frozenset()):(1,0,0)}
    # The initial cut should have a zero polynomial cross row.
    assert U.label(0)==((0,frozenset()),0)
    peak=0
    width=0
    for leaf in order:
        V=Cut(n,f,leaf,A,p)
        P=Cut(n,f,U.S|V.S,A,p)
        left=merge(f-{0},P,U,V,left,V.leaf())
        if p and n<=10:
            assert len(left)<=P.gauge_rank()
        width=max(width,P.rank)
        peak=max(peak,len(left))
        if len(left)>cap:
            return None,peak,width
        U=P
    assert U.S==full and len(left)<=1
    val=next(iter(left.values()),(0,0,0))[0]
    return val*(1-2*(0 in f)),peak,width

def normalized_gauss(poly):
    used=0
    for v in poly:
        used|=v
    forms=[1<<i for i in indices(used)]
    pos={v.bit_length()-1:1<<i for i,v in enumerate(forms)}
    done={sum(pos[i] for i in indices(v)) for v in poly}
    return gauss(len(forms),lambda x:ev(done,x))*pow2(-len(forms))

def gram_squared(D,ext_rank):
    diagonal=sum(w[0]**2 for w in D.values())
    v=Fraction(diagonal)
    cache={}
    for ((e,u),(a,_,_)),((f,s),(b,_,_)) in combinations(D.items(),2):
        if e!=f:
            continue
        poly=u^s
        if poly not in cache:
            cache[poly]=normalized_gauss(poly)
        v+=2*a*b*cache[poly]
    assert v>=0
    return v*pow2(-ext_rank)

def upper_sqrt(y,prec):
    if not y:
        return Fraction(0)
    a=y.numerator<<(2*prec)
    b=y.denominator
    t=isqrt(a//b)
    return Fraction(t+(t*t*b<a),1<<prec)

def sparse_sweep(n,f,A,p,order,cap,expo):
    U=Cut(n,f,0,A,p)
    left={(0,frozenset()):(1,0,0)}
    err=Fraction(0)
    dropped=null=0
    for leaf in order:
        V=Cut(n,f,leaf,A,p)
        P=Cut(n,f,U.S|V.S,A,p)
        left=merge(f-{0},P,U,V,left,V.leaf())
        if len(left)>cap:
            keys=set(sorted(left,key=lambda k:(-abs(left[k][0]),left[k][1]))[:cap])
            lack={k:v for k,v in left.items() if k not in keys}
            rank=len(echelon(A[j] for j in indices(P.T)))
            square=gram_squared(lack,rank)*pow2(2*(expo-P.S.bit_count()))
            err+=upper_sqrt(square,n+max(0,expo)+16)
            dropped+=len(lack)
            null+=not square
            left={k:v for k,v in left.items() if k in keys}
        U=P
    val=next(iter(left.values()),(0,0,0))[0]
    return val*(1-2*(0 in f))*pow2(expo-n),err,dropped,null

def gram_null_example():
    gs={frozenset([3]):2,frozenset():-1,frozenset([1]):-1,
        frozenset([2]):-1,frozenset([1,2]):1}
    table={(0,k):(v,0,0) for k,v in gs.items()}
    assert gram_squared(table,0)==0

def small():
    rng=Random(341)
    comparisons=0
    drops=0
    for _ in range(120):
        n=rng.randrange(2,11)
        p=rng.randrange(4)
        a=[rng.randrange(1<<p) for k in range(n)]
        T=[sum(1<<i for i in q) for j in range(4) for q in combinations(range(n),j)]
        f={t for t in T if rng.randrange(3)==0}
        order=[1<<i for i in range(n)]
        rng.shuffle(order)
        truth=sum(1-2*ev(f,x) for x in range(1<<n) if not fold(a,x))
        s,peak,w=sweep(n,f,a,p,order,1<<n)
        assert truth==s
        x,err,omit,zeros=sparse_sweep(n,f,a,p,order,3,4)
        assert abs(truth*pow2(4-n)-x)<=err
        drops+=omit
        comparisons+=1
    return comparisons,drops

def exact_n9_stress():
    M=[[(8,0,5),(1,4,7),(6,2,3)],[(7,8,2),(4,6,5),(1,3,0)],
       [(0,2,4),(3,7,5),(8,1,6)]]
    n=9
    U=[('H',i) for i in range(n)]
    for j in range(6):
        U += [('T',*v) for v in M[j%3]]
        if j<5:
            U += [('H',i) for i in range(n)]
    t=6
    U += [('H',t)]
    exact=exact_circuit(n,U,t)
    assert exact.numerator==3309 and exact.denominator==8192
    N,H,f=path_echo(n,U+[('P',t)]+list(reversed(U)))
    expo=N-H//2
    val,raw_peak,raw_w=sweep(N,f,[0]*N,0,[1<<i for i in range(N)],1024)
    assert val*pow2(expo-N)==exact
    new,phase,e,h=exact_radical(N,f)
    assert new==69 and phase is not None
    order=raw_steer(new,phase)
    q,new_peak,new_w=sweep(new,phase,[0]*new,0,order,4096)
    if q is not None:
        assert q*pow2(expo+e-new)==exact
    less,err,omit,null=sparse_sweep(N,f,[0]*N,0,[1<<i for i in range(N)],64,expo)
    assert abs(exact-less)<=err
    return (N,raw_peak,raw_w,new,new_peak,new_w,q is not None), (less,err,omit,null)

def main():
    s=small()
    gram_null_example()
    v,tail=exact_n9_stress()
    print("PASS",s,"random exact cubic/affine contractions and clipped labels; raw variables/peak/feature-width and",
          "reduced variables/peak/width/complete:",v)
    print("CAP 64 raw approximation, physical certified error, dropped labels, zero-energy drops:",*tail)
if __name__=="__main__":
    main()
