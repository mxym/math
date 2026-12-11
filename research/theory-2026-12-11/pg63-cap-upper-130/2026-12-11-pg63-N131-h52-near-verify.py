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
 C=set(combinations(range(36),r));L=[]
 while C:
  B=min(C);ORB={tuple(sorted(p[j] for j in B)) for p in mps}
  assert ORB<=C
  C-=ORB;L.append((B,len(ORB)))
 return L

from collections import defaultdict
from math import lcm
def masks(T,R,s):
 RR=set(R);M=Counter();c=0
 for W in T:
  U=sum(1<<j for i,j in W if i not in RR)
  if U.bit_count()>s:continue
  if U:M[U]+=1
  else:c+=1
 return c,M
def data(typ):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 P=defaultdict(list);Q=defaultdict(list)
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   P[add(a,b)].append((i,j));Q[add(a,b,-1)].append((i,j))
 return [F for F in P.values() if len(F)>=2]+list(Q.values())
def linbound(c,M,s):
 ds=Counter()
 for U,m in M.items():
  ds.update({i:m*2520//U.bit_count() for i in bits(U)})
 return c+sum(sorted(ds.values(),reverse=True)[:s])//2520

def data2(typ):
 X,A,U=model((0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1))
 P=defaultdict(list);Q=defaultdict(list)
 for i,a in enumerate(A):
  for j,b in enumerate(A):
   P[add(a,b)].append((i,j));Q[add(a,b,-1)].append((i,j))
 return [F for F in P.values() if len(F)==2],[F for F in P.values() if len(F)>=4]+list(Q.values())
def closure(M,b):
 M=sorted(M,key=lambda U:(U.bit_count(),U));Uset={0}
 for x in M:
  Uset|={y for a in Uset if (y:=x|a).bit_count()<=b}
 return Uset
def exact(T,R,s,try2=True):
 U,V=data2(T);c,M=masks(V,R,s);c2,M2=masks(U,R,s)
 US=closure(M,s)
 q=max(c+sum(m for x,m in M.items() if x&~y==0) for y in US)
 if M2 and try2:
  Slist=list(set.union(*(set(bits(U)) for U in M2)))
  q2=max(c2+sum(m for x,m in M2.items() if x&~y==0) for Y in combinations(Slist,min(s,len(Slist))) for y in [sum(1<<i for i in Y)])
 else:q2=c2
 return q,q2,len(US),max(U.bit_count() for U in US)

def find(hole,K,n):
 H=tuple(sorted(hole));L={w:i for i,w in enumerate(H)}
 adj=[sum(1<<j for j,y in enumerate(H) if i!=j and norm(add(x,y,-1)) not in K) for i,x in enumerate(H)]
 th=[[1<<L[z] if (z:=scale(2,add(x,y))) in L else 0 for y in H] for x in H]
 def color(P):
  out=[];k=0
  while P:
   U=P;k+=1
   while U:
    b=U&-U;i=b.bit_length()-1;P^=b;U&=~(b|adj[i]);out.append((i,k))
  return out
 def v(P,S,n):
  if not n:return True
  if P.bit_count()<n:return False
  for i,c in reversed(color(P)):
   if c<n:return False
   P^=1<<i
   U=P&adj[i]
   for j in S:U&=~th[i][j]
   if v(U,S+[i],n-1):return True
  return False
 return v((1<<len(H))-1,[],n)


X0,A0,_=model((0,0,0,0,0,1))
K0=set(X0);VV=list(V); caps=[]
mps=maps("D");U,V=data2("D");s=int(__import__('sys').argv[1]);stat=Counter();cmax=0;hits=[]
for ii,(R,w) in enumerate(rmorbs(mps,4)):
 if ii%50==0:print('near d1 orbit',ii,'count',len(hits),flush=True)
 c,M=masks(V,R,s);h=c+max(sum(m for x,m in M.items() if x&~y==0) for y in closure(M,s))
 c2,M2=masks(U,R,s)
 L=sorted(set().union(*(set(bits(u)) for u in M2))); L2=sorted(set(range(36))-set(L)); RR=sum(1<<r for r in R)
 ans=[]
 for k in range(min(len(L),s)+1):
  for v in combinations(L,k):
   A=sum(1<<j for j in v)
   q=c2+sum(m for x,m in M2.items() if x&~A==0)-(RR&A).bit_count()
   if h+q<19:continue
   stat['tight S intersect']+=1
   for W in combinations(L2,s-k):
    S=A|sum(1<<j for j in W)
    qn=c+sum(m for x,m in M.items() if x&~S==0)
    v=q+qn-(RR&S&~A).bit_count()
    cmax=max(cmax,v)
    if v>=19:hits.append((R,w,list(bits(S)),q,qn))

print('N131 H52 raw',s,len(hits),'score',cmax,dict(stat),'examined',ii+1,flush=True)
assert ii+1==444
assert (len(hits),cmax)=={6:(0,18),7:(12,19)}[s]
if s==6:assert stat['tight S intersect']==1490
for R,_,S,_,__ in hits:
 W=[set(VV)-{add(a,b,v) for i,a in enumerate(A0) if i not in R for j,b in enumerate(A0) if j not in S} for v in (1,2)]
 C=[next(i for i in range(len(W0),-1,-1) if find(W0,K0,i)) for W0 in W]
 assert sum(C)<50
 caps.append(tuple(C));print('true capacities',R,S,[len(U0) for U0 in W],C,flush=True)
print('N131 H52 no matches with companion>=49',s,Counter(caps),flush=True)
