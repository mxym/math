#!/usr/bin/env python3
"""Synthetic exact perturbation identities and high-precision heat checks."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
import mpmath as mp

rng=Random(705631)


def perturb():
    c=0
    for q, N in ((3,3),(5,2)):
        r=list(product(range(q),repeat=N))
        b=[F(1)]+[F(1,2)]*(q-1)
        J=2
        tests=list(product(range(q),repeat=J))
        def sgn(v):
            return 0 if v==0 else (1 if v<q-v else -1)
        def h(v):
            return F(sgn(v[0])*sgn(v[1]),2)+F(1,4)
        eta=F(1,32)
        eta0=1+eta*h((0,)*N)
        w=lambda v: prod(b[j] for j in v)
        tilted=lambda v: w(v)*(1+eta*h(v))/eta0
        def inv(g,v):
            a=mp.fsum(mp.mpf(g(u).numerator)/g(u).denominator*
                      mp.cos(2*mp.pi*sum(u1*v1 for u1,v1 in zip(u,v))/q)
                      for u in r)/len(r)
            return a
        for v in r:
            a=inv(w,v)
            b1=inv(tilted,v)
            assert a>0 and b1>0
            assert abs(a-b1)<mp.mpf("0.1")
        assert abs(mp.fsum(inv(tilted,v) for v in r)-1)<mp.mpf("1e-42")
        zz=sum(w(v) for v in r)
        assert eta0*sum(tilted(v) for v in r)-zz==eta*sum(w(v)*h(v) for v in r)
        for a in r:
            T=[u for u in r if any(u) and sum(u1*a1 for u1,a1 in zip(u,a))%q==0]
            D=sum(w(v) for v in T);Dt=sum(tilted(v) for v in T)
            assert eta0*Dt-D==eta*sum(w(v)*h(v) for v in T)
            assert 1+Dt>=sum(tilted(v) for v in r)/q
            c+=1
    return c


def covariance():
    c=0
    for _ in range(400):
        v=[rng.randrange(-29,30) for _ in range(3)]
        w=[rng.randrange(-31,32) for _ in range(3)]
        tau=mp.mpf("0.7"); n=151
        norm=lambda u:sum(x*x for x in u)
        dot=sum(x*y for x,y in zip(v,w))
        p=mp.exp(-tau*norm([u-x for u,x in zip(v,w)])/n)
        q=mp.exp(-tau*(norm(v)+norm(w))/n)
        assert abs(p-q)<=2*tau*abs(dot)/n+mp.mpf("1e-43")
        c+=1
    return c


def heat():
    c=0
    terms=range(-32,33)
    for q,t,tau in product((3,5),map(mp.mpf,(".24",".7","1.02")),map(mp.mpf,(".4","1","3"))):
        def theta(t,q):
            return mp.fsum(mp.exp(-t*q*q*j*j) for j in terms)
        m1=mp.fsum(j*j*mp.exp(-t*j*j) for j in terms)/theta(t,1)
        mq=mp.fsum(q*q*j*j*mp.exp(-t*q*q*j*j) for j in terms)/theta(t,q)
        n=mp.mpf("10000000"); d=tau/n
        assert abs(2*n*mp.log(theta(t+d,q)/theta(t,q))+2*tau*mq)<mp.mpf("0.0001")
        err=(2*n*mp.log(theta(t+d,1)*theta(t,q)/(theta(t,1)*theta(t+d,q)))+
             2*tau*(m1-mq))
        assert abs(err)<mp.mpf("0.0001")
        c+=1
    return c


if __name__=="__main__":
    mp.mp.dps=52
    print("PASS block perturbation / Gaussian covariance / heat derivative =",
          perturb(),covariance(),heat())
