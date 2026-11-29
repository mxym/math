#!/usr/bin/env python3
"""Supplementary exact identities and scaled sanity, not an interpolation kernel."""
from fractions import Fraction as F
from math import cos,exp,expm1,log,log1p,pi,sin


def exact_geometric_remainder():
    count=0
    for u in range(1,35):
        for v in range(1,21):
            x=F(u,v)
            for h in range(8):
                assert x/(1+x)==sum((-1)**(s+1)*x**s for s in range(1,h+1))+(-1)**h*x**(h+1)/(1+x)
                count+=1
    return count


def logistic(z):
    return min(z,0)-log1p(exp(-abs(z)))


def theta(x,Q):
    out=1.
    for i in range(160):
        out*=(1-x*Q**i)*(1-Q**(i+1)/x)
    return out


def theta_ratio(rho,gamma=pi):
    Q,A,z=exp(-2*rho),-exp(-rho),-exp(-gamma)
    p=1.
    for i in range(1,161):
        p*=1-Q**i
    return p*p*theta(A*z,Q)/(theta(A,Q)*theta(z,Q))


def residual(h,rho,j):
    x=rho*(2*j+1)
    return h*x+logistic(x)


def normalized(rho,h,gamma=pi):
    return (-1)**h*sum((-1)**j*exp(-gamma*j+residual(h,rho,j)) for j in range(-1200,1201))


def scaled_border(N,rho,h,angle):
    a=pi/(2*N)-log(N)/(4*N*N)
    return (-1)**h*sum((-1)**j*cos((1+j/N)*angle)*
                       exp(-a*(2*N*j+j*j)+residual(h,rho,j))
                    for j in range(-N+1,N-1))


def scaled_regularization():
    count=0
    for den in (2.3,2.9,3.2,4.7,6.4,8.7):
        rho=pi/den
        h=int(den/2)
        assert abs(theta_ratio(rho)-normalized(rho,h))<1e-9
        count+=1
    for k in (1,2,3,4):
        rho=pi/(2*k)
        for angle in (0.0,1.1,2.9):
            truth=cos(angle)*theta_ratio(rho)
            for h in (k-1,k):
                assert abs(scaled_border(4096,rho,h,angle)-truth)<0.04
                count+=1
    return count


def scaled_resonance():
    count=0
    for h in (0,1,2,4):
        rho=pi/(2*h+1)
        D=(-1)**h*sum((-1)**j*(2*j+1)*exp(-pi*j+residual(h,rho,j))
                     for j in range(1200))
        dprime=-(theta_ratio(rho,pi+1e-5)-theta_ratio(rho,pi-1e-5))/(2e-5)
        assert abs(D-dprime)<1e-7 and D*(-1)**h>0
        for lam in (0.0,-2.1/(2*h+1)):
            N=32768
            rn=rho+lam*log(N)/N
            a=pi/(2*N)-(3*log(N)/4-log(log(N))/2)/(N*N)
            for angle in (0.0,2.6):
                L=(a*(2*N-1)-(2*h+1)*rn)
                sumi=0.
                for j in range(1200):
                    x=(N+j)*angle/N
                    y=(N-1-j)*angle/N
                    t=-2*sin((x+y)/2)*sin((x-y)/2)-expm1(L*(2*j+1))*cos(y)
                    sumi+=(-1)**(h+j)*exp(-a*(2*N*j+j*j)+residual(h,rn,j))*t
                got=sumi*N/log(N)
                target=(1.5+(2*h+1)*lam)*D*cos(angle)
                assert abs(got-target)<0.35*(1+abs(D))
                count+=1
    return count


if __name__=="__main__":
    print("PASS exact finite geometric subtraction:",exact_geometric_remainder())
    print("PASS regularized/Abel and resonant scaled sanity:",scaled_regularization(),scaled_resonance())
