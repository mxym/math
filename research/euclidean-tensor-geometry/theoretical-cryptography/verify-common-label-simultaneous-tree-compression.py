#!/usr/bin/env python3
"""Finite exact checks for the known shared-label tree compression theorem."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random

def nth_floor(a,m):
    low,high=0,1
    while high**m<=a:
        high*=2
    while high-low>1:
        mid=(low+high)//2
        if mid**m<=a:
            low=mid
        else:
            high=mid
    return low

def integer_rows(total, caps):
    if not caps:
        if not total:
            yield ()
        return
    for a in range(min(total,caps[0])+1):
        for tail in integer_rows(total-a,caps[1:]):
            yield (a,)+tail

def support_min(a,b):
    g=gcd(a,b)
    states={(a//g,)*b:0}
    for _ in range(a):
        nxt={}
        for caps,used in states.items():
            for row in integer_rows(b//g,caps):
                rem=tuple(c-x for c,x in zip(caps,row))
                n=used+sum(x>0 for x in row)
                nxt[rem]=min(n,nxt.get(rem,n))
        states=nxt
    return states[(0,)*b]

def fair_grid(a,b,h):
    assert h%a==h%b==0
    return tuple((i*a//h,i*b//h) for i in range(h))

def project_support(sym,cut):
    return {tuple(s[i] for i in cut) for s in sym}

def diagonal_profile(ks,labels,q,root_states,cuts=()):
    """Direct finite stochastic model, with largest leaf at the root."""
    n=len(labels)
    assert n<=q
    freq=Counter(labels)
    assert len(freq)<=root_states
    for js,cap in cuts:
        assert len(project_support(labels,js))<=cap
    W={s:F(t,n) for s,t in freq.items()}
    other=[]
    for j,k in enumerate(ks):
        p=[tuple(F(k,n) if s[j]==r else F(0) for s in labels)
           for r in range(k)]
        assert all(sum(row)==1 for row in p)
        other.append(p)
    first={s:tuple(F(1,freq[s]) if u==s else F(0) for u in labels)
           for s in W}
    assert all(sum(row)==1 for row in first.values())
    d=tuple(sum(w*first[s][i]*prod(P[sj][i] for P,sj in zip(other,s))
                for s,w in W.items()) for i in range(n))
    assert all(z==F(prod(ks),n**(len(ks)+1)) for z in d)
    return sum(min(F(1,q),x) for x in d)

def finite_saturation():
    count=0
    for a in range(1,5):
        for b in range(a,5):
            g=gcd(a,b)
            for h in range((a*b)//g,50,(a*b)//g):
                if h**3%(a*b):
                    continue
                q=h**3//(a*b)
                if q<h:
                    continue
                s=fair_grid(a,b,h)
                assert len(set(s))==a+b-g
                for c in range(b,8):
                    if c>=len(set(s)):
                        assert diagonal_profile((a,b),s,q,c)==F(h,q)
                        count+=1
    s=fair_grid(2,3,6)
    assert diagonal_profile((2,3),s,36,4)==F(1,6)
    assert len(set(s))==4>3
    s=tuple((0,*x) for x in s)
    assert len(project_support(s,(1,2)))==4>3
    assert diagonal_profile((1,2,3),s,216,4,[((1,2),4)])==F(1,36)
    for k,a,m in product(range(1,5),range(1,5),range(2,7)):
        s=tuple((j,)*(m-1) for j in range(k) for _ in range(a))
        q=k*a**m
        assert diagonal_profile((k,)*(m-1),s,q,k)==F(k*a,q)
        count+=1
    return count

def rounding():
    # Three correlated hidden atoms; exact cubes sum to one and all nonzero
    # diagonals in this inner example have rational cube roots.
    w=tuple(F(i,6)**3 for i in (3,4,5))
    shapes=((F(1,5),F(2,5),F(2,5)),(F(1,3),F(2,3)),(F(1,1),))
    d=tuple(z*f**3 for z,p in zip(w,shapes) for f in p)+(F(0),)
    roots=tuple((p*f) for p,row in zip((F(1,2),F(2,3),F(5,6)),shapes)
                 for f in row)+(F(0),)
    assert sum(w)==1 and tuple(z**3 for z in roots)==d
    j=0
    for q in range(64,690):
        pp=tuple(nth_floor(q*x,3) for x in d)
        n=tuple(max(1,a) for a in pp)
        if sum(n)>q:
            continue
        out=sum(b*min(F(1,q),x/b**3) for x,b in zip(d,n))
        assert out>=F(sum(pp),q)
        # Sum of floors differs from q**(1/3) sum roots by less than L.
        assert F(sum(pp),1)**3<=q*sum(roots)**3
        assert F(sum(pp)+len(d),1)**3>q*sum(roots)**3
        j+=1
    return j

def normalization():
    # Two internal vertices joined by u; orient from leaf 0.
    rng=Random(7041)
    k=(2,1,2,2)
    z=0
    for _ in range(40):
        E=[[[rng.randrange(4) for x in range(3)] for a in range(kj)] for kj in k]
        A={(u,s):rng.randrange(3) for u,s in product(range(2),range(2))}
        B={(u,s,t):rng.randrange(3) for u,s,t in product(range(2),range(2),range(2))}
        M=[[sum(row) for row in F0] for F0 in E]
        b=[sum(B[u,s,t]*M[2][s]*M[3][t] for s,t in product(range(2),repeat=2))
           for u in range(2)]
        a=[sum(A[u,s]*M[1][0]*b[u] for u in range(2)) for s in range(2)]
        Z=sum(a[s]*M[0][s] for s in range(2))
        if not Z:
            continue
        for x in product(range(3),repeat=4):
            raw=0; directed=F(0)
            for u,s,v,w in product(range(2),repeat=4):
                raw+=A[u,s]*B[u,v,w]*E[0][s][x[0]]*E[1][0][x[1]]*E[2][v][x[2]]*E[3][w][x[3]]
                if not all((a[s],M[0][s],b[u],M[1][0],M[2][v],M[3][w])):
                    continue
                directed+=(F(a[s]*M[0][s],Z)*F(E[0][s][x[0]],M[0][s])
                     *F(A[u,s]*M[1][0]*b[u],a[s])*F(E[1][0][x[1]],M[1][0])
                     *F(B[u,v,w]*M[2][v]*M[3][w],b[u])
                     *F(E[2][v][x[2]],M[2][v])*F(E[3][w][x[3]],M[3][w]))
            assert directed==F(raw,Z)
            z+=1
    return z

if __name__=="__main__":
    count=0
    for a,b in product(range(1,5),repeat=2):
        assert support_min(a,b)==a+b-gcd(a,b)
        assert len(set(fair_grid(a,b,a*b//gcd(a,b))))==support_min(a,b)
        count+=1
    print("PASS: support tables, saturation constructions, rounding sizes, normalized cells:",
          count,finite_saturation(),rounding(),normalization())
