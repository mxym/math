#!/usr/bin/env python3
"""Synthetic checks of positive mixtures, dyadic quotients and scalar quadrature.
Uses Python 3 and SymPy; no external inputs or cryptographic instance.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import cos, exp, log, pi, sqrt
from random import Random
from sympy import Poly, Symbol

rng = Random(918023)


def normalize(vals):
    return [F(v, sum(vals)) for v in vals]


def mixtures():
    cases = checked = hits = 0
    for _ in range(117):
        a, b, r = (rng.randrange(2, 9), rng.randrange(2, 9), rng.randrange(1, 8))
        pts = list(product(range(a), range(b)))
        p = dict(zip(pts, normalize([1 + rng.randrange(12) if x and y else 0 for x,y in pts])))
        pl = [sum(p[x,y] for y in range(b)) for x in range(a)]
        pr = [sum(p[x,y] for x in range(a)) for y in range(b)]
        wt = normalize([1+rng.randrange(15) for _ in range(r)])
        l = [normalize([1+rng.randrange(18) for _ in range(a)]) for _ in wt]
        rt = [normalize([1+rng.randrange(18) for _ in range(b)]) for _ in wt]
        ql = [sum(w*l[i][x] for i,w in enumerate(wt)) for x in range(a)]
        qr = [sum(w*rt[i][y] for i,w in enumerate(wt)) for y in range(b)]
        Q = {(x,y):sum(w*l[i][x]*rt[i][y] for i,w in enumerate(wt)) for x,y in pts}
        tv = sum(abs(p[e]-Q[e]) for e in pts)/2
        for eta, K, B in ((F(1,4), F(3,2), F(2)),
                          (F(2,3), F(5,4), F(9,8)),
                          (F(19,20), F(41,40), F(41,40))):
            good = [(x,y) for x,y in pts if pl[x] and pr[y] and ql[x]<=K*pl[x] and qr[y]<=K*pr[y]]
            assert 1-sum(p[e] for e in good)<=2/K
            hi = [(x,y) for x,y in pts if p[x,y]>(r/eta)*K*K*B*pl[x]*pr[y]]
            assert sum(pl[x]*pr[y] for x,y in hi)<=eta/(r*K*K*B)
            keep = [i for i,w in enumerate(wt) if w>=eta/r]
            assert sum(w for i,w in enumerate(wt) if i not in keep)<=eta
            for x,y in good:
                qp = sum(wt[i]*l[i][x]*rt[i][y] for i in keep)
                assert qp <= (r/eta)*ql[x]*qr[y] <= (r/eta)*K*K*pl[x]*pr[y]
                checked += 1
            assert sum(p[e] for e in hi)<=tv+eta+2/K+1/B
            hits += len(hi)
            cases+=1
    assert hits
    return cases, checked, hits


def collision():
    """Exact field toy verifies clipping, true-set lower and own term."""
    count = 0
    for q, k, ell in ((3,1,2),(3,2,3),(5,1,2)):
        vec = list(product(range(q),repeat=k))
        pts = list(product(range(q),repeat=ell))
        mats = list(product(vec,repeat=ell))
        inp, M = len(vec),len(pts)
        noise = dict(zip(pts, normalize([2**(2+sum(x))*(1+rng.randrange(7)) for x in pts])))
        K = {x:(w if w <= F(inp,M)*F(4,5) else F(0)) for x,w in noise.items()}
        alpha = sum(K.values())
        S2 = F(0)
        gain = F(5,4)
        large = {x for x,w in noise.items() if w> F(inp,M)*gain}
        for rows in mats:
            image = [tuple(sum(u*v for u,v in zip(a,s))%q for a in rows) for s in vec]
            exact = dict.fromkeys(pts,F(0))
            clipped = dict.fromkeys(pts,F(0))
            union = set()
            for h in image:
                for x in pts:
                    y=tuple((j+j1)%q for j,j1 in zip(h,x))
                    exact[y]+=noise[x]/inp
                    clipped[y]+=K[x]/inp
                    if x in large:
                        union.add(y)
            for h in set(image):
                for x,w in noise.items():
                    y=tuple((j+j1)%q for j,j1 in zip(h,x))
                    assert exact[y]>=w/inp
            assert sum(exact[y] for y in union)>=sum(noise[x] for x in large)
            assert F(len(union),M)<1/gain
            S2 += M*sum((v-alpha/M)**2 for v in clipped.values())
            count += 1
        assert S2/len(mats)==F(M,inp)*sum(w*w for w in K.values())-alpha**2/inp
    return count


def quotients():
    x=Symbol('x')
    checks=factors=0
    for q in (3,5,7,11,13,17,19,31):
        n0 = 32
        base = [j for j, e in Poly(x**n0+1,x,modulus=q).factor_list()[1]]
        for m in (1,2,4,8):
            lift = [Poly(f.as_expr().subs(x,x**m),x,modulus=q) for f in base]
            assert all(f.is_irreducible for f in lift)
            factors += len(lift)
            for num in range(1, min(4,len(base))):
                for sel in combinations(range(len(base)),num):
                    B=Poly(1,x,modulus=q)
                    L=Poly(1,x,modulus=q)
                    for j in sel:
                        B*=base[j]
                        L*=lift[j]
                    arr = [[rng.randrange(q) for _ in range(n0)] for j in range(m)]
                    X = Poly({(j+i*m,):arr[j][i] for j in range(m)
                              for i in range(n0)}, x, modulus=q)
                    Y = Poly(0,x,modulus=q)
                    for j,v in enumerate(arr):
                        H = Poly({(i,):a for i,a in enumerate(v)},x,modulus=q).rem(B)
                        Y += Poly({(j+m*i,):a for (i,),a in H.terms()},x,modulus=q)
                    assert Y == X.rem(L)
                    checks+=1
    return factors,checks


def scalar():
    def heat_positive(t,u):
        u%=1.
        return sqrt(pi/t)*sum(exp(-pi*pi*(u-j)**2/t) for j in range(-6,7))
    def heat_fourier(t,u):
        return 1.+2.*sum(exp(-t*h*h)*cos(2.*pi*h*u) for h in range(1,60))
    def integral(q,t,L,f,offset):
        H = W = 0.
        for i in range(L):
            u=(i+offset)/L
            pp=[f(t,(u+j)/q)/q for j in range(q)]
            m=sum(pp)
            for v in pp:
                x=-log(v/m)
                H+=v*x/L
                W+=v*x*x/L
        return H,W
    checks = 0
    for q,t in product((3,5,7),(.22,.4,.65,1.1)):
        m1=integral(q,t,512,heat_positive,0)
        m2=integral(q,t,1024,heat_fourier,.5)
        assert max(abs(v-w) for v,w in zip(m1,m2))<2e-12
        assert 0<m1[0]<log(q) and m1[1]-m1[0]**2>0
        checks += 1
    return checks


if __name__ == "__main__":
    print("PASS positive-mixture/field-collision/quotient/heat checks =",
          mixtures(),collision(),quotients(),scalar())
