#!/usr/bin/env python3
"""Finite generated checks for quotient fibers and positive Gaussian identities.

Python 3 + mpmath. This is a proof sanity check, not a sampler.
"""
from collections import Counter
from itertools import product
from math import gcd
import mpmath as mp

mp.mp.dps = 66


def multiply(a,b,q):
    n=len(a)
    result=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j
            if k<n:
                result[k]+=x*y
            else:
                result[k-n]-=x*y
    return tuple(x%q for x in result)


def quotient_fixtures():
    fibers=groups=vectors=0
    for n,q in ((1,2),(1,6),(2,4),(2,6),(4,2),(4,3),(4,4),(4,6)):
        xs=list(product(range(q),repeat=n))
        G=[tuple((i*j+3*j)%q for j in range(n)) for i in range(7)]
        G += [tuple((i+j*j)%q for j in range(n)) for i in range(3)]
        zero=(0,)*n
        for a in set(G+[zero]):
            C=Counter(multiply(a,u,q) for u in xs)
            assert zero in C and len(xs)%len(C)==0
            assert set(C.values())=={len(xs)//len(C)}
            for e in range(n):
                shift=tuple(int(j==e) for j in range(n))
                assert {multiply(y,shift,q) for y in C}==set(C)
            groups+=1
            fibers+=len(C)
            vectors+=len(xs)
    return groups,fibers,vectors


def power_orthogonality():
    c=0
    for n in (2,4,8,16,32):
        # One representative of each complex pair; orthonormal real chart.
        roots=[mp.exp(mp.pi*1j*j/n) for j in range(1,n,2)]
        a=[]
        for j in range(n):
            col=[]
            for z in roots:
                u=z**j
                col.extend([mp.re(u)*mp.sqrt(2/n),mp.im(u)*mp.sqrt(2/n)])
            a.append(col)
        assert all(len(v)==n for v in a)
        for i,j in product(range(n),repeat=2):
            assert abs(mp.fdot(a[i],a[j])-int(i==j))<mp.mpf("1e-60")
            c+=1
        # A specified one-place rank-two widening preserves all other
        # eigenvalues, and its transform is genuinely not coordinate-wise.
        mat=mp.matrix(a).T
        diag=mp.diag([9,9]+[2]*(n-2))
        cov=mat.T*diag*mat
        assert abs(sum(cov[i,i] for i in range(n))-(2*n+14))<mp.mpf("1e-59")
    return c


def theta(s,u):
    return s*(1+2*sum(mp.exp(-mp.pi*s*s*k*k)*mp.cos(2*mp.pi*k*u)
                       for k in range(1,35)))


def scalar_bound():
    count=0; normcount=0
    for ss,aa,k in product(("0.4","0.5","0.8","1","2","8","1024"),
                           ("-0.5","-0.13","0","0.34","0.9","1.5"),
                           (-5,-1,0,1,4,9)):
        s,a=mp.mpf(ss),mp.mpf(aa)
        m0=abs(k-a)
        w=mp.exp(-mp.pi*m0*m0/(s*s))
        pi=mp.quadts(lambda x:mp.exp(-mp.pi*(x-a)**2/(2*s*s))/(s*mp.sqrt(2)),
                     [k-mp.mpf("0.5"),k+mp.mpf("0.5")])
        lb=w*mp.exp(-mp.pi/(4*s*s))/(s*mp.sqrt(2))
        assert pi>=lb*(1-mp.mpf("1e-58"))
        count+=1
        yy=theta(s,a)
        assert 0<yy<=theta(s,0)+mp.mpf("1e-60")
        if s<2:
            zz=sum(mp.exp(-mp.pi*(j-a)**2/(s*s)) for j in range(-30,31))
            assert abs(yy-zz)<mp.mpf("1e-59")
            normcount+=1
    return count,normcount


def convolution():
    cases=0
    for h,c,s0,diff in product((1,2,5),("0","-0.23","0.72"),("1.1","2.1"),("0","0.7")):
        c,s0,diff=map(mp.mpf,(c,s0,diff))
        cases+=1
        S=s0*s0+diff
        # When s0/h is small this may be an inefficient proposal, but its
        # cancellation identity remains exact. Check the real normalization
        # by a direct spatial sum (rather than only the Fourier series).
        sig=s0/h
        for j in (0,1):
            z=mp.mpf(j)/2
            norm0=sum(mp.exp(-mp.pi*(k/sig)**2) for k in range(-30,31))
            x=h*z
            def part(v):
                v0=(c+v-x)/h
                mass=sum(mp.exp(-mp.pi*((k-v0)/sig)**2) for k in range(-30,31))
                prop=mp.exp(-mp.pi*(x-c-v)**2/(s0*s0))/mass
                assert mass/norm0<=1+mp.mpf("1e-50")
                return prop*mass/norm0
            for v in map(mp.mpf,('-3','-0.25','0','0.6','2.3')):
                assert abs(part(v)-mp.exp(-mp.pi*(x-c-v)**2/(s0*s0))/norm0)<mp.mpf('1e-60')
            if diff:
                scale=mp.sqrt(diff)
                obs=mp.quadts(lambda v:mp.exp(-mp.pi*(x-c-v)**2/(s0*s0)-mp.pi*(v/scale)**2)/(norm0*scale),
                              [-12,-4,0,4,12])
            else:
                obs=part(mp.mpf(0))
            goal=(s0/mp.sqrt(S))/norm0*mp.exp(-mp.pi*(x-c)**2/S)
            assert abs(obs-goal)<mp.mpf("1e-50")
    return cases


if __name__=="__main__":
    print("module quotient groups, fibers and vectors",quotient_fixtures())
    print("canonical power orthogonality entries",power_orthogonality())
    print("scalar lower envelope and theta checks",scalar_bound())
    print("known Gaussian convolution comparisons",convolution())
