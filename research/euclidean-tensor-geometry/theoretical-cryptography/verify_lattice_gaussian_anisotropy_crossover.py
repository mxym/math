#!/usr/bin/env python3
"""Finite checks for lattice-gaussian-anisotropy-crossover.md (mpmath).
The entropy calculations use a large finite truncation; the uniform
infinite-volume asymptotics and error bounds are proved in the note.
"""
from fractions import Fraction
from itertools import product
from math import ceil

import mpmath as mp


def parity_and_curvature():
    pc = 0
    # Exact rational positive-definite quadratic forms on Z^2.
    for a,b,c in ((1,0,1),(2,1,2),(4,-1,3),(1,0,5),(2,1,6),(5,2,1),(3,-1,7)):
        assert a*c-b*b > 0
        norm = lambda x,y:a*x*x+2*b*x*y+c*y*y
        grid = [(x,y) for x,y in product(range(-12,13),repeat=2) if x or y]
        lo = min(norm(x,y) for x,y in grid)
        vs = [(x,y) for x,y in grid if norm(x,y)==lo]
        ch = {(x%2,y%2) for x,y in vs}
        assert (0,0) not in ch and len(ch)*2==len(vs)
        av = Fraction(0)
        avsq = Fraction(0)
        for i,j in product(range(2),repeat=2):
            z = sum((-1)**((x*i+y*j)%2) for x,y in vs)
            av+=Fraction(z,4)
            avsq+=Fraction(z*z,4)
        assert av==0 and avsq==2*len(vs)
        pc+=1
    dc=0
    for v,w in ((1,1),(1,5),(5,1),(123,321),(10,10**20),(1,10**75)):
        k=mp.mpf(w)/(v+w)
        e=mp.mpf('1e-12')
        f=lambda x:mp.log(1-k+k*mp.exp(x))
        exact= (v+w)*mp.expm1((f(e)+f(-e))/2)
        expect=mp.mpf(v)*w/(v+w)*e*e/2
        assert abs(exact/expect-1)<mp.mpf('1e-8')
        dc+=1
    return pc,dc


def thinlaw(v,emin):
    radius=ceil(mp.sqrt(2*v*emin))+1
    coeff=[mp.exp(-mp.mpf(k*k)/(2*v)) for k in range(-radius,radius+1)]
    z=mp.fsum(coeff)
    return [x/z for x in coeff]


def entropy(p):
    return -mp.fsum(x*mp.log(x) for x in p if x)


def convolution(a,b):
    # Positive terms only; no cancellation or rationalized asymptotics here.
    out=[mp.mpf(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def entropy_replay():
    cnt=0
    sign=0
    maxerr=mp.mpf(0)
    beta=2*mp.pi**2
    norm=2*mp.pi*mp.e
    for v in (mp.mpf("2.5"),mp.mpf("3.0")):
        mass=thinlaw(v,beta*v+75)
        h1=2*entropy(mass)
        for w in (v,v+mp.mpf('.09'),2*v,32*v):
            eu=mp.exp(-beta*(w-v)/2)
            coslow=4*(1+eu)**2
            crit=mp.sqrt(coslow*(v+w)/w*2)
            for frac in (mp.mpf(".60"),mp.mpf(1),mp.mpf("1.40")):
                theta=frac*crit
                eps=theta*mp.exp(-beta*v/2)
                laws=[thinlaw(w*mp.exp(e*eps),beta*v+75) for e in (1,-1)]
                h2=sum(entropy(p) for p in laws)
                hc=sum(entropy(convolution(mass,p)) for p in laws)
                defect=(mp.exp(hc)-mp.exp(h1)-mp.exp(h2))/(norm*v*mp.exp(-beta*v))
                predicted=w/(2*(v+w))*theta**2-coslow
                err=abs(defect-predicted)
                maxerr=max(err,maxerr)
                assert err < mp.mpf(".30"), (v,w,frac,float(defect),float(predicted),float(err))
                if frac!=1:
                    assert mp.sign(defect)==mp.sign(frac-1)
                    sign+=1
                cnt+=1
    return cnt,sign,float(maxerr)


if __name__=="__main__":
    with mp.workdps(125):
        print("PASS: exact shortest-shell parities / determinant examples",parity_and_curvature())
    with mp.workdps(85):
        print("PASS: high-precision finite convolutions / decisive signs / worst illustration error",
              entropy_replay())
