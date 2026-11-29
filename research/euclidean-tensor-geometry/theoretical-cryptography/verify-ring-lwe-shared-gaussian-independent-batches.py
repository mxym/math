#!/usr/bin/env python3
"""Synthetic exact covariance and normal-profile checks; not a proof or solver."""
from fractions import Fraction as F
from math import erf, log, sqrt, exp, pi
from cmath import exp as cexp

# Independent exact covariance reconstruction in row coordinates.
cov = 0
for m in range(2,31):
    for a in range(41):
        c = F(a,40)
        v0 = max(0,1-m*c)
        v1 = 1-max(0,m*c-1)/F(m-1)
        zdiag = v1 + (v0-v1)/m
        zoff = (v0-v1)/m
        assert zdiag == 1-c
        assert zdiag+c == 1
        assert (m-1)*(zoff+c)+1 == max(1,m*c)
        assert 1-(zoff+c) == v1
        assert (zoff+c == 0) == (m*c <= 1)
        assert 0 <= v1 <= 1
        cov += 1

# Real trigonometric projector: independently reconstruct full complex DFT
# projector, keeping sign-closed sets of frequencies.
ranks = pairs = 0
for m in range(2,24):
    for k in range(1,m+1):
        if m == k:
            modes = set(range(m))
        else:
            modes = set(range(1,k//2+1))
            modes |= {(-a) % m for a in list(modes)}
            if k % 2:
                modes.add(0)
        assert len(modes) == k
        assert all((-a) % m in modes for a in modes)
        proj = [sum(cexp(2j*pi*a*b/m) for a in modes)/m for b in range(m)]
        assert abs(proj[0]-k/m) < 1e-12
        for b in range(m):
            assert abs(proj[b].imag) < 1e-11
            assert abs(sum(proj[j]*proj[(b-j)%m] for j in range(m))-proj[b]) < 1e-11
            pairs += 1
        ranks += 1

# Isotropic radial event crossing, independent d=1 and d=2 closed forms.
cdf = {1: lambda x: erf(sqrt(x/2)), 2: lambda x: -__import__('math').expm1(-x/2)}
windows = 0
for d, fun in cdf.items():
    for b in range(1,30):
        delta = b/17
        lam = 1+delta
        r2 = d*log(lam)*lam/delta
        profile = fun(r2)-fun(r2/lam)
        assert 0 < profile < 1
        assert abs(-d*log(lam)/2+delta*r2/(2*lam)) < 1e-12
        aff = (2*sqrt(lam)/(1+lam))**(d/2)
        assert 1-aff <= profile+1e-12
        for m in [3,4,5,10,100,1000,10000]:
            if delta < m-1:
                x = delta/(m-1)
                piece = -x-__import__('math').log1p(-x)
                assert 0 < piece <= x*x/(2*(1-x))+1e-14
                assert sqrt((m-1)*d*piece/4) <= delta*sqrt(d/(8*(m-1)*(1-x)))+1e-10
                windows += 1

print("PASS exact marginal/covariance rows, spectral ranks and projector entries, finite profile rows:",
      cov, (ranks,pairs), windows)
