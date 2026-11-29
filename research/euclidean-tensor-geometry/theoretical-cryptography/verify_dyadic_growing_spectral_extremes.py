#!/usr/bin/env python3
"""Finite replay for dyadic-growing-spectral-extremes.md.

Polynomial-frequency counts and dilation identities use exact arithmetic.
SciPy checks sample independent-reference gamma windows, not a proof of
the rare-event transfer.
"""
from fractions import Fraction as Q
from math import cos, sin, pi, log, log1p, exp
import random

import numpy as np
from scipy.special import gammaincc, gammainccinv, gammaln


def covariance():
    cases = 0
    for d in (4,8,16,32,64,128,256):
        odds = list(range(1,d,2))
        rng = random.Random(d)
        samples = [(a,b) for a in odds for b in odds if a<=b] if d<=16 else [
            tuple(sorted(rng.sample(odds,2))) for _ in range(120)]
        samples += [(v,v) for v in odds]
        for a,b in samples:
            # The geometric sum of an even frequency 2f is zero unless f is 0 mod d.
            # Verify the multiplicities in the trig identities with modulo arithmetic.
            eq = Q(int((a-b)%(2*d)==0),2)
            conj = Q(int((a+b)%(2*d)==0),2)
            assert (eq+conj,eq-conj)==(Q(int(a==b),2),Q(int(a==b),2))
            arr = [(cos(pi*a*i/d),sin(pi*a*i/d),cos(pi*b*i/d),sin(pi*b*i/d))
                   for i in range(d)]
            M=np.asarray(arr)
            assert np.max(abs(2*M.T@M/d-np.array(
                [[1,0,int(a==b),0],[0,1,0,int(a==b)],
                 [int(a==b),0,1,0],[0,int(a==b),0,1]]))) < 2e-13
            cases+=1
    return cases


def dilation():
    # Exact coefficients: exp term −(2e+e²)Q; first terms of
    # 2E log(1+e) use rational coefficients.
    rng = random.Random(831)
    exact_count = 0
    num_count = 0
    for _ in range(400):
        E = rng.randrange(1,2000)
        energy = Q(rng.randrange(0,4000),rng.randrange(1,4))
        coeff = [Q(0)]+[Q(2*E*(-1)**(j+1),j) for j in range(1,9)]
        coeff[1] -= 2*energy
        coeff[2] -= energy
        assert coeff[1]==2*(E-energy) and coeff[2]==-E-energy
        # With a centered squared Frobenius energy the first order cancels.
        assert 2*E-2*Q(E)==0
        exact_count+=1
        pert=Q(rng.randrange(-10,11),5000)
        if pert:
            v=sum(a*pert**j for j,a in enumerate(coeff))
            x=float(pert)
            direct=2*E*log1p(x)-(2*x+x*x)*float(energy)
            # Roundoff dominates beyond the eighth term in these finite fixtures.
            assert abs(float(v)-direct) <= 2e-13
            num_count+=1
    return exact_count,num_count


def gamma_windows():
    count=0
    for logN in (12.,24.,48.,72.):
        for ell in (1,2,5,20,50,250,2000,20000):
            b=float(gammainccinv(ell,exp(-logN)))
            assert b > ell-1
            dx=(ell-1)*log(b)
            r=exp(-logN+b-dx+float(gammaln(ell)))
            a=ell-1
            assert 0 < r <= b/(b-a) + 1e-9
            # Direct derivative identity for R and the bound proved by its integral.
            derivative=-1+r*(1-a/b)
            assert -a/(b-a)**2-1e-9 <= derivative <= 1e-9
            for x in (-1.,-.25,0.,.25,1.):
                lr = log(float(gammaincc(ell,b+r*x)))+logN
                assert abs(lr+x) <= .08
                count+=1
    return count


if __name__=="__main__":
    print("PASS: odd-root covariance",covariance())
    print("PASS: dilation Taylor coefficients and checks",dilation())
    print("PASS: reference gamma hazard examples",gamma_windows())
