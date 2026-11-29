#!/usr/bin/env python3
"""Exact finite checks for an algebraic ideal chart and metric-field note."""
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial


def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def ideal_actions():
    # theta=sqrt(5)=2*w-1, w^2=w+1. On O_K the integral centralizer
    # contains w, whereas on the smaller equation order it does not.
    t1=((-1,2),(2,1))
    t2=((0,5),(1,0))
    w1=((1+t1[0][0],t1[0][1]), (t1[1][0],1+t1[1][1]))
    w1=tuple(tuple(x//2 for x in row) for row in w1)
    assert w1==((0,1),(1,1))
    assert ((F(1,2),F(5,2)),(F(1,2),F(1,2))) != w1
    count=0
    for a,b,c,d in product(range(-6,7),repeat=4):
        x=((a,b),(c,d))
        assert (mm(x,t1)==mm(t1,x))==(c==b and d==a+b)
        assert (mm(x,t2)==mm(t2,x))==(b==5*c and d==a)
        count+=2
    # The cyclic vectors (v,theta v) and the trace dual pairing.
    for u,v in product(range(-9,10),repeat=2):
        if u==v==0:
            continue
        assert u*(2*u+v)-v*(-u+2*v) != 0
        assert u*u-5*v*v != 0
        count+=2
    e=((1,0),(0,1))
    pair=tuple(tuple(trace(mm(x,y)) for y in (e,w1)) for x in (e,w1))
    assert pair==((2,1),(1,3))
    assert mm(pair,((F(3,5),F(-1,5)),(F(-1,5),F(2,5))))==e
    return count


def involutions():
    adjs = (((1,0),(0,1)),((1,0),(0,-1)))
    results=[]
    for b in (2, -1):
        g=((2,0),(0,2*b))  # T in 1,theta with theta^2=b
        ok=[]
        for j in adjs:
            h=mm(g,j)
            if h[0][0]>0 and h[0][0]*h[1][1]-h[1][0]*h[0][1]>0:
                ok.append(j)
        assert len(ok)==1
        results+=ok
    assert tuple(results)==adjs
    return len(results)


def trace_field():
    checked = 0
    for n in range(2,8):
        for r in range(1,n//2+1):
            c=tuple(i^1 if i<2*r else i for i in range(n))
            count=0
            for g in permutations(range(n)):
                if tuple(g[c[i]] for i in range(n))==tuple(c[g[i]] for i in range(n)):
                    count+=1
                checked+=1
            assert count == 2**r*factorial(r)*factorial(n-2*r)
    vals=[]
    x=(1,2,4,8)
    for a,b in product(range(4),repeat=2):
        if not a<b:
            continue
        norm=sum(t*t for t in x)-(x[a]-x[b])**2
        vals.append(norm)
    assert len(vals)==len(set(vals))==6
    return checked, len(vals)


def quartic():
    f=(-1,-1,0,0,1)
    reductions={
        2: ((1,1,0,0,1),),
        7: ((-3,1),(-2,2,3,1)),
        17: ((2,1),(5,1),(5,-7,1)),
    }
    count=0
    def reduce_mod(a,p):
        return tuple(x%p for x in a)
    def pmul(a,b,p):
        r=[0]*(len(a)+len(b)-1)
        for i,j in product(range(len(a)),range(len(b))):
            r[i+j]=(r[i+j]+a[i]*b[j])%p
        return tuple(r)
    def pdiv(a,b,p):
        a=list(a)
        for k in range(len(a)-len(b),-1,-1):
            u=a[k+len(b)-1]
            for j,v in enumerate(b):
                a[k+j]=(a[k+j]-u*v)%p
        return not any(a)
    for p,pr in reductions.items():
        val=(1,)
        assert len(pr)==len(set(pr))
        for r in pr:
            d=len(r)-1
            for k in range(1,d//2+1):
                for b in product(range(p),repeat=k):
                    assert not pdiv(r,b+(1,),p)
                    count+=1
            val=pmul(val,r,p)
        assert val==reduce_mod(f,p)
    return count


if __name__=="__main__":
    print("PASS centralizers / involutions / conjugacy / modular factors:",
          ideal_actions(), involutions(), trace_field(), quartic())
