#!/usr/bin/env python3
"""Finite checks of support cuts and phases, with algebra only on synthetic rings."""
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import product, permutations
from math import gcd
from random import Random


def basis_add(b,x,p):
    x=list(x)
    for j in range(len(x)):
        z=x[j]%p
        if not z:
            continue
        if j in b:
            x=[(w-z*v)%p for w,v in zip(x,b[j])]
        else:
            inv=pow(z,-1,p)
            b[j]=[w*inv%p for w in x]
            return


def rank(cols,p):
    b={}
    for x in cols:
        basis_add(b,x,p)
    return len(b)


def matrices(a,p):
    n=len(a)
    I=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    A=[tuple(a[(i-j)%n]*(1 if i>=j else -1)%p for i in range(n))
       for j in range(n)]
    return I,A


def check_cut(I,A,U,V,p):
    n=len(I)
    UU=[u for u in range(n) if U>>u&1]
    VV=[v for v in range(n) if V>>v&1]
    cu=[u for u in range(n) if not U>>u&1]
    cv=[v for v in range(n) if not V>>v&1]
    side=rank([I[i] for i in UU]+[A[i] for i in VV],p)
    other=rank([I[i] for i in cu]+[A[i] for i in cv],p)
    blocks=[[tuple(A[j][i] for i in cu) for j in VV],
            [tuple(A[j][i] for i in UU) for j in cv]]
    crossing=sum(bool(y) for b in blocks for x in b for y in x)
    equality=sum(rank(b,p) for b in blocks)
    k=sum(a!=0 for a in A[0])
    assert side+other-n==equality
    assert equality<=crossing<=k*k*equality
    return equality


def best_small(lam,m):
    allv=(1<<m)-1
    @lru_cache(None)
    def rec(S):
        if S&(S-1)==0:
            return lam[S]
        anchor=S&-S
        sub=(S-1)&S
        vals=[]
        while sub:
            if sub&anchor:
                vals.append(max(rec(sub),rec(S^sub)))
            sub=(sub-1)&S
        return max(lam[S],min(vals))
    return rec(allv^1)


def diam(n,offsets):
    d=[-1]*n
    d[0]=0
    q=deque([0])
    while q:
        x=q.popleft()
        for z in offsets:
            for s in (-1,1):
                y=(x+s*z)%n
                if d[y]<0:
                    d[y]=d[x]+1
                    q.append(y)
    assert min(d)>=0
    return max(d)


def all_small():
    n=4
    total=0
    for a in product(range(3),repeat=n):
        I,A=matrices(a,3)
        lam={}
        for U,V in product(range(1<<n),repeat=2):
            lam[U|(V<<n)]=check_cut(I,A,U,V,3)
            total+=1
        w=best_small(lam,2*n)
        supp=[i for i,a_i in enumerate(a) if a_i]
        if len(supp)==0:
            assert w==0
        elif len(supp)==1:
            assert w==1
        else:
            diffs=[(i-supp[0])%n for i in supp[1:]]
            g=gcd(n,*diffs)
            m=n//g
            D=diam(m,[u//g for u in diffs])
            assert Fraction(m,6*len(supp)**2*D)<=w
            if len(supp)==2:
                assert w<=2
    return total


def wrap(v,n):
    t=v%n
    return min(t,n-t)


def random_phase():
    rng=Random(113341)
    cnt=0
    for n,k in product((8,16,32,64,128),(2,3,4,5,6)):
        for _ in range(40):
            d=rng.sample(range(1,n),k-1)
            if gcd(n,*d)!=1:
                continue
            key=lambda t:max(wrap(t*v,n) for v in d)
            t=min(range(1,n),key=key)
            w=key(t)
            assert gcd(t,n)<=w
            if k==2:
                assert w==1
            D=diam(n,d)
            assert w*D<=(k-1)**1.5*n/2
            V=sorted(((t*j)%n,j,typ) for j in range(n) for typ in (0,1))
            jpos={(j,typ):i for i,(_,j,typ) in enumerate(V)}
            edges=[(jpos[j,1],jpos[(j+y)%n,0]) for j in range(n) for y in [0]+d]
            for cut in range(1,2*n):
                seen={z for i,j in edges if (i<cut)!=(j<cut) for z in (i,j)}
                assert len(seen)<=16*w
                cnt+=1
    return cnt


def primitive():
    c=0
    for n,b in ((32,4),(64,5),(128,7),(256,9)):
        assert b*b<n
        for s in (2,3,4):
            pairs={}
            for v in permutations(range(1,b+1),s):
                if gcd(*v)!=1:
                    continue
                for t in range(1,n,2):
                    y=tuple(t*z%n for z in v)
                    assert y not in pairs
                    pairs[y]=v
            c+=len(pairs)
    return c


def universal_blocks():
    q=3
    I,A=matrices((1,2),q)
    M=I+A
    count=0
    for cut in range(1,15):
        L=[i for i in range(4) if cut>>i&1]
        R=[i for i in range(4) if not cut>>i&1]
        def query(S):
            return Counter(tuple(sum(M[i][j]*z for i,z in zip(S,x))%q for j in range(2))
                           for x in product(range(q),repeat=len(S)))
        a,b=query(L),query(R)
        lam=rank([M[i] for i in L],q)+rank([M[i] for i in R],q)-2
        for c in product(range(q),repeat=2):
            areas=[a[p]*b[tuple((x-y)%q for x,y in zip(c,p))] for p in a
                   if tuple((x-y)%q for x,y in zip(c,p)) in b]
            assert len(areas)==q**lam and len(set(areas))==1
            count+=1
    return count



def triple_ideal_fibers():
    count=0
    for q in (3,5):
        R=list(product(range(q),repeat=2))
        def mul(a,x):
            u,v=a
            s,t=x
            return ((u*s-v*t)%q,(u*t+v*s)%q)
        by_ideal={}
        for x in R[1:]:
            f=Counter(mul(a,x) for a in R)
            I=tuple(sorted(f))
            assert set(f.values())=={len(R)//len(I)}
            by_ideal.setdefault(I,[]).append(x)
        thresholds=range(5)
        predicted=Counter({t:0 for t in thresholds})
        for I,xs in by_ideal.items():
            I_ball=Counter(sum(z!=0 for z in a+b+c) for a,b,c in product(I,repeat=3))
            for t in thresholds:
                predicted[t]+=len(xs)*(len(R)//len(I))**3*sum(I_ball[j] for j in range(t+1))
        observed=Counter({t:0 for t in thresholds})
        for a,b,c in product(R,repeat=3):
            for x in R[1:]:
                w=sum(z!=0 for z in mul(a,x)+mul(b,x)+mul(c,x))
                for t in thresholds:
                    if w<=t:
                        observed[t]+=1
                count+=1
        assert predicted==observed, (q,predicted,observed)
    return count


if __name__=="__main__":
    print("PASS exact cut ranks and small optimal widths:",all_small())
    print("PASS phase prefix cuts:",random_phase())
    print("PASS disjoint primitive-orbit witnesses:",primitive())
    print("PASS equal-size universal indicator blocks:",universal_blocks())
    print("PASS three-row exact ideal-fiber counts:",triple_ideal_fibers())
