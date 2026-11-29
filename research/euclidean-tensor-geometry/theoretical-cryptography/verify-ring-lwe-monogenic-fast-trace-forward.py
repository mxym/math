#!/usr/bin/env python3
"""Exact tests of polynomial identities and finite output bookkeeping on small declared models."""
from fractions import Fraction as F
from math import prod
from random import Random
rng = Random(20261129)

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return c

def reciprocal(q,n):
    assert q[0]==1
    v=[1]
    while len(v)<n:
        h=min(n,2*len(v))
        t=conv(q,v)[:h]
        t+= [0]*(h-len(t))
        t=[(2 if i==0 else 0)-t[i] for i in range(h)]
        v=conv(v,t)[:h]
        v+= [0]*(h-len(v))
    return v

def pmod(poly,f,q):
    n=len(f)-1
    x=list(poly)+[0]*max(0,n-len(poly))
    for j in range(len(x)-1,n-1,-1):
        a=x[j]%q
        for i in range(n):
            x[i+j-n]-=a*f[i]
    return [x[i]%q for i in range(n)]

counts=[0,0,0,0]
for n in range(1,13):
    for q in range(2,22):
        for _ in range(4):
            f=[rng.randrange(-12,13) for j in range(n)]+[1]
            Q=f[::-1]
            a=[rng.randrange(q) for j in range(n)]
            s=[rng.randrange(q) for j in range(n)]
            V=reciprocal(Q,2*n-1)
            assert conv(V,Q)[:2*n-1]==[1]+[0]*(2*n-2)
            extension=conv(conv(Q,s)[:n],V)[:2*n-1]
            check=conv(a[::-1],extension)[n-1:2*n-1]
            for k in range(n):
                a_red=pmod([0]*k+a,f,q)
                value=sum(x*y for x,y in zip(a_red,s))
                assert (value-check[k])%q==0
                for b in (0,1,5):
                    G=1<<b
                    t=F(rng.randrange(-11,12),17)
                    assert int((G*(t+F(value,q)))//1)%G == int((G*(t+F(check[k]%q,q)))//1)%G
                    counts[0]+=1

def product_tree(nodes, weights):
    if len(nodes)==1:
        return [1,-nodes[0]],[weights[0]]
    m=len(nodes)//2
    q1,p1=product_tree(nodes[:m],weights[:m])
    q2,p2=product_tree(nodes[m:],weights[m:])
    return conv(q1,q2),add(conv(p1,q2),conv(p2,q1))

for n in range(1,25):
    for L in (1,6,25,80):
        nodes=[F(i,2**L)+F(-13,5) for i in range(n)]
        weights=[F(rng.randrange(-15,16),13) for i in range(n)]
        den,num=product_tree(nodes,weights)
        out=conv(num,reciprocal(den,n))[:n]
        for k in range(n):
            assert out[k]==sum(w*z**k for z,w in zip(nodes,weights))
            counts[1]+=1

# Real-root fixtures for the moment variance bound.  The coefficients have the
# covariances of product standard normals, and an integer nonzero root product
# suffices for the AM-GM inequality tested here.
for n in range(1,13):
    for _ in range(30):
        nodes=[F(rng.randrange(1,6),rng.randrange(1,6)) for unused in range(n-1)]
        nodes+=[F(rng.randrange(1,6))/prod(nodes)]
        widths=[F(rng.randrange(1,10),16) for x in nodes]
        for k in range(n):
            assert sum(w*w*x**(2*k) for x,w in zip(nodes,widths))>=n*min(widths)**2
            counts[2]+=1

for q in range(2,12):
    for n in range(1,5):
        M=q**n
        B=(M-1).bit_length()+3
        cnt=[0]*M
        for x in range(1<<B):
            value=M*x//(1<<B)
            cnt[value]+=1
        assert max(cnt)-min(cnt)<=1
        err=sum(abs(F(k,1<<B)-F(1,M)) for k in cnt)/2
        assert err<=M*F(1,1<<B)
        counts[3]+=M

print("PASS modular mean/floor, exact weighted moments, variance fixtures, dyadic digit masses:", *counts)
