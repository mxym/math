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

from itertools import permutations
IH={a:i for i,a in enumerate(Hill)};mp=set()
for p in permutations(range(6)):
 def perm(a):return tuple(a[i] for i in p)
 if any(supp(perm(a)) not in T for a in Hill if not all(a)):continue
 for s in product((1,2),repeat=6):
  if s.count(2)%2:continue
  mp.add(tuple(IH[norm(tuple(a*b%3 for a,b in zip(s,perm(x))))] for x in Hill))
print('Full monomial group',len(mp),flush=True)

def evalrow(u):
 return tuple(u[i]*u[j]%3 for i in range(6) for j in range(i,6))
def reduce3(A,D=21):
 rows=[list(a) for a in A]; piv=[];k=0
 for t in range(D):
  j=next((j for j in range(k,len(rows)) if rows[j][t]),None)
  if j is None:continue
  rows[j],rows[k]=rows[k],rows[j]
  rows[k]=[r*rows[k][t]%3 for r in rows[k]];piv.append(t)
  for j in range(k+1,len(rows)):
   z=rows[j][t]
   if z: rows[j]=[(x-z*y)%3 for x,y in zip(rows[j],rows[k])]
  k+=1
 return k,any(any(a[D:]) for a in rows[k:])


def components(A,N=21):
 rows=[list(a) for a in A]; piv=[];k=0
 for t in range(N):
  j=next((j for j in range(k,len(rows)) if rows[j][t]),None)
  if j is None:continue
  rows[j],rows[k]=rows[k],rows[j]
  rows[k]=[r*rows[k][t]%3 for r in rows[k]];piv.append(t)
  for j in range(len(rows)):
   if j==k:continue
   z=rows[j][t]
   if z:rows[j]=[(x-z*y)%3 for x,y in zip(rows[j],rows[k])]
  k+=1
 if any(rows[j][N] for j in range(k,len(rows))):return None
 free=[i for i in range(N) if i not in piv]
 q=[0]*N
 for j,t in enumerate(piv):q[t]=rows[j][N]
 D=[]
 for i in free:
  c=[0]*N;c[i]=1
  for j,t in enumerate(piv):c[t]=-rows[j][i]%3
  D.append(c)
 return q,D
def skew(q):
 a=b=c=0
 for i,s in enumerate(X):
  k=sum(u*v for u,v in zip(q,s))%3
  if not k:a|=1<<i
  elif k==1:b|=1<<i
  else:c|=1<<i
 return a,b,c
def addbit(x,y):
 a,b,c=x;u,v,w=y
 return ((a&u)|(b&w)|(c&v),(a&v)|(b&u)|(c&w),(a&w)|(b&v)|(c&u))
def extend(q,d,i=0):
 if i==len(d):
  yield q
 else:
  y=d[i]; z=(y[0],y[2],y[1])
  yield from extend(q,d,i+1)
  yield from extend(addbit(q,y),d,i+1)
  yield from extend(addbit(q,z),d,i+1)
X=[];E=[];P=[]
for p in P6:
 M=sum(1<<i for i,v in enumerate(Hill) if dot(p,v)==0)
 if M.bit_count()==20:
  E.append((M,bool(dot(p,p))));X.append(evalrow(p));P.append(p)
assert len(X)==308 and len(mp)==960
def search():
 k=5;m=81;h=51
 C=[[comb(i,j) for j in range(k+1)] for i in range(56)]
 key=lambda S:sum(C[x][j] for j,x in enumerate(S,1))
 N=comb(56,k);seen=bytearray(N);cover=orbs=nf=0;mx=-10**6
 for R in combinations(range(56),k):
  b=key(R)
  if seen[b]:continue
  orb={key(sorted(p[j] for j in R)) for p in mp}
  assert b in orb and not any(seen[z] for z in orb)
  for x in orb:seen[x]=1
  orbs+=1;cover+=len(orb)
  M=sum(1<<i for i in R);D=[(b&M).bit_count() for b,t in E]
  sel=[i for i,(d,(_,t)) in enumerate(zip(D,E)) if t and d==0]
  assert rank3([P[i] for i in sel])==6
  q,ds=components([X[i]+(2,) for i in sel])
  nf+=3**len(ds)
  hist=Counter()
  for i,(d,(_,t)) in enumerate(zip(D,E)):hist[d,t if d in (0,1) else False]|=1<<i
  coeff=[]
  for (d,t),bm in hist.items():
   cut=31 if d==0 and not t else 29 if d==1 and not t else 27+d
   c=tuple((9*(v-27)**2 if v>=27 else -10**6) for r in range(3) for v in [cut-(cut-r+5-d)%3])
   coeff.append((bm,c))
  for v in extend(skew(q),tuple(skew(y) for y in ds)):
   U=sum((t&i).bit_count()*w for t,c in coeff for i,w in zip(v,c) if w)
   mx=max(mx,U)
  if orbs%500==0:print("h51",orbs,nf,mx,flush=True)
 assert cover==3819816 and orbs==4275 and nf==791289
 assert mx==8343 and mx<8748
 print('Exact h51 permitted-moments separator',orbs,nf,mx,flush=True)
search()
