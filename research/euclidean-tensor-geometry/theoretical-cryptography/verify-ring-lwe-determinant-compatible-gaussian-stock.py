#!/usr/bin/env python3
"""Exact checks of the joined Gaussian-stock certificate on synthetic matrices."""
from fractions import Fraction as F
from itertools import product
from math import prod
import random


def transpose(A):
    return list(map(list,zip(*A)))


def mul(A,B):
    return [[sum(a*b for a,b in zip(u,v)) for v in zip(*B)] for u in A]


def inner(u,M,v):
    return sum(x*M[i][j]*y for i,x in enumerate(u) for j,y in enumerate(v))


def gs(B,M):
    C=[]
    lengths=[]
    for b in transpose(B):
        w=list(b)
        for c,a in zip(C,lengths):
            k=F(inner(c,M,b),a)
            w=[x-k*y for x,y in zip(w,c)]
        k=inner(w,M,w)
        assert k>0
        C.append(w)
        lengths.append(k)
    return lengths


def diagonal(n, f=1):
    return [[F(f)*int(i==j) for j in range(n)] for i in range(n)]


def triangular_and_metric():
    rng=random.Random(990147)
    checks=0
    for n in range(1,8):
        for D in (1,2,4,6,12):
            for _ in range(10):
                B=[[F(rng.randint(-3,3)) if i<j else
                    F(rng.randint(1,7)) if i==j else F(0)
                    for j in range(n)] for i in range(n)]
                hs=[rng.choice([x for x in range(1,D+1) if D%x==0]) for _ in range(n)]
                T=[[F(rng.randint(0,hs[i]-1),D) if i<j else
                    F(hs[i], D) if i==j else F(0)
                    for j in range(n)] for i in range(n)]
                I=diagonal(n)
                H=mul(B,T)
                assert gs(H,I)==[b*F(h,D)**2 for b,h in zip(gs(B,I),hs)]
                # An unequal metric P^T P plus a ridge dominated by I/c.
                P=[[F(rng.randint(-3,3)) for _ in range(n)] for _ in range(n)]
                W=mul(transpose(P),P)
                c=F(rng.randint(1,7))
                f=F(1,c*(6+n*n*9))
                S=[[(f*(W[i][j]+(i==j))) for j in range(n)] for i in range(n)]
                old,new=gs(H,I),gs(H,S)
                assert all(c*v<=u for u,v in zip(old,new))
                checks+=n
    return checks


def correction_fixtures():
    grid=range(-3,4)
    checks, batches=0,0
    for a,b,c,d in [(2,3,1,1),(3,1,-2,2),(2,4,3,-1),(1,5,-1,4)]:
        # Finite positive analog of triangular scalar masses; the uniform
        # denominator cap for each stage is selected by enumeration.
        tabs=[]
        for y in grid:
            wy=F(1,2**(b*y*y))
            table={x:F(1,2**(a*(x-c*y-d)**2)) for x in grid}
            tabs.append((y,wy,table))
        Zy=sum(w for _,w,_ in tabs)
        maxZ=max(sum(tab.values()) for _,_,tab in tabs)
        mass=sum(w*sum(tab.values()) for _,w,tab in tabs)
        corrected=F(0)
        for y,wy,tab in tabs:
            Zx=sum(tab.values())
            for x,wx in tab.items():
                proposed=(wy/Zy)*(wx/Zx)
                a_prob=Zx/maxZ
                assert 0<a_prob<=1
                W=proposed*a_prob
                assert W==wy*wx/(Zy*maxZ)
                assert W/(mass/(Zy*maxZ))==wy*wx/mass
                corrected+=W
                checks+=1
        assert corrected==mass/(Zy*maxZ)
        batches+=1
    return checks,batches


def ceil_log2_nominal(n):
    return n.bit_length()


def padding():
    count=0
    for n in range(2,401):
        b=max(2,ceil_log2_nominal(n))
        N=b*((n+b-1)//b)
        U=(2*b)**((N+b-2)//(b-1))
        assert N%b==0 and 0<=N-n<b and n<=N<=2*n
        # Powers clear exponents; determinant scale and extra-length factor.
        assert (2*U)**N <= (4*U*U)**n
        # Twice-reverted length coefficient <= 6U^2, from the worst
        # approximation ratio at N-n extra dimensions.
        assert (2*U)**N * (8*U*U)**(N-n) <= (6*U*U)**N
        count+=1
    return count


def qary_test():
    # Cyclotomic |discriminant|=M^n/product p^(n/(p-1)).
    cases=0
    for M,primes in [(5,(5,)),(15,(3,5)),(105,(3,5,7)),(210,(2,3,5,7)),
                     (1155,(3,5,7,11)),(24,(2,3)),(32,(2,))]:
        n=M
        for p in primes:
            n=n//p*(p-1)
        Delta=M**n//prod(p**(n//(p-1)) for p in primes)
        CM2=prod(F(2*(p-1),p) for p in primes)
        if M==105:
            assert CM2>2 and n**n<16**n*Delta
        for q in (2,3,4,25):
            for g in (1,q):
                for NJ in (1,q,q*q):
                    # Pure n-th powers, no floating roots.
                    ok=(g*g*n)**n <= (16*q*q)**n*NJ*NJ*Delta
                    if n**n<=16**n*Delta and g<=q:
                        assert ok
                    if ok:
                        L=12
                        # Baseline^2/max GS^2 >= L/2 in n-th powers.
                        rho=(8*q*q*L)**n *NJ*NJ*Delta
                        assert rho >= F(L,2)**n*(g*g*n)**n
                    cases+=1
    return cases


if __name__=='__main__':
    print("PASS upper triangular basis identities and metric inequalities:", triangular_and_metric())
    print("PASS finite positive correction identities:", correction_fixtures())
    print("PASS rank padding inequalities:", padding())
    print("PASS exact containment/determinant joint checks:", qary_test())
