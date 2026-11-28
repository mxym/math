#!/usr/bin/env python3
"""Bounded artificial checks of Fourier frequencies and entropy formulas.

Requires mpmath; the limiting and exact-uniform conclusions are proved in
the accompanying text, not certified by these numerical examples.
"""
from fractions import Fraction as F
from math import comb, prod
import mpmath as mp

mp.mp.dps=58

def mom(q, k):
    # Integral of (chi+chi^-1)^k from expansion of a Laurent polynomial.
    return sum(comb(k,j) for j in range(k+1) if (2*j-k)%q==0)

def feature_checks():
    n=0
    for q in range(3,41):
        assert mom(q,1)==0 and mom(q,2)==2
        assert mom(q,3)==(2 if q==3 else 0)
        for k in range(2,15):
            assert mom(q,k) <= 2**k
            n+=1
        if q==3: continue
        for phase in ("0","0.44","1.27"):
            xs=[mp.cos(2*mp.pi*j/q+mp.mpf(phase)) for j in range(q)]
            for s in ("0.0001","0.41","1.87","3.7"):
                s=mp.mpf(s)
                mgf=mp.fsum(mp.exp(s*x) for x in xs)/q
                assert mgf<=mp.cosh(s/2)**2+mp.mpf("1e-54")
                assert mp.cosh(s/2)**2<mp.exp(s*s/4)
                n+=1
    for k in range(1,31):
        gauss=prod(range(1,2*k,2))
        assert 3**(k-1)<=gauss
        assert (3**(k-1)==gauss)==(k<=2)
    return n

def Ent(d):
    return mp.fsum(x*mp.log(x) for x in d if x)/len(d)

def pure_checks():
    count=0
    for r in (3,4,5):
        for lam0 in ("0.01","0.07","0.15"):
            lam=mp.mpf(lam0)
            assert lam<=F(1,r).numerator/F(1,r).denominator
            for t0 in ("0.01","0.003","0.0001","0.000002"):
                t=mp.mpf(t0)
                Z=(mp.cosh(mp.sqrt(r)*t)+r-1)/r
                mu=[mp.exp(mp.sqrt(r)*t)/Z,mp.exp(-mp.sqrt(r)*t)/Z]+[1/Z]*(2*r-2)
                m=mp.sqrt(r)*mp.sinh(mp.sqrt(r)*t)/(mp.cosh(mp.sqrt(r)*t)+r-1)
                expected=mp.sqrt(r)*(mu[0]-mu[1])/(2*r)
                assert abs(expected-m)<mp.mpf("1e-55")
                assert abs(Ent(mu)-(t*m-mp.log(Z)))<mp.mpf("1e-54")
                g=m*mp.sqrt(r)
                out=[1+lam*g,1-lam*g]+[mp.mpf(1)]*(2*r-2)
                # r=3 is the strict-quartic degeneracy; r>=4 also has C_S>1.
                assert Ent(out)>lam**2*Ent(mu)
                if r==3:
                    assert mp.log(Z)<t*t/2
                else:
                    assert mp.log(Z)>t*t/2
                count+=1
    for q in (3,):
        g=[2*mp.cos(2*mp.pi*j/q) for j in range(q)]
        for t in (mp.mpf("0.01"),mp.mpf("0.00001")):
            a=[1+t*x for x in g]
            for lam in (mp.mpf("0.15"),mp.mpf("0.55"),mp.mpf("0.95")):
                assert Ent([1+lam*t*x for x in g])>lam**2*Ent(a)
                count+=1
    return count

def grid_checks():
    checks=0
    for q in (4,5,6,7,8,9,13,16,31,61):
        for t0 in ("2.8","4.1","6.5"):
            t=mp.mpf(t0)
            es={k:mp.exp(-t*k*k) for k in range(-18,19)}
            Z=mp.fsum(v for k,v in es.items() if k%q==0)
            spec=[mp.fsum(v for k,v in es.items() if (k-j)%q==0)/Z for j in range(q)]
            assert abs(spec[1]*mp.exp(t)-1)<5*mp.exp(-8*t)
            assert mp.fsum(spec[2:q-1])<3*mp.exp(-4*t)
            K=[mp.fsum(spec[k]*mp.cos(2*mp.pi*k*j/q) for k in range(q))/q for j in range(q)]
            assert all(x>0 for x in K) and mp.almosteq(sum(K),1)
            for tag in range(5):
                row=[1+((j*j+7*j+tag*(j+1))%(3+tag)) if (j+tag)%3 else (tag+1) for j in range(q)]
                mu=[mp.mpf(x)*q/sum(row) for x in row]
                out=[mp.fsum(mu[j]*K[(i-j)%q] for j in range(q)) for i in range(q)]
                assert Ent(out) <= spec[1]**2*Ent(mu)+mp.mpf("1e-50")
                checks+=1
    return checks

if __name__=="__main__":
    print("PASS",feature_checks(),"feature/moment fixtures;",
          pure_checks(),"pure-block obstructions;",grid_checks(),"folded-grid entropy fixtures")
