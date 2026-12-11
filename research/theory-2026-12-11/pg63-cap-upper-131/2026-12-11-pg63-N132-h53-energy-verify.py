#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 132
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

from itertools import permutations
IH={a:i for i,a in enumerate(Hill)};mp=set()
for p in permutations(range(6)):
 def perm(a):return tuple(a[i] for i in p)
 if any(supp(perm(a)) not in T for a in Hill if not all(a)):continue
 for s in product((1,2),repeat=6):
  if s.count(2)%2:continue
  mp.add(tuple(IH[norm(tuple(a*b%3 for a,b in zip(s,perm(x))))] for x in Hill))
print('Full monomial group',len(mp),flush=True)
sets=[];covered=set()
for A in combinations(range(56),3):
 if A in covered:continue
 orb={tuple(sorted(p[a] for a in A)) for p in mp}
 assert A in orb and not orb&covered
 covered|=orb;sets.append((A,len(orb)))
assert len(covered)==comb(56,3)
print('Orbits',len(sets),flush=True)
U=[];types=[]
for u in P6:
 if sum(dot(u,v)==0 for v in Hill)==20:
  U.append(u);types.append(not bool(dot(u,u)))

assert len(U)==308 and sum(types)==56
assert {u for u in P6 if u not in U}==set(Hill)
assert all(sum(dot(u,v)==0 for u in U)==110 for v in Hill)
assert all(sum(dot(u,v)==dot(u,w)==0 for u in U)==38 for v,w in combinations(Hill,2))
H3=Counter()
for R,w in sets:
 ds=[sum(dot(u,Hill[i])==0 for i in R) for u in U]
 e0=sum((2+3*d)**2 for d in ds)
 assert e0==10214 and sum(25-2*d for d in ds)==7040
 v=e0+21*sum(t and not d for t,d in zip(types,ds))
 H3[v]+=w
assert max(H3)==10571
print('h53 pre-loss exact histogram',dict(sorted(H3.items())),flush=True)
H2={tuple(sorted(Counter(sum(dot(u,v)==0 for v in R) for u in U).items())) for R in combinations(Hill,2)}
assert H2=={((0,126),(1,144),(2,38))}
MU=[[0,0,0] for v in S6]; VI={v:i for i,v in enumerate(S6)}
for i,u in enumerate(U):
 for j,w in enumerate(S6):MU[j][dot(u,w)]|=1<<i
MU0=[MU[VI[a]] for a in Hill]
m=79;F={}
for d in range(4):
 for cap in (27+d,28):
  Q=[-1000000]*3
  for b in range(cap+1):
   for c in range(cap+1):
    if (b-c)%3:continue
    a=m-b-c
    if a<0 or a>cap:continue
    e=a*a+b*b+c*c-a*b-a*c-b*c
    q=(b-d)%3;Q[q]=max(Q[q],e)
  F[d,cap]=Q
HIGH=Counter();number=0;maxbad=0
for R,norbit in sets:
 states={}
 for j,u in enumerate(U):
  d=sum(dot(u,Hill[i])==0 for i in R)
  t=28 if d==0 and types[j] else 27+d
  states[d,t]=states.get((d,t),0)|(1<<j)
 spec=[(b,*F[d,t]) for (d,t),b in states.items()]
 base=sum(b.bit_count()*q0 for b,q0,q1,q2 in spec)
 cur=-1000000
 for i in R:
  _,A,B=MU0[i]
  for j,(_,C,D) in enumerate(MU):
   if not j:continue
   Y=(A&C)|(B&D);Z=(A&D)|(B&C)
   v=base+sum((b&Y).bit_count()*(q1-q0)+(b&Z).bit_count()*(q2-q0) for b,q0,q1,q2 in spec)
   cur=max(cur,v)
   number+=1
 maxbad=max(maxbad,cur)
 HIGH[cur]+=norbit
assert len(sets)==55 and len(mp)==960 and maxbad==8324 and number==120120 and HIGH=={8324:27720}
print('N132 h53 nonzero factored',number,'max',maxbad,'by literal deleted triples',sorted(HIGH.items()))
