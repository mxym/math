#!/usr/bin/env python3
"""Finite CRT stabilizers, level collapse, and diagonal character intersections."""
from collections import deque
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, prod


pows=((3,3),(5,2),(7,1))
mod=tuple(p**t for p,t in pows)
identity=(1,1,1)
conj=tuple(n-1 for n in mod)


def mul(x,y):
    return tuple(a*b%n for a,b,n in zip(x,y,mod))


def subgroup(gens):
    X={identity}
    Q=deque([identity])
    while Q:
        x=Q.popleft()
        for g in gens:
            y=mul(x,g)
            if y not in X:
                X.add(y)
                Q.append(y)
    return X


full=tuple(tuple((x if i==j else 1) for i in range(3))
           for j,n in enumerate(mod) for x in range(1,n) if gcd(x,n)==1)
gens=[(conj,), (conj,(2,2,3)), (conj,(4,3,2)), (conj,(10,6,2),(2,14,3)), full]
subgroups=[subgroup(X) for X in gens]
assert all(conj in X for X in subgroups)
assert len(subgroups[-1])==18*20*6


cases=[]
for p,t in pows:
    # The exponent of a cyclic input can exceed the pairing level.
    cases.append([e[::-1] for r in range(1,5)
                  for e in combinations_with_replacement(range(1,t+2),r)
                  if r==1 or e[-2]<=t])


def M(e,l):
    return sum(min(x,l) for x in e[1::2])


checked=nonprod=0
for H in subgroups:
    deg={}
    for lv in product(*(range(t+1) for p,t in pows)):
        N=tuple(p**l for (p,t),l in zip(pows,lv))
        deg[lv]=len({tuple(a%n for a,n in zip(x,N)) for x in H})
        locals_prod=prod(len({x[j]%N[j] for x in H}) for j in range(3))
        assert locals_prod%deg[lv]==0
        nonprod+=locals_prod>deg[lv]
    for i in range(104):
        es=tuple(L[(i*(2*j+1)+j*j)%len(L)] for j,L in enumerate(cases))
        tops=tuple(e[1] if len(e)>1 else 0 for e in es)
        for lv in product(*(range(t+1) for t in tops)):
            active=tuple(t if l else 0 for l,t in zip(lv,tops))
            upgrade=prod(p**(a-l) for (p,t),a,l in zip(pows,active,lv))
            assert deg[active]%deg[lv]==0 and upgrade%(deg[active]//deg[lv])==0
            packet=deg[lv]*prod(p**(sum(e)-M(e,l)) for (p,t),e,l in zip(pows,es,lv))
            g=deg[active]*prod(p**(sum(e)-M(e,l)) for (p,t),e,l in zip(pows,es,active))
            assert packet%g==0
            checked+=1
print("CRT subgroup orders / level and packet checks / genuinely nonproduct indices:",
      list(map(len,subgroups)),checked,nonprod)


def primes_mod(m,s):
    X=[]
    q=2*m+1
    while len(X)<s:
        if all(q%j for j in range(2,isqrt(q)+1)):
            X.append(q)
        q+=2*m
    return X


zc=0
zcact=0
for m,s in product(range(2,7),range(2,6)):
    ps=primes_mod(m,s)
    masks=range(1<<s)
    support_count={}
    for v in product(range(m),repeat=s):
        if sum(v)%m:
            continue
        zc+=1
        supp=sum(1<<i for i,x in enumerate(v) if x)
        support_count[supp]=support_count.get(supp,0)+1
    assert sum(support_count.values())==m**(s-1)
    sem=[]
    for S in masks:
        cnt=sum(n for T,n in support_count.items() if T&S==T)
        assert cnt==(m**(S.bit_count()-1) if S else 1)
        base=prod(p*(p-1) if S>>i&1 else p*p for i,p in enumerate(ps))
        assert base%cnt==0
        sem.append(base//cnt)
        zcact+=1
    assert min(sem)==sem[-1] and min(sem)*m**(s-1)==prod(p*(p-1) for p in ps)
print("diagonal characters / active supports / largest tested reduction:",zc,zcact,6**4)
