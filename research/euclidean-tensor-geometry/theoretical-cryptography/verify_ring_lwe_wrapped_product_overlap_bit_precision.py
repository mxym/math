"""Synthetic replay for the population-overlap bounds; not a law evaluator."""
from fractions import Fraction as F
from itertools import product
from math import cos, log, pi, sqrt


def add(z,w):
    return (z[0]+w[0],z[1]+w[1])


def neg(z):
    return (-z[0],-z[1])


def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]


def sq(z):
    return z[0]**2+z[1]**2


def mode(z,k):
    y=(F(1),F(0))
    for _ in range(k):
        y=mul(y,z)
    a=sq(z)**((k*k-k)//2)
    return (a*y[0],a*y[1])


def cancellations():
    tau=F(1,2**20)
    ratio=F(3,2)**4*tau**5
    assert 32*tau**3/(1-ratio) < 100*tau**3
    assert 2*tau+8*tau**4/(1-F(3,2)**2*tau**5) < 3*tau
    b=1-3*tau
    assert 3*tau/b < 20*tau and 3*tau/b**2 < 20*tau
    assert 3*tau/b**2+2*(3*tau)**2/b**3 < 20*tau
    assert 100*tau**3+4*(2+100*tau**3)*20*tau < 300*tau < F(1,100)
    dots=[(tau*x/7,tau*y/7) for x,y in product(range(-3,4),repeat=2)]
    shifts=((tau/2**32,F(0)),(F(0),tau/2**70),(tau/17,-tau/19))
    hits=0
    for z,w,k in product(dots,dots,range(1,5)):
        a=sq(add(z,neg(w)))
        assert sq(add(mode(z,k),neg(mode(w,k)))) <= k**4*tau**(2*k*k-2)*a
        hits+=1
    for z,v,k in product(dots,shifts,range(1,9)):
        w=add(z,v)
        assert sq(z)<=tau*tau and sq(w)<=tau*tau
        a=sq(v)
        assert sq(add(mode(z,k),neg(mode(w,k)))) <= k**4*tau**(2*k*k-2)*a
        hits+=1
    return hits


def linear(poly,b):
    # Multiply by X-b exactly.
    out=[F(0)]*(len(poly)+1)
    for j,v in enumerate(poly):
        out[j] -= b*v
        out[j+1] += v
    return out


def cardinal():
    count=0
    for k in range(2,26):
        xs=[F(2*j,k-1)-1 for j in range(k)]
        ws=[]
        for i,x in enumerate(xs):
            p,den=[F(1)],F(1)
            for j,y in enumerate(xs):
                if i!=j:
                    p=linear(p,y)
                    den *= x-y
            ws.append(sum(2*v/(j+1) for j,v in enumerate(p) if j%2==0)/den)
        assert sum(abs(w) for w in ws) <= 2*6**(k-1)
        for j in range(k):
            assert sum(w*x**j for w,x in zip(ws,xs)) == (F(2,j+1) if j%2==0 else 0)
            count += 1
    return count


def spectral_tail():
    cnt=0
    for P,r,i in product((1,13,57,117),(1,3,29,175),(7,20,100)):
        d=F(1,2**i)
        exponent=(2*(P+12)+r-1)//r
        U=int(10**6/d) * 2**exponent
        assert F(10**6,1)/(U*d)<=F(1,2**exponent)
        assert r*exponent >= 2*(P+12)
        k=2*(P+U.bit_length()+20)
        assert 64*(U+1)*F(3,8)**k < F(1,2**(P+12))
        cnt+=1
    return cnt


def toy_inversion():
    # This is a finite-alphabet Cauchy-transform check, unrelated to ring data.
    p=(.25,.5,.25)
    q=(.5,.375,.125)
    for n in (1,2,3):
        ledger=[]
        target=0.0
        for x in product(range(3),repeat=n):
            a,b = 1.,1.
            for j in x:
                a *= p[j]
                b *= q[j]
            target += min(a,b)
            ledger.append((sqrt(a*b),log(a/b)))
        U,N=90.,18000
        v=0.0
        for k in range(N):
            u=(k+.5)*U/N
            v+=sum(a*cos(u*b) for a,b in ledger)/(u*u+.25)
        v *= U/(N*pi)
        assert abs(v-target) < 1/(pi*U)+1e-6
    return 3


if __name__=='__main__':
    print('PASS near-cancelling harmonic pairs / exact quadrature / cutoffs / inversion:',
          cancellations(),cardinal(),spectral_tail(),toy_inversion())
