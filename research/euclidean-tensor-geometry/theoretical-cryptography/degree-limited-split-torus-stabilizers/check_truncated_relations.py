#!/usr/bin/env python3
"""Exact relation lattices, field torsion, and a finite feasibility oracle."""
from itertools import combinations, product
from math import gcd
from random import Random


def comp(d,r):
    if r==1:
        yield (d,)
    else:
        for j in range(d+1):
            for h in comp(d-j,r-1):
                yield (j,)+h


def det(x):
    if len(x)==1:
        return x[0][0]
    return sum((-1)**j*v*det(tuple(row[:j]+row[j+1:] for row in x[1:]))
               for j,v in enumerate(x[0]) if v)


def profile(vectors,r):
    for j in range(min(len(vectors),r),0,-1):
        ans=0
        for inds in combinations(range(r),j):
            for V in combinations(vectors,j):
                ans=gcd(ans,det(tuple(tuple(v[i] for i in inds) for v in V)))
                if ans==1:
                    return j,ans
        if ans:
            return j,ans
    return 0,1


rng = Random(316)
oracle_panels=points=enlargements=0
for _ in range(85):
    W=tuple(rng.randint(-4,4) for i in range(3))
    D=rng.randrange(3,9)
    V=[v for d in range(1,D+1) for v in comp(d,3) if sum(x*y for x,y in zip(W,v))==0]
    rng.shuffle(V)
    U=[]
    R=profile(U,3)
    for v in V:
        T=profile(U+[v],3)
        if T==R:
            continue
        if T[0]==R[0]:
            assert R[1]%T[1]==0 and R[1]>=2*T[1]
        else:
            assert T[0]==R[0]+1
        U.append(v)
        R=T
        enlargements+=1
    assert R==profile(V,3)
    assert {j for v in V for j,t in enumerate(v) if t}=={j for v in U for j,t in enumerate(v) if t}
    oracle_panels+=1
    points+=len(V)


def panel(m,D):
    V=[]
    for a,b,c in product(range(D+1),repeat=3):
        if (a+c)%m or (b+c)%m:
            continue
        d,e=(a+c)//m,(b+c)//m
        if 1<=a+b+c+d+e<=D:
            V.append((a,b,c,d,e))
    return V


gap_panels=odd=fg=sign_checks=0
for m in range(2,38):
    A=panel(m,m+1)
    B=panel(m,m+2)
    C=panel(m,m+3)
    assert all(a[2]==0 for a in A)
    assert profile(B,5)==(3,m)
    assert profile(C,5)==(3,1)
    assert {j for v in B for j,t in enumerate(v) if t}==set(range(5))
    gap_panels+=1
    odd+=m%2
    for q in (2,3,4,5,6):
        def count(V):
            return sum(all(sum(x*y for x,y in zip(z,v))%q==0 for v in V)
                       for z in product(range(q),repeat=5))
        nb,nc=count(B),count(C)
        assert nb==gcd(q,m)*nc
        if q==2:
            assert (nb==nc)==(m%2==1)
            sign_checks+=1
        fg+=1

chain=0
for q,M in product(range(1,8),(2,3,5,99,1001)):
    ray=[M**i for i in range(q+1)]
    assert gcd(*ray)==1 and all(ray[i+1]==M*ray[i] for i in range(q))
    assert sum(ray)==(M**(q+1)-1)//(M-1)
    chain+=1
packed_panels=packed_points=subsets=0
for n in (2,3,4):
    for _ in range(12):
        w=[rng.randrange(1,24) for _ in range(n)]
        goal=rng.randrange(1,sum(w)+2)
        D=n+1
        base=2*D*max(goal,*w)+1
        packed=sum(-base**i for i in range(n))-goal*base**n
        coeff=[packed]
        for i,v in enumerate(w):
            coeff.extend((base**i+v*base**n,base**i))
        hits=0
        for h in range(D+1):
            for v in comp(h,2*n+1):
                t=v[0]
                x=v[1::2]
                y=v[2::2]
                want=all(a+b==t for a,b in zip(x,y)) and sum(a*b for a,b in zip(w,x))==goal*t
                have=(sum(a*b for a,b in zip(coeff,v))==0)
                assert want==have
                if have and t:
                    assert t==1
                    hits+=1
                packed_points+=1
        assert hits==sum(sum(a*b for a,b in zip(w,x))==goal for x in product((0,1),repeat=n))
        packed_panels+=1
        subsets+=hits

print("oracle panels / feasible vectors / enlargements / field-gap panels / odd gaps / finite torsion tests / parity tests / chain weights:",
      oracle_panels,points,enlargements,gap_panels,odd,fg,sign_checks,chain)
print("rank-one packed panels / degree-capped vectors / subset witnesses:",
      packed_panels,packed_points,subsets)

# Domokos Example 9.4 in all tested ranks. Enumerate the entire capped
# relation set using c and the excess in each (a_i,b_i) pair, not atoms.
def domokos_panel(q,m,D):
    out=[]
    for c in range(D+1):
        a=(-c)%m
        b=(a+c)//m
        left=D-(q*(a+b)+c)
        for h in range(1+left//(m+1)):
            for t in comp(h,q):
                v=tuple(a+m*j for j in t)+(c,)+tuple(b+j for j in t)
                if any(v):
                    assert sum(v)<=D and all(m*v[q+1+i]==v[i]+c for i in range(q))
                    out.append(v)
    return out


wide_panels=wide_points=wide_minors=wide_odd=0
for q,m in product(range(2,7),range(2,16)):
    A=m+q
    B=m+2*q-1
    early=domokos_panel(q,m,A-1)
    assert early and all(v[q]==0 for v in early)
    # Project to the free integer coordinates (c,b_1,...,b_q).
    rays=[tuple(int(i==j) for j in range(q+1)) for i in range(1,q+1)]
    rays.append((m,)+(1,)*q)
    assert abs(det(tuple(rays)))==m
    for D in range(A,B+1):
        V=domokos_panel(q,m,D)
        assert len(V)==len(set(V))
        assert all(any(v[i]>0 for v in V) for i in range(2*q+1))
        labels={v[q:] for v in V}
        assert set(rays)<=labels
        # The independent rays and the q-subsets replacing one ray with an
        # enumerated point suffice to recover the index in this family.
        g=m
        for u in labels:
            for i in range(q+1):
                g=gcd(g,det(tuple(rays[:i]+[u]+rays[i+1:])))
                wide_minors+=1
        assert g==(m if D<B else 1)
        wide_points+=len(V)
        wide_panels+=1
    wide_odd+=m%2
print("Domokos degree panels / nonzero relations / replacement minors / odd families:",
      wide_panels,wide_points,wide_minors,wide_odd)
