#!/usr/bin/env python3
"""Exact small-instance checks of the balanced public-lift mathematics.

This is not a discrepancy optimizer, a Gaussian sampler, or a numerical
cryptographic test.  All examples are finite algebraic fixtures.
"""
from fractions import Fraction as F
from itertools import product


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def tr(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in tr(b)] for row in a]


def scal(a,c):
    return [[c*x for x in row] for row in a]


def add(a,b,c=1):
    return [[x+c*y for x,y in zip(u,v)] for u,v in zip(a,b)]


def inverse(a):
    n=len(a)
    A=[list(map(F,row))+id_row for row,id_row in zip(a,eye(n))]
    for i in range(n):
        pivot=next(j for j in range(i,n) if A[j][i])
        A[i],A[pivot]=A[pivot],A[i]
        z=A[i][i]
        A[i]=[x/z for x in A[i]]
        for j in range(n):
            if j!=i:
                c=A[j][i]
                A[j]=[x-c*y for x,y in zip(A[j],A[i])]
    return [row[n:] for row in A]


def is_pd(a):
    A=[list(map(F,row)) for row in a]
    n=len(A)
    for i in range(n):
        if A[i][i]<=0:
            return False
        for j in range(i+1,n):
            c=A[j][i]/A[i][i]
            for k in range(i+1,n):
                A[j][k]-=c*A[i][k]
    return True


def signed_cyclic(a):
    n=len(a)
    return [[a[(i-j)%n]*(-1 if i<j else 1) for j in range(n)]
            for i in range(n)]


def center(a,q):
    return tuple((x+q//2)%q-q//2 for x in a)


def frob(a):
    return sum(x*x for row in a for x in row)


def trace(a):
    return sum(row[i] for i,row in enumerate(a))


def applied(a,x):
    return [sum(y*z for y,z in zip(row,x)) for row in a]


def sq(x):
    return sum(y*y for y in x)


def exact_lift_checks():
    lifts,grid,identity=0,0,0
    for n,q in [(2,3),(4,3),(2,5),(4,2)]:
        for a in product(range(q),repeat=n):
            A=signed_cyclic(a)
            c=center(a,q)
            assert frob(signed_cyclic(c)) == n*sq(c)
            choices=[(0,) if x==0 else (x-q,x) for x in a]
            for a0 in product(*choices):
                T=signed_cyclic(a0)
                # Centered-column bound persists for non-ring lifts.
                U=[[x+q*((i+2*j+1)%3-1) for j,x in enumerate(row)]
                   for i,row in enumerate(T)]
                assert frob(U)>=n*sq(c)
                assert all((x-y)%q==0 for r,s in zip(U,A) for x,y in zip(r,s))
                for x in ((1,)*n,tuple(range(n))):
                    assert [z%q for z in applied(T,x)]==[z%q for z in applied(A,x)]
                    assert [z%q for z in applied(U,x)]==[z%q for z in applied(A,x)]
                    grid+=1
                cov=mul(T,tr(T))
                assert trace(cov)==n*sq(a0)
                assert cov==mul(tr(T),T) # normal real multiplication
                # An exact rational, loose padding completion.
                tgt=F(1+frob(T))
                pad=add(scal(eye(n),tgt),cov,-1)
                assert is_pd(pad)
                assert add(pad,cov)==scal(eye(n),tgt)
                identity+=1
                lifts+=1
    return (lifts,grid,identity)


def projections():
    bases=[
        [[1,F(1,3),-1]],
        [[1,F(1,4),1],[0,1,0]],
        [[1,F(1,2),0,-1], [0,0,1,0]],
        [[1,F(2,7),0,-1,0],[-1,0,1,0,0],[0,0,0,0,1]],
        [[1,1,1,1],[1,-1,0,0],[0,0,1,-1]],
        [[1,0],[0,1]],
    ]
    count=0
    for B in bases:
        B=[list(map(F,row)) for row in B]
        n=len(B[0])
        P=add(eye(n),mul(mul(tr(B),inverse(mul(B,tr(B)))),B),-1)
        assert P==tr(P) and P==mul(P,P) and trace(P)==n-len(B)
        expect=[[F(0) for _ in range(n)] for _ in range(n)]
        for eps in product((-1,1),repeat=n):
            inc=applied(P,eps)
            assert sq(inc)<=n
            assert applied(B,inc)==[0]*len(B)
            expect=add(expect,[[x*y for y in inc] for x in inc],F(1,2**n))
            count+=1
        assert expect==P
    return count


def fixture():
    a=(0,0,0,1,1,1,1,1)
    a1=(0,0,0,-2,1,1,1,1)
    assert tuple(x%3 for x in a1)==a
    A=signed_cyclic(a)
    B=signed_cyclic(a1)
    v=(-2,-2,-2,-2,-2,-2,-2,-1)
    assert sq(applied(A,v))>16*sq(v)
    assert is_pd(add(scal(eye(8),F(49,4)),mul(B,tr(B)),-1))
    assert frob(B)>frob(A) # the smaller operator norm need not minimize F
    return True


def main():
    print("PASS exact lift/grid/covariance, fair-sign projections, strict norm gap:",
          exact_lift_checks(), projections(), fixture())


if __name__ == "__main__":
    main()
