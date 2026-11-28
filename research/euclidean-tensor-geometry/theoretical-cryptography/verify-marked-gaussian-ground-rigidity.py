#!/usr/bin/env python3
"""Exact finite marked ground-energy and splitting checks. No inputs."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, isqrt
from random import Random

rng=Random(108681)


def det(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *prod_int(A[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def prod_int(ls):
    result=1
    for x in ls:
        result*=x
    return result


def inner(A,x,y):
    return sum(A[i][j]*x[i]*y[j] for i in range(len(x)) for j in range(len(y)))


def plus(x,y,mods):
    return tuple((a+b)%m for a,b,m in zip(x,y,mods))


def qtable(A,mods):
    # For the fixed, synthetic positive definite fixtures only.
    d=len(mods)
    rooms=list(product(*(range(n) for n in mods)))
    base=lambda r:tuple(a if a<=m//2 else a-m for a,m in zip(r,mods))
    bound=max(inner(A,base(r),base(r)) for r in rooms)
    eigen_lower=F(det(A),sum(A[i][i] for i in range(d))**(d-1))
    R=isqrt(int(bound/eigen_lower))
    D,B={},{}
    for x in product(range(-R,R+1),repeat=d):
        z=inner(A,x,x)
        if z>bound:
            continue
        r=tuple(a%m for a,m in zip(x,mods))
        if r not in D or z<D[r]:
            D[r],B[r]=z,[x]
        elif z==D[r]:
            B[r].append(x)
    assert len(D)==len(rooms)
    return D,B


def selected_tests(A,mods):
    d=len(mods)
    D,B=qtable(A,mods)
    S={r:B[r][0] for r,z in D.items() if D[plus(r,r,mods)]==4*z}
    assert all(len(B[r])==1 for r in S)
    # GCD of maximal minors is the index of the generated sublattice.
    g=0
    for vv in combinations(list(S.values()),d):
        g=gcd(g,det(vv))
        if g==1:
            break
    assert g==1
    for r,x in S.items():
        for s,y in S.items():
            assert 2*inner(A,x,y)==D[plus(r,s,mods)]-D[r]-D[s]
    return D,len(S),len(S)**2


def matrix_product(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(ar,bc)) for bc in zip(*B)) for ar in A)


def shape_checks():
    single,pair=0,0
    for mods in ((4,4),(5,5),(4,8),(4,4,4),(5,5,5),(4,8,4)):
        d=len(mods)
        for _ in range(6):
            A=[[0]*d for _ in range(d)]
            for i in range(d):
                for j in range(i):
                    A[i][j]=A[j][i]=rng.randrange(-2,3)
            for i in range(d):
                A[i][i]=rng.randrange(2,6)+sum(abs(x) for x in A[i])
            D,x,y=selected_tests(A,mods)
            single+=x;pair+=y
    return single,pair


def marked_shear_and_splitting():
    counter=0
    for q in (4,5,6,7):
        A=((2,0),(0,3))
        S=((1,q),(0,1))
        B=matrix_product(tuple(zip(*S)),matrix_product(A,S))
        assert A!=B
        D,B1=qtable(A,(q,q))
        E,B2=qtable(B,(q,q))
        assert D==E
        for r,p in D.items():
            assert p==D[r[0],0]+D[0,r[1]]
            if D[plus(r,r,(q,q))]==4*p:
                assert len(B1[r])==len(B2[r])==1
                x=B2[r][0]
                assert (x[0]+q*x[1],x[1])==B1[r][0]
                counter += 1
        C=((2,1),(1,3))
        F0,_=qtable(C,(q,q))
        assert any(p!=F0[r[0],0]+F0[0,r[1]] for r,p in F0.items())
    return counter


if __name__=="__main__":
    s,g=shape_checks()
    print("PASS exact selected lifts, full lattice spans and Gram pair rows:",s,g)
    print("PASS selected marked shear and nontrivial energy splitting rows:",marked_shear_and_splitting())
