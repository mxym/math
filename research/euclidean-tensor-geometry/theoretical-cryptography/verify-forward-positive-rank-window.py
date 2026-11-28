#!/usr/bin/env python3
"""Bounded, synthetic certificates for the forward rank-window note."""
from fractions import Fraction as F
from itertools import product
from math import atanh, comb, erf, exp, lgamma, log, log1p, prod, sqrt
from random import Random

def masks(n):
    return range(1<<n)

def chi(s,x):
    return 1-2*((s&x).bit_count()%2)

def wht(f):
    n=len(f)
    return [sum(v*chi(s,x) for x,v in enumerate(f))/n for s in range(n)]

def check_amplitudes():
    ctr=0
    for a,b in ((F(24,25),F(7,25)),(F(12,13),F(5,13)),(F(4,5),F(3,5))):
        assert a*a+b*b==1
        rho=2*a*b
        for n in range(1,7):
            f=[(1+rho)**(n-x.bit_count())*(1-rho)**x.bit_count() for x in masks(n)]
            for d in range(n+1):
                h=[sum(a**(n-s.bit_count())*b**s.bit_count()*chi(s,x)
                       for s in masks(n) if s.bit_count()<=d) for x in masks(n)]
                norm=sum(v*v for v in h)/(1<<n)
                assert 1-norm==sum(comb(n,j)*b**(2*j)*a**(2*(n-j)) for j in range(d+1,n+1))
                g=[v*v/norm for v in h]
                assert sum(g)==1<<n
                assert all(v>=0 for v in g)
                assert all(v>=0 and (v==0 or s.bit_count()<=2*d) for s,v in enumerate(wht(g)))
                tv=sum(abs(u-v) for u,v in zip(f,g))/(2*(1<<n))
                assert tv*tv<=1-norm
                ctr+=1
    return ctr

def check_chi2():
    ctr=0
    for t in (F(1,2),F(1,3),F(1,4),F(1,5),F(2,3),F(1,10)):
        rho=t*t
        k=1+2*rho/(1+rho)
        for n in range(1,5):
            # All latent configurations give equal chi-square by translation.
            w=0
            a=sum(prod(((1+t*chi(1,(x>>i)&1))*(1+t*chi(1,(y>>i)&1))/4)**2
                       /((1+rho*chi(1,((x^y)>>i)&1))/4) for i in range(n))
                  for x in masks(n) for y in masks(n))
            assert a==k**n
            ctr+=1
    return ctr

def diag_spectrum_checks():
    rng=Random(317)
    cases=0
    for dl,dr,dw in product(range(2),range(2),range(1,3)):
        U,V,W=[1<<d for d in (dl,dr,dw)]
        for _ in range(8):
            fl=[[F(rng.randint(0,6)) for j in range(W)] for i in range(U)]
            fr=[[F(rng.randint(0,6)) for j in range(W)] for i in range(V)]
            for f,s in ((fl,U),(fr,V)):
                z=sum(sum(r) for r in f)/(s*W)
                if z==0:
                    f[0][0]=1
                    z=F(1,s*W)
                for i in range(len(f)):
                    f[i]=[a/z for a in f[i]]
            gl=[wht(row) for row in fl]
            gr=[wht(row) for row in fr]
            a=[(u,x) for u in range(U) for x in range(W)]
            b=[(v,y) for v in range(V) for y in range(W)]
            A=[[sum(fl[u][x^j]*fr[v][y^j] for j in range(W))/W for v,y in b] for u,x in a]
            assert all(A[i][j]==sum(gl[u][s]*gr[v][s]*chi(s,x^y) for s in range(W))
                       for i,(u,x) in enumerate(a) for j,(v,y) in enumerate(b))
            assert sum(sum(r) for r in A)==len(a)*len(b)
            G=[[sum(A[i][k]*A[j][k] for k in range(len(b)))/(len(a)*len(b))
                 for j in range(len(a))] for i in range(len(a))]
            eigen=[sum(r[s]**2 for r in gl)/U * sum(r[s]**2 for r in gr)/V for s in range(W)]
            assert sum(G[i][i] for i in range(len(a)))==sum(eigen)
            assert sum(x*x for row in G for x in row)==sum(e*e for e in eigen)
            cases+=1
    return cases

def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def check_characters():
    rng=Random(21)
    cases=0
    co,si=F(3,5),F(4,5)
    for n in range(1,6):
        for _ in range(12):
            f=[F(rng.randrange(1,8)) for _ in masks(n)]
            g=[F(rng.randrange(1,8)) for _ in masks(n)]
            f=[(1<<n)*x/sum(f) for x in f]
            g=[(1<<n)*x/sum(g) for x in g]
            fp,gp=wht(f),wht(g)
            lhs=[F(0),F(0)]
            rhs=[F(0),F(0)]
            for x,y in product(masks(n),repeat=2):
                c=(F(1),F(0))
                for i in range(n):
                    c=cmul(c,(co,si*chi(1<<i,x^y)))
                for j in range(2):
                    lhs[j]+=c[j]*f[x]*g[y]/(1<<(2*n))
            for s in masks(n):
                c=(F(1),F(0))
                for i in range(s.bit_count()):
                    c=cmul(c,(0,si))
                for j in range(2):
                    rhs[j]+=co**(n-s.bit_count())*c[j]*fp[s]*gp[s]
            assert lhs==rhs
            cases+=1
    return cases

def check_tv():
    # Numeric demonstration of the normal-profile limit, not its proof.
    cases=0
    for c in (.5,1,2,3):
        truth=erf(c/(2*sqrt(2)))
        for n in (16,81,625,4096):
            rho=c/sqrt(n)
            z=0.0
            for k in range(n+1):
                logbase=lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)-n*log(2)
                ll=(n/2)*log1p(-rho*rho)+(2*k-n)*atanh(rho)
                if ll>0:
                    z+=exp(logbase+ll)-exp(logbase)
            if n==4096:
                assert abs(z-truth)<.002
            assert 0<=z<=1
            cases+=1
    return cases


def check_group_factor():
    count=0
    for h in ((F(1),F(0),F(-1)),(F(2),F(-1),F(0),F(1),F(-2)),(F(4,3),F(-1,3),F(-1))):
        m=len(h)
        a=[m-1]+[-1]*(m-1)
        assert sum(h)==0
        for t in (F(1,5),F(1,10),F(1,20)):
            for x,y in product(range(m),repeat=2):
                p=(1+t*t*h[(x+y)%m])/(m*m)
                cond=[(1+t*a[(x-w)%m])*(1+t*h[(y+w)%m])/(m*m) for w in range(m)]
                assert all(q>0 for q in cond)
                assert sum(cond)/m==p
                count+=1
    return count

def check_group_amplitude():
    from cmath import exp as cexp
    from math import pi
    m=3
    h=(1.,-.25,-.75)
    wins=0
    for rho in (.1,.4):
        for n in range(1,5):
            xs=list(product(range(m),repeat=n))
            oo=len(xs)
            D=[prod(1+rho*h[x] for x in z) for z in xs]
            A=[sqrt(z) for z in D]
            B=[[cexp(2j*pi*sum(x*y for x,y in zip(s,z))/m) for z in xs] for s in xs]
            f=[sum(A[i]*v.conjugate() for i,v in enumerate(row))/oo for row in B]
            beta=1-(sum(sqrt(1+rho*x) for x in h)/m)**2
            for d in range(n+1):
                keep=[sum(z!=0 for z in s)<=d for s in xs]
                V=[sum(f[i]*B[i][j] for i in range(oo) if keep[i]) for j in range(oo)]
                assert max(abs(v.imag) for v in V)<1e-10
                norm=sum(v.real*v.real for v in V)/oo
                tail=sum(comb(n,k)*beta**k*(1-beta)**(n-k) for k in range(d+1,n+1))
                assert abs(1-norm-tail)<1e-10
                C=[v.real*v.real/norm for v in V]
                chat=[sum(C[i]*v.conjugate() for i,v in enumerate(row))/oo for row in B]
                assert all(abs(v)<1e-10 or sum(z!=0 for z in ss)<=2*d for ss,v in zip(xs,chat))
                assert (sum(abs(x-y) for x,y in zip(D,C))/(2*oo))**2<=tail+1e-10
                wins+=1
    return wins

if __name__=="__main__":
    print("PASS amplitude, chi-square, cut spectrum, characters, numerical TV:",
          check_amplitudes(),check_chi2(),diag_spectrum_checks(),check_characters(),check_tv())
    print("PASS exact finite-group factor and numeric amplitude:",check_group_factor(),check_group_amplitude())
