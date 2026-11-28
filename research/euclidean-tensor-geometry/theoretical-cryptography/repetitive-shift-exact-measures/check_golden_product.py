#!/usr/bin/env python3
"""Direct gap checks at interleaved golden-tail reset depths."""

from fractions import Fraction as F
from math import isqrt


def ladder(a):
    p,q,u,v=0,1,1,0
    out=[(p,q)]
    for z in [a]+[1]*35:
        p,q,u,v=z*p+u,z*q+v,p,q
        out.append((p,q))
    return out


def extrema(p,q,n):
    x=sorted(j*p%q for j in range(n))
    assert len(set(x))==n and x[0]==0
    g=[b-a for a,b in zip(x,x[1:]+[q])]
    return min(g),max(g)


def even_before(x):
    return 2*((x-1)//2)


def even_after(x):
    return 2*(x//2+1)


def check():
    out=[ladder(i) for i in (1,3)]
    ps=[a[-1][0] for a in out]
    qs=[a[-1][1] for a in out]
    scale=10**12
    sqrt5=F(isqrt(5*scale*scale),scale)
    phi=(1+sqrt5)/2
    phase=sqrt5/phi
    D=phi**3/sqrt5
    b0=1/sqrt5
    assert 1<phase<phi
    M=[D**2/phase,D**2*phase/phi]
    b=[b0**2*phi/phase,b0**2*phase]
    maximizer=max(M)
    minimizer=min(b)
    assert maximizer < D**2 and minimizer > b0**2
    peak_checks=trough_checks=0
    for k in (15,17,19,21,23):
        U,V,W=out[0][k][1],out[1][k-1][1],out[0][k+1][1]
        assert U<V<W
        assert abs(F(V,U)-phase)<F(1,1000)
        for j,depth in enumerate((U,V)):
            n=even_before(depth)
            _,M1=extrema(ps[0],qs[0],n)
            _,M2=extrema(ps[1],qs[1],n)
            assert abs(F(n*n*M1*M2,qs[0]*qs[1])-M[j])<F(2,100)
            peak_checks+=1
            n=even_after(depth)
            m1,_=extrema(ps[0],qs[0],n)
            m2,_=extrema(ps[1],qs[1],n)
            assert abs(F(n*n*m1*m2,qs[0]*qs[1])-b[j])<F(2,1000)
            trough_checks+=1
    print("strict shift phases / direct even-depth peaks / direct even-depth troughs:",
          5,peak_checks,trough_checks)


if __name__=="__main__":
    check()
