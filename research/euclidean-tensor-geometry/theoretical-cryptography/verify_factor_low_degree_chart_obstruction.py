#!/usr/bin/env python3
"""Exact checks for the Gowers obstruction to decoded phase-chart descriptions."""
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def pfull(k):
    p=F(1)
    for i in range(k):
        p*=1-F(1,1<<(k-i))
    return p

def rank(rs):
    pivots={}
    for u in rs:
        while u:
            i=u.bit_length()-1
            if i not in pivots:
                pivots[i]=u
                break
            u^=pivots[i]
    return len(pivots)

def cubes(rs):
    a=[0]
    for s in rs:
        a += [z^s for z in a]
    return a

def k_derivative():
    for k in range(1,5):
        full=0
        mask=(1<<k)-1
        for j in range(1<<(k*k)):
            H=[(j>>(r*k))&mask for r in range(k)]
            d=int(rank(H)==k)
            c=cubes(H)
            if k<4:
                assert all((c.count(mask^x)&1)==d for x in range(1<<k))
            else:
                assert (c.count(mask)&1)==d
                assert (c.count(mask^5)&1)==d
            full+=d
        assert F(full,1<<(k*k))==pfull(k)
        assert F(1,4)<pfull(k)<=F(1,2)
    print('PASS all direction matrices through 4x4 and determinant probabilities')

def f(k,m,x):
    z=(1<<k)-1
    return sum(int((x>>(j*k))&z==z) for j in range(m))&1

def ev(Q,x):
    return sum((v&x)==v for v in Q)&1

def correlations():
    r=Random(358)
    t=0
    for k,m in ((2,1),(2,3),(3,2),(4,2),(5,2)):
        n=k*m
        for _ in range(40):
            mon=[j for j in range(1<<n) if j.bit_count()<k]
            d=r.sample(mon,min(len(mon),r.randrange(1,80)))
            ans=F(sum(1-2*(f(k,m,x)^ev(d,x)) for x in range(1<<n)),1<<n)
            base=(1-2*pfull(k))**m
            assert abs(ans)**(1<<k)<=base
            t+=1
    print('PASS',t,'low-degree phase correlations against independent monomial blocks')

def charts():
    r=Random(358456)
    for kk,mm in ((3,2),(5,2)):
        n=kk*mm
        for _ in range(70):
            d=r.randrange(n+1)
            rows=r.sample(range(n),d)
            other=[i for i in range(n) if i not in rows]
            mon=[v for v in range(1<<d) if v.bit_count()<=2]
            fo=[r.sample(mon,min(5,len(mon))) for i in other]
            q=r.sample(mon,min(8,len(mon)))
            p=r.sample(mon,min(6,len(mon)))
            num=0
            for x in range(1<<d):
                if ev(q,x):
                    continue
                z=sum((x>>i&1)<<j for i,j in enumerate(rows))|sum(ev(a,x)<<j for a,j in zip(fo,other))
                num+=1-2*(ev(p,x)^f(kk,mm,z))
            ov2=F(num*num,1<<(n+d))
            assert ov2**(1<<kk)<=(1-2*pfull(kk))**mm
    print('PASS 140 flat chart support/phase checks over several physical scales')

def gate_check():
    for k in range(2,10):
        K=list(range(k,2*k-1))
        G=[(0,1,K[0])]+[(K[i-1],i+1,K[i]) for i in range(1,k-1)]
        def toff(x,a,b,t):
            return x^((1<<t) if x>>a&1 and x>>b&1 else 0)
        phase=[]
        for x in range(1<<k):
            u=x
            for V in G:
                u=toff(u,*V)
            sign=1-2*(u>>K[-1]&1)
            phase.append(sign)
            for V in reversed(G):
                u=toff(u,*V)
            assert u==x and sign==1-2*f(k,1,x)
        assert F(sum(phase[x]*phase[x^1] for x in range(1<<k)),1<<k)==1-F(4,1<<k)
    m=1<<20;k=(m.bit_length()-1)//2
    assert m//(1<<(k+1))==512 and 3**2<k
    print('PASS exact reversible phase preparation and physical X readout; example exponent',512)

if __name__=='__main__':
    k_derivative()
    correlations()
    charts()
    gate_check()
