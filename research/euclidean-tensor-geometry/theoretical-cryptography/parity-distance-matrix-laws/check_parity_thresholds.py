#!/usr/bin/env python3
"""Partial-extension, syndrome, extremal, and exact-cover checks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random

def xors(rows):
    tau=0
    U=0
    for row in rows:
        tau^=row
        U|=row
    return tau,U

def masks(k):
    return range(1<<k)

def bit(i):
    return 1<<i

def mask(indices):
    return sum(bit(i) for i in set(indices))

def select(rows, b):
    return [r for j,r in enumerate(rows) if b&bit(j)]

def row_min(rows, T, shift):
    val=None
    witnesses=[]
    for J in masks(len(rows)):
        tau,U=xors(select(rows,J))
        if tau&~T or (tau&shift).bit_count()%2==0:
            continue
        cost=J.bit_count()+U.bit_count()
        if val is None or cost<val:
            val,witnesses=cost,[]
        if cost==val:
            witnesses.append((J,tau,U))
    return val,witnesses

def local_extensions(r, U, z):
    # Enumerate every local even shift, not only the full-support rows.
    return [a for a in masks(r.bit_length())
            if ((a&~r)==0 and a.bit_count()%2==0 and (a^z)&U&r==0)]

def direct_mask_min(n,rows,T,s):
    cost=None
    minimum=[]
    for U in masks(n):
        for W in masks(len(rows)):
            obs=select(rows,W)
            small=U.bit_count()+W.bit_count()
            if cost is not None and small>cost:
                continue
            ok=False
            for z in masks(n):
                if z&~U or (z^s)&T&U:
                    continue
                if all(local_extensions(r,U,z) for r in obs):
                    ok=True
                    break
            if not ok:
                if cost is None or small<cost:
                    cost,minimum=small,[]
                minimum.append((W,U))
    return cost,set(minimum)

def syndrome_tv(rows,U,T,s):
    a,b=Counter(),Counter()
    for z in masks(U.bit_length()):
        if z&~U:
            continue
        rho=tuple((z&r).bit_count()%2 for r in rows)
        w=lambda x: prod(3 if x&bit(i)==0 else 1 for i in range(U.bit_length())
                         if T&U&bit(i))
        a[rho]+=w(z)
        b[rho]+=w(z^s)
    assert sum(a.values())==sum(b.values())
    return Fraction(sum(abs(x-b[t]) for t,x in a.items()),2*sum(a.values()))

def small_systems():
    rng=Random(78477)
    totals=[0,0,0]
    for v in (3,4,5):
        poss=[mask(c) for r in (2,3) for c in combinations(range(v),r)]
        for _ in range(35):
            rows=tuple(rng.choice(poss) for _ in range(1+rng.randrange(4)))
            T=rng.randrange(1,1<<v)
            s=T&rng.randrange(1,1<<v)
            L,w=row_min(rows,T,s)
            l,D=direct_mask_min(v,rows,T,s)
            assert L==l
            assert D=={(J,U) for J,_,U in w}
            totals[0]+=1
            totals[1]+=bool(w)
            for J,tau,U in w:
                assert syndrome_tv(select(rows,J),U,T,s)==Fraction(1,2**tau.bit_count())
                totals[2]+=1
    assert totals[1]>30
    print("Incidence systems / finite thresholds / first-syndrome TV checks:",*totals)

def extremal():
    paths,circs=0,0
    for w in range(2,6):
        a=2**(w-1)
        for c in range(1,8):
            # Edges of a path supply adjacent unbiased pairs.
            R=[set() for _ in range(c)]
            for e in range(c-1):
                R[e].add(e); R[e+1].add(e)
            v=c-1
            biased=[]
            for r in R:
                while len(r)<w:
                    r.add(v);biased.append(v);v+=1
            L,J=row_min(tuple(map(mask,R)),mask(biased),bit(biased[0]))
            N=a*c+2*v
            assert L==w*c+1 and len(J)==1
            assert L==Fraction(w*N+a-2,a+2*w-2)
            paths+=1
    for w in (3,5):
        a=2**(w-1)
        for h in (w,w+1):
            c=2*h+1
            edges={tuple(sorted((i,(i+j)%c))) for i in range(c)
                   for j in range(1,(w-1)//2+1)}
            edges.update((i,i+h) for i in range(1,h+1))
            R=[set() for _ in range(c)]
            for e,(i,j) in enumerate(sorted(edges)):
                R[i].add(e);R[j].add(e)
            t=len(edges);R[0].add(t)
            assert set(map(len,R))=={w}
            N=a*c+2*(t+1)
            L,J=row_min(tuple(map(mask,R)),bit(t),bit(t))
            assert L==((w+2)*c+1)//2 and len(J)==1
            assert L==Fraction((w+2)*N+a-2,2*(a+w))
            circs+=1
    print("Sharp width-path / one-bias circulant panels:",paths,circs)

def exact_cover_regression():
    rng=Random(72081)
    totals=[0,0,0]
    from itertools import permutations
    for q in (1,2,3):
        u=3*q
        t=u
        variables=list(range(u+1))
        link=tuple(range(u+1,2*u-1))
        m=u+1
        chain=[mask((variables[0],variables[1],link[0]))]
        for j in range(2,m-2):
            chain.append(mask((link[j-2],variables[j],link[j-1])))
        chain.append(mask((link[-1],variables[-2],variables[-1])))
        tx,ux=xors(chain)
        assert tx==(1<<(u+1))-1 and ux.bit_count()==2*u-1
        assert len(chain)==u-1
        link_mask=mask(link)
        for z in masks(len(chain)):
            x,_=xors(select(chain,z))
            if x&bit(t) and not x&link_mask:
                assert z==(1<<len(chain))-1
        h=2*q+1
        c=2*h+1
        edge={tuple(sorted((i,(i+1)%c))) for i in range(c)}
        edge.update((i,i+h) for i in range(1,h+1))
        F=[set() for _ in range(c)]
        for k,(i,j) in enumerate(sorted(edge),2*u-1):
            F[i].add(k);F[j].add(k)
        F[0].add(t)
        fallback=tuple(map(mask,F))
        assert set(map(len,F))=={3}
        full=(1<<c)-1
        for z in masks(c):
            x,y=xors(select(fallback,z))
            if not x&~bit(t):
                assert z in (0,full)
        x,y=xors(fallback)
        assert x==bit(t) and c+y.bit_count()==10*q+8
        for trial in range(16):
            E={(i,j) for i in range(q) for j in range(q)
               if trial==0 or (trial>1 and rng.randrange(2))}
            permanent=sum(all((i,p[i]) in E for i in range(q))
                          for p in permutations(range(q)))
            orig=[mask((i,q+j,2*q+i)) for i,j in sorted(E)]
            assert max(sum(bool(r&bit(j)) for r in chain+orig+list(fallback))
                       for j in range(2*u-1+len(edge)))<=4
            best,how=10*q+8,0
            for subset in masks(len(orig)):
                rows=select(orig,subset)
                for A,B in product((0,1),repeat=2):
                    z=(chain if A else [])+rows+(list(fallback) if B else [])
                    x,y=xors(z)
                    if x!=bit(t):
                        continue
                    val=len(z)+y.bit_count()
                    if val<best:
                        best,how=val,0
                    if val==best:
                        how+=1
            k0=10*q-2
            assert best>=k0
            assert (how if best==k0 else 0)==permanent
            totals[0]+=1
            totals[1]+=best==k0
            totals[2]+=permanent
    print("Exact-cover/permanent panels / yes instances / counted covers:",*totals)

def count_pm(l,r,edges):
    from functools import lru_cache
    assert l==r
    A=[tuple(j for i2,j in edges if i==i2) for i in range(l)]
    @lru_cache(None)
    def rec(i,used):
        if i==len(A):
            return 1
        return sum(rec(i+1,used|bit(j)) for j in A[i] if not used&bit(j))
    return rec(0,0)

def low_degree(l,r,edges):
    side=[0,0]; H=set()
    ports=[{},{}]
    for x,k in enumerate((l,r)):
        for v in range(k):
            neighbors=sorted(j if x==0 else i for i,j in edges if (i,j)[x]==v)
            p=list(range(side[x],side[x]+len(neighbors)))
            assert p
            side[x]+=len(p)
            ports[x].update({(v,u):j for u,j in zip(neighbors,p)})
            for i,j in zip(p,p[1:]):
                new=side[1-x]
                side[1-x]+=1
                if x==0:
                    H.update(((i,new),(j,new)))
                else:
                    H.update(((new,i),(new,j)))
    H.update((ports[0][i,j],ports[1][j,i]) for i,j in edges)
    return (*side,H)

def paths():
    outputs=[]
    for E in [
        {(0,j) for j in range(4)}|{(i,i) for i in range(1,4)},
        {(0,j) for j in range(4)}|{(i,i) for i in range(1,4)}|{(1,0),(2,1)},
        {(i,0) for i in range(4)}|{(i,i) for i in range(1,4)}|{(2,1),(3,2)}
    ]:
        x,y,G=low_degree(4,4,E)
        assert max(Counter(i for i,j in G).values())<=3
        assert max(Counter(j for i,j in G).values())<=3
        p=count_pm(4,4,E)
        assert count_pm(x,y,G)==p
        outputs.append((x,y,p))
    print("Parsimonious maximum-degree-three matching lifts:",tuple(outputs))

if __name__=="__main__":
    small_systems()
    extremal()
    exact_cover_regression()
    paths()
