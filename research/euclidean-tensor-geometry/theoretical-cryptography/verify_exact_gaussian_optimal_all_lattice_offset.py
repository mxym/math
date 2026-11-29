#!/usr/bin/env python3
"""Finite parity-contact, transverse Gaussian and positivity checks."""
from cmath import exp as cexp
from fractions import Fraction as F
from itertools import product
from math import cos, exp, isqrt, pi, sqrt

def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))
def scale(a,x):
    return tuple(a*v for v in x)
def parity(x):
    return tuple(v%2 for v in x)

def interp(G,u,v):
    return sum(x*G[i][j]*y for i,x in enumerate(u) for j,y in enumerate(v))

gramlist=(
    ((1,),),
    ((2,1),(1,2)),
    ((5,1),(1,3)),
    ((2,0),(0,11)),
    ((6,4),(4,7)),
    ((4,-1,1),(-1,6,2),(1,2,5)),
    ((3,1,0),(1,4,0),(0,0,8)),
    ((4,1,0,-1),(1,5,1,0),(0,1,5,1),(-1,0,1,6)),
)
lattice_cases=[]
invari=contact=prim=transzero=0
for G in gramlist:
    d=len(G)
    low=min(G[i][i]-sum(abs(G[i][j]) for j in range(d) if i!=j) for i in range(d))
    assert low>0
    Q=lambda x:interp(G,x,x)
    B=max(Q(x) for x in product(range(2),repeat=d))
    bound=isqrt(B//low)
    points=[x for x in product(range(-bound,bound+1),repeat=d) if Q(x)<=B]
    W={}
    for x in points:
        p=parity(x)
        if p not in W or Q(x)<Q(W[p][0]):
            W[p]=[x]
        elif Q(x)==Q(W[p][0]):
            W[p].append(x)
    assert len(W)==2**d
    R={x for rr in W.values() for x in rr if any(x)}
    rays={v for v in R if v>scale(-1,v)}
    hset={p for p in points if any(p)}
    assert len(rays)*2==len(R)
    # Every minimizing representative is primitive and has no other
    # collinear representative directions except its negative.
    frac_radii={}
    for v in rays:
        rv=Q(v)
        f={F(Q(w))-F(interp(G,w,v)**2,rv) for w in R}
        radii={x for x in f if x}
        assert all(x>0 for x in radii)
        frac_radii[v]=radii
        for u in R:
            ip=interp(G,u,v)
            w2=F(Q(u))-F(ip*ip,rv)
            if w2==0:
                assert u==v or u==scale(-1,v)
                prim+=1
            else:
                assert any(1-w2/z==0 for z in radii)
                transzero+=1

    # Identify all potential primary weighted contacts to an even lattice
    # carrier; use a separate parity minimization for each bounded residue.
    for v in rays:
        for m in range(1,5):
            base=scale(2*m,v)
            for u in points:
                j=plus(base,u)
                rhs=Q(W[parity(j)][0])
                assert Q(u)>=rhs
                if Q(u)==rhs:
                    if interp(G,u,v)**2==Q(u)*Q(v):
                        assert not any(u) or u==v or u==scale(-1,v)
                    else:
                        assert F(Q(u))-F(interp(G,u,v)**2,Q(v)) in frac_radii[v]
                    contact+=1

        # Iterate all potentially nonzero arrows from the high residual
        # set, not just contact pairs having small absolute coordinates.
        todo=[scale(k,v) for k in (-9,-7,-5,-3,3,5,7,9)]
        seen=set()
        while todo:
            j=todo.pop()
            if j in seen:
                continue
            seen.add(j)
            rj=W[parity(j)]
            mu=Q(rj[0])
            assert mu>0 and abs(interp(G,j,v))>=3*Q(v)
            two=scale(2,v)
            assert any(plus(x,two) in rj for x in rj)
            for h in hset:
                i=plus(j,h)
                ri=W[parity(i)]
                if Q(ri[0])==mu+Q(h):
                    assert interp(G,h,v)==0
                    assert all(plus(h,r) in ri for r in rj)
                    todo.append(i)
                    invari+=1
    lattice_cases.append((len(R),sum(len(w) for w in W.values())))
assert invari>0  # at least one nontrivial contact path was exercised

# Corroborate (6) using a finite Gaussian-polynomial transform and
# independent trapezoidal integration on the shifted contour.
gauss_cases=0
C=1.2
a=.72
def stable_transform(D,p):
    a0=pi/D+C/(D*D)
    return sqrt(pi/(a0*D))*exp((pi*D*C/(pi*D+C))*p*p)*(
                1+(1/(2*a0)-pi*pi*p*p/(a0*a0))/(a*a*D*D))
for D in (4.,15.,150.,4000.):
    for p in (-1.1,-a,-.3,0.,.4,a,1.2):
        exact=stable_transform(D,p)
        integral=0j
        for j in range(-800,801):
            x=j/100
            z=x/sqrt(D)-1j*p
            integral+=exp(-pi*x*x)*cexp(-C*z*z)*(1+z*z/(a*a))/100
        assert abs(integral-exact)<1e-10*max(1,abs(exact))
        if D>1000:
            expected=exp(C*p*p)*(1-p*p/(a*a))
            assert abs(exact-expected)<.01
        gauss_cases+=1

# A replay of separation for triangular directions in slow real space.
# Use an elementary boundary-zero packet; the near-extremal packet itself
# is checked in the rectangular dependency's replay.
G=((2,1),(1,2))
dirs=((1,0),(0,1),(1,-1))
r=.8
pos_count=0
def F0(x):
    # A finite analytic reflection packet with exact f(0)=0 and sup <=1.
    A=cexp(2j*pi*x*.13)-exp(-6*pi*.13)*cexp(-2j*pi*x*.13)
    B=cexp(2j*pi*x*.41)-exp(-6*pi*.41)*cexp(-2j*pi*x*.41)
    w=(1-exp(-6*pi*.13))/(1-exp(-6*pi*.41))
    return r*(A-w*B)/(1+exp(-6*pi*.13)+w*(1+exp(-6*pi*.41)))
for ix,iy in product(range(-48,49),repeat=2):
    y=(ix/20,iy/20)
    if sum(v*v for v in y)>11:
        continue
    H=1.
    for v in dirs:
        l2=interp(G,v,v)
        u=interp(G,v,y)/l2
        p2=max(0,interp(G,y,y)-l2*u*u)
        # Here every nonzero transverse projection of a minimal
        # representative has squared norm 3/2.
        gj=exp(-500*p2)*(1+p2/(1.5))
        Z=cexp(2j*pi*49.17*interp(G,v,y))*F0(u)*gj
        H+=(1-abs(Z)**2)/abs(1-Z)**2-1
    assert H>0.10
    pos_count+=1

print("PASS lattice cases",lattice_cases,"prim/contact/transverse/invariant",
      prim,contact,transzero,invari,"Gaussian/positivity",gauss_cases,pos_count)
