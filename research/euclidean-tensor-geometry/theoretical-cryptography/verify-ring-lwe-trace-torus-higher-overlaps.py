#!/usr/bin/env python3
"""Exact toy alignment/DP checks and small declared-density quadrature."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, pi, sqrt, log
from random import Random

rng = Random(1903)


def energy(a, z):
    A = sum(a)
    return sum(t*x*x for t,x in zip(a[1:],z)) - sum(
        t*x for t,x in zip(a[1:],z))**2/A


def hist_dp(b, S, a, T):
    m, d = len(b), len(S)
    q = {(0,)*d: Counter({F(0):1})}
    rr = tuple(product(range(-T,T+1), repeat=d))
    for row in b:
        r = defaultdict(Counter)
        weights = [(z, energy(a, [F(zz)-cc for zz,cc in zip(z,row)])) for z in rr]
        for u, h in q.items():
            for z, e in weights:
                v = tuple(uu+zz for uu,zz in zip(u,z))
                for h0,mul in h.items():
                    r[v][h0+e] += mul
        q = r
    return q.get(S, Counter())


def hist_brute(b, S, a, T):
    m, d = len(b), len(S)
    h = Counter()
    for dat in product(range(-T,T+1), repeat=m*d):
        if tuple(sum(dat[i*d+j] for i in range(m)) for j in range(d))!=S:
            continue
        e = sum(energy(a, [F(dat[i*d+j])-b[i][j] for j in range(d)]) for i in range(m))
        h[e] += 1
    return h


def randq():
    return F(rng.randrange(-12,13), rng.choice((1,3,5,11)))


def centers(m,d,S):
    b = [[randq() for _ in range(d)] for _ in range(m-1)]
    b.append([S[j]-sum(row[j] for row in b) for j in range(d)])
    return b


def conditional_checks():
    total=0
    for m,k in product(range(2,8),range(2,7)):
        for rollout in range(16):
            a = sorted([F(2)**rng.randrange(-90,91) for _ in range(k)],reverse=True)
            d = k-1
            S = tuple(rng.randrange(m) for _ in range(d))
            b=centers(m,d,S)
            z=centers(m,d,S)
            x = [[zz-bb for zz,bb in zip(zr,br)] for zr,br in zip(z,b)]
            A = sum(a)
            peak = max(abs(v) for row in x for v in row)
            checked=0
            for j in range(d):
                aj=a[j+1]
                K=aj*(1-aj/A)
                lam = [F(0) if r==j else a[r+1]/(A-aj) for r in range(d)]
                assert sum(lam)<=1-F(1,k) and 1/K<=2/aj
                u = [br[j]+sum(la*xx for la,xx in zip(lam,xr)) for br,xr in zip(b,x)]
                assert sum(u)==S[j]
                for i in range(m):
                    row = x[i][:]
                    scalar = randq()
                    z0 = row[j]+b[i][j]
                    row[j]=scalar-b[i][j]
                    assert energy(a,row)-energy(a,x[i])==K*((scalar-u[i])**2-(z0-u[i])**2)
                    if abs(x[i][j])==peak:
                        assert abs(z0-u[i])>=peak/k
                        checked+=1
                    total+=1
            assert checked
            v0=randq()
            row=[0]+x[0]
            mu=sum(x0*y0 for x0,y0 in zip(a,row))/A
            assert sum(aa*(v0-rr)**2 for aa,rr in zip(a,row))==A*(v0-mu)**2+energy(a,x[0])
    return total


def row_check():
    total=cases=0
    for m,d in ((2,1),(2,2),(3,1),(3,2),(4,1)):
        for S in product(range(m),repeat=d):
            for rep in range(2):
                a=sorted([F(2)**rng.randrange(-20,21) for _ in range(d+1)],reverse=True)
                b=centers(m,d,S)
                h=hist_dp(b,S,a,1)
                j=hist_brute(b,S,a,1)
                assert h==j and sum(h.values())>0
                cases+=1
                total+=sum(h.values())
    return cases,total


def transpose_checks():
    num=0
    for m,k,is_dual in product(range(2,8),range(2,8), (False,True)):
        for rep in range(8):
            z=[[rng.randrange(-7,8) for _ in range(m)] for _ in range(k-1)]
            c=[centers(m,1,(0,)) for _ in range(k)]
            z.insert(0,[0]*m)
            s=[]
            for zc in z:
                if is_dual:
                    mean=F(sum(zc),m)
                    S=sum(zc)%m
                    zr=[x-(sum(zc)-S)//m for x in zc]
                    pp=[x-mean for x in zc]
                    assert sum(zr)==S and pp==[x-F(S,m) for x in zr]
                    s.append(pp)
                else:
                    zc[-1]=-sum(zc[:-1])
                    s.append(zc)
            error=[[F(x)+q[0] for x,q in zip(zc,cc)] for zc,cc in zip(s,c)]
            mu=[sum(zz)/k for zz in zip(*error)]
            ac=sum((x-v)**2 for q in error for x,v in zip(q,mu))
            coeff=[]
            for row in error:
                yy=row[:-1] if not is_dual else [x-row[-1] for x in row[:-1]]
                coeff.append(yy)
            means=[sum(zz)/k for zz in zip(*coeff)]
            e=F(0)
            for yy in coeff:
                pp=[x-v for x,v in zip(yy,means)]
                e+=sum(x*x for x in pp)+sum(pp)**2 if not is_dual else sum(x*x for x in pp)-sum(pp)**2/m
            assert ac==e
            num+=1
    return num


def circle_overlap():
    num=0
    for scale,ss in product((sqrt(2),1/sqrt(2)),
            ((.26,.26),(.42,.42,.42),(.23,.72,.35),(.31,.12,.51),(.12,.42,.63,.69))):
        k=len(ss)
        cc=[scale*(j*0.19-0.27) for j in range(k)]
        a=[1./s**2 for s in ss]
        A=sum(a)

        def integrand(j,N):
            x=scale*j/N
            p=1.
            for ai, sc, ci in zip(a,ss,cc):
                p*=scale/sc * sum(exp(-pi*ai*(x-ci-z*scale)**2) for z in range(-6,7))
            return p

        N=2048
        sand=sum((1 if j in (0,N) else 4 if j%2 else 2)*integrand(j,N) for j in range(N+1))/(3*N)
        zsum=0.
        for zz in product(range(-6,7),repeat=k-1):
            x=[z0*scale+ci-cc[0] for z0,ci in zip(zz,cc[1:])]
            first=sum(aa*x0*x0 for aa,x0 in zip(a[1:],x))
            proj=sum(aa*x0 for aa,x0 in zip(a[1:],x))**2/A
            zsum+=exp(-pi*(first-proj))
        rhs=scale**(k-1)*product_f(1./sc for sc in ss)/sqrt(A)*zsum
        assert abs(log(rhs)-log(sand))<3e-9,(scale,ss,rhs,sand)
        num+=1
    return num


def product_f(it):
    out=1.
    for x in it:
        out*=x
    return out


if __name__ == "__main__":
    print("conditional rational energy checks:",conditional_checks())
    print("row-histogram cases and total retained points:",*row_check())
    print("exact transpose and alias charts:",transpose_checks())
    print("declared circle integral checks:",circle_overlap())
    print("PASS")
