"""Independently compare a bridge strip with real-quadratic norm orbit enumeration."""
from itertools import product
from math import isqrt

def sign(a,b):
    if not a:
        return (b>0)-(b<0)
    if not b or (a>0)==(b>0):
        return (a>0)-(a<0)
    larger = a*a > 2*b*b
    return (1 if a>0 else -1) if larger else (1 if b>0 else -1)

def slab(t,x1,x2,y):
    a = t*y+x1
    b = t*t*x1+x2
    return sign(a+1,b)>=0 and sign(1-a,-b)>=0

T = 5000
direct = set()
for t in range(1,T+1):
    base = isqrt(2*t*t)
    for x1,x2 in product((-1,1),(-1,0,1)):
        for y in range(-x1*base-5,-x1*base+6):
            if slab(t,x1,x2,y):
                direct.add((t,x1,x2,y))

# |w|<=4/t and |bar w|<=4/t+2sqrt(2)t; hence 0<|N(w)|<=28.
# A normalized seed has 1<=|w|<3+2sqrt(2), |bar w|<=28, so both coefficients are <=20.
seed = []
for u,v in product(range(-20,21),repeat=2):
    if not 0 < abs(u*u-2*v*v) <= 28:
        continue
    a,b = (u,v) if sign(u,v)>0 else (-u,-v)
    if sign(a-1,b)>=0 and sign(3-a,2-b)>0:
        seed.append((u,v))

via = set()
for u,v in seed:
    # For a true match |w|<=4 so j>=0, and |w|>=1/(4+3T).
    for j in range((6*(4+3*T)).bit_length()+1):
        t,x1=abs(v),(1 if v>0 else -1)
        if 1<=t<=T:
            for x2 in (-1,0,1):
                if slab(t,x1,x2,u):
                    via.add((t,x1,x2,u))
        u,v = 3*u-4*v, -2*u+3*v
assert direct==via

s,t = 1,0
for j in range(100):
    s,t = 3*s+4*t,2*s+3*t
    assert slab(t,1,0,-s)
    # (1,sqrt(2),0) P(t) = (1+sqrt(2)t^2,sqrt(2),t), the stable eigenvalue is 3-2sqrt(2).
    U=((3,-4,0),(-2,3,0),(0,0,2))
    P=((1,0,t),(t*t,1,0),(0,0,1))
    left=tuple((U[0][i],U[1][i]) for i in range(3))
    right=((3,-2),(-2*2,3),(0,0))  # (3-2theta)(1,theta,0)
    assert left==right and sign(3,-2)>0 and sign(-2,2)>0
    assert tuple((P[0][i],P[1][i]) for i in range(3))==((1,t*t),(0,1),(t,0))
    assert t>0 and P[0][0]*P[1][1]*P[2][2]-P[0][1]*P[1][0]*P[2][2]==1

def trace_denominators(D,a,b,limit):
    s,t=1,0
    ans=set()
    while True:
        s,t = a*s+D*b*t,b*s+a*t
        if t>limit:
            return ans
        assert s*s-D*t*t==1
        ans.add(t)

A=trace_denominators(2,3,2,10**200)
B=trace_denominators(3,2,1,10**200)
both=sorted(A&B)
print("bridge bound, normalized norm orbits, matched strip quadruples, large support panels:",T,len(seed),len(via),100)
print("two-field sample trace counts and sample overlap:",len(A),len(B),len(both))
