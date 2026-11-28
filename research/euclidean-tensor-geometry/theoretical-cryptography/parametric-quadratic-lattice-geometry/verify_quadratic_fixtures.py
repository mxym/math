#!/usr/bin/env python3
"""Exact weighted-parity and Euclidean rational-denominator fixtures."""
from fractions import Fraction as Q
from itertools import product


def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def add(a,b,k):
    return tuple(x+k*y for x,y in zip(a,b))


def metric_parity():
    branches=lead_cases=0
    for t in range(5,101):
        k=(t+1)//2
        v=t-2*k
        assert v==-(t%2)
        mu=Q(v,2)
        assert -Q(1,2)<=mu<=Q(1,2)
        assert (v*v+t)-(2*v)**2//4==t
        # A short vector with second coefficient not zero must have
        # second coefficient +/-1 to compete with the reduced second axis.
        norm2=lambda a,b:(2*a+v*b)**2+t*b*b
        assert norm2(1,0)==4 and norm2(0,1)==t+(t%2)
        assert min(norm2(a,b) for a,b in product(range(-4,5),range(-2,3)) if b)==t+(t%2)
        branches+=1

        a,b,c=(t,1,0),(2*t,0,1),(1,0,0)
        b1=add(b,a,-2)
        a1=add(a,c,-t)
        b2=add(b1,a1,2)
        assert abs(det(a,b,c))==abs(det(a1,b1,c))==abs(det(a1,b2,c))==1
        assert (a1,b2,c)==((0,1,0),(0,0,1),(1,0,0))
        # Metric diag(1,t,1): a,b initially have equal integral leading
        # degree along row one. The intermediate b1 is half-integral,
        # and after the two same-parity cancellations all axes separate.
        assert a[0]==t and b[0]==2*t and b1[0]==0 and b1[1]!=0
        lead_cases+=1
    return branches,lead_cases


def circle_test():
    panels=sites=targets=0
    for t in range(1,86):
        U,V,W=t*t+1,t*t+2,t*t
        Delta=U*V-W*W
        a,b=Q(V*(U-W),2*Delta),Q(U*(V-W),2*Delta)
        N=lambda x,y:U*x*x+2*W*x*y+V*y*y
        assert 2*(U*a+W*b)==U and 2*(W*a+V*b)==V
        R=N(a,b)
        assert R==Q(3*(t*t+1)*(t*t+2),4*(3*t*t+2))
        for m,n in product(range(-6,7),repeat=2):
            lhs=N(m-a,n-b)-R
            rhs=(U-W)*m*(m-1)+(V-W)*n*(n-1)+W*(m+n)*(m+n-1)
            assert lhs==rhs and rhs>=0
            sites+=1
        for p in range(13):
            for q in range(13-p):
                x,y=Q(p,12),Q(q,12)
                v=(N(x,y),N(x-1,y),N(x,y-1))
                assert (1-x-y)*v[0]+x*v[1]+y*v[2]==R-N(x-a,y-b)
                assert min(v)<=R
                targets+=1
        panels+=1

    # At the denominator root, considered in the variable z=t^2,
    # the numerator is nonzero. No polynomial piece can agree infinitely.
    root=-Q(2,3)
    assert 3*root+2==0 and 3*(root+1)*(root+2)!=0
    return panels,sites,targets


if __name__=="__main__":
    print("weighted half-degree and primitive-leading cancellation panels:",*metric_parity())
    print("exact Euclidean radius panels, site separations, barycentric bounds:",*circle_test())
