#!/usr/bin/env python3
"""Exact finite checks and floating-point replays for power-basis rigidity."""
from cmath import exp, phase
from fractions import Fraction as Q
from math import log1p, pi, sin, sqrt


def circle(x, n):
    return abs((x+n/2) % n-n/2)


def u(x):
    return exp(2j*pi*x)


def dirichlet(x, n):
    if x == 0:
        return 1
    return exp(1j*pi*(n-1)*x/n)*sin(pi*x)/(n*sin(pi*x/n))


def log_nodes(n, a):
    s = n//4
    return [j+a*(log1p(circle(j-s,n))-log1p(circle(j+s,n)))
            for j in range(n)]


def spectral_rows():
    checked = 0
    for n in range(2, 47):
        for k in range(1, n):
            count = [0]*n
            for a in range(k):
                for b in range(k):
                    count[(a-b)%n] += 1
            assert count[0] == k and sum(count) == k*k
            assert n*count[0] - sum(count) == k*(n-k)
            checked += 1
    return checked


def rational_radial():
    checked = 0
    for n in range(2, 31):
        for q in range(1, 8):
            r = [1+Q((i*i+3*q*i)%13, 13*q*n) for i in range(n)]
            lo, hi = min(r), max(r)
            d = [sum(x**(2*k) for x in r) for k in range(n)]
            diff = sum((hi**(2*k)-lo**(2*k))/d[k] for k in range(n))
            main = sum((1-(lo/hi)**(2*k))/n for k in range(n))
            assert diff >= main >= (1-(lo/hi)**n)/3
            c = Q(1,9*q)
            z = 1+c/(8*n)
            assert z**n-1-(c/n)*sum(z**k for k in range(1,n)) < 0
            checked += 1
    return checked


def dyadic_lift(t):
    n = len(t)
    phases = [u(x-j) for j,x in enumerate(t)]
    prefix = [0j]
    for z in phases:
        prefix.append(prefix[-1]+z)
    def mu(a,b):
        return (prefix[b]-prefix[a])/(b-a)
    leaf = [None]*n
    count = 0
    # Pairwise orthogonal martingale increments, weighted by leaf counts.
    tree = [(0,n,phase(mu(0,n)),mu(0,n))]
    while tree:
        a,b,theta,z = tree.pop()
        if b == a+1:
            leaf[a] = theta
        else:
            m = (a+b)//2
            children = [(a,m),(m,b)]
            assert abs(sum((v-w)*mu(w,v) for w,v in children)-(b-a)*z)<2e-10
            loss = sum((v-w)*abs(mu(w,v)-z)**2 for w,v in children)
            residual = sum((v-w)*(1-abs(mu(w,v))**2) for w,v in children)
            assert abs((b-a)*(1-abs(z)**2)-loss-residual)<2e-8
            for w,v in children:
                zz=mu(w,v)
                tree.append((w,v,theta+phase(zz/z),zz))
            count += 1
    for j in range(n):
        k=(j+1)%n
        assert abs((leaf[k]-leaf[j])-2*pi*(t[k]-k-t[j]+j))<2e-9
    return count, max(leaf)-min(leaf)


def gram_and_energy(t, a):
    n=len(t)
    lam=[u(x-j) for j,x in enumerate(t)]
    w=[u(x/n) for x in t]
    exact=base=0.0
    count=0
    for i in range(n):
        for j in range(n):
            x=t[i]-t[j]
            A=dirichlet(x,n)
            assert abs(n*A*(1-w[i]*w[j].conjugate())-(1-lam[i]*lam[j].conjugate()))<2e-11
            if i!=j:
                assert abs(abs(A)**2-abs(lam[i]-lam[j])**2/(4*n*n*sin(pi*x/n)**2))<1e-13
                exact+=abs(A)**2
                base+=abs(lam[i]-lam[j])**2/(4*n*n*sin(pi*(i-j)/n)**2)
            count+=1
    mu=[sum(lam[j]*u(-k*j/n) for j in range(n))/n for k in range(n)]
    freq=sum(k*(n-k)*abs(mu[k])**2/n for k in range(n))
    assert abs(freq-base)<2e-11
    assert abs(exact-base)<max(12*a*base,2e-12)
    return count


def schur(n):
    dist=[[circle(i-j,n) for j in range(n)] for i in range(n)]
    r=[1+circle(j-n//4,n) for j in range(n)]
    maxrow=0
    for i in range(n):
        total=sum(abs(log1p(r[j]-1)-log1p(r[i]-1))*sqrt(r[i]/r[j])/dist[i][j]
                  for j in range(n) if j!=i)
        maxrow=max(maxrow,total)
    assert 0<maxrow<32
    return n


def main():
    print('exact radial/coefficient inequalities, Fourier multiplicities:',
          rational_radial(),spectral_rows())
    pairs=branches=rows=0
    for n in (4,8,12,16,24,32,48,64,96,128):
        a=0.035/(1+log1p(n))**2
        for t in ([j+0.5+a*(-1)**j for j in range(n)],log_nodes(n,a)):
            pairs+=gram_and_energy(t,a)
            branches+=dyadic_lift(t)[0]
        rows+=schur(n)
    for n in range(3,90,2):
        branches+=dyadic_lift([j+0.01*sin(17*j) for j in range(n)])[0]
    c,span=dyadic_lift(log_nodes(16384,0.075))
    assert span>2*pi  # Genuine phase winding; not merely a short-arc example.
    branches+=c
    print('commutator/energy entries, dyadic lift nodes, Schur rows:',pairs,branches,rows)


if __name__=='__main__':
    main()
