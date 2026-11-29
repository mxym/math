#!/usr/bin/env python3
"""Exact rational Klein-four example and finite fractional-quotient controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def trim(A):
    while A and A[-1]==0:A.pop()
    return A
def add(A,B,k=1):
    Z=[0]*max(len(A),len(B))
    for i,a in enumerate(A): Z[i]+=a
    for i,b in enumerate(B): Z[i]+=k*b
    return trim(Z)
def mul(A,B):
    Z=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B): Z[i+j]+=a*b
    return trim(Z)
def powp(A,n):
    Z=[1]
    for i in range(n):Z=mul(Z,A)
    return Z
def deriv(A):return [i*a for i,a in enumerate(A)][1:]
def evalp(A,t):
    z=0
    for a in reversed(A):z=z*t+a
    return z
def divide(A,B):
    Z=[0]*(len(A)-len(B)+1)
    A=list(map(F,A))
    while len(A)>=len(B):
        j=len(A)-len(B)
        Z[j]=F(A[-1])/B[-1]
        for i,b in enumerate(B): A[i+j]-=Z[j]*b
        trim(A)
    assert A==[]
    return trim(Z)
def shifted(A,j):return [0]*j+A

def symmetric(A,m):
    V=A+[0]*(2*m+1-len(A))
    assert len(V)==2*m+1 and V==V[::-1]
    L=[[2],[0,1]]
    for j in range(2,m+1): L.append(add([0]+L[j-1],L[j-2],-1))
    out=[V[m]]
    for j in range(1,m+1):out=add(out,L[j],V[m+j])
    return out

# Construct the claimed rational descended map from reciprocal
# polynomials, independently of a rational-function simplifier.
R=[-217,-34,8]
S=R[::-1]
P=symmetric(add(shifted(powp(R,4),10),powp(S,4)),9)
Q=symmetric(shifted(mul(powp(R,2),powp(S,2)),5),9)
assert len(P)==10 and len(Q)==5
s0=F(17,4)
assert evalp(Q,s0) and evalp(P,s0)==s0*evalp(Q,s0)
assert evalp(deriv(P),s0)==s0*evalp(deriv(Q),s0)
assert evalp(deriv(deriv(P)),s0)!=s0*evalp(deriv(deriv(Q)),s0)
cert=0
for sign in (-1,1):
    G=add(shifted(powp(R,2),5),powp(S,2),sign)
    U=symmetric(divide(G,[sign,1]),4)
    V=symmetric(shifted(mul(R,S),2),4)
    # Ratio (g+/-1/g)/(z+/-1/z) as a rational function of s.
    assert mul(mul(powp(U,2),Q),[2*sign,1])==mul(powp(V,2),add(P,Q,2*sign))
    assert evalp(U,s0)==evalp(V,s0)!=0
    assert evalp(P,-2*sign)==-2*sign*evalp(Q,-2*sign)
    cert+=1

# Degree-zero branch valuation vectors for the two radicals are
# independent in (Z/2)^3. At infinity their two halves both count.
b1=(1,0,1)
b2=(0,1,1)
assert len({tuple((a*x+b*y)%2 for x,y in zip(b1,b2))
            for a,b in product(range(2),repeat=2)})==4

# Finite-quotient preservation used for singular coupling: test
# all signed 2x2 matrices in small ranges and a variety of pull maps.
# Only actual generated images satisfying G=F*G N are counted.
def mv(A,v,D):
    return tuple(sum(x*y for x,y in zip(r,v))%D for r in A)

checked=working=injective=0
for D in (2,3,4):
  params=tuple(product(range(D),repeat=2))
  for a,b,c,d in product(range(-1,2),repeat=4):
    N=((a,b),(c,d))
    for F0 in (((1,0),(0,1)),((0,1),(1,0)),((0,0),(0,1)),((2,0),(0,1))):
      for g in (((1,0),(0,1)),((1,1),(0,0)),((0,1),(0,1)),((2,0),(0,1))):
        checked+=1
        def fstar(z):return mv(F0,z,D)
        def Y(u): return mv(g,u,D)
        if any(Y(u)!=fstar(Y(mv(N,u,D))) for u in params):continue
        H={Y(u) for u in params}
        assert H=={fstar(x) for x in H}
        assert all((Y(u)==(0,0))==(Y(mv(N,u,D))==(0,0)) for u in params)
        working+=1;injective+=sum(fstar(x)==(0,0) for x in H)
print("Exact rational descent squares / branch sites / finite extension degree:",cert,3,4)
print("Finite divisor-quotient tables / compatible / unique zero preimages:",checked,working,injective)
