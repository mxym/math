#!/usr/bin/env python3
"""Exact exponent algebra and finite numerical sanity checks on a unit circle."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import exp, cos, pi
from cmath import exp as cexp

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def norm(a):
    return dot(a,a)

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))

def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))

def scale(t,a):
    return tuple(t*x for x in a)

def exact():
    rng=Random(65536)
    n=0
    for d in range(1,8):
        for _ in range(1000):
            a,b=(F(rng.randrange(1,30),rng.randrange(1,15)) for _ in range(2))
            t=a+b; s=a*b/t
            x,y,z=(tuple(F(rng.randrange(-20,21),rng.randrange(1,10)) for _ in range(d)) for j in range(3))
            u,v,i,j=(tuple(rng.randrange(-6,7) for _ in range(d)) for k in range(4))
            X=plus(x,u); Y=plus(y,v); center=scale(1/t,plus(scale(b,X),scale(a,Y)))
            assert norm(minus(X,z))/a+norm(minus(Y,z))/b == norm(minus(X,Y))/t+norm(minus(z,center))/s
            assert center==plus(scale(1/t,plus(plus(scale(b,x),scale(a,y)),scale(b,minus(u,v)))), v)
            k=plus(i,j)
            gap=a*norm(k)+t*norm(j)-(a*norm(i)+b*norm(j))
            assert gap==2*a*dot(k,j)
            assert a*norm(i)+b*norm(j)==s*norm(k)+t*norm(minus(j,scale(a/t,k)))
            n+=1
    return n

def heat(t,x):
    # All calls have t >= 0.025. The tail past 48 is < 2 exp(-pi*.025*49^2)/(1-exp(-pi*.025*99)).
    return 1+2*sum(exp(-pi*t*k*k)*cos(2*pi*k*x) for k in range(1,49))

def twopi(k,x):
    return cexp(-2j*pi*k*x)

def check_bridge(a,b,mu,alias_pair=None,N=96):
    t=a+b
    s=a*b/t
    xs=[j/N for j in range(N)]
    A=[[heat(a,x-z) for z,w in mu] for x in xs]
    B=[[w*heat(b,y-z) for z,w in mu] for y in xs]
    H=[heat(t,x) for x in xs]
    w=[sum(z*a_ for (_,z),a_ in zip(mu,row)) for row in A]
    assert abs(sum(w)/N-1)<1e-12
    joint=[]
    row_tv=[]
    row_rel=[]
    for n,x in enumerate(xs):
        d_=[]
        err=0
        r_=0
        for m,y in enumerate(xs):
            h=H[(n-m)%N]
            q=dot(A[n],B[m])
            d_.append(q-w[n]*h)
            err+=abs(q/w[n]-h)
            r_=max(r_,abs(q/h-1))
        joint.append(d_)
        row_tv.append(err/(2*N))
        row_rel.append(r_)
    E=max(row_tv)
    modes=((-5,2),(-1,1),(2,3),(0,2),(1,0),(2,-3),(3,3),(-1,4))
    if alias_pair:
        modes+= (alias_pair,)
    for i,j in modes:
        k=i+j
        fi=[twopi(i,x) for x in xs]; gj=[twopi(j,y) for y in xs]
        sampled=sum(fi[n]*dot(row,gj) for n,row in enumerate(joint))/(N*N)
        phat=sum(wz*twopi(k,z) for z,wz in mu)
        rhs=phat*(exp(-pi*(a*i*i+b*j*j))-exp(-pi*(a*k*k+t*j*j)))
        assert abs(sampled-rhs)<3e-12, (a,b,i,j,sampled,rhs)
        assert abs(sampled)<=2*E+3e-12
    grid_r=len(mu)
    if alias_pair:
        delta=2*sum(exp(-pi*s*(grid_r*j)**2) for j in range(1,49))
        assert max(row_rel)<=delta+5e-11
        if delta<1:
            assert E<=delta/(1-delta)+5e-11
    return len(modes)

def finite_lp():
    # Nonnegative physical test |sum_{j=0}^{m-1} e(j x)|^2;
    # exact coefficients m-|k| on |k|<m, all others zero.
    count=0
    for m,h in product(range(2,17),range(2,21)):
        mu=[((j/h+0.231)%1,1/h) for j in range(h)]
        a=sum(w*v*abs(sum(twopi(k,z-y) for k in range(m)))**2 for z,w in mu for y,v in mu)
        b=sum((m-abs(k))*abs(sum(w*twopi(k,z) for z,w in mu))**2 for k in range(1-m,m))
        assert abs(a-b)<1e-10 and a>=m*m/h-1e-10
        if h>=m:
            assert abs(a-m)<1e-10
        count+=1
    return count

def mode_compensation():
    rng=Random(46348)
    count=0
    beta=F(1,5)
    for dim in range(1,8):
        for _ in range(200):
            # Values of two zero-mean basis families at hypothetical (x,y).
            # Verify the identity and positivity over exact rational samples.
            a=[F(rng.randrange(1,17),12800*dim) for j in range(dim)]
            x=[F(rng.randrange(-30,31),30) for j in range(dim)]
            y=[F(rng.randrange(-25,26),25) for j in range(dim)]
            assert sum(a)<=beta/8
            g0=1-dot(a,y)/beta
            gs=[g0+v/2 for v in y]
            w=[2*v*(1+s) for v,s in zip(a,x)]
            w0=beta-sum(w)
            assert all(z>=0 for z in [w0,g0]+gs+w)
            assert w0*g0+dot(w,gs)==beta+sum(v*s*t for v,s,t in zip(a,x,y))
            count+=1
    return count

if __name__=='__main__':
    print('PASS exact Euclidean/frequency exponents and mode compensation:',exact(),mode_compensation())
    rows=[check_bridge(a,b,[(j/h+0.037,1/h) for j in range(h)],(h//2,h-h//2))
          for (a,b),h in product(((0.06,0.06),(0.05,0.14),(0.13,0.09),(0.25,0.12)),(4,5,7,9))]
    other=[check_bridge(a,b,((0.03,0.17),(0.151,0.07),(0.39,0.32),(0.861,0.44)))
           for a,b in ((0.06,0.06),(0.05,0.14),(0.13,0.09),(0.25,0.12))]
    print('PASS circle numerical Fourier modes:',sum(rows),sum(other))
    print('PASS finite positive diagonal and Fourier identities:',finite_lp())
