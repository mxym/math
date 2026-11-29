#!/usr/bin/env python3
"""Exact rational sign brackets for the exceptional two-block example."""
from fractions import Fraction as F


def coeff5(k):
    r=k%5
    lo,hi=F(223606797749,10**11),F(223606797751,10**11)
    assert lo**2<5<hi**2
    if r==0:return F(1),F(1)
    if r in (1,4):return (lo-1)/4,(hi-1)/4
    return -(hi+1)/4,-(lo+1)/4


def theta_bounds(b,name,K=6):
    ll=uu=F(1)
    for k in range(1,K+1):
        if name in ("fifth","plus-half"):lo,hi=coeff5(k)
        else:lo=hi=F(1)
        if name in ("plus-half","half") and k%2:
            lo,hi=-hi,-lo
        z=2*b**(k*k)
        ll+=z*lo
        uu+=z*hi
    tail=2*b**((K+1)**2)/(1-b)
    assert 0<ll-tail<uu+tail
    return ll-tail,uu+tail


def diff(b):
    l,h=theta_bounds(b,"fifth")
    p,q=theta_bounds(b,"plus-half")
    u,v=theta_bounds(b*b,"half")
    s,t=theta_bounds(b*b,"zero")
    return l*u-q*t,h*v-p*s


def group_table(n):
    # Phases on each parity class differ only by 1/2. Mixed ratio
    # at (1,1) is twice the parity log ratio.
    z={(x,y):F(x+y,2)%1 for x in range(n) for y in range(n)}
    assert z[0,0]==z[1,1]==0
    assert z[0,1]==z[1,0]==F(1,2)
    return len(z)


if __name__=="__main__":
    lo,hi=diff(F(1,2))
    a,b=diff(F(1,4))
    assert hi<0<a
    assert F(1,2)*(F(1,4)-F(1,2)+F(1,6))==-F(1,24)
    print("PASS exceptional brackets:",float(lo),float(hi),float(a),float(b),
          "phase table",group_table(2))
