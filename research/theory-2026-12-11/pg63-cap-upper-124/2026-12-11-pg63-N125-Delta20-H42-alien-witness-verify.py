#!/usr/bin/env python3
"""Every no9 44-cap with a fixed intact Delta20 lies in a normalized Hill bank.
Python 3.10+ stdlib. Use python FILE 44. Do not use -O.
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


from collections import Counter
p=(0,0,0,0,0,1)
X,A0,U=model(p)
z=next(y for y in projective(V) if sum(dot(y,a)==0 for a in X)==8)
j=next(i for i,x in enumerate(z) if x)
def strip(a): return a[:j]+a[j+1:]
def coords(a): return strip(a)+(dot(z,a),)
D=[norm(coords(a)+(0,)) for a in X]
Base={coords(x) for x in A0}
V5=list(product(range(3),repeat=5))
H=[{add(t,x,m) for x in Base} for t in V5 for m in (1,2)]
assert len(set(map(frozenset,H)))==486
W=[
(0,3,9,30,33,69,79,80,99,106,110,118,136,146,148,180,194,200,218,220,226,230),
(0,3,27,36,46,47,57,69,86,98,112,116,122,154,159,170,178,196,202,235,236,240),
(0,3,9,33,42,52,53,60,69,80,99,106,112,118,146,166,183,187,190,194,202,220),
]
for A in W:
 T={V5[i] for i in A}
 K=D+[a+(1,) for a in sorted(T)]
 assert len(T)==22 and cap(K) and len(set(K))==42
 F=[sum(1<<i for i,a in enumerate(K) if not dot(a,h)) for h in P6]
 joint=max((a&b).bit_count() for a,b in combinations(F,2))
 assert joint==8
 h=Counter(x.bit_count() for x in F)
 ov=Counter(len(T&t) for t in H)
 assert max(ov)==21 and ov[21]>=1
 print("H42 Delta20 external local witness",A,"maxsolid",joint,"plane-spectrum",sorted(h.items()),"best overlap",max(ov),"num best",ov[21],flush=True)
