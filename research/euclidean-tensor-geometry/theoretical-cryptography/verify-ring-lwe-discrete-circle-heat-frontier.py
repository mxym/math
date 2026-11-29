#!/usr/bin/env python3
"""Algebraic bookkeeping and scaled analytic sanity checks; no sampler."""
from fractions import Fraction as F
from math import cos,cosh,exp,expm1,log,log1p,pi,sin,sqrt,tanh,tan


def exact_gaps():
    cases=0
    for q in range(3,56,2):
        M=q//2
        for r in range(-M,M+1):
            for j in range(-5,6):
                if j:
                    assert (r+q*j)**2-r*r>=q*abs(j)
                    cases+=1
        for k in range(1,q):
            assert k*k-(q-k)**2==q*(2*k-q)
            assert (-1)**k==-(-1)**(q-k)
            assert all((k+q*j)**2-min(k*k,(q-k)**2)>=q*q
                       for j in (-5,-4,-3,-2,1,2,3,4,5))
            cases+=1
    # q=5 threshold: normalized quadratic (coefficients over Q(sqrt(2))).
    # Its x^2 and constant coefficients are exact; x coefficient squared is 2.
    u2=F(1,2)
    assert 4*u2*u2==1 and 1-2*u2*u2==u2 and 4*u2==2
    return cases


def loglogistic(x):
    return min(0,x)-log1p(exp(-abs(x)))


def series(rho):
    return sum((-1)**j*exp(-pi*j+loglogistic(rho*(2*j+1))) for j in range(-130,131))


def product_theta(x,q):
    ans=1
    for j in range(45):
        ans*=(1-x*q**j)*(1-q**(j+1)/x)
    return ans


def verify_specialization():
    count=0
    for rho in (pi*0.54,pi*0.67,pi*0.79,pi,pi*1.05,pi*1.5,pi*5):
        b,z,A=exp(-2*rho),-exp(-pi),-exp(-rho)
        norm=1
        for j in range(1,45):
            norm*=1-b**j
        result=norm*norm*product_theta(A*z,b)/(product_theta(A,b)*product_theta(z,b))
        assert abs(result-series(rho))<1e-10
        assert abs(result)<1e-14 if rho==pi else (result>0)==(rho>pi)
        count+=1
    return count


def maximum_phase(eta):
    if eta>0:
        return 0
    x,y=pi/2,pi
    for _ in range(70):
        z=(x+y)/2
        if tan(z)+tanh(z)<0:
            x=z
        else:
            y=z
    return (x+y)/2


def soft_edge(n,rho,theta):
    # c=0 slice in the stated nonresonant window. Ratio multiplier E removed.
    a=pi/(2*n)-log(n)/(4*n*n)
    return sum((-1)**j*cos((n+j)*theta/n)*
               exp(-a*(2*n*j+j*j)+loglogistic(rho*(2*j+1)))
               for j in range(1-n,n-1))


def resonant_edge(n,theta):
    # c=0 slice, scaled by log(n)/n with exact paired cancellation.
    a=pi/(2*n)-(3*log(n)/4-log(log(n))/2)/(n*n)
    t0=pi/(2*n-1)
    val=0
    for j in range(n-1):
        x=(n+j)*theta/n
        y=(n-1-j)*theta/n
        z=(a-t0)*(2*n-1)*(2*j+1)
        bracket=-2*sin((x+y)/2)*sin((x-y)/2)-expm1(z)*cos(y)
        val+=(-1)**j*exp(-a*(2*n*j+j*j)+loglogistic(pi*(2*j+1)))*bracket
    return val*n/log(n)


def scaled_limits():
    checks=0
    s1=sum((-1)**j*exp(-pi*j+loglogistic(pi*(2*j+1)))*(2*j+1)
                for j in range(80))
    for rho in (pi*0.75,pi*1.5,pi*5):
        for eta in (1,-1):
            theta=maximum_phase(eta)
            target=cos(theta)*series(rho)
            assert abs(soft_edge(1024,rho,theta)-target)<0.04
            checks+=1
    for eta in (1,-1):
        theta=maximum_phase(eta)
        assert s1>0
        assert abs(resonant_edge(16384,theta)-1.5*s1*cos(theta))<0.22
        checks+=1
    return checks


if __name__=="__main__":
    print("PASS exact lift gaps and paired phases:",exact_gaps())
    print("PASS bilateral-product and scaled edge sanity:",verify_specialization(),scaled_limits())
