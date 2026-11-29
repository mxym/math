#!/usr/bin/env python3
"""Integer partition constructions around the critical alphabet scale."""
from fractions import Fraction as Q
from math import factorial

def coeff(n,q,r,H):
    # A(z)=(q-r)z+H z^2.  Compute the exact reciprocal polynomial
    # coefficient over integers; the final cardinality is qT_{n-1}-T_n.
    a=q-r
    u,v=1,a
    for k in range(2,n):
        u,v=v,a*v+H*u
    return (q-a)*v-H*u

def peak(n):
    return Q((n-1)**(n-1),n**n)

def target(D):
    return D*D/2 if D<=1 else D-Q(1,2)

eL=sum((Q(1,factorial(j)) for j in range(20)),Q(0))
eU=eL+Q(21,20*factorial(20))
profile=moderate=0
for n in (128,256,512,1024):
    p=Q(1,n-1)
    M=n**3*(peak(n)-p*(1-p)**(n-1))
    assert 1/(2*eU)-Q(2,n)<=M<=1/(2*eL)+Q(2,n)
    moderate+=1
    for c in (Q(1,8),Q(1,4),Q(2,5),Q(49,100),Q(1,2),Q(3,4),Q(3,2)):
        for t in (Q(1,4),Q(1,2),Q(3,4)):
            q=n*int(c*n)+int(t*n)
            for r in (q//n,q//n+1):
                D=n*n*(Q(r,q)-Q(1,n))
                H=int(max(D-1,0)*Q(q*q,n*n))
                assert 0<=H<=r*(q-r)
                M=n**3*(peak(n)-Q(coeff(n,q,r,H),q**n))
                tol=(10+8*abs(D)**3)/n
                assert target(D)/eU-tol<=M<=target(D)/eL+tol
                profile+=1
print(f"Integer critical lattice / sharp moderate curvature panels: {profile} / {moderate}")

one=0
for n in (512,1024,2048,4096):
    for c in (Q(1,16),Q(1,4),Q(2,5),Q(19,40),Q(49,100)):
        t=Q(3,4)-c/2
        q=n*int(c*n)+int(t*n)
        r=q//n+1
        z=r*(q-r)**(n-1)
        assert z>(r-1)*(q-r+1)**(n-1)
        z1=coeff(n,q,r,1)
        lead=(q-r)**(n-3)*((n-1)*r-q)
        assert lead>0 and z1>z
        assert abs(z1-z-lead)*q*q*(q*q-n)<=2*n*n*q**n
        one+=1
print(f"One-word second-layer perturbations beating both rounded blocks: {one}")
