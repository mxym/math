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
 expected=({2:20},30) if (typ,d)==("D",1) else ({0:190 if d==2 else 20},0)
 assert (dict(out_ct),max_read)==expected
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

def base_edges(ty):
 X,A,U=model((0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1))
 holes=sorted(set(V)-{add(a,b,-1) for a in A for b in A})
 skip=0 if ty=="D" else 2
 assert len(holes)==40+skip
 E=[]
 for i,a in enumerate(holes):
  if i<skip:continue
  for j,b in enumerate(holes[:i]):
   if j<skip:continue
   d=norm(add(a,b,-1))
   if d in X:E.append((i,j,X.index(d)))
 assert sorted([i for i,j,k in E]+[j for i,j,k in E])==list(range(skip,40+skip))
 assert sorted(k for i,j,k in E)==list(range(20))
 print("BASE MATCH",ty,E,flush=True)
 for d in range(4):
  Q=quadratic_rows(X)
  for DD in combinations(range(20),d):
   assert rank3([p for i,p in enumerate(Q) if i not in DD])==14
 if ty=="D":
  px=projective(V)
  for DD in combinations(range(20),3):
   keep=[a for i,a in enumerate(X) if i not in DD]
   nope=set(keep)|{norm(add(a,b,s)) for a,b in combinations(keep,2) for s in (1,2)}
   good=[u for u in px if u not in nope]
   ext=[frozenset(E) for E in combinations(good,3) if cap(keep+list(E))]
   assert ext==[frozenset(X[j] for j in DD)]
for ty in ("D","G"):
 base_edges(ty)
 mps=maps(ty)
 assert len(mps)==(160 if ty=="D" else 24)
 opts={(0,5):6,(1,6):12,(2,7):19} if ty=="D" else {(0,5):1,(1,6):3,(2,7):5,(3,6):6}
 for (r,s),bnd in opts.items():
  out=[]
  for R,w in rmorbs(mps,r):
   p,q,*_=exact(ty,R,s)
   out.append(p+q)
  assert max(out)==bnd
  print("DELETIONS",ty,r,s,max(out),len(out),flush=True)
M=[]
for p in P6:
 a=sum(1<<j for j,x in enumerate(Hill) if dot(p,x)==0)
 if a.bit_count()==20:M.append((a,dot(p,p)!=0))
assert Counter(delta for a,delta in M)=={True:252,False:56}
for i in range(56):
 assert sum(bool(a>>i&1) for a,_ in M)==110
for i,j in combinations(range(56),2):
 assert sum(bool(a>>i&1) and bool(a>>j&1) for a,_ in M)==38
for h,e,b in [(56,6804,9009),(55,7126,8927),(54,7792,8840)]:
 m=134-h
 assert (46*(729*m-m*m)//2-112*m*m)==54*b and e<b
print("HIGH ENERGY h56,h55,h54 upper/lower",[(6804,9009),(7126,8927),(7792,8840)],flush=True)
stat=Counter();E=(12,9,36,144,36,9,36,144)
for DD in combinations(range(56),3):
 D=sum(1<<j for j in DD)
 q=Counter((int(not delta),(D&a).bit_count()) for a,delta in M)
 stat[tuple(q[A,d] for A in (0,1) for d in range(4))]+=1
assert stat=={(63,117,63,9,16,24,12,4):8400,(63,117,63,9,17,21,15,3):6720,(66,114,60,12,13,27,15,1):10080,(72,102,66,12,8,36,12,0):2520}
Emax=max(sum(a*b for a,b in zip(v,E)) for v in stat)
m=134-53
assert Emax==7173 and (46*(729*m-m*m)//2-112*m*m)//54==8748 and Emax<8748
print("MAXIMUM ENERGY",dict(stat),Emax,flush=True)

X,A,U=model((0,0,0,0,0,1)); I={a:i for i,a in enumerate(A)}
hist=Counter();least=36;argc=[]
for j,u in enumerate(V):
 for sg in (1,2):
  E0=[]
  for a,x in enumerate(A):
   for b,y in enumerate(A):
    if (z:=scale(sg,add(add(x,y),u,-1))) in I:
     E0.append((1<<a,1<<b,1<<I[z],a,b,I[z]))
  st=j*2+sg; best=[];E=E0[:]
  for t in range(100):
   for k in range(len(E)-1,0,-1):
    st=(1664525*st+1013904223)&0xffffffff
    l=st%(k+1);E[k],E[l]=E[l],E[k]
   x=y=z=0;M=[]
   for a,b,c,*q in E:
    if (x&a or y&b or z&c):continue
    M.append(q);x|=a;y|=b;z|=c
   if len(M)>len(best):best=M
   if len(M)>=25:break
  assert len(best)>=23 and all(len({q[k] for q in best})==len(best) for k in range(3))
  assert all(add(A[a],A[b])==add(u,A[c],sg) for a,b,c in best)
  hist[len(best)]+=1
  if len(best)<least:least=len(best);argc=[(j,sg)]
  elif len(best)==least:argc.append((j,sg))
print(dict(hist),'mincases',argc)

for ty in ("D","G"):
 for d in (1,2):make(ty,d)
