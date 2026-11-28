#!/usr/bin/env python3
"""Exact finite replays for vector-square-law-identity.md; stdlib only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from random import Random

def assert_(b):
    if not b: raise AssertionError

def laws(N, A, V):
    counts=Counter({A:1})
    mult=Counter(x*x%N for x in range(N))
    for v in V:
        step=Counter()
        for y,a in counts.items():
            for z,b in mult.items():
                step[tuple((g+z*x)%N for g,x in zip(y,v))]+=a*b
        counts=step
    return tuple(sorted((w,Q(t,N**len(V))) for w,t in counts.items()))

def prime_factors(M):
    # Only an independent checker oracle, never the partition algorithm.
    p=2
    while p*p<=M:
        if M%p:
            p+=1; continue
        Qp=1
        while M%p==0:
            M//=p; Qp*=p
        yield p,Qp
    if M>1: yield M,M

def leg(a,p):return 1 if pow(a%p,(p-1)//2,p)==1 else -1

def local_signature(p,N,A,V):
    Ac=tuple(x%N for x in A)
    ans={}
    for v in V:
        v=tuple(x%N for x in v)
        order=N//gcd(N,*v)
        if order==1:continue
        units={tuple(x*z%N for x in v):z for z in range(order) if gcd(z,order)==1}
        key=min(units)
        a=leg(units[key],p)
        t,b=ans.get(key,(0,1))
        ans[key]=(t+1,a*b)
    return Ac,tuple(sorted(ans.items()))

def full_law_checks():
    rng=Random(87228)
    cases=0
    for p,N,d,exh in ((3,3,2,True),(3,9,1,True),(3,9,2,False),(5,25,2,False),(7,7,2,False)):
        pts=list(product(range(N),repeat=d))
        if exh:
            tests=((a,v) for a in pts for k in range(3) for v in combinations_with_replacement(pts,k))
        else:
            tests=((rng.choice(pts),[rng.choice(pts) for i in range(rng.randrange(5))]) for _ in range(550))
        left,right={},{}
        for A,V in tests:
            x,y=local_signature(p,N,A,V),laws(N,A,V)
            assert left.setdefault(x,y)==y
            assert right.setdefault(y,x)==x
            cases+=1
    return cases

def bezout(a,b):
    if b==0:return (a,1,0)
    g,x,y=bezout(b,a%b)
    return g,y,x-a//b*y

def oracles(M,A,V,B,W):
    if any((x-y)%M for x,y in zip(A,B)): return None
    allv=[(side,tuple(x%M for x in v)) for side,L in enumerate((V,W)) for v in L]
    allv=[(side,v) for side,v in allv if any(v)]
    m=len(allv);d=len(A)
    gs=[gcd(M,*v) for _,v in allv]
    orders=[M//g for g in gs]
    primitive=[tuple(x//g for x in v) for (_,v),g in zip(allv,gs)]
    D={}
    tests=set(orders)
    for i,j in combinations(range(m),2):
        xi,xj=primitive[i],primitive[j]
        z=gcd(M,*(xi[a]*xj[b]-xi[b]*xj[a] for a,b in combinations(range(d),2)))
        D[i,j]=D[j,i]=z
        tests.update((orders[i]//gcd(orders[i],z),orders[j]//gcd(orders[j],z),
                      orders[i]//gcd(orders[i],orders[j]),orders[j]//gcd(orders[i],orders[j])))
    blocks=[M]
    for z in tests:
        S=gcd(M,pow(z,(M-1).bit_length(),M))
        split=[]
        for k in blocks:
            v=gcd(k,S)
            if v>1:split.append(v)
            if k//v>1:split.append(k//v)
        blocks=split
    queries=[]
    for B0 in blocks:
        classes=[]
        os=[gcd(B0,o) for o in orders]
        for i,o in enumerate(os):
            if o==1:continue
            for C in classes:
                if o==os[C[0]] and D[i,C[0]]%o==0:
                    C.append(i);break
            else:classes.append([i])
        sub=[]
        for C in classes:
            if sum(allv[i][0] for i in C)*2!=len(C):return None
            U=os[C[0]]; scale=B0//U
            f=[tuple(x//scale%U for x in allv[i][1]) for i in C]
            r=[0]*d;g=U
            for j in range(d):
                g2,c,b=bezout(g,f[0][j])
                r=[v*c for v in r]
                r[j]+=b
                g=g2
            assert g==1
            u=1
            for x in f:
                a=sum(xj*rj for xj,rj in zip(x,r))%U
                assert gcd(a,U)==1 and tuple(a*v%U for v in f[0])==x
                u=u*a%U
            assert gcd(u,B0)==1
            sub.append(u)
        queries.append(sub)
    res=[]
    for i in range(max(map(len,queries),default=0)):
        a=0
        for B0,s in zip(blocks,queries):
            h=M//B0
            a+=h*pow(h,-1,B0)*(s[i] if i<len(s) else 1)
        res.append(a%M)
    assert len(res)<=min(len(V),len(W))
    return res

def composite_tests():
    rng=Random(44119)
    total=0
    passed=0
    for M in (15,45,75,105,315,825,2205):
        ff=list(prime_factors(M))
        units=[x for x in range(1,M) if gcd(x,M)==1]
        for j in range(290):
            d=1+rng.randrange(4)
            A=(0,)*d
            v=[tuple(rng.randrange(M) for _ in range(d)) for i in range(rng.randrange(6))]
            w=list(v)
            if j%4==0:
                # Change generators independently by square units without changing law.
                w=[]
                for x in v:
                    a=pow(rng.choice(units),2,M)
                    w.append(tuple(a*b%M for b in x))
            elif j%4==1:
                # Same local subgroups, potentially different class signs.
                w=[]
                for x in v:
                    a=rng.choice(units)
                    w.append(tuple(a*b%M for b in x))
            elif j%4==2 and w:
                w[0]=tuple(rng.randrange(M) for _ in range(d))
            elif j%4==3:
                # Insert unrelated directions supported on proper primary summands.
                f=ff[rng.randrange(len(ff))][1]
                w.append(tuple((M//f)*rng.randrange(f) for _ in range(d)))
            rng.shuffle(w)
            queue=oracles(M,A,v,A,w)
            eq=queue is not None and all(leg(u,p)==1 for u in queue for p,_ in ff)
            direct=all(local_signature(p,P,A,v)==local_signature(p,P,A,w) for p,P in ff)
            assert eq==direct
            passed+=eq;total+=1
    assert passed>300
    return total,passed

def gauss_two_checks():
    total=0
    for h in range(1,10):
        M=2**h;r=M//2
        for a in range(1,M,2):
            actual=[0]*r;expected=[0]*r
            def march(x,w,k):
                x%=M
                k[x%r]+=w if x<r else -w
            for x in range(M):
                march(a*x*x,1,actual)
            if h>=2:
                if h%2:
                    march(a*(M//8),2**((h+1)//2),expected)
                else:
                    march(0,2**(h//2),expected)
                    march(a*(M//4),2**(h//2),expected)
            assert actual==expected
            total+=1
    return total

def implications():
    total=0
    triples=list(combinations(range(4),3))
    for p in (3,5,7):
        for mask in range(1<<len(triples)):
            clauses=[c for j,c in enumerate(triples) if mask>>j&1]
            for X in product(range(p),repeat=4):
                for t in {1,p-1}:
                    val=[(x*pow(t,-1,p))%p for x in X]
                    direct=all(x<=1 for x in val) and all(sum(val[i] for i in c)==1 for c in clauses)
                    allowed=all((x-j*t)%p for x in X for j in range(2,p))
                    allowed=allowed and all((sum(X[i] for i in c)-(1+q)*t)%p
                                            for c in clauses for q in range(1,p))
                    assert bool(allowed)==direct
                    total+=1
    return total

if __name__=="__main__":
    print("PASS exact wrapped laws:",full_law_checks())
    print("PASS factorization-free packed oracle cases/success:",composite_tests())
    print("PASS exact two-adic cyclotomic Gauss rows:",gauss_two_checks())
    print("PASS odd-prime implication cases:",implications())
