#!/usr/bin/env python3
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

from sys import argv
r,s=map(int,argv[1:])
assert 0<=r<=4 and r<=s and r+s<=11
MID={(0,s):35+s for s in range(5,12)}
MID.update({(1,4):40,(2,4):41,(3,4):42,(4,4):43,(1,10):41,(2,9):42,(3,8):43})
assert (r,s) in MID
mps=maps("D")
assert len(mps)==160
UL,VL=data2("D")
X,A,_=model((0,0,0,0,0,1))
p=Counter(add(a,b) for a in A for b in A)
n=Counter(add(a,b,-1) for a in A for b in A)
assert sum(z==1 for z in p.values())==36
assert len(p)==243 and 243-len(n)==40
for z,j in ((UL,2),(VL,4)):
 c0,Y0=masks(z,(),4)
 assert c0==0 and all(x.bit_count()==j and w==1 for x,w in Y0.items())
if r==0:
    a,b=masks(VL,(),4)
    assert a==0 and all(w.bit_count()==4 and v==1 for w,v in b.items())
P={v for v in list(product(range(3),repeat=5)) if v not in n}
E={(i,j) for i,u in enumerate(sorted(P)) for j,v in enumerate(sorted(P)) if i<j and norm(add(u,v,-1)) in set(X)}
assert len(E)==20 and len({i for a in E for i in a})==40
tried=checked=0
cap=0
hits=0
stats=Counter();ACT=Counter()
K=set(X)
iv={a:i for i,a in enumerate(V)}
FB=[sum(1<<j for j,y in enumerate(V) if x!=y and norm(add(x,y,-1)) in K) for x in V]
PReq=[{} for sign in (1,2)]
for sign,pm in zip((1,2),PReq):
 for i,a in enumerate(A):
  for j,b in enumerate(A):pm.setdefault(iv[add(a,b,sign)],[]).append((i,j))
FULL=(1<<243)-1
EE=[FULL^w^(1<<i) for i,w in enumerate(FB)]
T2=[[1<<iv[scale(2,add(x,y))] for y in V] for x in V]
from functools import lru_cache
@lru_cache(maxsize=200000)
def real(mask,k):
 def col(p):
  R=[];c=0
  while p:
   c+=1;q=p
   while q:
    b=q&-q;i=b.bit_length()-1;p^=b;q&=~(b|EE[i]);R.append((i,c))
  return R
 def dfs(p,k,L):
  if not k:return True
  if p.bit_count()<k:return False
  for i,c in reversed(col(p)):
   if c<k:return False
   p^=1<<i;u=p&EE[i]
   for v in L:u&=~T2[v][i]
   if dfs(u,k-1,L+[i]):return True
  return False
 return dfs(mask,k,[])
def bound(mask):
    q=0
    while mask:
      i=max(bits(mask),key=lambda j:(FB[j]&mask).bit_count())
      mask^=1<<i; t=FB[i]&mask;q+=1
      while t:
       b=t&-t;j=b.bit_length()-1
       mask^=b;t&=FB[j]&~b
    return q

tight=0
total=0
for R,w in rmorbs(mps,r):
    tried+=1
    total+=w
    c,M=masks(VL,R,s); c2,M2=masks(UL,R,s)
    upper=c+max(sum(m for x,m in M.items() if (x&~y)==0) for y in closure(M,s))
    RR=sum(1<<b for b in R)
    RRset=set(R)
    required=[[(i,sum(1<<j for k,j in pm.get(i,()) if k not in RRset)) for i in range(243)] for pm in PReq]
    L=sorted(set().union(*(set(bits(u)) for u in M2)))
    L2=sorted(set(range(36))-set(L))
    for k in range(max(0,s-len(L2)),min(len(L),s)+1):
        for v in combinations(L,k):
            Z=sum(1<<j for j in v)
            q=c2+sum(m for x,m in M2.items() if x&~Z==0)-(RR&Z).bit_count()
            if upper+q<15: continue
            if r==0:
                maskL=sum(1<<i for i in L)
                Msub=Counter()
                for w,m in M.items():
                    if w&maskL&~Z:continue
                    res=w&~maskL
                    if res.bit_count()<=s-k:Msub[res]+=m
                if q+c+sum(Msub.values())<15:continue
                if q+c+max(sum(m for w,m in Msub.items() if w&~t==0) for t in closure(Msub,s-k))<15:continue
            tight+=1
            for W in combinations(L2,s-k):
                S=Z|sum(1<<j for j in W)
                checked+=1
                z=q+c+sum(m for x,m in M.items() if x&~S==0)-(RR&S&~Z).bit_count()
                cap=max(cap,z)
                if z>=15:
                  hits+=1
                  masks0=[sum(1<<i for i,w in pm if w&~S==0) for pm in required]
                  ub=tuple(bound(w) for w in masks0)
                  stats[ub]+=1
                  if sum(min(23,k) for k in ub)>=MID[r,s]:
                    mid=MID[r,s]
                    T0,T1=masks0
                    u,v=(min(k,23) for k in ub)
                    pairs=[(x,mid-x) for x in range(mid-v,u+1)]
                    assert not any(real(T0,x) and real(T1,y) for x,y in pairs),(r,s,R,S,ub)
                    ACT[ub]+=1
assert total==comb(36,r)
expect={(0,9):1120,(0,10):31328,(0,11):396568,(4,4):7,(1,10):115205,(2,9):68378,(3,8):44351}
assert hits==expect.get((r,s),0)
if (r,s)==(3,8): assert max(map(sum,stats))==41
if (r,s)==(4,4): assert max(map(sum,stats))==37
if (r,s)==(0,11): assert max(map(sum,stats))==45

print('intact Delta N127 bounded trial',r,s,'orbits',tried,'tight',tight,'leaves',checked,'largest candidate',cap,'hits',hits,'caps',sorted(stats.items()),'actual',sorted(ACT.items()),flush=True)
