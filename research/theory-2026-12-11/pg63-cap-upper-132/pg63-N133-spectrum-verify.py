#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 133
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.

Z=[]
for p in P6:
 M=sum(1<<i for i,a in enumerate(Hill) if dot(a,p)==0)
 if M.bit_count()==20:Z.append((M,0 if dot(p,p) else 1))
assert Counter(t for M,t in Z)=={0:252,1:56}
assert all(sum(bool(M>>i&1) for M,t in Z)==110 for i in range(56))
assert all(sum(M>>i&1 and M>>j&1 for M,t in Z)==38 for i,j in combinations(range(56),2))
W={56:252*16+56*49,55:110*36+(198-56)*9+56*36,54:38*64+144*25+(126-56)*13+56*25}
for k in (3,4):
 r=k+1;counts=Counter()
 E=[19,16,49,100,16,16,49,100] if k==3 else [0,9,36,81,144,36,9,36,81,144]
 for C in combinations(range(56),k):
  b=sum(1<<i for i in C);v=[0]*(2*r)
  for M,t in Z:v[(M&b).bit_count()+t*r]+=1
  counts[tuple(v)]+=1
 assert sum(counts.values())==comb(56,k)
 Wi={v:sum(a*b for a,b in zip(E,v)) for v in counts}
 W[56-k]=max(Wi.values())
 print('MAX spectral h',56-k,W[56-k], 'maximizers',[(v,counts[v]) for v in Wi if Wi[v]==W[56-k]], flush=True)
expect={56:(6776,9086),55:(7254,9009),54:(8342,8927),53:(8726,8840),52:(8532,8748)}
for h in (56,55,54,53,52):
 m=133-h;b=(46*(729*m-m*m)//2-112*m*m)
 assert b%54==0 and (W[h],b//54)==expect[h] and W[h]<b//54
print('ALL HIGH SPECTRAL',expect,flush=True)
