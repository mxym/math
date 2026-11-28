#!/usr/bin/env python3
"""Exact two-place integral jet shear and neutral obstruction."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb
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


def floor_lattice(up,down):
    b=(up-down)/s5
    a=up-b*phi
    return nearest(a)+nearest(b)*phi


def mul(a,b,e):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(e)]


def inv_unit(a,e):
    assert a[0]==R(1)
    b=[R(1)]
    for k in range(1,e):
        b.append(-sum(a[j]*b[k-j] for j in range(1,k+1)))
    return b


def O_integer(x):
    return (2*x.b).denominator==1 and (x.a-x.b).denominator==1


def at(z,s):
    return z if s==0 else z.conj()


def run():
    rng=Random(1332)
    shears=layers=jets=balanced=0
    for exp in (1,2,3):
        for positive in (False,True):
            alpha=at(phi**exp,0 if positive else 1)
            expanding=0 if positive else 1
            for g in list(range(1,35))+[60,125]:
                weights=[max(R(1),abs(at(alpha,s))**g) for s in (0,1)]
                u=phi**((-1 if positive else 1)*(exp*g//2))
                assert O_integer(u) and O_integer(R(1)/u)
                scale2=phi**(exp*g)
                for s in (0,1):
                    ratio2=(weights[s]*abs(at(u,s)))**2/scale2
                    assert R(1)/phi**2 <= ratio2 <= phi**2
                balanced+=1
                for e in (2,3,4,5):
                    N=[R(comb(g,j) if j<=g else 0) for j in range(e)]
                    S=[R(1)]
                    for k in range(1,e):
                        d=-sum(N[j]*S[k-j] for j in range(1,k+1))
                        target=[R(0),R(0)]
                        target[expanding]=at(d,expanding)
                        S.append(floor_lattice(*target))
                        assert all(abs(at(S[k],s)-target[s])<=R(2) for s in (0,1))
                        layers+=1
                    assert all(O_integer(z) for z in S)
                    assert all(O_integer(z) for z in inv_unit(S,e))
                    NS=mul(N,S,e)
                    assert mul(S,inv_unit(S,e),e)==[R(1)]+[R(0)]*(e-1)

                    for s in (0,1):
                        a=abs(at(alpha,s))**g
                        S_s=[at(z,s) for z in S]
                        T_s=[at(z,s) for z in NS]
                        U,V=(T_s,S_s) if s==expanding else (S_s,T_s)
                        decay=R(1)/a if s==expanding else a
                        assert max(map(abs,U))<=R(2)
                        assert max(map(abs,inv_unit(U,e)))<=R(256)
                        assert max(abs(z)*decay for z in V)<=R(1024)

                        t=[R(rng.randrange(-7,8),rng.randrange(-7,8)) for _ in range(e)]
                        radius=max(map(abs,t))
                        actual=max(max(map(abs,mul(S_s,t,e))),
                                   a*max(map(abs,mul(T_s,t,e))))/weights[s]
                        assert radius <= actual*(256*e) and actual<=radius*(1024*e)
                        jets+=1
                    shears+=1

    obstructions=0
    for g in range(1,25):
        for n in range(-12,13):
            for m in range(-6,7):
                a=Q(1,2)-m
                b=-n
                assert max(abs(b),abs(b+g*a))>=Q(g,4)
                obstructions+=1
    print("integral two-embedding shears:",shears,"; recursive levels:",layers,
          "; exact jet norm panels:",jets)
    print("unit balancing panels:",balanced,"; neutral obstruction tests:",obstructions)


if __name__=="__main__":
    run()
