#!/usr/bin/env python3
"""Toy forward-law checks; they do not replace the asymptotic argument.

Requires mpmath. Exact rational checks for the balanced sign calculus and
high-precision bounded-series checks for the circular/grid Fourier formulas.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import mpmath as mp

mp.mp.dps = 70

def rational_checks():
    count = 0
    for n in (2, 4, 6, 8):
        signs = [tuple(1 if i in C else -1 for i in range(n))
                 for C in combinations(range(n), n//2)]
        for k in range(n+1):
            ref = F(0) if k % 2 else F((-1)**(k//2)*comb(n//2,k//2),comb(n,k))
            assert sum(prod(a[:k]) for a in signs)/F(len(signs)) == ref
        for s in (F(1,8), F(1,3)):
            S2 = F(0)
            for x in product((-s,s),repeat=n):
                D = sum(prod(1+a[i]*x[i] for i in range(n)) for a in signs)/len(signs)
                c = [F(1)]
                for g in x:
                    r = [F(0)]*(len(c)+1)
                    for j,v in enumerate(c):
                        r[j] += v*(1-g)
                        r[j+1] += v*(1+g)
                    c = r
                assert D == c[n//2]/len(signs)
                S2 += (D-1)**2
                count += 1
            expected = sum(s**(4*k)*F(comb(n//2,k)**2,comb(n,2*k)) for k in range(1,n//2+1))
            assert S2/(2**n) == expected <= s**4/(1-s**4)
    return count

def spectral_checks():
    cases = 0
    for q in (2,3,4,5,6,7,8,13,53,None):
        # N=67 trapezoids represent circle integrals in these finite-mode
        # fixtures up to negligible terms; the denominator is the circle's.
        Q = q or 67
        xs = [mp.mpf(j)/Q for j in range(Q)]
        modes = [[2*mp.cos(2*mp.pi*k*x) for x in xs] for k in range(21)]
        psi1,psi2 = modes[1:3]
        av = lambda a: mp.fsum(a)/Q
        norm = lambda a: max(map(abs,a))
        beta1 = av([p*p for p in psi1])
        assert mp.almosteq(beta1,4 if q==2 else 2)
        if q not in (2,3):
            assert abs(av([a*b for a,b in zip(psi1,psi2)])) < mp.mpf("1e-60")
            beta2 = av([p*p for p in psi2])
            assert mp.almosteq(beta2,4 if q==4 else 2)
        def p(r):
            z = 1+sum(2*r**(k*k) for k in range(1,21) if q is not None and k%q==0)
            w = [r**(k*k) for k in range(1,21)]
            return [(1+mp.fsum(w[k-1]*modes[k][j] for k in range(1,21)))/z for j in range(Q)]
        def m1(r):
            return av([a*b for a,b in zip(psi1,p(r))])
        for r0 in ("0.1","0.03","0.004"):
            r = mp.mpf(r0)
            for h0 in ("0.4","0.003","1e-12"):
                h=mp.mpf(h0)
                s, t = p(r*mp.exp(h)), p(r*mp.exp(-h))
                pp=[(a+b)/2 for a,b in zip(s,t)]
                g=[(b-a)/(a+b) for a,b in zip(s,t)]
                v=av([x*y*y for x,y in zip(pp,g)])
                B=r*(mp.cosh(h)-1)
                delta=[a-b for a,b in zip(pp,p(r))]
                assert norm([a-B*b for a,b in zip(delta,psi1)]) < 80*r**4*h*h
                assert abs(v/(r*mp.sinh(h))**2-beta1) < 40*r
                want=av([a*b for a,b in zip(pp,psi1)])
                star=mp.findroot(lambda z:m1(z)-want,(r*mp.mpf(".85"),r*mp.mpf("1.25")))
                assert abs(m1(star)-want) < mp.mpf("1e-62")
                delta=[a-b for a,b in zip(pp,p(star))]
                if q in (2,3):
                    assert norm(delta) < mp.mpf("1e-62")
                else:
                    A=r**4*mp.sinh(h)**2*(6+7*mp.sinh(h)**2)
                    assert abs(A-r**4*(mp.cosh(4*h)-mp.cosh(h)**4)) < mp.mpf("1e-61")
                    assert norm([a-A*b for a,b in zip(delta,psi2)]) < 400*r**9*h*h
                    assert abs(av([a*b for a,b in zip(delta,psi1)])) < mp.mpf("1e-62")
                cases += 1
    return cases

if __name__=="__main__":
    print("PASS",rational_checks(),"exact balanced identities;",spectral_checks(),"high-precision grid fixtures")
