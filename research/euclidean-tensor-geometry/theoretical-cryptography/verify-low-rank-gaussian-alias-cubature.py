#!/usr/bin/env python3
"""Exact rational tail checks and high-precision finite Fourier sanity checks."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product
from math import prod
getcontext().prec=75
PI=D('3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628')
EPS=D('1e-52')

def dec(x):
    if isinstance(x,F):
        return D(x.numerator)/x.denominator
    return D(x)

def center(z):
    return z-int(z.to_integral_value(rounding='ROUND_HALF_EVEN'))

def cis(z):
    z=2*PI*center(z)
    s,co=z,D(1)
    p,q=z,D(1)
    for j in range(1,110):
        p*=-z*z/D((2*j)*(2*j+1));q*=-z*z/D((2*j-1)*(2*j))
        s+=p;co+=q
    return co,s

def e(z):
    return (-PI*z).exp()

def realimag(vals):
    a=b=D(0)
    for mag,ph in vals:
        c,s=cis(ph)
        a+=mag*c;b+=mag*s
    return a,b

def poisson_cases():
    num=0
    for d,c,v in product(map(dec,(F(1,10),F(1,4),F(1,2),1,2)),
       map(dec,(F(-2,3),0,F(1,2),F(7,5))),map(dec,(F(-71,11),F(-3,4),0,F(2,3),F(44,7)))):
        z=realimag((e(d*(D(k)-c)**2),v*(D(k)-c)) for k in range(-42,43))
        w=realimag((e((D(k)-v)**2/d),-D(k)*c) for k in range(-33,34))
        assert max(abs(a-b/d.sqrt()) for a,b in zip(z,w))<EPS
        num+=1
    return num

def aliases():
    num=0
    for H,x in product(range(1,8),
               map(dec,(F(-97,11),F(-3,5),0,F(1,2),F(9,7),F(100,13)))):
        z=realimag((e((D(k)/H)**2),x*D(k)/H)
                     for k in range(-11*H,11*H+1))
        w=sum(e((x-H*k)**2) for k in range(-30,31))
        assert abs(z[0]/H-w)<EPS and abs(z[1]/H)<EPS
        num+=1
    return num

def quadratic_ratio(scales,centers,U,b):
    ptr=[]
    for d,c in zip(scales,centers):
        p=[(D(x)-c,e(d*(D(x)-c)**2)) for x in range(-1,3)]
        nom=sum(w for _,w in p)
        ptr.append([(x,w/nom) for x,w in p])
    out=D(0)
    for vals in product(*ptr):
        y=[sum(c*x for c,(x,_) in zip(row,vals))-b[j] for j,row in enumerate(U)]
        out+=e(sum(c*c for c in y))*prod(w for _,w in vals)
    return out

def partition():
    num=0
    samples=[((1,1),True),((1,2),False),((1,2,3),True),
             ((1,2,4),False),((2,2,4,8),True),((4,8,16,32),False),
             ((5,5,8,10),False),((6,7,10,11),True)]
    for a,truth in samples:
        n=len(a)
        I=quadratic_ratio([D(n)]*n,[D(1)/2]*n,[[4*n*w for w in a]],[D(0)])
        assert any(sum(s*t for s,t in zip(x,a))*2==sum(a) for x in product((0,1),repeat=n))==truth
        # Omitted j>=2 shells have j(j+1)>=6+6(j-2).
        # Use pi>3 and e>2 to bound the full TV error by a dyadic number.
        err=2*n*D(2)**(-18*n)
        if truth:
            assert I-err >= D(3)/4 * D(2)**(-n)
        else:
            assert I+err < D(2)**(-n)/8
        num+=1
    return num

def rational_tails():
    n=0
    for r,k in product((F(1,4),F(1,2),F(3,4),F(9,10)),range(1,14)):
        total=sum(r**(j*j) for j in range(k,k+14))
        assert total <= r**(k*k)/(1-r)
        assert sum(r**(j*(j+1)//2) for j in range(1,k+15)) <= r/(1-r)
        n+=1
    return n

if __name__=="__main__":
    print("PASS: shifted twisted theta, periodization nodes, partition-gap fixtures, rational Gaussian tails:",
          poisson_cases(),aliases(),partition(),rational_tails())
