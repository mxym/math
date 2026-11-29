#!/usr/bin/env python3
"""Generated scalar/cube examples for the finite-period Gaussian identity.

No cryptographic samples, target data, or implementation is used.  Floating
quadrature is a sanity check, not a certificate of the general theorem.
"""
from fractions import Fraction
from math import cos, exp, factorial, pi, sqrt
from functools import lru_cache


def theta(a, x):
    return 1.0 + 2.0 * sum(exp(-pi * a*k*k)*cos(2*pi*k*x)
                           for k in range(1, 18))


def circle(a, x, q):
    x = x - q*round(x/q)
    if a > q*q:
        return theta(a/(q*q), x/q)/q
    return sum(exp(-pi*(x+k*q)**2/a) for k in range(-18, 19))/sqrt(a)


def kernel(a, b, q, x):
    # input squared width a; positive squared increment b
    corr = (1.0 - theta(b, x)/theta(a+b, 0.0))/q
    return [circle(b, x-j, q)/theta(a+b, 0.0) + corr
            for j in range(q)]


def gaussian_checks():
    rows = quadratures = fft = 0
    for q in (2, 3, 4, 5, 6, 8, 9, 12, 19):
        for a in (0.021, 0.49, float(q), 4*q):
            for b in (q/2, q/2+0.125, 1.7*q*q):
                for k in range(43):
                    x = q*k/43 + 0.011
                    p = kernel(a, b, q, x)
                    assert abs(sum(p)-1) < 8e-14
                    assert min(p) > -3e-15
                    for z in (-2, 1, 3):
                        pz = kernel(a, b, q, x+z)
                        assert max(abs(pz[j]-p[(j-z) % q])
                                   for j in range(q)) < 5e-14
                    if q <= 9 and k < 2:
                        g = circle(b, x, q)
                        fr = theta(b/q**2, x/q)/q if b/q**2 >= 0.2 else (
                            sum(exp(-pi*b*l*l/(q*q))*cos(2*pi*l*x/q)
                                for l in range(-80,81))/q)
                        assert abs(g-fr) < 5e-14
                        fft += 1
                    rows += 1
    for q in (2, 3, 4, 7, 9):
        for a in (0.031, 0.8, 4*q):
            b = q/2
            steps = 768
            center = (q+1)//2 % q
            step = q/steps
            observed = [0.0]*q
            haar = [0.0]*q
            for i in range(steps):
                x = i*step
                source = circle(a, x-center, q)
                p = kernel(a, b, q, x)
                for j in range(q):
                    observed[j] += step*source*p[j]
                    haar[j] += p[j]/steps
            target = [circle(a+b, j-center, q)/theta(a+b,0.0)
                      for j in range(q)]
            assert max(abs(r-s) for r,s in zip(observed,target)) < 3e-13
            assert max(abs(r-1/q) for r in haar) < 3e-13
            quadratures += q
    return rows, quadratures, fft


def add(a,b):
    c = [Fraction(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i] += x
    for i,x in enumerate(b): c[i] += x
    return c


@lru_cache(None)
def cheb(n):
    if n==0: return [Fraction(1)]
    if n==1: return [Fraction(0),Fraction(1)]
    return add([Fraction(0)]+[2*x for x in cheb(n-1)],
               [-x for x in cheb(n-2)])


def poly_value(a,x):
    v=Fraction(0)
    for y in reversed(a):
        v=v*x+y
    return v


def derivative(a):
    return [i*a[i] for i in range(1,len(a))]


def low_moment_checks():
    coeffs=tails=ratios=0
    for q in range(8,35):
        l=q//4
        T=cheb(q)
        cur=T
        a=Fraction(1)
        for j in range(l+1):
            assert poly_value(cur,1)/factorial(j)==a
            assert a<=Fraction((2*q*q)**j,factorial(2*j))
            for k in range(-8,9):
                assert abs(poly_value(cur,Fraction(k,8)))<=poly_value(cur,1)
                coeffs+=1
            if j<l:
                a*=Fraction(q*q-j*j,(2*j+1)*(j+1))
                cur=derivative(cur)
        a=poly_value(cur,1)/factorial(l)
        F=[(-1)**j*sum(Fraction(factorial(i),factorial(i-j)*factorial(j))*T[i]
                         for i in range(j,len(T))) for j in range(l)]
        for j in range(65):
            u=Fraction(j,32)
            assert abs(poly_value(T,1-u)-poly_value(F,u))<=a*u**l
            tails+=1
        for k in range(-l,l+1):
            for j in range(-9,10):
                if j:
                    gap=j*j+2*j*Fraction(k,q)
                    assert gap>=Fraction(abs(j),2)
                    ratios+=1
        assert (2*(exp(1.1)/10)**l+
                10*exp(-2*pi*q+2*q+l/10)) < 0.3
    return coeffs,tails,ratios


if __name__ == "__main__":
    print("PASS periodization / Haar and translation", gaussian_checks())
    print("PASS low moments / exact Chebyshev tails", low_moment_checks())
