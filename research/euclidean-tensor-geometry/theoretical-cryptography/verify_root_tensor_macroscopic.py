#!/usr/bin/env python3
"""Finite and scalar checks for the root-tensor theta theorem."""
from itertools import combinations, product
from collections import Counter
from math import prod, exp, log, comb
from random import Random

R=Random(821325)

def allx(s):
    return list(product(*map(range,s)))

def extend_array(s,values):
    core=allx(tuple(n-1 for n in s))
    out={}
    for p in allx(s):
        out[p]=sum(v*prod((int(u==w)-int(u==n-1)) for u,w,n in zip(p,q,s))
                   for q,v in zip(core,values))
    return out

def lines(s):
    ans=[]
    for i,n in enumerate(s):
        minus=s[:i]+s[i+1:]
        for u in allx(minus):
            ans.append([u[:i]+(j,)+u[i:] for j in range(n)])
    return ans

def shell_checks():
    n=0
    for s in ((2,2,2,2),(2,2,2,3),(2,2,3,3),(2,2,2,2,3)):
        d=prod(k-1 for k in s)
        M=2**len(s)
        hist=Counter()
        for z in product(range(-2,3),repeat=d):
            X=extend_array(s,z)
            assert all(sum(X[p] for p in row)==0 for row in lines(s))
            E=sum(v*v for v in X.values())
            if E:
                assert E>=M
                hist[E]+=1
            n+=1
        assert hist[M]==2*prod(comb(a,2) for a in s)
    return n

def comp_checks():
    nset=ncomp=0
    for s in ((3,), (3,3),(2,2,3),(2,2,2,2)):
        X=allx(s)
        L=[set(a) for a in lines(s)]
        edges={p:{q for q in X if sum(x!=y for x,y in zip(p,q))==1} for p in X}
        for bits in range(1,1<<len(X)):
            S={p for i,p in enumerate(X) if bits>>i&1}
            if any(len(S&row)==1 for row in L):
                continue
            nset+=1
            T=set(S)
            while T:
                p=T.pop()
                J=[p]
                for u in J:
                    m=edges[u]&T
                    J.extend(sorted(m))
                    T-=m
                assert len(J) >= 2**len(s)
                assert all(len(set(J)&row)!=1 for row in L)
                ncomp+=1
    return nset,ncomp

def gauge_checks():
    tests=0
    for k in (3,4,5,6):
        mods=(5,6,9,13)
        N=tuple(2 for i in range(k))
        for mod in mods:
            def rest(x,ex):
                return tuple(x[i] for i in range(k) if i not in ex)
            orig={(i,j,p):R.randrange(mod) for i,j in combinations(range(k),2)
                  for p in allx((2,)*(k-2))}
            def edge(i,j,x):
                return orig[min(i,j),max(i,j),rest(x,(i,j))] * (1 if i<j else -1)
            def face(i,x):
                return sum(edge(i,j,x) for j in range(k) if j!=i)%mod
            ans={(i,j,p):0 for i,j in combinations(range(k),2)
                  for p in allx((2,)*(k-2))}
            for q in range(k+1):
                for S in combinations(range(k),q):
                    J=[i for i in range(k) if i not in S]
                    for x in allx(N):
                        z={}
                        for i in J:
                            z[i]=sum((-1)**(q-t)*face(i,[x[h] if h in T else 0
                                                        for h in range(k)])
                                     for t in range(q+1) for T in combinations(S,t))
                        assert sum(z.values())%mod==0
                    if len(J)<2:
                        continue
                    p=J[0]
                    for i in J[1:]:
                        ids=[h for h in range(k) if h not in (p,i)]
                        for w in allx((2,)*(k-2)):
                            x={h:w[j] for j,h in enumerate(ids)}
                            correction=sum((-1)**(q-t)*face(i,[x[h] if h in T else 0
                                                              for h in range(k)])
                                           for t in range(q+1) for T in combinations(S,t))
                            ans[p,i,w]-=correction
            for x in allx(N):
                for i in range(k):
                    assert face(i,x)==sum(ans[min(i,j),max(i,j),rest(x,(i,j))]
                                           * (1 if i<j else -1) for j in range(k)
                                           if i!=j)%mod
                    tests+=1
    return tests

def bessel(t):
    # Ordinary positive power-series sum, with all test parameters below 90.
    z=t*t/4
    v,a=1.0,1.0
    w,b=t/2,t/2
    for j in range(1,240):
        v*=z/(j*j)
        w*=z/(j*(j+1))
        a+=v
        b+=w
        if v+w<1e-17*a:
            break
    return a,b/a

def rx(x,beta):
    a,b=0., max(3.,2*x*beta)
    for _ in range(52):
        t=(a+b)/2
        I0,r=bessel(t)
        if t*r<x*beta:
            a=t
        else:
            b=t
    t=(a+b)/2
    I0,r=bessel(t)
    q=t*(1/r-r)-1
    return r,t*r-log(I0),q/(1+q)

def scalar_checks():
    checks=[]
    for betas in ((1.,)*3,(1.,)*4,(1.,)*5,(0.47,0.81,1.13,1.4),
                  (0.51,0.68,0.96,1.14,1.34,1.67)):
        def quantities(x):
            row=[rx(x,beta) for beta in betas]
            return (sum(r[2] for r in row),x-sum(r[1]/b for r,b in zip(row,betas)),
                    x/(2*prod(r[0] for r in row)))
        samples=[quantities(exp(-5+8*i/160)) for i in range(161)]
        assert all(a[0]>b[0] for a,b in zip(samples,samples[1:]))
        assert samples[0][0]>1>samples[-1][0]
        assert samples[0][1]<0<samples[-1][1]
        a,b=0.01,24.
        for _ in range(54):
            s=(a+b)/2
            if quantities(s)[1]<0:
                a=s
            else:
                b=s
        kappa,val,c=quantities((a+b)/2)
        assert abs(val)<1e-12 and kappa<1
        if betas==(1.,)*3:
            assert 2.38088737 < c < 2.38088760
        checks.append(c)
    return checks

if __name__=="__main__":
    print("PASS finite arrays and shortest shells:",shell_checks())
    print("PASS support patterns/components:",*comp_checks())
    print("PASS exact phase gauge rows:",gauge_checks())
    print("PASS scalar critical values:",*(f"{v:.9f}" for v in scalar_checks()))
