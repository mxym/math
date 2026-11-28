#!/usr/bin/env python3
"""Finite checks for dyadic place spectral trace processes (no external data)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, pi
from cmath import exp
from random import Random


def rooted_partitions(k):
    if not k:
        yield ()
        return
    for a in rooted_partitions(k-1):
        for j in range(max(a,default=-1)+2 if a else 1):
            yield a+(j,)


def trace_trees(k):
    ans=[]
    for u,v in product(list(rooted_partitions(k)),repeat=2):
        vR,vC=max(u)+1,max(v)+1
        if vR+vC!=k+1:
            continue
        ep=Counter((u[i],v[i]) for i in range(k))
        ep.update((u[(i+1)%k],v[i]) for i in range(k))
        if len(ep)==k and set(ep.values())=={2}:
            ans.append((vR,vC,tuple(ep)))
    return ans


def tree_check():
    saved={}
    for k in range(1,7):
        t=trace_trees(k)
        c=Counter(r for r,s,_ in t)
        assert c==Counter({j:comb(k,j)*comb(k,j-1)//k for j in range(1,k+1)})
        saved[k]=(t,c)
    glued=0
    for k,l in product(range(1,5),repeat=2):
        t,c=saved[k]
        z,d=saved[l]
        target=Counter()
        for a,ma in c.items():
            for b,mb in d.items():
                target[a+b-1]+=k*l*ma*mb
        actual=Counter()
        for r,s,e in t:
            for R,S,f in z:
                for u,v in e:
                    for U,V in f:
                        # Keep all other row and column vertices disjoint.
                        ae={((0,i),(0,j)) for i,j in e}
                        af={((0,u) if i==U else (1,i),(0,v) if j==V else (1,j))
                            for i,j in f}
                        assert ae&af=={((0,u),(0,v))}
                        A=ae|af
                        row=len({i for i,j in A})
                        col=len({j for i,j in A})
                        assert len(A)==k+l-1 and row+col==k+l
                        actual[row]+=1
                        glued+=1
        assert actual==target
    return sum(len(t) for t,c in saved.values()),glued


def cycle_count(p):
    seen=set()
    cnt=0
    for j in range(len(p)):
        if j in seen:
            continue
        cnt+=1
        while j not in seen:
            seen.add(j)
            j=p[j]
    return cnt


def wishart_leading(k,l):
    K=k+l
    gamma=tuple((a+1)%k if a<k else k+(a+1-k)%l for a in range(K))
    hist=Counter()
    for sig in permutations(range(K)):
        if not any(sig[a]>=k for a in range(k)):
            continue
        c=cycle_count(sig)
        r=cycle_count(tuple(gamma[sig[a]] for a in range(K)))
        assert r+c<=K
        if r+c==K:
            hist[r]+=1
    return hist


def laurent_coeff(k,s):
    y=s*s
    d={0:Q(1)}
    for _ in range(k):
        out=Counter()
        for h,c in d.items():
            out[h+1] += -s*c
            out[h-1] += -s*c
            out[h] += (1+y)*c
        d=out
    return d


def covariance_check():
    checks=0
    for k,l in product(range(1,5),repeat=2):
        h=wishart_leading(k,l)
        for s in (Q(1,2),Q(1),Q(3,2),Q(2)):
            y=s*s
            a=laurent_coeff(k,s)
            b=laurent_coeff(l,s)
            assert sum(w*y**r for r,w in h.items())==sum(j*a[j]*b[j] for j in range(1,1+min(k,l)))
            for m,c in ((k,a),(l,b)):
                mu=sum(Q(comb(m,j)*comb(m,j-1),m)*y**(j-1) for j in range(1,m+1))
                assert c[1]==-s*m*mu
            checks+=1
    return checks


def exact_root_mean(n,p):
    c=Counter()
    for j in range(n):
        q,r=divmod(j*p,n)
        c[r]+=(-1)**(q%2)
    assert all(c[i]==0 for i in c if i)
    return Q(c[0],n)


def fourier():
    checks=0
    rng=Random(43)
    for n in (2,4,8,16,32,64):
        places=list(range(1,n,2))
        for a,b in product(places,repeat=2):
            assert exact_root_mean(n,a-b)==(a==b)
            assert exact_root_mean(n,a+b)==0
            assert exact_root_mean(n,a-a+b-b)==1
            for s,t,w,v in product((-1,1),repeat=4):
                g=(s+t)*a+(w+v)*b
                assert exact_root_mean(n,g)==(g%(2*n)==0)
                checks+=1
        for _ in range(20):
            c=[rng.randint(-20,20)+1j*rng.randint(-20,20) for a in places]
            sp=sum((sum(z*exp(1j*pi*a*j/n) for z,a in zip(c,places)).real)**2 for j in range(n))
            exact=n/2*sum(abs(z)**2 for z in c)
            assert abs(sp-exact)<=1e-11*max(1,exact)
            checks+=1
    return checks


def scalar_moments():
    checks=0
    for vals,wt in (((-1,1),(Q(1,2),Q(1,2))),
                    ((-2,0,2),(Q(1,8),Q(3,4),Q(1,8)))):
        n=8
        vs=range(len(vals))
        places=list(range(1,n,2))
        trig=[[exp(1j*pi*a*j/n) for j in range(n)] for a in places]
        av=[0.0]*len(places)
        cov=[[0.0]*len(places) for _ in places]
        for u in product(vs,repeat=n):
            p=1.0
            for i in u:
                p*=float(wt[i])
            x=[abs(sum(vals[k]*z for k,z in zip(u,tu)))**2/n for tu in trig]
            assert abs(sum(x)-sum(vals[k]**2 for k in u)/2)<1e-12
            for i in range(len(x)):
                av[i]+=p*x[i]
                for j in range(len(x)):
                    cov[i][j]+=p*(x[i]-1)*(x[j]-1)
        kap=sum(float(w)*x**4 for w,x in zip(wt,vals))-3
        for i,j in product(range(len(places)),repeat=2):
            assert abs(av[i]-1)<1e-12
            assert abs(cov[i][j]-((i==j)+kap/n))<1e-12
            checks+=1
        t=len(places)
        assert abs(sum(sum(a) for a in cov)/t-(1+kap/2))<1e-12
    return checks


if __name__=="__main__":
    print("PASS tree words and marked gluing",tree_check())
    print("PASS leading exact Gaussian covariances and first coefficient",covariance_check())
    print("PASS dyadic pair/quartet and real Fourier orthogonality",fourier())
    print("PASS direct enumeration of scalar prefix covariance and Parseval",scalar_moments())
