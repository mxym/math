#!/usr/bin/env python3
"""Exact synthetic midpoint/triangular checks and small Poisson fixtures."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod
import mpmath as mp
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

rng=Random(350271)


def energy(z,a,mu,y):
    n=len(z)
    return sum(a[i]*(z[i]-y[i]+sum(mu[i][j]*z[j] for j in range(i+1,n)))**2
               for i in range(n))


def nearest(a,mu,y,parity=None):
    n=len(y); out=[]
    def rec(z):
        i=n-len(z)-1
        if i<0:
            out.append((energy(z,a,mu,y),z))
            return
        center=y[i]-sum(mu[i][j]*z[j-i-1] for j in range(i+1,n))
        lim=2**((i+2)//2)+1
        if parity is None:
            q=center.__floor__()
            zs=range(q-lim,q+lim+2)
        else:
            q=((center-parity[i])/2).__floor__()
            zs=(2*t+parity[i] for t in range(q-lim,q+lim+2))
        for x in zs:
            rec((x,)+z)
    rec(())
    return min(out)


def parity_fixtures():
    got=0
    for d in (1,2,3):
        for _ in range(10):
            a=[F(2)**rng.randrange(-1,4)]
            for i in range(1,d):
                a.append(a[-1]*rng.choice([F(1,2),F(1),F(2),F(4)]))
            y=[F(rng.randrange(-5,6),7) for j in range(d)]
            mu=[[F(rng.randrange(-3,4),8) for j in range(d)] for i in range(d)]
            pool=list(product(range(-5,6),repeat=d))
            es={z:energy(z,a,mu,y) for z in pool}
            m,z=nearest(a,mu,y)
            assert m==min(es.values())
            for par in product(range(2),repeat=d):
                v,x=nearest(a,mu,y,par)
                es1={z:w for z,w in es.items() if tuple(t%2 for t in z)==par}
                assert v==min(es1.values())
                for z,w in es1.items():
                    wbar=energy(tuple((u+v)//2 for u,v in zip(z,x)),a,mu,y)
                    dist=energy(tuple(u-v for u,v in zip(z,x)),a,mu,(0,)*d)
                    assert wbar==(w+v)/2-dist/4
                    assert dist<=4*(max(v,w)-m)
                    got+=1
    # Target with enormous minimum, but comparable parity ties all preserved.
    a=[F(1),F(2),F(10)**80]
    y=[F(1,3),F(2,7),F(1,2)]
    mu=[[F(0),F(1,4),F(-1,3)],[0,F(0),F(1,5)],[0,0,0]]
    m,z=nearest(a,mu,y)
    base=a[-1]/4
    assert m>=base and m<base+2
    assert all(energy(t,a,mu,y)>m+10 for t in ((0,0,-1),(0,0,2)))
    for h in (0,1):
        v,w=nearest(a,mu,y,(0,0,h))
        assert 0<=v-m<10 and v>=base
    return got


def images():
    count=0
    for q in (4,6,9):
        for _ in range(8):
            z=[(rng.randrange(-9,10),rng.randrange(-9,10)) for i in range(3)]
            C={tuple(sum(w*m[j] for w,m in zip(coeff,z))%q for j in range(2))
               for coeff in product(range(q),repeat=3)}
            H=hermite_normal_form(Matrix([[q,0]+[u[0] for u in z],
                                          [0,q]+[u[1] for u in z]]))
            assert q*q//abs(int(H.det()))==len(C)
            code={(int(H[0,0]*i+H[0,1]*j)%q,int(H[1,0]*i+H[1,1]*j)%q)
                  for i,j in product(range(q),repeat=2)}
            assert C==code
            count+=1
    return count


def poisson():
    count=0
    for B,xi in product((18,39,51),map(mp.mpf,("-0.48","0","0.21","0.5","7.9"))):
        a=1/mp.mpf(B)
        lhs=mp.fsum(mp.exp(-mp.pi**2*a*(z-xi)**2) for z in range(-140,141))
        rhs=(1+2*mp.fsum(mp.exp(-h*h/a)*mp.cos(2*mp.pi*h*xi) for h in range(1,8)))/mp.sqrt(mp.pi*a)
        assert abs(lhs-rhs)<mp.mpf("1e-54")
        assert abs(lhs*mp.sqrt(mp.pi*a)-1)<=4*mp.exp(-B)
        count+=1
    return count


if __name__=="__main__":
    mp.mp.dps=65
    print("PASS rational parity/midpoint, composite-grid lift, Poisson =",
          parity_fixtures(),images(),poisson())
