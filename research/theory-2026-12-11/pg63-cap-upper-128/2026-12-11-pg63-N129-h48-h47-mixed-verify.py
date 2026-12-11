#!/usr/bin/env python3
"""N=131, hmax47 ordinary Hill pair certificate. Stdlib; do not use -O.
Run: python FILE [D|G] lo hi, zero-based half-open; hi=-1 for full right interval.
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
 omit_original=next(x for x in Hill if not dot(x,p) and norm(drop(x))==X[omit])
 req={sum(1<<i for i,x in enumerate(af) if not dot(x,q)) for q in N if dot(omit_original,q)}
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
 search(0,full,8,live)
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

def alien_check(ty,j,X,A,U):
 K=set(X)-{X[j]}; I={a:i for i,a in enumerate(U)}
 A0=sum(1<<I[a] for a in A)
 A1=sum(1<<I[scale(2,a)] for a in A) if ty=="D" else A0
 F=(1<<len(U))-1;C=[]
 E=[sum(1<<k for k,b in enumerate(U) if a!=b and norm(add(a,b,-1)) not in K) for a in U]
 T=[[1<<I[t] if (t:=scale(2,add(a,b))) in I else 0 for b in U] for a in U]
 def color(P):
  ns=[];cs=[];k=0
  while P:
   k+=1;Q=P
   while Q:
    b=Q&-Q;i=b.bit_length()-1;P^=b;Q&=~(b|E[i]);ns.append(i);cs.append(k)
  return ns,cs
 def go(P,L,k):
  if not k:
   C.append(tuple(U[i] for i in L))
   return
  if P.bit_count()<k:return
  I,J=color(P)
  for i,q in zip(reversed(I),reversed(J)):
   if q<k:return
   P^=1<<i;ban=0
   for a in L:ban|=T[i][a]
   go(P&E[i]&~ban,L+[i],k-1)
 R=F
 for i in bits(F&~(A0|A1)):
  R^=1<<i
  go(R&E[i],[i],27)
 if ty=="D":
  for a in bits(A0&~A1):
   for b in bits(E[a]&A1&~A0):
    go((A0|A1)&E[a]&E[b]&~T[a][b],[a,b],26)
  # skip alien in this witness: routine never called
 # Computing 47-domains; include all survivors.
 cut_hist=[]
 for B in C:
  S=[a+(0,) for a in sorted(K)]+[a+(1,) for a in B]
  hist=Counter(sum(dot(a,u)==0 for a in S) for u in P6)
  if not hist[20]:cut_hist.append(B)
 print('H48 non-Hill:',ty,j,'count',len(C),'no20',len(cut_hist),flush=True)


def admiss29(ty,omit):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A,U=model(p);j=next(i for i,v in enumerate(p) if v)
 drop=lambda a:a[:j]+a[j+1:]
 charts={drop(scale(dot(p,a),a)):a for a in Hill if dot(p,a)}
 af=[charts[a] for a in A]
 N=[q for q in P6 if sum(dot(q,x)==0 for x in Hill)==20]
 omit_original=next(x for x in Hill if not dot(x,p) and norm(drop(x))==X[omit])
 req={sum(1<<i for i,x in enumerate(af) if not dot(x,q)) for q in N if dot(omit_original,q)}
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
 search(0,full,7,live)
 assert len(set(S))==len(S)
 print('N132 48no20',ty,omit,'clauses',len(req),len(live),'sizes',Counter(x.bit_count() for x in live),'calls',calls,'solutions',len(S),'sample',S[:8],flush=True)
 return X,A,S


def acts(ty,X,A,p):
 from itertools import permutations
 j=next(i for i,c in enumerate(p) if c);I={a:i for i,a in enumerate(A)}
 inj=lambda a,b:a[:j]+((b-dot(p[:j]+p[j+1:],a))%3,)+a[j:]
 A0=[inj(a,1) for a in A];X0=inj(X[0],0);M=set()
 for per in permutations(range(6)):
  ix=tuple(i for i,q in enumerate(per) if p[q])
  if ix!=tuple(i for i,q in enumerate(p) if q):continue
  def f(a):return tuple(a[i] for i in per)
  if any(supp(f(v)) not in T for v in Hill if not all(v)):continue
  for sg in product((1,2),repeat=6):
   if sg.count(2)%2 or len({sg[i] for i in ix})!=1:continue
   ap=lambda a:tuple(x*y%3 for x,y in zip(f(a),sg))
   if norm(ap(X0))!=X0:continue
   Q=[]
   for a in A0:
    v=ap(a);v=scale(dot(p,v),v)
    Q.append(I[v[:j]+v[j+1:]])
   M.add(tuple(Q))
 return M
def addb(V,b):
 for j,x in enumerate(V):
  V[j]^=b;b&=x
  if not b:break
 else:assert not b
def geq(P,W,k):
 G=0
 for i in range(len(W)-1,-1,-1):
  if k>>i&1:P&=W[i]
  else:G|=P&W[i];P&=~W[i]
 return G|P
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

def verify(ty,l,h):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A,U=model(p);X,A,S=admiss(ty,0);S=sorted(S);SS=set(S)
 M=acts(ty,X,A,p);Z=set();Y=[]
 for R in S:
  if R in Z:continue
  U={sum(1<<g[i] for i in bits(R)) for g in M}
  assert U<=SS and not Z&U
  Z|=U;Y.append(R)
 assert (len(S),len(M),len(Y))==((137084,8,17154) if ty=='D' else (137520,2,68770))
 print("ordinary H47",ty,len(S),len(M),len(Y),flush=True)
 qbits=[bytearray((len(S)+7)//8) for i in A]
 for j,R in enumerate(S):
  for i in bits(R):qbits[i][j//8]|=1<<(j%8)
 BB=[int.from_bytes(x,'little') for x in qbits]
 F=(1<<len(S))-1
 I={a:i for i,a in enumerate(V)};T={X[i] for i in range(1,20)}
 P=[[I[add(a,b)] for b in A] for a in A];Q=[[I[add(a,b,-1)] for b in A] for a in A]
 old=set(range(243))-{v for e in Q for v in e}
 witness={"D":[[114,219],[35,58],[13,26],[111,222],[117,234],[141,192],[100,173],[153,198],[101,172],[16,23],[92,181],[31,62],[91,182],[32,61],[126,225],[34,59],[144,207],[17,22],[138,195],[14,25]],"G":[[4,211],[32,61],[11,19],[15,21],[8,207],[86,169],[10,20],[12,24],[153,198],[33,57],[83,163],[134,229],[126,225],[117,234],[157,206],[121,242],[88,167],[34,59],[30,60],[82,164]]}[ty]
 wdirs={norm(add(V[i],V[j],-1)) for i,j in witness}
 assert len(old)==(40 if ty=='D' else 42) and len(wdirs)==20 and wdirs==set(X)
 assert len({i for e in witness for i in e})==40 and all(i in old for e in witness for i in e)
 from itertools import combinations
 PP=[(i,j) for i,j in combinations(range(243),2) if norm(add(V[i],V[j],-1)) in T]
 from itertools import combinations
 def masks(R,T):
  U=[0]*243
  for i,a in enumerate(T):
   if not R>>i&1:
    for j,v in enumerate(a):U[v]|=1<<j
  return U
 Xh,Ah,Y=admiss29('D',0)
 assert Xh==X and Ah==A and len(Y)==12
 if h<0:h=len(Y)
 second=surv=0;raw=0
 for ix,R in enumerate(Y[l:h],l):
  U,V0=masks(R,P),masks(R,Q);V1=[0]*8;cache={0:F}
  def lookup(U):
   if U in cache:return cache[U]
   if U.bit_count()>8:return 0
   b=U&-U;v=BB[b.bit_length()-1]&lookup(U^b);cache[U]=v
   return v
  P0=[lookup(U) for U in U]
  for B in P0:
   if B:addb(V1,B)
  R0=geq(F,V1,26)
  if not R0:continue
  raw+=R0.bit_count()
  # Match fixed, pairwise disjoint forbidden-direction edges. For each S, an available edge costs one point.
  match=[]
  for i,j in PP:
   Z=P0[i]&P0[j]&R0
   if Z:match.append((Z.bit_count(),i,j,Z))
  used=0
  def sub(V,b):
   for j,x in enumerate(V):
    V[j]^=b;b&=~x
    if not b:break
   assert not b
  for _,i,j,Z in sorted(match,reverse=True):
   q=(1<<i)|(1<<j)
   if used&q:continue
   used|=q;sub(V1,Z)
  R1=geq(R0,V1,26);R2=geq(R0,V1,27)
  if not R1:continue
  second+=R1.bit_count()
  V2=[0]*8
  for j,M0 in enumerate(V0):
   if j not in old:
    Z0=lookup(M0)&R1
    if Z0:addb(V2,Z0)
  base=21 if ty=="D" else 23
  S0=geq(R1,V2,27-base)|geq(R2,V2,26-base)
  if S0:
   for si in bits(S0):
    D=set(X)-{X[0]}
    H0=[V[k] for k,Q in enumerate(P0) if Q>>si&1]
    H1=[V[k] for k,Q in enumerate(V0) if lookup(Q)>>si&1]
    if (find(H0,D,26) and find(H1,D,27)) or (find(H0,D,27) and find(H1,D,26)):
     surv+=1;print('N130 PHYSICAL SURVIVE',ty,ix,si,list(bits(R)),list(bits(S[si])),len(H0),len(H1),flush=True)
   print('N130 raw relaxed survivors',ty,ix,S0.bit_count(),flush=True)
  if ix%25==24:print('ellipse probe',ty,ix+1,raw,second,surv,flush=True)
 assert (ty,l,h,raw,second,surv)==('D',0,12,29168,0,0)
 print('N129 MIXED H48/H47 FINISH',ty,l,h,raw,second,surv,flush=True)
import sys
verify(sys.argv[1],*map(int,sys.argv[2:]))
