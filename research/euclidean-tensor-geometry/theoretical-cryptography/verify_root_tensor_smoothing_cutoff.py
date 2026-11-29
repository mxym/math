#!/usr/bin/env python3
"""Finite exact checks of higher tensor support and core exposure."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb, prod
from random import Random

R=Random(899032)

@lru_cache(None)
def ridges(f):
    return tuple(f[:i]+f[i+1:] for i in range(len(f)))

def allfacets(shape):
    return list(product(*(tuple((i,j) for j in range(n)) for i,n in enumerate(shape))))

def support_test(S,ell):
    counts=Counter(r for f in S for r in ridges(f))
    assert counts and min(counts.values())>=2
    deg=Counter(v for f in S for v in f)
    assert min(deg.values())>=2**(ell-1)
    assert len(deg)*2**(ell-1)<=ell*len(S)
    if len(S)==2**ell:
        assert len(deg)==2*ell
        assert all(sum(u[0]==i for u in deg)==2 for i in range(ell))
    return counts

def small_supports():
    # Binary-axis incidences force all fibers above a choice in the other axes.
    total=compared=0
    for tail in ((3,), (3,3), (2,3), (2,2,3)):
        for k in (1,2,3):
            ell=len(tail)+k
            X=allfacets((2,)*k+tail)
            cells=sorted({f[k:] for f in X})
            expected=len(cells)
            C=defaultdict(list)
            for f in X:
                C[f[k:]].append(f)
            hist=Counter()
            for mask in range(1,1<<expected):
                S={f for j,u in enumerate(cells) if (mask>>j)&1 for f in C[u]}
                deg=Counter(r for f in S for r in ridges(f))
                if min(deg.values())==1:
                    continue
                support_test(S,ell)
                hist[len(S)]+=1
                assert len(S)>=2**ell
                compared+=1
            assert hist[2**ell]==prod(comb(n,2) for n in tail)
            total+=(1<<expected)-1
    return total,compared

def heavy_sets(rds,ell,T):
    D=ell-1
    H={}
    C=Counter(x for r in rds for x in ridges(r))
    # T is the least integer greater than or equal to h.
    H[D-1]={x for x,c in C.items() if c>=T}
    for size in range(D-2,0,-1):
        C=Counter(x for r in H[size+1] for x in ridges(r))
        H[size]={x for x,c in C.items() if c>=T}
    for r in range(1,D-1):
        assert T*len(H[r])<=(r+1)*len(H[r+1])
    assert T*len(H[D-1])<=D*len(rds)
    return H

def decode_H(top,D,T):
    H={D-1:set(top)}
    for r in range(D-2,0,-1):
        C=Counter(f for x in H[r+1] for f in ridges(x))
        H[r]={x for x,c in C.items() if c>=T}
    return H

def expose(S,ell,T):
    D=ell-1
    C=support_test(S,ell)
    H=heavy_sets(C,ell,T)
    assert decode_H(H[D-1],D,T)==H
    fac=defaultdict(set)
    for f in S:
        for r in ridges(f):
            fac[r].add(f)
    @lru_cache(None)
    def profile(r):
        return tuple(sum(u in H[size] for u in combinations(r,size))
                     for size in range(1,D))
    prim=lambda r:not any(profile(r))
    key=lambda r:(profile(r),r)
    first=min(S)
    past={first}
    seen=set(ridges(first))
    open_r=set(seen)
    moves=[]
    p=s=w=0
    maxrun=run=0
    M=prod(comb(D,r)+1 for r in range(1,D))
    last_nonprimary=None
    types=[0,0,0]
    degree_ge3=0
    while len(past)<len(S):
        assert open_r
        rho=min(open_r,key=key)
        if last_nonprimary is not None:
            assert profile(rho)<profile(last_nonprimary)
        last_nonprimary=None
        new=min(fac[rho]-past)
        y=next(iter(set(new)-set(rho)))
        I=(y,) in H[1]
        II=any(Tau not in H[D-1] and tuple(sorted(Tau+(y,))) in seen for Tau in ridges(rho))
        III=any(Tau not in H[k] and tuple(sorted(Tau+(y,))) in H[k+1]
                        for k in range(1,D-1) for Tau in combinations(rho,k))
        types=[a+b for a,b in zip(types,(I,II,III))]
        before=sum(map(prim,open_r))
        now=past|{new}
        flags=tuple(0 if fac[r]<=now else 1 for r in ridges(new))
        for r,flag in zip(ridges(new),flags):
            if r not in seen:
                assert flag
            if flag:
                open_r.add(r)
            else:
                open_r.discard(r)
            if len(fac[r])>=3 and flag and len(fac[r]&now)>1:
                degree_ge3+=1
        after=sum(map(prim,open_r))
        if I or II or III:
            s+=1
            assert after>=before-ell
            maxrun=max(maxrun,run)
            run=0
        elif prim(rho):
            p+=1
            assert after>=before+D-1
            maxrun=max(maxrun,run)
            run=0
        else:
            w+=1
            run+=1
            assert before==0
            assert any(profile(x)<profile(rho) for x in open_r)
            last_nonprimary=rho
        past=now
        seen.update(ridges(new))
        assert open_r=={r for r in seen if not fac[r]<=past}
        moves.append((y,flags))
    assert not open_r and last_nonprimary is None
    assert (D-1)*p<=ell*s
    assert w<=M*(s+p+1) and max(maxrun,run)<=M
    assert s+p+w==len(S)-1
    # Decoder knows neither the target nor the actual degrees of any ridges.
    known=set(ridges(first))
    replay={first}
    for y,flags in moves:
        rho=min(known,key=key)
        new=tuple(sorted(rho+(y,)))
        assert new not in replay
        replay.add(new)
        for r,b in zip(ridges(new),flags):
            if b:
                known.add(r)
            else:
                known.discard(r)
    assert not known and replay==S
    return (len(S)-1,s,p,w,*types,degree_ge3)

def random_core(ell,side,size):
    S=set()
    for _ in range(size):
        anc=R.choice(sorted(S)) if S else tuple((i,R.randrange(side)) for i in range(ell))
        v=[((i,u),(i,R.choice([j for j in range(side) if j!=u]))) for i,u in anc]
        S.update(tuple(f) for f in product(*v))
    return S

def exposure_checks():
    totals=(0,)*8
    cases=0
    for ell in (3,4,5,6):
        for _ in range(10):
            S=random_core(ell,R.randrange(4,10),R.randrange(2,10))
            D=ell-1
            h=next(i for i in range(1,len(S)+1) if i**D>=len(S))
            for T in sorted({h-1,h,h+1,h+4}):
                assert T>=1
                r=expose(S,ell,T)
                totals=tuple(x+y for x,y in zip(totals,r))
                cases+=1
    assert totals[2] and totals[3] and totals[-1]
    return cases,totals

if __name__=="__main__":
    print("PASS small supports enumerated / accepted:",*small_supports())
    cases,totals=exposure_checks()
    print("PASS exact exposure/decode instances:",cases)
    print("PASS steps / saving / primary nonsaving / nonprimary nonsaving / saving flags I,II,III / degree>=3 witnesses:",*totals)
