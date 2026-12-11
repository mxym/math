#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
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
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1


from itertools import permutations
V4=list(product(range(3),repeat=4));P=projective(V4);IX={v:i for i,v in enumerate(P)}
E=tuple(P.index(tuple(int(i==j) for j in range(4))) for i in range(4))
B=set(E);C=set()
for v in combinations(set(range(40))-B,4):
 X=tuple(sorted(set(v)|B))
 if cap([P[i] for i in X]):C.add(X)
print('normalized solid8 spanning caps with standard basis',len(C),flush=True)
O=[]
while C:
 X=min(C);Z=[P[i] for i in X];U=set()
 for B0 in combinations(Z,4):
  if rank3(B0)!=4:continue
  Inv={tuple(sum(x*a[k] for x,a in zip(q,B0))%3 for k in range(4)):q for q in V4}
  Y=[Inv[x] for x in Z]
  for p in permutations(range(4)):
   T0=[tuple(v[i] for i in p) for v in Y]
   for c1 in product((1,2),repeat=3):
    c=(1,)+c1
    U.add(tuple(sorted(IX[norm(tuple(x*y%3 for x,y in zip(c,v)))] for v in T0)))
 assert X in U and U<=C
 C-=U;O.append((X,len(U)))
 print('orbit',O[-1],tuple(sorted(Counter(sum(dot(u,P[i])==0 for i in X) for u in P).items())),flush=True)
print('solid8 orbits',len(O),O,flush=True)

assert O==[((0,1,4,8,13,17,23,25),472),((0,1,4,8,13,17,23,27),58),((0,1,4,8,13,17,24,28),360)]
