#!/usr/bin/env python3
"""Artificial numerical checks accompanying the small Euler-step proof."""
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps=63

def scalar_checks():
    C=0
    vals=[F(i,7) for i in range(1,26)]
    for a0 in vals:
        for b0 in vals:
            a=mp.mpf(a0.numerator)/a0.denominator
            b=mp.mpf(b0.numerator)/b0.denominator
            lhs=(a*a-b*b)*2*mp.log(a/b)-4*(a-b)**2
            rhs=4*(a-b)**4/(3*(a+b)**2)
            assert lhs>=rhs
            C+=1
    return C

def entropy(z):
    return mp.fsum(x*mp.log(x) for x in z if x)/len(z)

def cycle_l(z):
    return [x-(z[i-1]+z[(i+1)%len(z)])/2 for i,x in enumerate(z)]

def step_checks():
    checks=0
    for q in (4,5,6,7,8,11):
        gamma=1-mp.cos(2*mp.pi/q)
        for a in (mp.mpf("0.01"),mp.mpf("0.07"),mp.mpf("0.31")):
            X=[mp.cos(2*mp.pi*j/q) for j in range(q)]
            assert abs(mp.fsum(x**3 for x in X))<mp.mpf("1e-60")
            Y=[mp.sin(4*mp.pi*j/q) for j in range(q)]
            f=[1+a*x+a*a*y for x,y in zip(X,Y)]
            g=cycle_l(f)
            D=entropy(f)
            J=mp.fsum(y*mp.log(x) for x,y in zip(f,g))/q
            B=mp.fsum((x-1)**2 for x in f)/q
            assert J-2*gamma*D >= gamma**2/(24*q**3)*B*B
            for h0 in ("0.001","0.02"):
                h=mp.mpf(h0)
                f1=[x-h*y for x,y in zip(f,g)]
                core=mp.quad(lambda r:(1-r)*mp.fsum(y*y/(x-r*h*y) for x,y in zip(f,g))/q,[0,1])
                assert abs((1-h*gamma)**2*D-entropy(f1)-h*(J-2*gamma*D)-
                           h*h*(gamma**2*D-core))<mp.mpf("1e-59")
                assert entropy(f1)<(1-h*gamma)**2*D
                checks+=1
        boundary=[mp.mpf(q)]+[mp.mpf(0)]*(q-1)
        g=cycle_l(boundary)
        Q=lambda h:(entropy(boundary)-entropy([x-h*y for x,y in zip(boundary,g)]))/h
        assert Q(mp.mpf("1e-6"))>Q(mp.mpf("0.01"))
    return checks

def theta_checks():
    checks=0
    for q in (4,5,7,8,11,14):
        for r0 in ("0.001","0.033","0.15","0.44"):
            r=mp.mpf(r0)
            t=-mp.pi**2/(q*q*mp.log(r))
            gammas=[1-mp.cos(2*mp.pi*k/q) for k in range(q)]
            betas=[2*r**(2*j-1)/(1+r**(2*j-1))**2 for j in range(1,120)]
            assert all(0<b<mp.mpf(".5") for b in betas)
            z=mp.fsum(mp.exp(-t*(q*j)**2) for j in range(-32,33))
            for k,g in enumerate(gammas):
                v=mp.fsum(mp.exp(-t*(k+q*j)**2) for j in range(-32,33))/z
                w=mp.fprod(1-b*g for b in betas)
                assert abs(v-w)<mp.mpf("1e-60")
                checks+=1
    return checks

if __name__=="__main__":
    print("PASS",scalar_checks(),"scalar gaps;",step_checks(),"Euler identities;",
          theta_checks(),"theta product coefficients")
