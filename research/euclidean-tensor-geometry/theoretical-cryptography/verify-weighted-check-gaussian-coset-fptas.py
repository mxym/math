#!/usr/bin/env python3
"""Artificial fixtures for the weighted-neighborhood forward theorem.

Exact rational tests for series support and recurrence, plus small
Fourier-vs-direct probability checks (mpmath).
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import mpmath as mp

mp.mp.dps=75

def fixture(q,n,H,l):
    N=[{i} for i in range(n)]
    for h in H:
        s={i for i in range(n) if h[i]%q}
        for i in s: N[i]|=s
    A=[7*F(1,2**e) for e in l]
    assert all(sum(A[j] for j in N[i])<F(1,32) for i in range(n))
    U=[list(i for i in range(n) if (s>>i)&1) for s in range(1<<n)]
    C=[u for u in product(range(q),repeat=n)
       if all(sum(a*b for a,b in zip(u,h))%q==0 for h in H)]
    tab={}
    for s,sites in enumerate(U):
        d=defaultdict(F)
        for u in C:
            if any(u[i] for i in range(n) if not ((s>>i)&1)): continue
            ms=[min(k,q-k) for k in u]
            e=sum(a*b*b for a,b in zip(l,ms))
            d[e]+= F((-1)**sum((i+1)*m for i,m in enumerate(ms)),2**(2*e))
        tab[s]=dict(d)
    return N,A,U,C,tab

def series_log(p,L):
    z={j:x for j,x in p.items() if 0<j<=L and x}
    pwr={0:F(1)}
    r=defaultdict(F)
    for a in range(1,L+1):
        new=defaultdict(F)
        for i,x in pwr.items():
            for j,y in z.items():
                if i+j<=L: new[i+j]+=x*y
        pwr={j:x for j,x in new.items() if x}
        if not pwr: break
        for j,x in pwr.items(): r[j]+=F((-1)**(a+1),a)*x
    return {j:x for j,x in r.items() if x}

def isconn(N,W):
    if not W: return False
    S={next(iter(W))}
    while True:
        S0=S|{j for i in S for j in N[i] if j in W}
        if S0==S: return S==W
        S=S0

def exact_checks():
    rec=mob=0
    for q,n,H,l in (
      (4,4,((1,1,0,0),(0,0,2,2)),(12,15,14,15)),
      (6,5,((2,3,0,0,0),(0,1,1,0,0),(0,0,0,2,4)),(14,17,14,14,14)),
      (7,4,((1,1,1,0),(0,0,1,2)),(13,13,15,13)),
      (8,4,((1,2,0,1),(0,6,1,0)),(14,15,17,14)),
      (9,3,((0,0,0),),(10,11,18)),
      (3,4,((1,1,1,1),),(13,13,13,13)),
    ):
        N,A,U,C,tab=fixture(q,n,H,l)
        L=57
        logs={s:series_log(p,L) for s,p in tab.items()}
        connected=defaultdict(F)
        for s,p in tab.items():
            W=set(U[s])
            for z in (-2,-1,1,2):
                def ev(p): return sum(a*z**k for k,a in p.items())
                den=ev(p)
                assert den>0
                for i in W:
                    f=ev(tab[s^(1<<i)])
                    assert abs(den/f-1)<=4*A[i]
                    rec+=1
            B=defaultdict(F)
            for t in tab:
                if t&s!=t: continue
                for j,x in logs[t].items():
                    B[j]+=(-1)**((s^t).bit_count())*x
            B={j:x for j,x in B.items() if x}
            if not isconn(N,W): assert not B
            assert all(j>=sum(l[i] for i in W) for j in B)
            if isconn(N,W) and sum(l[i] for i in W)<=L:
                for j,x in B.items(): connected[j]+=x
            mob+=1
        assert {j:x for j,x in connected.items() if x}==logs[(1<<n)-1]
    return rec,mob

def forward_checks():
    ncase=0
    for q in (3,4,6,8,11):
        n=3
        H=((2,0,1),(0,2,2))
        t=[mp.mpf(20),mp.mpf("22.5"),mp.mpf(24)]
        C=[u for u in product(range(q),repeat=n) if
           all(sum(x*y for x,y in zip(u,h))%q==0 for h in H)]
        U=list(product(range(q),repeat=n))
        spec=[]
        for Ti in t:
            vv=[mp.fsum(mp.exp(-Ti*j*j) for j in range(-14,15) if j%q==k)
                for k in range(q)]
            spec.append([v/vv[0] for v in vv])
        pmf=[[mp.fsum(spec[i][k]*mp.cos(2*mp.pi*k*j/q) for k in range(q))/q for j in range(q)]
             for i in range(n)]
        for v in ((0,0,0),(1,1,1),(2,0,1),(q-1,1,0)):
            p1=mp.fsum(mp.fprod(pmf[i][x[i]] for i in range(n))
                       for x in U if all(sum(u[i]*(x[i]-v[i]) for i in range(n))%q==0 for u in C))
            p2=mp.fsum(mp.fprod(spec[i][u[i]] for i in range(n))*
                       mp.cos(2*mp.pi*sum(u[i]*v[i] for i in range(n))/q) for u in C)/len(C)
            assert p1>0 and abs(p1-p2)<mp.mpf("1e-69")
            ncase+=1
    return ncase

if __name__=="__main__":
    print("PASS",exact_checks(),"exact deletion and Mobius checks;",forward_checks(),"Gaussian fiber checks")
