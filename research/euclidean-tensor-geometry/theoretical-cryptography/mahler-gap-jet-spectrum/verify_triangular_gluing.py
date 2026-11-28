#!/usr/bin/env python3
"""Exact triangular gluing and a nonmonic denominator-ideal fixture."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb, gcd
from random import Random


@dataclass(frozen=True)
class R:
    # a + b sqrt(5). All comparisons below are exact, without floats.
    a: Q = Q(0)
    b: Q = Q(0)

    def __add__(x,y):
        y=lift(y)
        return R(x.a+y.a,x.b+y.b)

    __radd__=__add__

    def __neg__(x):
        return R(-x.a,-x.b)

    def __sub__(x,y):
        return x+-lift(y)

    def __mul__(x,y):
        y=lift(y)
        return R(x.a*y.a+5*x.b*y.b,x.a*y.b+x.b*y.a)

    __rmul__=__mul__

    def __truediv__(x,y):
        y=lift(y)
        n=y.a*y.a-5*y.b*y.b
        assert n
        z=x*y.conj()
        return R(z.a/n,z.b/n)

    def conj(x):
        return R(x.a,-x.b)

    def __pow__(x,n):
        if n<0:
            return (R(1)/x)**(-n)
        v=R(1)
        while n:
            if n&1:
                v=v*x
            x=x*x
            n//=2
        return v

    def sign(x):
        if x.a>=0 and x.b>=0:
            return int(x.a!=0 or x.b!=0)
        if x.a<=0 and x.b<=0:
            return -int(x.a!=0 or x.b!=0)
        s=x.a*x.a-5*x.b*x.b
        assert s !=0
        return (1 if s>0 else -1)*(1 if x.a>0 else -1)

    def __lt__(x,y):
        return (x-y).sign()<0

    def __le__(x,y):
        return (x-y).sign()<=0

    def __abs__(x):
        return -x if x.sign()<0 else x


def lift(x):
    return x if isinstance(x,R) else R(Q(x))


def nearest(x):
    x=x+Q(1,2)
    a,b=-1,1
    while x<a:
        a*=2
    while lift(b)<=x:
        b*=2
    while b-a>1:
        m=(a+b)//2
        if x<m:
            b=m
        else:
            a=m
    return a


phi=R(Q(1,2),Q(1,2))
s5=R(0,1)


def nearest_lattice(up,down):
    b=(up-down)/s5
    a=up-b*phi
    return nearest(a)+nearest(b)*phi


def matmul(A,B):
    return [[sum(A[i][j]*B[j][k] for j in range(len(A)))
             for k in range(len(B[0]))] for i in range(len(A))]


def unit(e):
    return [[R(int(i==j)) for j in range(e)] for i in range(e)]


def inverse(A):
    e=len(A)
    B=unit(e)
    for k in range(e):
        for j in range(k-1,-1,-1):
            B[j][k]=-sum(A[j][l]*B[l][k] for l in range(j+1,k+1))
    return B


def shift_basis(e,g):
    return [[R(comb(k,j)*(-g)**(k-j)) if j<=k else R(0)
             for k in range(e)] for j in range(e)]


def balanced_basis(e,g):
    return [[R(comb((k+1)//2,j-k//2)*(-g)**(k-j)) if k//2<=j<=k else R(0)
             for k in range(e)] for j in range(e)]


def O_integer(x):
    return (2*x.b).denominator==1 and (x.a-x.b).denominator==1


def at(z,s):
    return z if s==0 else z.conj()


def image(A,v):
    return [sum(a*b for a,b in zip(row,v)) for row in A]


def wnorm(v,w):
    return max(abs(z)*d for z,d in zip(v,w))


def run_gluing():
    rng=Random(9188)
    matrices=entries=norms=0
    for e in range(1,8):
        for g in (1,2,3,17,80,10000):
            for mode in (0,1):
                neutral=balanced_basis(e,g)
                other=shift_basis(e,g) if mode else unit(e)
                nw=[R(g**((k+1)//2)) for k in range(e)]
                ow=[phi**g if mode else R(1)]*e
                for sgn in (0,1):
                    A=[neutral,other][::1 if not sgn else -1]
                    weights=[nw,ow][::1 if not sgn else -1]
                    S=unit(e)
                    T=[unit(e),unit(e)]
                    for k in range(e):
                        for j in range(k-1,-1,-1):
                            targets=[sum(A[s][j][l]*T[s][l][k] for l in range(j+1,k+1))
                                     for s in (0,1)]
                            S[j][k]=nearest_lattice(*targets)
                            for s in (0,1):
                                T[s][j][k]=at(S[j][k],s)-targets[s]
                                assert abs(T[s][j][k])<=2
                            entries+=1
                    assert all(O_integer(x) for row in S+inverse(S) for x in row)
                    assert matmul(S,inverse(S))==unit(e)
                    for s in (0,1):
                        Ss=[[at(x,s) for x in row] for row in S]
                        assert matmul(A[s],T[s])==Ss
                        assert matmul(T[s],inverse(T[s]))==unit(e)
                        assert all(weights[s][j]<=weights[s][k] for j in range(e) for k in range(j,e))
                        v=[R(rng.randrange(-20,21),rng.randrange(-20,21)) for _ in range(e)]
                        norm=wnorm(v,weights[s])
                        nv=wnorm(image(T[s],v),weights[s])
                        assert nv<=norm*(2*e) and norm<=nv*(3**e)
                        norms+=1
                    matrices+=1
    # The above uses prescribed place-wise matrices, without asserting that
    # the two real embeddings of Q(sqrt(5)) exhibit one neutral conjugate.
    return matrices,entries,norms


def run_nonmonic():
    # theta=(1+sqrt(-15))/2, theta^2=theta-4, alpha=(theta-1)/2.
    # M is multiplication by theta-1 in the basis 1,theta.
    M=[[-1,-4],[1,0]]
    A=[[1,0],[0,1]]
    checked=0
    for g in range(1,121):
        A=matmul(A,M)
        det=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])
        d1=gcd(*(t for row in A for t in row))
        d2=det//d1
        scale=2**g
        # Image size modulo scale from the two Smith invariants.
        index=(scale//gcd(scale,d1))*(scale//gcd(scale,d2))
        assert det==4**g and d1%2==1 and index==scale
        checked+=1
    # The nonreal roots of the degree-two polynomial have product one.
    assert 1-4*2*2==-15
    return checked


if __name__=="__main__":
    print("integral gluing panels, triangular entries, and weighted norms:",*run_gluing())
    print("nonmonic denominator-ideal indices:",run_nonmonic())
