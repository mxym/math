#!/usr/bin/env python3
"""Finite checks for the log-depth negacyclic output calculation."""
from cmath import exp
from fractions import Fraction
from math import cos, exp as rexp, expm1, gamma, log, pi, sqrt, comb
from random import Random

RNG=Random(823640)

def mult(a,b):
    d=len(a)
    out=[0]*d
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j
            out[k%d] += (1 if k<d else -1)*x*y
    return out

def forward(p,angles):
    d=len(p)
    return [sum(p[i]*exp(1j*i*t) for i in range(d))/sqrt(d) for t in angles]

def fourier_checks():
    comparisons=marks=covariance=0
    for d in (4,6,8,16,26,32,64):
        angles=[(2*j+1)*pi/d for j in range(d//2)]
        for L in (1,2,3,8):
            factors=[[RNG.uniform(-1,1) for _ in range(d)] for _ in range(L+1)]
            a=factors[0]
            z=forward(a,angles)
            for b in factors[1:]:
                a=[x/sqrt(d) for x in mult(a,b)]
                z=[x*y for x,y in zip(z,forward(b,angles))]
            for i in range(d):
                rec=sum(2*(x*exp(-1j*i*t)).real/sqrt(d) for x,t in zip(z,angles))
                assert abs(rec-a[i])<2e-12
                comparisons+=1
            # Independently build the conditional coefficient operator when the final
            # vector is standard Gaussian, then compare its row Gram to (4).
            prefix=factors[0]
            for b in factors[1:-1]:
                prefix=[x/sqrt(d) for x in mult(prefix,b)]
            az=forward(prefix,angles)
            weights=[abs(x)**2 for x in az]
            S=sorted(RNG.sample(range(d),min(6,d)))
            for i in S:
                for h in S:
                    rr=sum((prefix[(i-u)%d]*prefix[(h-u)%d]
                             * (-1 if (i<u)!=(h<u) else 1))/d for u in range(d))
                    ff=sum(w*cos((i-h)*t) for w,t in zip(weights,angles))*2/d
                    assert abs(rr-ff)<2e-12
                    covariance+=1
        for i in range(d):
            for h in range(d):
                assert abs(sum(cos((i-h)*t) for t in angles)*2/d-(i==h))<2e-12
                marks+=1
        assert all(abs(cos((d//2)*t))<2e-12 for t in angles)
    return comparisons,covariance,marks

def finite_cutoff_bookkeeping():
    tests=0
    for n in (2,3,4,5,8,12,20):
        for q in (3,11,19,101):
            p=Fraction(1,q)
            # The contribution of the error of the one-large-jump split on K>=2.
            e=sum((2+2*k)*comb(n,k)*p**k*(1-p)**(n-k) for k in range(2,n+1))
            assert e <= 3*n*(n-1)*p*p
            tests+=1
    return tests

def simpson(fun,a,b,n):
    assert n%2==0
    h=(b-a)/n
    return h/3*(fun(a)+fun(b)+sum((4 if i%2 else 2)*fun(a+h*i) for i in range(1,n)))

def centered_num(z):
    if abs(z) > 1e-3:
        return expm1(-z)+z
    return z*z*(0.5+z*(-1/6+z*(1/24+z*(-1/120+z/720))))

def integrated_generator():
    gamma_e=0.57721566490153286061
    cases=0
    for b in (0.007,0.04,0.1,0.25,0.9,1.,2.8,4.,13.):
        zero=simpson(lambda a:centered_num(b*rexp(a))*rexp(-a),-30,0,20000)
        tail=simpson(lambda a:expm1(-b*rexp(a))*rexp(-a),0,30,20000)
        assert abs(zero+tail-b*(log(b)+gamma_e-1)) < 6e-10
        cases+=1
        for alpha in (0.2,0.5,0.8):
            integ=simpson(lambda a:-alpha*expm1(-b*rexp(a))*rexp(-alpha*a),
                          -145,145,50000)
            assert abs(integ-gamma(1-alpha)*b**alpha) < 6e-10
            cases+=1
    return cases

def marks_compare():
    tests=0
    for d in (16,64,256,4096):
        t=[(2*j+1)*pi/d for j in range(d//2)]
        v=[1+cos(x) for x in t]
        assert abs(sum(v)/len(v)-1)<1e-14
        assert sum(x*log(x) for x in v)/len(v)>0
        for alpha in (0.2,0.5,0.8):
            a=sum(x**alpha for x in v)/len(v)
            assert 0<a<1
            if d==4096 and alpha==0.5:
                assert abs(a-2*sqrt(2)/pi)<1e-6
            tests+=1
    return tests

if __name__ == "__main__":
    print("PASS multiplication / conditional covariance / Fourier entries:",*fourier_checks())
    print("PASS finite rare-jump split cases:",finite_cutoff_bookkeeping())
    print("PASS scalar compensated and stable quadratures:",integrated_generator())
    print("PASS geometry comparisons:",marks_compare())
