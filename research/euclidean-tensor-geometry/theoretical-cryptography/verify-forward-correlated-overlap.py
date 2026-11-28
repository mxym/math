#!/usr/bin/env python3
"""Exact and numerical checks for forward-correlated-overlap.md; stdlib only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil, exp, floor, hypot, log, pi, sqrt

W = [tuple(Q(i,6) for i in row) for row in ((3,2,1),(1,3,2),(2,1,3))]
zstar = (2,3,1)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def counts(ps):
    d = {(0,0):Q(1)}
    for p in ps:
        e = defaultdict(Q)
        for (i,j), w in d.items():
            e[i+1,j] += w*p[0]
            e[i,j+1] += w*p[1]
            e[i,j] += w*p[2]
        d = e
    return d


def exact_tilts():
    c = [dot(row,zstar) for row in W]
    assert c == [Q(13,6),Q(13,6),Q(10,6)]
    Qt = [tuple(w*z/a for w,z in zip(row,zstar)) for row,a in zip(W,c)]
    assert Qt == [tuple(Q(j,13) for j in (6,6,1)), tuple(Q(j,13) for j in (2,9,2)),
                  tuple(Q(j,10) for j in (4,3,3))]
    nchecked = 0
    for n in range(1,9):
        for a in range(n+1):
            for b in range(n+1-a):
                k = n-a-b
                v = counts([W[0]]*a+[W[1]]*b+[W[2]]*k)
                tv = counts([Qt[0]]*a+[Qt[1]]*b+[Qt[2]]*k)
                for (i,j), mass in v.items():
                    assert tv[i,j] == mass*2**i*3**j/(c[0]**a*c[1]**b*c[2]**k)
                    nchecked +=1
    return Qt,nchecked


def slab_sum(scale, b, origin, width=7.):
    # Finite lattice count sums in a score slab, with a tangential normal test.
    u,v = b
    z0,z1 = origin
    span = hypot(u,v)
    P = []
    for j in range(ceil(z0-scale*width-width),floor(z0+scale*width+width)+1):
        shift = u*(j-z0)
        for k in range(ceil(z1+(-width-shift)/v),floor(z1+(width-shift)/v)+1):
            l = shift+v*(k-z1)
            x = (v*(j-z0)-u*(k-z1))/(span*scale)
            if abs(x)<=width:
                P.append(exp(-(x*x+l*l)/2))
    return sum(P)/scale


def count_slabs():
    cases = []
    for origin in ((.37,-.23),(4/7,10/13),(-2.6,55.1)):
        case = []
        irr = (1.,sqrt(2))
        expected=2*pi/hypot(*irr)
        case.append(abs(slab_sum(160,irr,origin)-expected))
        h = 2/3
        B = (2,3)
        delta = dot(B,origin)%1
        expected = sqrt(2*pi)/hypot(*B)*sum(
            exp(-h**2*(j-delta)**2/2) for j in range(-40,41)
        )
        case.append(abs(slab_sum(160,tuple(h*x for x in B),origin)-expected))
        assert max(case)<.003
        cases.append(case)
    return cases


def scalar_integral():
    total = 0
    for s,a,b in product((.125,.25,.5,.8),(.1,.6,1.5),(1.,.02,.5,2.)):
        seam=log(b/a)
        h=.001
        # Exact geometric integration on cells on each side of the seam.
        split = a*exp((1-s)*seam)/(1-s)+b*exp(-s*seam)/s
        exact = (1/s+1/(1-s))*a**s*b**(1-s)
        assert abs(split-exact)<1e-12
        # Riemann with analytic geometric sums, independent of the split integral.
        n=ceil(seam/h)
        R=a*exp((1-s)*(n-1)*h)/(1-exp(-(1-s)*h))
        R+=b*exp(-s*n*h)/(1-exp(-s*h))
        assert abs(h*R/exact-1)<1e-6
        total+=1
    return total


def gaussian_fixture(Qt):
    m = [Q(4,12),Q(5,12),Q(3,12)]
    q = [Q(8,26),Q(15,26),Q(3,26)]
    assert all((u+v)/2 == t for u,v,t in zip(Qt[0],Qt[1],q))
    assert 2**4 != 3**3  # Exact nonzero tilted mean contrast.
    ell=dot(q,[log(x) for x in zstar])
    g=lambda k: log(sum(m[y]*zstar[y]**k for y in range(3)))/k
    lo,hi=1.,10.
    assert g(lo)<ell<g(hi)
    for _ in range(65):
        mid=(lo+hi)/2
        if g(mid)<ell:lo=mid
        else:hi=mid
    s=2/(lo+hi)
    scale = hypot(log(2),log(3))
    b=[log(2)/scale,log(3)/scale,0]
    e=[b[1],-b[0],0]
    def cov(w,u,v):
        return sum(x*y*z for x,y,z in zip(w,u,v))-dot(w,u)*dot(w,v)
    t00,t01,t11 = (cov(q,u,v) for u,v in ((b,b),(b,e),(e,e)))
    p00,p01,p11 = (sum(cov(w,u,v) for w in Qt[:2])/2 for u,v in ((b,b),(b,e),(e,e)))
    delta=[a-t for a,t in zip(Qt[0],q)]
    db,de=dot(delta,b),dot(delta,e)
    assert max(abs(t00-p00-db**2),abs(t01-p01-db*de),abs(t11-p11-de**2))<1e-13
    assert t00>p00>0
    K0=t11-t01*t01/t00
    Kf=p11-p01*p01/p00
    T=de-(p01/p00)*db
    P=(db/T)**2/p00
    cf,c0=1/sqrt(2*pi*p00),1/sqrt(2*pi*t00)
    def F(C):
        K=Kf+C/(1+P*C)
        return c0**s*cf**(1-s)*(1+P*C)**(-(1-s)/2)*K0**(-s/2)*K**(-(1-s)/2)/sqrt(s/K0+(1-s)/K)
    assert abs(F(T*T)/c0-1)<1e-12
    assert F(T*T/2)/c0>1.0002
    return s, F(T*T/2)/c0


if __name__ == "__main__":
    tilted,n=exact_tilts()
    print("PASS rational tilted type entries:",n)
    print("PASS score integrals:",scalar_integral())
    print("PASS arithmetic/nonarithmetic slab checks:",count_slabs())
    print("PASS ternary convolution strict competitive Gaussian shift:",gaussian_fixture(tilted))
