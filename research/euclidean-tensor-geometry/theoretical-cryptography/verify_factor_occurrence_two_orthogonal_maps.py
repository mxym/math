#!/usr/bin/env python3
"""Exact rotation, half-plane roots and the small cube classification."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O")


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg(a):
    return -a[0],-a[1]


def mul(a,b,d):
    return a[0]*b[0]+d*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def matmul(A,B):
    return [[add(mul(A[i][0],B[0][j],2),mul(A[i][1],B[1][j],2))
             for j in (0,1)] for i in (0,1)]


one,zero,sqrt2=(1,0),(0,0),(0,1)
t=(-1,1)
R=[[one,t],[neg(t),one]]
Rt=[[R[j][i] for j in (0,1)] for i in (0,1)]
K=[[one,one],[one,neg(one)]]
d=add(one,mul(t,t,2))
assert matmul(Rt,R)==[[d,zero],[zero,d]]
assert matmul(matmul(Rt,K),R)==[[zero,mul(sqrt2,d,2)],[mul(sqrt2,d,2),zero]]
assert mul(t,(1,1),2)==one
assert add(one,neg(mul(t,t,2)))==add(t,t)  # real part of the Mobius numerator

q=(F(1,2),F(1,2))  # second coordinate times i sqrt(3)
qb=(F(1,2),F(-1,2))
assert mul(q,q,-3)==neg(qb) and mul(q,qb,-3)==one
assert F(2,7)<F(1,2)


def output_monomial(y,p,qpos,y0):
    f=one
    for j in (p,qpos):
        if y>>j&1:
            f=mul(f,q if y0>>j&1 else qb,-3)
    return f


for n in range(1,4):
    N=1<<n
    edges=[(u,u|(1<<j),j) for u in range(N) for j in range(n) if not (u>>j&1)]
    symmetries=set()
    for pi in permutations(range(n)):
        for flip in range(N):
            symmetries.add(tuple(flip^sum(((x>>j)&1)<<pi[j] for j in range(n)) for x in range(N)))
    good=bad=0
    sample=None
    for sigma in permutations(range(N)):
        for a,b,j in edges:
            d=sigma[a]^sigma[b]
            if d.bit_count()>=2:
                p,r=[k for k in range(n) if d>>k&1][:2]
                fa=output_monomial(sigma[a],p,r,sigma[a])
                fb=output_monomial(sigma[b],p,r,sigma[a])
                assert add(fa,mul(qb,fb,-3))==zero
                assert sigma not in symmetries
                if sample is None:
                    sample=(sigma,a,b,j,p,r)
                bad+=1
                break
        else:
            assert sigma in symmetries
            good+=1
    assert good==len(symmetries)==(2,8,48)[n-1]
    if sample:
        sigma,a,b,j,p,r=sample
        L=100
        A=[zero,zero]
        for x in range(N):
            scale=F(1,L**(((x^a)&~(1<<j)).bit_count()))
            y=output_monomial(sigma[x],p,r,sigma[a])
            e=x>>j&1
            A[e]=add(A[e],tuple(scale*v for v in y))
        # The root is -A[0]*conj(A[1])/norm(A[1]); check its real part.
        num=neg(mul(A[0],(A[1][0],-A[1][1]),-3))
        assert A[1]!=zero and num[0]>0
    print(n,good,"cube isometries;",bad,"exact nonisometry witnesses")
print("all exact tests PASS")
