#!/usr/bin/env python3
"""Finite rational checks for theta sectors and the level-two algebra.
Does not approximate an observation, or verify a classical complex embedding theorem.
"""
from fractions import Fraction as F
from itertools import permutations, product
import random

def transpose(a):
    return list(map(list,zip(*a)))

def matmul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in transpose(b)] for r in a]

def bilinear(a,b,Q):
    return sum(x*q*y for i,x in enumerate(a) for q,y in zip(Q[i],b))

def theta_automorphy():
    rng=random.Random(90731)
    out=0
    for n,q in product(range(1,6),range(2,10)):
        for _ in range(40):
            A=[[rng.randint(-3,3) for j in range(n)] for i in range(n)]
            Q=matmul(A,transpose(A))
            for i in range(n):
                Q[i][i]+=1
            k=[rng.randint(-9,9) for i in range(n)]
            m=[rng.randint(-3,3) for i in range(n)]
            K=[x+q*y for x,y in zip(k,m)]
            assert all(x%q==y%q for x,y in zip(k,K))
            assert bilinear(k,k,Q)+2*q*bilinear(k,m,Q)==(
                bilinear(K,K,Q)-q*q*bilinear(m,m,Q))
            u=[[int(i==j) if i>=j else rng.randint(-2,2)
                for j in range(n)] for i in range(n)]
            Q1=matmul(matmul(u,Q),transpose(u))
            uk=matmul(transpose(u),[[x] for x in k])
            uk=[x for x, in uk]
            assert bilinear(k,k,Q1)==bilinear(uk,uk,Q)
            out+=1
    # One-dimensional character orthogonality is an exact cyclic identity.
    # Tensoring it over coordinates gives the alias selection in (5).
    for q in range(2,29):
        for d in range(q):
            c=[0]*q
            for h in range(q):
                c[(d*h)%q]+=1
            assert sum(c)==q
            assert all(c[i]==c[(i-d)%q] for i in range(q))
            if d==0:
                assert c==[q]+[0]*(q-1)
    return out

def hadamard(v):
    v=list(v)
    n=len(v)
    s=1
    while s<n:
        for j in range(0,n,2*s):
            for i in range(j,j+s):
                x,y=v[i],v[i+s]
                v[i],v[i+s]=x+y,x-y
        s*=2
    return v

def binary_factor_rows():
    # For a Boolean label permutation, support only in one scalar
    # Fourier factor forces a signed singleton row.
    good=0
    preserves_marked_single_factor=0
    for p in permutations(range(8)):
        rows=[]
        for bit in (1,2,4):
            f=hadamard([1-2*bool(s&bit) for s in p])
            assert f[0]==0 and sum(x*x for x in f)==64
            sup=[i for i,x in enumerate(f) if x]
            if sup in ([1],[2],[4]):
                i,=sup
                assert abs(f[i])==8
                rows.append(i)
            if bit==4 and sup==[4]:
                preserves_marked_single_factor+=1
        if len(rows)==3:
            assert sorted(rows)==[1,2,4]
            good+=1
    assert good==48
    assert preserves_marked_single_factor==1152
    return good,preserves_marked_single_factor

def semidirect(p,q):
    v,s=p
    w,t=q
    return tuple(x+s*y for x,y in zip(v,w)),s*t

def conjugacy_split():
    # Conjugation of (v,s) by translations gives v+(1-s)g.
    rows=0
    for d in range(1,6):
        for s in (-1,1):
            v=tuple(range(d))
            g=[(j,)+(0,)*(d-1) for j in range(-7,8)]
            conj=set()
            for w in g:
                y=semidirect(semidirect((w,1),(v,s)),(tuple(-a for a in w),1))
                assert y==(tuple(x+(1-s)*z for x,z in zip(v,w)),s)
                conj.add(y)
                rows+=1
            assert len(conj)==(1 if s==1 else len(g))
    return rows

def stationary_orbit_kernel():
    # Two known label laws; states 0/1 and 2/3 are two sign orbits.
    p=(F(1,3),F(1,3),F(1,6),F(1,6))
    p1=(F(1,6),F(1,6),F(1,3),F(1,3))
    def push(mu,K):
        return tuple(sum(mu[i]*K[i][j] for i in range(4)) for j in range(4))
    checked=0
    wrong=0
    m=tuple((a+b)/2 for a,b in zip(p,p1))
    for a,b,c,d in product((F(0),F(1,2),F(1)),repeat=4):
        # Support implements orbit interchange, regardless of balance.
        K=((0,0,a,1-a),(0,0,b,1-b),(c,1-c,0,0),(d,1-d,0,0))
        stays=push(m,K)==m
        assert stays==(a+b==1 and c+d==1)
        assert stays==(push(p,K)==p1 and push(p1,K)==p)
        checked+=stays
        wrong+=not stays
    assert checked==9 and wrong==72
    return checked,wrong

def scalar_ratios():
    # At x=0, a positive-rational nome gives positive even/odd sums
    # with certified geometric tails. These are checks, not a
    # replacement for strict heat convolution in the proof.
    ratios=[]
    for b in map(lambda d:F(1,d),(2,3,4,5,6)):
        R=7
        ev=sum(b**(z*z) for z in range(-R,R+1) if z%2==0)
        od=sum(b**(z*z) for z in range(-R,R+1) if z%2)
        err=2*b**((R+1)**2)/(1-b**(2*R+3))
        ratios.append((od/(ev+err),(od+err)/ev))
    assert all(v0[0]>v1[1] for v0,v1 in zip(ratios,ratios[1:]))
    return len(ratios)

if __name__=="__main__":
    print("PASS exact theta shifts and affine metric identities:",theta_automorphy())
    print("PASS among all 40320 binary permutations, singleton rows:",*binary_factor_rows())
    print("PASS deck conjugacy identities:",semidirect.__name__,conjugacy_split())
    print("PASS stationary vs biased orbit kernels:",*stationary_orbit_kernel())
    print("PASS scalar ratio intervals:",scalar_ratios())
