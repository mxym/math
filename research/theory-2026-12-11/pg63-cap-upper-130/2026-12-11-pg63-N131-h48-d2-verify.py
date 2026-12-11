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
def admiss(ty,omit):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A,U=model(p);j=next(i for i,v in enumerate(p) if v)
 drop=lambda a:a[:j]+a[j+1:]
 charts={drop(scale(dot(p,a),a)):a for a in Hill if dot(p,a)}
 af=[charts[a] for a in A]
 N=[q for q in P6 if sum(dot(q,x)==0 for x in Hill)==20]
 omit_original=[x for x in Hill if not dot(x,p) and norm(drop(x)) in {X[i] for i in omit}]
 req={sum(1<<i for i,x in enumerate(af) if not dot(x,q)) for q in N if all(dot(v,q) for v in omit_original)}
 # Drop supersets of already-required masks. Geometry makes distinction only count, not needed for ext result.
 live=[]
 for a in sorted(req,key=lambda v:(v.bit_count(),v)):
  if not any(a&b==b for b in live):live.append(a)
 assert all(live)
 full=(1<<36)-1
 S=[];calls=0
 def search(cur,free,b,need):
  nonlocal calls
  calls+=1
  if not need:
   assert all(cur&t for t in req)
   U=list(bits(free))
   for V0 in combinations(U,b):S.append(cur|sum(1<<v for v in V0))
   return
  if not b:return
  # Greedily pack disjoint necessary sets as a lower bound on needed points.
  todo=sorted((a&free for a in need),key=int.bit_count)
  if not todo[0]:return
  W=0;j=0
  for a in todo:
   if not W&a:
    W|=a;j+=1
  if j>b:return
  U0=todo[0]
  while U0:
   k=U0&-U0;U0^=k;free^=k
   search(cur|k,free,b-1,[a for a in need if not a&k])
 search(0,full,8-len(omit),live)
 assert len(set(S))==len(S)
 print('N132 48no20',ty,omit,'clauses',len(req),len(live),'sizes',Counter(x.bit_count() for x in live),'calls',calls,'solutions',len(S),'sample',S[:8],flush=True)
 return X,A,S


from itertools import permutations
def make_cut_maps(ty,p,X,A):
 from itertools import product
 k=next(i for i,x in enumerate(p) if x);IX={x:i for i,x in enumerate(X)};M=set()
 ins=lambda y:y[:k]+((-dot(p[:k]+p[k+1:],y))%3,)+y[k:]
 xp=[ins(y) for y in X]
 for per in permutations(range(6)):
  L=tuple(i for i,j in enumerate(per) if p[j])
  if L!=tuple(i for i,j in enumerate(p) if j):continue
  def perm(u):return tuple(u[j] for j in per)
  if any(supp(perm(u)) not in T for u in Hill if not all(u)):continue
  for sg in product((1,2),repeat=6):
   if sg.count(2)%2 or len({sg[i] for i in L})!=1:continue
   y=[tuple(t*a%3 for t,a in zip(sg,perm(u))) for u in xp]
   M.add(tuple(IX[norm(u[:k]+u[k+1:])] for u in y))
 return M
def orbits(maps,r,n):
 C=set()
 for R in combinations(range(n),r):
  if R in C:continue
  Q={tuple(sorted(p[i] for i in R)) for p in maps}
  assert Q and R in Q and not(Q&C)
  C.update(Q)
  yield R,len(Q)
 assert len(C)==comb(n,r)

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


def solve3(A,N=21):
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
 if any(rows[j][N] for j in range(k,len(rows))):return []
 inds=[i for i in range(N) if i not in piv];L=[]
 for T in product(range(3),repeat=len(inds)):
  w=[0]*N
  for i,c in zip(inds,T):w[i]=c
  for j,t in enumerate(piv):w[t]=(rows[j][N]-sum(rows[j][i]*x for i,x in zip(inds,T)))%3
  L.append(w)
 return L



from itertools import combinations_with_replacement
def find(hole,K,n):
 H=tuple(sorted(hole));L={w:i for i,w in enumerate(H)}
 adj=[sum(1<<j for j,y in enumerate(H) if i!=j and norm(add(x,y,-1)) not in K) for i,x in enumerate(H)]
 th=[[1<<L[z] if (z:=scale(2,add(x,y))) in L else 0 for y in H] for x in H]
 def v(P,S,n):
  if not n:return True
  while P.bit_count()>=n:
   b=P&-P;P^=b;i=b.bit_length()-1
   U=P&adj[i]
   for j in S:U&=~th[i][j]
   if v(U,S+[i],n-1):return True
  return False
 return v((1<<len(H))-1,[],n)
def main(ty):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A,U=model(p);M=make_cut_maps(ty,p,X,A)
 total=0;F={}
 for S,w in orbits(M,2,20):
  X,A,sets=admiss(ty,S);F[S]=sets
  total+=w*len(sets)
 assert len(F)==(5 if ty=='D' else 14) and total==(260 if ty=='D' else 720)
 print("N131 H48 d2 literal distribution",ty,len(F),total,[(r,len(A)) for r,A in F.items() if A],flush=True)
 import sys
 for S,SS in F.items():
  W=set(X)-{X[j] for j in S}
  if not SS:continue
  B=[tuple(a for i,a in enumerate(A) if not(R>>i&1)) for R in SS]
  hits=[]
  for A0,B0 in combinations_with_replacement(B,2):
   plus=set(V)-{add(a,b) for a in A0 for b in B0}
   minus=set(V)-{add(a,b,-1) for a in A0 for b in B0}
   bitsort=tuple(sorted((len(plus),len(minus))))
   if bitsort[0]>=23 and sum(bitsort)>=53:
    a=next(n for n in range(min(30,len(plus)),0,-1) if find(plus,W,n))
    b=next(n for n in range(min(30,len(minus)),0,-1) if find(minus,W,n))
    hits.append((bitsort,a,b))
    assert a+b<53
  print("N131 H48 d2 raw",ty,S,len(B),len(hits),sorted(Counter(hits).items())[:100],flush=True)
if __name__=="__main__":
 import sys
 main(sys.argv[1])
