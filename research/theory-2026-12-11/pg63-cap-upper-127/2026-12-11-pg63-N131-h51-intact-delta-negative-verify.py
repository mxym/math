#!/usr/bin/env python3
"""N=131 exact Delta negative holes for the four hmax51 intact-cut cases.
Use Python 3.10+ stdlib without -O. No external data.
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
def make(typ,d):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 I={u:i for i,u in enumerate(U)}; IU={u:i for i,u in enumerate(V)}
 E0=[]
 NONE=len(U); FULL=(1<<NONE)-1
 D=[[(norm(add(u,v,-1)) if u!=v else None) for v in U] for u in U]
 T=[[1<<I[third] if (third:=scale(2,add(u,v))) in I else 0 for v in U] for u in U]
 A0=sum(1<<I[a] for a in A)
 A1=sum(1<<I[scale(2,a)] for a in A) if typ=="D" else A0
 plus=[[IU[add(u,v)] for v in U] for u in A]
 mins=[[IU[add(u,v,-1)] for v in U] for u in A]
 n0=0;all_count=0;out_ct=Counter();max_read=0
 for il,O in enumerate(combinations(range(20),d)):
  st=set(X)-{X[o] for o in O}
  n=48-len(st);cnt=Counter(); hit=set()
  E=[sum(1<<j for j,v in enumerate(row) if v is not None and v not in st) for row in D]
  def color(P):
   ns=[];cs=[];k=0
   while P:
    k+=1;U=P
    while U:
     b=U&-U;j=b.bit_length()-1;P^=b;U&=~(b|E[j])
     ns.append(j);cs.append(k)
   return ns,cs
  def visit(P,L,k,Lmask):
   cnt["nodes"]+=1
   if not k:
    assert Lmask&A0!=Lmask and Lmask&A1!=Lmask
    hit.add(Lmask);return
   if P.bit_count()<k:return
   ns,cs=color(P)
   for j,c in zip(reversed(ns),reversed(cs)):
    if c<k:return
    b=1<<j; P^=b
    forb=0
    for v in L:forb|=T[j][v]
    visit(P&E[j]&~forb,L+[j],k-1,Lmask|b)
  aliens=FULL & ~(A0|A1)
  pv=FULL
  for u in bits(aliens):
   b=1<<u;pv^=b;visit(pv&E[u],[u],n-1,b)
  if typ=="D":
   for a in bits(A0&~A1):
    for b in bits(E[a]&A1&~A0):
     visit((A0|A1)&E[a]&E[b]&~T[a][b],[a,b],n-2,(1<<a)|(1<<b))
  out_ct[len(hit)]+=1;n0+=cnt["nodes"]
  max_h=0
  for B in hit:
   Bseq=tuple(bits(B))
   LP=[sum(1<<k for k in {r[b] for b in Bseq}) for r in plus]
   LM=[sum(1<<k for k in {r[b] for b in Bseq}) for r in mins]
   for rem in combinations(range(36),3-d):
    pp=mm=0;dd=set(rem)
    for i in range(36):
     if i not in dd:pp|=LP[i];mm|=LM[i]
    h=486-pp.bit_count()-mm.bit_count()
    max_h=max(max_h,h)
  max_read=max(max_read,max_h)
  if il%20==19 or hit and max_h>=51:
   print(typ,d,il+1,dict(out_ct),'nodes',n0,'max',max_read,flush=True)
  if hit and max_h>=51:
   print("WARNING",O,len(hit),max_h,flush=True)
 print("DONE",typ,d,"counts",dict(out_ct),"nodes",n0,"max holes",max_read,flush=True)

from itertools import permutations
def maps(typ):
 p=(0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1)
 k=next(i for i,c in enumerate(p) if c); out=[]
 X,A,U=model(p); I={a:i for i,a in enumerate(A)}
 def ins(u):return u[:k]+((1-dot(p[:k]+p[k+1:],u))%3,)+u[k:]
 At=[ins(a) for a in A]
 for per in permutations(range(6)):
  ps=tuple(sorted(i for i,j in enumerate(per) if p[j]))
  if ps!=tuple(i for i,j in enumerate(p) if j):continue
  def perm(x):return tuple(x[j] for j in per)
  if any(supp(perm(u)) not in T for u in Hill if not all(u)):continue
  for s in product((1,2),repeat=6):
   if s.count(2)%2:continue
   if len({s[i] for i in ps})>1:continue
   new=[tuple(s[k]*v*s[i]%3 for i,v in enumerate(perm(u))) for u in At]
   assert all(dot(p,a)==1 for a in new)
   out.append(tuple(I[a[:k]+a[k+1:]] for a in new))
 return sorted(set(out))
def rmorbs(mps,r):
 T=[[comb(a,b) for b in range(r+1)] for a in range(36)]
 def key(S):return sum(T[x][j] for j,x in enumerate(S,1))
 N=comb(36,r);seen=bytearray(N)
 total=0
 for L in combinations(range(36),r):
  k=key(L)
  if seen[k]:continue
  orbit={key(sorted(p[j] for j in L)) for p in mps}
  assert k in orbit and not any(seen[v] for v in orbit)
  for v in orbit:seen[v]=1
  total+=len(orbit)
  yield L,len(orbit)
 assert total==N
ty="D";X,A,U=model((0,0,0,0,0,1))
from collections import defaultdict
YY=defaultdict(list)
for i,a in enumerate(A):
 for j,b in enumerate(A):YY[add(a,b,-1)].append((i,j))
H=sorted(set(V)-set(YY)); Q=sorted(YY)
# index each left witness by right bit, loss table marks which bit to remove from the require mask
all_need=[sum(1<<j for i,j in YY[q]) for q in Q]
lose=[[0]*len(Q) for a in A]
for k,q in enumerate(Q):
 for i,j in YY[q]:lose[i][k]=1<<j
HT=set(X);hix={h:i for i,h in enumerate(H)};qix={q:i for i,q in enumerate(Q)}
SF={}
for i,h in enumerate(H):
 for j,u in enumerate(H[:i]):
  if norm(add(h,u,-1)) in HT:
   assert h not in SF and u not in SF
   p=len(SF)//2;SF[h]=2*p;SF[u]=2*p+1
assert len(SF)==40
assert set(H)=={scale(z,x) for z in (1,2) for x in X}
oldedge=[[] for q in Q]
for j,x in enumerate(Q):
 for a,b in combinations(H,2):
  if add(add(a,b),x)==(0,0,0,0,0):oldedge[j].append((SF[a],SF[b]))
pairs=sum(1<<(2*j) for j in range(20))
neighbors=[sum(1<<SF[h] for h in H if norm(add(q,h,-1)) in HT) for q in Q]
adj=[{i for i,u in enumerate(Q) if q!=u and norm(add(q,u,-1)) not in HT} for q in Q]
third=[[scale(2,add(q,u)) for u in Q] for q in Q]
th_L=[[1<<SF[h] if h in SF else 0 for h in row] for row in third]
th_R=[[qix.get(h,-1) for h in row] for row in third]
ms=maps("D")
assert len(ms)==160
calls=0
def canold(ban,L,k):
 oldmax=20-(ban&(ban>>1)&pairs).bit_count()
 if oldmax<k:return False
 if oldmax-k>1:return True # deliberately weaker upper outside tight cases
 ee=tuple(set((i,j) for q in L for i,j in oldedge[q] if not (ban>>i&1 or ban>>j&1)))
 if not ee:return True
 alive=[i for i in range(20) if (ban>>(2*i)&3)!=3]
 def sat(skip):
  K=[0]*40
  for i in alive:
   if i==skip:continue
   x=2*i
   if ban>>x&1:K[x]|=1<<(x+1)
   if ban>>(x+1)&1:K[x+1]|=1<<x
  for i,j in ee:
   if i//2!=skip and j//2!=skip:
    K[i]|=1<<(j^1);K[j]|=1<<(i^1)
  for i in range(40):
   x=K[i]
   if not x:continue
   for j in range(40):
    if K[j]>>i&1:K[j]|=x
  return not any((K[2*i]>>(2*i+1)&1) and (K[2*i+1]>>(2*i)&1) for i in alive if i!=skip)
 return sat(-1) or (oldmax==k+1 and any(sat(i) for i in {a//2 for e in ee for a in e}))
def trycase(r,s,z):
 global calls
 calls=0
 failed=0;hit=[];flog=Counter();prefweight=0
 for ir,(R,w) in enumerate(rmorbs(ms,r)):
  req=[a for a in all_need]
  for i in R:
   L=lose[i]
   req=[a^b for a,b in zip(req,L)]
  P=[(j,x) for j,x in enumerate(req) if x.bit_count()<=s]
  E=[[]]
  def extended(P,used=0,ban=0,L=[]):
   global calls
   calls+=1
   c=len(L);blocked=(ban&(ban>>1)&pairs).bit_count()
   if c+20-blocked>=z and canold(ban,L,z-c):
    E[0].append((used,ban,L));return True
   if c+len(P)+20-blocked<z:return False
   for i,(j,x) in enumerate(P):
    if c+len(P)-i+20-blocked<z:return False
    y=x|used; b0=ban|neighbors[j];st=set()
    for old in L:
     b0|=th_L[j][old];st.add(th_R[j][old])
    re=[(jj,y|xx) for jj,xx in P[i+1:] if jj in adj[j] and jj not in st and (y|xx).bit_count()<=s]
    if extended(re,y,b0,L+[j]):return True
   return False
  if extended(P):
   hit.append((R,w,E[0][0]))
   if len(hit)<=4:print('SURVIVE',r,s,z,R,w,E[0][0],flush=True)
  if ir%500==499:print('PROGRESS',r,s,z,ir+1,'passes',len(hit),'calls',calls,flush=True)
 print('RESULT',r,s,z,len(hit),sum(w for R,w,_ in hit),calls,'orbit count',ir+1,'samples',hit[:8],flush=True)
 assert not hit
 return calls,ir+1

CASES=[[2,8,23],[3,7,23],[3,8,24],[4,6,23],[4,7,24],[4,8,25],[5,5,23],[5,6,24
EXPECTED={(5,5,22):420797,(5,6,23):1154757,(5,7,24):3555809,(5,8,25):10545199}
if __name__=="__main__":
 import sys
 for q in ([tuple(map(int,sys.argv[1:]))] if len(sys.argv)>1 else EXPECTED):
  c,o=trycase(*q)
  assert (c,o)==(EXPECTED[q],2544)
