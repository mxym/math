#!/usr/bin/env python3
"""Exact finite replay for FactorRealTwoNormStability.md."""
from fractions import Fraction as F
from math import comb, isqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")

ZERO=(F(0),F(0))
ONE=(F(1),F(0))
I=(F(0),F(1))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def scale(c,x):
    return c*x[0],c*x[1]


def conj(x):
    return x[0],-x[1]


def d2(a,b=ZERO):
    return (a[0]-b[0])**2+(a[1]-b[1])**2


def prod(xs):
    out=ONE
    for x in xs:
        out=mul(out,x)
    return out


def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def polynomial_eval(c,z):
    y=ZERO
    for t in reversed(c):
        y=add(t,mul(y,z))
    return y


def elementary(c,coords):
    n=len(coords)
    e=[ONE]+[ZERO]*n
    for i,z in enumerate(coords):
        for k in range(i+1,0,-1):
            e[k]=add(e[k],mul(e[k-1],z))
    f=ZERO
    for k,a in enumerate(c):
        f=add(f,scale(F(1,comb(n,k)),mul(a,e[k])))
    return f


def taylor(n,r,kappa):
    c=[ONE]
    for k in range(n):
        x=scale(2*kappa*r,mul(I,c[k]))
        if k>=2:
            x=add(x,scale(r*r*(k-1),c[k-1]))
        c.append(scale(F(1,k+1),x))
    return c


def univariate_mul(a,b,n):
    out=[ZERO]*(n+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:n-i+1]):
            out[i+j]=add(out[i+j],mul(x,y))
    return out


def exp_log_model(n,r,kappa):
    log=[ZERO if k%2==0 else scale(2*kappa*r**k/k,I) for k in range(n+1)]
    accum=[ONE]+[ZERO]*n
    power=accum[:]
    for k in range(1,n+1):
        power=[scale(F(1,k),x) for x in univariate_mul(power,log,n)]
        accum=[add(a,b) for a,b in zip(accum,power)]
    return accum


def test_taylor(rng):
    count=0
    for n in range(1,17):
        m=isqrt(n-1)+1
        r=1-F(1,max(2,m))
        k=F(1,64*((n+1).bit_length()))
        p=taylor(n,r,k)
        assert p==exp_log_model(n,r,k)
        for _ in range(8):
            z=circle(F(rng.randint(-4,4),5))
            assert elementary(p,[z]*n)==polynomial_eval(p,z)
            u=[circle(F(rng.randint(-8,8),7)) for _ in range(n)]
            shuffled=u[:]
            rng.shuffle(shuffled)
            assert elementary(p,u)==elementary(p,shuffled)
            count+=1
    # For selected n the tail bound divided by kappa follows using
    # log(4m)+2 <= m at m >=64; only integer/rational arithmetic here.
    for n in (4096,4097,8192,16384,32768):
        m=isqrt(n-1)+1
        assert m>=64
        assert 4*m*m*F(2*m,2*m+1)**n<=F(1,4)
    return count


def test_orient(rng):
    count=0
    eps=F(1,500)
    for n in range(1,10):
        for _ in range(24):
            weights={0:ONE}
            nu=rng.randrange(1<<n)
            for j in range(2*n+5):
                s=rng.randrange(1,1<<n)
                x=scale(eps/F(16*n+40),(F(rng.randrange(-1,2)),F(rng.randrange(-1,2))))
                weights[s]=add(weights.get(s,ZERO),x)

            def q(w):
                y=ZERO
                for s,x in weights.items():
                    y=add(y,mul(x,prod(t for j,t in enumerate(w) if s>>j&1)))
                return y

            a=q([ONE]*n)
            for k in range(n):
                zi=[ONE]*n
                zi[k]=scale(-1,ONE)
                bi=mul(scale(1 if nu>>k&1 else -1,I),q(zi))
                A=scale(F(1,2),add(a,mul(I,bi)))
                B=scale(F(1,2),add(a,scale(-1,mul(I,bi))))
                assert (d2(B)>d2(A))==bool(nu>>k&1)
                da,db=(add(x,scale(F(1,16),(F(rng.randint(-2,2)),F(rng.randint(-2,2)))))
                       for x in (a,bi))
                ah=scale(F(1,2),add(da,mul(I,db)))
                bh=scale(F(1,2),add(da,scale(-1,mul(I,db))))
                assert (d2(bh)>d2(ah))==bool(nu>>k&1)
                count+=1

            coeff=[circle(F(rng.randint(-8,8),7)) for _ in range(n)]
            z=[mul(t,t) for t in coeff]
            w=[conj(t) if nu>>j&1 else t for j,t in enumerate(z)]
            phase=prod(t if nu>>j&1 else conj(t) for j,t in enumerate(coeff))
            f=mul(phase,q(w))
            assert abs(d2(f)-1)<=eps
            assert d2(f,mul(phase,a))<=eps**2

    # A tied z^j can be norm-one everywhere, while its polarization is
    # zero on a product of plus/minus local inputs; j=1 suffices here.
    for n in range(2,16,2):
        p=[ZERO,ONE]
        assert elementary(p,[ONE]*(n//2)+[scale(-1,ONE)]*(n//2))==ZERO
        assert elementary(p,[I]*n)==I
    return count


if __name__=='__main__':
    rng=Random(27920261129)
    a=test_taylor(rng)
    b=test_orient(rng)
    print("PASS",a,"Taylor-polarization examples;",b,
          "exact/noisy orientation recoveries; 5 tail checks")
