#!/usr/bin/env python3
"""Explicit finite replays for stable-group-law-triangles.md; stdlib only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import log, sqrt
from random import Random

def tv(a,b):
    return sum(abs(a.get(x,0)-b.get(x,0)) for x in a.keys()|b.keys())/2

def move(a,f):
    ans=defaultdict(Q)
    for x,p in a.items():ans[f(x)]+=p
    return ans

def independent(a,b):
    return {(x,y):u*v for x,u in a.items() for y,v in b.items()}

def uniform(H):
    return {h:Q(1,len(H)) for h in H}

def mix(a,b,eps):
    return {x:(1-eps)*a.get(x,0)+eps*b.get(x,0) for x in a.keys()|b.keys()}

def cyclic(n):
    return tuple(range(n)),0,lambda a,b:(a+b)%n,lambda a:(-a)%n

def nonabelian():
    G=tuple(permutations(range(3)))
    mult=lambda a,b:tuple(a[x] for x in b)
    inv=lambda a:tuple(a.index(i) for i in range(3))
    return G,(0,1,2),mult,inv

def p_round(G,mul,iv,p):
    d={g:tv(move(p,lambda x:mul(g,x)),p) for g in G}
    eps=sum(v*d[k] for k,v in p.items())
    if eps>=Q(1,36):return None
    H={g for g in G if d[g]<Q(1,3)}
    assert all(mul(x,y) in H for x in H for y in H)
    assert all(iv(x) in H for x in H)
    assert max(d[g] for g in H)<=6*eps
    assert tv(p,uniform(H))<=9*eps
    return H

def pair_maps(mul,iv):
    return ((lambda a,b:(a,b)),(lambda a,b:(a,mul(iv(a),b))),
                                    (lambda a,b:(b,mul(iv(a),b))))

def triangle_round(G,mul,iv,P):
    t=pair_maps(mul,iv)
    pairs=[move(P,lambda x:t0(*x)) for t0 in t]
    M=[move(pairs[0],lambda x:x[0]),move(pairs[0],lambda x:x[1]),move(pairs[1],lambda x:x[1])]
    m,n,l=M
    ab,ac,bc=[tv(p,independent(M[i],M[j])) for p,(i,j) in zip(pairs,((0,1),(0,2),(1,2)))]
    Delta=ab+ac+bc
    if Delta>=Q(1,108):return False
    a=min(m,key=lambda a:tv(move(n,lambda b:mul(iv(a),b)),l))
    b=min(n,key=lambda b:tv(move(m,lambda a:mul(iv(a),b)),l))
    p=move(l,lambda c:mul(mul(a,c),iv(b)))
    H=p_round(G,mul,iv,p)
    assert H is not None
    R=independent(uniform({mul(h,a) for h in H}),uniform({mul(h,b) for h in H}))
    assert tv(P,R)<=57*Delta
    return True

def closure(fi,G,mul,iv):
    A=set(fi)
    while True:
        B=A|{mul(a,b) for a in A for b in A}|{iv(a) for a in A}
        if A==B:return A
        A=B

def bound_and_projection():
    rng=Random(872)
    round_count=projection_count=0
    for G,identity,mul,iv in (cyclic(8),cyclic(9),nonabelian()):
        pairs=pair_maps(mul,iv)
        for j in range(150):
            H=closure((identity,*rng.choices(G,k=rng.randrange(4))),G,mul,iv)
            a,b=rng.choices(G,k=2)
            ref=independent(uniform({mul(h,a) for h in H}),uniform({mul(h,b) for h in H}))
            bump=uniform(set(rng.choices(list(product(G,repeat=2)),k=4)))
            P=mix(ref,bump,Q(j%13,30000))
            assert triangle_round(G,mul,iv,P)
            round_count+=1
            idx=list(product(sorted(H),repeat=2))
            q=len(H)
            T=[[a for a,b in idx],[b for a,b in idx],[mul(iv(a),b) for a,b in idx]]
            def project(f,t):
                d=defaultdict(Q)
                for a,b in zip(t,f):d[a]+=b/q
                return [d[a] for a in t]
            size=len(idx)
            inner=lambda a,b:sum(x*y for x,y in zip(a,b))/size
            center=lambda a:[x-sum(a)/size for x in a]
            f=center([Q(rng.randrange(-5,6)) for _ in idx])
            psi=center([Q((x>0)-(x<0)) for x in f])
            pf=[project(f,t0) for t0 in T]
            ps=[project(psi,t0) for t0 in T]
            rest=[v-sum(l) for v,l in zip(psi,zip(*ps))]
            G0=[[p+r/3 for p,r in zip(P0,rest)] for P0 in ps]
            assert sum(inner(g,g) for g in G0)<=1
            combined=sum(inner(G0[k],[x-y-z for x,y,z in zip(f,pf[i],pf[j])])
                         for i,j,k in ((0,1,2),(0,2,1),(1,2,0)))
            assert combined==inner(psi,f)
            projection_count+=1
    return round_count,projection_count

def shears():
    total=0
    for H in ({0},{0,1},{0,2},{0,1,2,3},set(range(8))):
        mu=uniform(H);pair=independent(mu,mu)
        for cols in product(range(8),repeat=3):
            def T(x):
                a=0
                for j,v in enumerate(cols):
                    if x>>j&1:a^=v
                return a
            actual=move(pair,lambda y:(y[0],y[1]^T(y[0])))
            marginal=move(actual,lambda y:y[1])
            assert tv(actual,independent(mu,marginal))==1-Q(len(H),len(marginal))
            assert (tv(actual,independent(mu,marginal))==0)==all(T(x) in H for x in H)
            total+=1
    return total

def sharp():
    results=[]
    for b in (.03,.01,.003,.001):
        eta=sum(p*log(2*p) for p in (.5+b,.5-b))
        ratio=b/sqrt(eta/2)
        results.append(ratio)
    assert all(a<b<=1 for a,b in zip(results,results[1:])) and results[-1]>.99999
    return results[-1]

if __name__=="__main__":
    print("PASS nonabelian/abelian rounding and projection fixtures:",bound_and_projection())
    print("PASS exact additive shear defects:",shears())
    print("PASS sharp ratio:",sharp())
