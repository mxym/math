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
def stats(t,d,k,m):
 F=[[] for _ in range(3)]
 for b in range(t+1):
  for c in range(t+1):
   if (b-c)%3:continue
   a=m-b-c
   if a<0 or a>t:continue
   e=a*a+b*b+c*c-a*b-a*c-b*c
   q=(b+k-d)%3
   F[q].append((a,e))
 return F
def search(k):
 n=132;h=56-k;m=n-h
 C=[[comb(i,j) for j in range(k+1)] for i in range(56)]
 key=lambda S:sum(C[x][j] for j,x in enumerate(S,1))
 N=comb(56,k);seen=bytearray(N);cover=0
 E=[]
 for p in P6:
  M=sum(1<<i for i,v in enumerate(Hill) if dot(p,v)==0)
  if M.bit_count()==20:E.append((M,bool(dot(p,p)),evalrow(p)))
 orbs=[]
 for R in combinations(range(56),k):
  b=key(R)
  if seen[b]:continue
  orb={key(sorted(p[j] for j in R)) for p in mp}
  assert not any(seen[z] for z in orb)
  for x in orb:seen[x]=1
  orbs.append((R,len(orb)));cover+=len(orb)
 assert k==4 and len(orbs)==478 and cover==comb(56,k)==367290
 print('ready',k,len(orbs),cover,flush=True)
 F={(t,d):stats(t,d,k,m) for d in range(k+1) for t in (27+d,29,28,27,24+d)}
 lam=[0,1,2,3,4,6,8,10,12,15,18,20,24,30,36]
 # max energy adjusted by optional lower bound on sum central affine slice counts.
 def run(mode):
  rejects=Counter();surv=[];bound=Counter()
  mx=-1000000
  form_count=0
  for R,w in orbs:
   M=sum(1<<i for i in R)
   C=[(bool(ty),(b&M).bit_count(),q) for b,ty,q in E]
   eq=[q+(k%3,) for ty,d,q in C if ty and not d]
   sols=solve3(eq);assert len(sols)==27
   for Q in sols:
    form_count+=1
    spec=Counter()
    for ty,d,L in C:
     # Mode0: assert d0 Gamma cap49 and all positive d caps47. Mode1 allows d1/d4 cap48.
     t=27+d
     if not ty and not d:t=29
     if mode and d in (1,k):t+=1
     q=sum(a*b for a,b in zip(Q,L))%3
     spec[t,d,q]+=1
    options=[]
    for (t,d,q),j in spec.items():
     if (t,d) not in F:F[t,d]=stats(t,d,k,m)
     options.append((j,F[t,d][q]))
    if any(not ls for w,ls in options):
     rejects['residue']+=w
     continue
    U=[sum(w*max(e+v*a for a,e in ls) for w,ls in options)-101*m*v for v in lam]
    ub=min(U);mx=max(mx,ub);bound[ub]+=w
    if 54*ub>=46*(729*m-m*m)//2-112*m*m:surv.append((R,Q,w,ub))
    else:rejects['energy']+=w
  print("AFFINE CENTER",k,mode,"max",mx,"necessary survivors",len(surv),sum(z[2] for z in surv),"samples",surv[:2],flush=True)
  assert form_count==12906 and mx==6239 and not surv
 run(0)
if __name__=="__main__":
 search(4)
