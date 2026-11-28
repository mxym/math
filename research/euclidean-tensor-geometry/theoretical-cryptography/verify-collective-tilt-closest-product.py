#!/usr/bin/env python3
"""Finite checks for the collective-tilt theorem and its scalar transition."""
from fractions import Fraction as Q
from math import atanh, cosh, erf, exp, lgamma, log, log1p, pi, sqrt, tanh
from itertools import product


def exact_series():
    a=[Q(1,2*n+1) for n in range(49)]
    c=[Q(0)]
    for n in range(1,len(a)):
        c.append(a[n]-sum(c[j]*a[n-j] for j in range(1,n)))
        assert 0<c[n]<=a[n]
    rows=0
    for d in range(3,16):
        for i in range(1,d):
            for j in range(i+1,d):
                u,w=Q(i,d),Q(j,d)
                for k in range(1,11):
                    lhs=(w-u)*(u*w)**k
                    rhs=w*(1-u)*u**k-u*(1-w)*w**k
                    assert lhs==rhs if k==1 else lhs>rhs
                    rows+=1
    return len(a)-1, rows


def exact_two_tilt():
    rows=0
    for s,n in product((Q(2),Q(4,3),Q(7,4),Q(11,9)),range(1,31)):
        h=(s+s**-1)/2
        pp=s/(s+s**-1)
        pm=1-pp
        for k in range(n+1):
            mix=(pp**k*pm**(n-k)+pm**k*pp**(n-k))/2
            collective=(s**(2*k-n)+s**(n-2*k))/(2**(n+1)*h**n)
            assert mix==collective
            rows+=1
    return rows


def logcosh(x):
    a=abs(x)
    return a+log1p(exp(-2*a))-log(2)


def phi(x):
    return exp(-x*x/2)/sqrt(2*pi)


def Phi(x):
    return (1+erf(x/sqrt(2)))/2


def bisect(lo,hi,pred,steps=85):
    for _ in range(steps):
        m=(lo+hi)/2
        if pred(m):
            lo=m
        else:
            hi=m
    return (lo+hi)/2


def radii(a,m):
    assert 0<=m<a
    g=lambda x:logcosh(a*(m+x))-m*x-(a*a+m*m)/2
    ans=[]
    for sign in (-1,1):
        b=1
        while g(sign*b)<0:
            b*=2
        ans.append(bisect(0,b,lambda r:g(sign*r)<0))
    return ans


def objective(a,m):
    l,r=radii(a,m)
    def mixcdf(x):
        return (Phi(x-a)+Phi(x+a))/2
    return Phi(r)-Phi(-l)-mixcdf(m+r)+mixcdf(m-l)


def curve(a,m):
    if m==0:
        return bisect(a*1e-8,a,lambda y:a*tanh(a*y)>y)
    return bisect(1e-10,a,lambda y:tanh(m*y)<tanh(a*m)*tanh(a*y))


def common(a,m):
    r=curve(a,m)
    return (logcosh(a*(m+r))+logcosh(a*(m-r))-(a*a+m*m))/2


def optimum(a,ac):
    if a<=ac:
        return 0.0
    m0=curve(a,0.0)
    return bisect(0,0.999999*m0,lambda m:common(a,m)>0)


def scalar_audit():
    t=bisect(1,2,lambda t:2*logcosh(t)*tanh(t)<t)
    ac=sqrt(t/tanh(t))
    assert 1.27177370 < ac < 1.27177371
    rows=0
    for a in (0.2,0.7,1,1.05,1.23,ac-1e-5,ac+1e-5,1.29,1.5,2,2.8,4):
        m=optimum(a,ac)
        test=[a*k/60 for k in range(1,60)]
        if m:
            test+= [m/3,m/2,m+(a-m)/3]
        for z in test:
            l,r=radii(a,z)
            sign=phi(l)-phi(r)
            if z<m:
                assert sign < 0
            else:
                assert sign > 0
            assert objective(a,m)<=objective(a,z)+1e-12
            rows+=1
    scaling=[optimum(ac+e,ac)**2/e for e in (0.00001,0.000001,0.0000001)]
    assert max(scaling)-min(scaling)<1e-3 and min(scaling)>1
    return rows,ac


def finite_sign_distance(n,a,m):
    def prob(k,h,lc):
        p=(1+tanh(h/sqrt(n)))/2
        return exp(lc+k*log(p)+(n-k)*log1p(-p))
    acc=0.
    for k in range(n+1):
        lc=lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
        acc+=abs((prob(k,a,lc)+prob(k,-a,lc))/2-prob(k,m,lc))
    return acc/2


def main():
    print("rational series and strict signs:",exact_series())
    print("exact finite-sign tilt coefficients:",exact_two_tilt())
    rows,ac=scalar_audit()
    print("crossing and optimizer checks:",rows,"critical a:",f"{ac:.10f}")
    done=0
    for a in (0.5,1.15,1.31,1.8,2.5):
        for m in (0.0,optimum(a,ac)):
            d=objective(a,m)
            assert abs(finite_sign_distance(2048,a,m)-d)<0.004
            done+=1
    print("finite-sign to limiting TV spot checks:",done)


if __name__=="__main__":
    main()
