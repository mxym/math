#!/usr/bin/env python3
"""Independent closed-domain replay for the 43/80 relaxed 6-D third-turn audit."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt

S=10**9  # exact downward rounding units

def require(b,s):
    if not b:
        raise ArithmeticError(s)

@lru_cache(None)
def cos_lower(x):
    # x is the fraction of 60 degrees. Use cos(u)=1-2 sin(u/2)^2,
    # upper-bound the argument by pi<=355/113, and upper-bound sin at
    # that point by its degree-nine alternating Taylor polynomial.
    require(0 <= x <= 1, ("fraction", x))
    if x==1: return S//2
    z=Q(355,678)*x
    h=z-z**3/6+z**5/120-z**7/5040+z**9/362880
    r=(S*(1-2*h*h)).__floor__()
    require(r>0, ("positive cosine", x))
    return r

@lru_cache(None)
def sqrt_lower(x):
    return isqrt(S*S*x.numerator//x.denominator)

def halves(w):
    p,q=w
    m=(p+q)/2
    return ((p,m),(m,q))

L=129*S**3
m=sqrt_lower(Q(74))

@lru_cache(None)
def radii(A):
    u,p,q=A
    return sqrt_lower(74+92*u[0]),sqrt_lower(166-92*u[1])

@lru_cache(None)
def viable(A):
    a,b=radii(A)
    return m*(a*cos_lower(A[1][1])+b*cos_lower(A[2][1]))<=L

def violation_bound(A,B):
    a,b=radii(A); c,d=radii(B)
    def ang(x,y):
        # Best possible opposite-sign phase distance cannot exceed this.
        return min(Q(1),x[1]+y[1],2-x[0]-y[0])
    return a*c*cos_lower(ang(A[1],B[1]))+b*d*cos_lower(ang(A[2],B[2]))>L

# These halves are all closed and may overlap at midpoints. Split all six
# dimensions independently, one at a time, rather than pair the octants.
# Do not identify the two orbit variables or discard equal boxes.
unit=(Q(0),Q(1))
todo=[((unit,)*3,(unit,)*3,0)]
nodes=depth=0
while todo:
    A,B,k=todo.pop()
    nodes+=1
    depth=max(depth,k)
    if not viable(A) or not viable(B) or violation_bound(A,B):
        continue
    require(k<66, ("unresolved box",A,B,k))
    i=k%6
    T=A+B
    for child in halves(T[i]):
        t=T[:i]+(child,)+T[i+1:]
        todo.append((t[:3],t[3:],k+1))

require(Q(277,5)**2<37*83,'radical')
t=Q(43,80); r2=Q(37,120); m2=Q(277,600)
require(m2+r2/4>t and Q(7,4)*r2>t and Q(7,5)*(r2+m2)>2*t,
        'pair and triple coarse margins')
require((Q(1,2)+Q(1,41))/(1-Q(1,41))==t,'variance transfer')
print("PASS independent closed-box replay",nodes,depth)
