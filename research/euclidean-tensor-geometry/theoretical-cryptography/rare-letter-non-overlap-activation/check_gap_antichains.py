#!/usr/bin/env python3
"""Exact arithmetic tests for the antichain recurrence and the activation window."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

def val(H,B,tau):
    # Prefix sums make the nonlinear stopped tree computation O(B)
    # exact rational operations regardless of the number of gap sequences.
    P=[Q(0)]; Qpos=[Q(0)]
    v=Q(0)
    for k in range(B+1):
        if k:
            v=tau*(P[k]+Qpos[k]-Qpos[max(0,k-H)])
        P.append(P[-1]+v)
        Qpos.append(Qpos[-1]+max(0,1-v))
    return v

def enum_small(H,B,tau):
    opts=[]
    def enter(path,k):
        for g in range(1,k+1):
            nxt=path+(g,)
            if g<=H:opts.append(nxt)
            enter(nxt,k-g)
    enter((),B)
    best=Q(0)
    for bits in product((0,1),repeat=len(opts)):
        A=[u for u,b in zip(opts,bits) if b]
        if any(x!=y and x==y[:len(x)] for x in A for y in A): continue
        best=max(best,sum((tau**len(u) for u in A),Q(0)))
    return best

calls=0
for B in range(1,5):
    for H in range(1,6):
        for tau in (Q(1,6),Q(1,2),Q(7,8),Q(3,2)):
            assert enum_small(H,B,tau)==val(H,B,tau)
            calls+=1
print(f"Exhaustive antichains versus rational recurrence: {calls}")

boundary=0
for n in list(range(3,77))+[91,128,199,256,301]:
    h=(n-1)//2; tau=Q(1,h)
    for H in range(1,n-1):
        B=n-H-1
        assert val(H,B,tau)<=1
        boundary+=1
print(f"Exact finite threshold panels (all gap cuts): {boundary}")

# Verify the active normalized weight formula independently of summation.
balanced=0
for tau in (Q(1,20),Q(7,60),Q(1,3),Q(4,7),Q(1),Q(3,2)):
    a=tau.denominator//tau.numerator+1
    for B in range(0,100):
        assert max(1,val(B+1,B,tau))==(Q(1) if B<a else tau*a*(1+tau)**(B-a))
        balanced+=1

# Very fine grid at the explicitly proved right window. Bounds on the
# expected exponential are exact Taylor enclosure, not float rounding.
windows=0
for R in (40000,80000):
    tau=Q(1,R); extra=R//10000; n=2*R+extra+1
    B=(n-1)//2
    h=B-R
    x=Q(h,R)
    lo=1+x+x*x/2
    hi=lo+x**3
    exact=max(Q(1),val(B+1,B,tau))
    assert lo-Q(5,R)<=exact<=hi
    for H in (R-5,R-1,R,R+1,B,B+1,B+3):
        # Only one of these is the truly balancing half split; no
        # unbalanced cut beats its analytic limiting target by O(1/R).
        z=val(H,n-H-1,tau)
        assert z<=hi+Q(5,R)
        windows+=1
print(f"Balanced activation formulas / fine-grid right-window panels: {balanced} / {windows}")
