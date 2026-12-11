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
def rref(A,n):
 B=[list(a) for a in A];cols=[];k=0
 for j in range(n):
  l=next((i for i in range(k,len(B)) if B[i][j]),None)
  if l is None:continue
  B[k],B[l]=B[l],B[k];B[k]=[x*B[k][j]%3 for x in B[k]]
  for l in range(len(B)):
   if l!=k and B[l][j]:
    f=B[l][j];B[l]=[(x-f*y)%3 for x,y in zip(B[l],B[k])]
  cols.append(j);k+=1
 return B[:k],cols
def kernel(B,n):
 A,cols=rref(B,n)
 ways=[]
 for j in range(n):
  if j in cols:continue
  v=[0]*n;v[j]=1
  for i,k in enumerate(cols):v[k]=-A[i][j]%3
  ways.append(v)
 return ways
CIDX=list(combinations_with_replacement(range(5),2))
def qmat(f):
 A=[[0]*5 for _ in range(5)]
 for c,(i,j) in zip(f,CIDX):A[i][j]=A[j][i]=c*(1 if i==j else 2)%3
 return A
def determinant(M):
 A=[v[:] for v in M];n=len(A);d=1
 for j in range(n):
  i=next((i for i in range(j,n) if A[i][j]),None)
  if i is None:return 0
  if i!=j:d=-d;A[j],A[i]=A[i],A[j]
  h=A[j][j];d=d*h%3
  for i in range(j+1,n):
   u=A[i][j]*h%3
   A[i]=[(x-u*y)%3 for x,y in zip(A[i],A[j])]
 return d%3
def quadric_extension(f):
 Q=qmat(f);r=rank3(Q)
 if r==5:
  c=determinant(Q);assert c in (1,2)
  qfun=lambda y:sum(t*y[i]*y[j] for (i,j),t in zip(CIDX,f))%3
  return tuple(y for y in V if (qfun(y)+c)%3==0)
 if r!=4:return ()
 (v,)=kernel(Q,5);j=next(i for i,t in enumerate(v) if t)
 q4=[[Q[i][l] for l in range(5) if l!=j] for i in range(5) if i!=j]
 if determinant(q4)!=2:return ()
 qfun=lambda y:sum(t*y[i]*y[j] for (i,j),t in zip(CIDX,f))%3
 return tuple(y for y in V if (qfun(y)+y[j])%3==0)
def orig_coeff(p):
 k=next(i for i,v in enumerate(p) if v)
 ins=lambda y:y[:k]+((-dot(p[:k]+p[k+1:],y))%3,)+y[k:]
 def Q(y):return dot(ins(y),ins(y))
 E=[tuple(int(i==j) for i in range(5)) for j in range(5)]
 return norm(tuple((Q(add(E[i],E[j]))-Q(E[i])-Q(E[j]))%3 if i!=j else Q(E[i]) for i,j in CIDX))
IX={v:j for j,v in enumerate(V)}
def bound_search(typ,d,rem,lim):
 p=(0,0,0,0,0,1) if typ=="D" else (0,0,0,1,1,1)
 X,A,V0=model(p);orig=orig_coeff(p);mps=make_cut_maps(typ,p,X,A)
 maps=list(orbits(mps,d,20));tot=0;c=Counter();qstats=Counter();counter=[]
 print('ALIEN LOW',typ,'maps',len(mps),'orbits',len(maps),flush=True)
 fixp={u:sum(1<<IX[add(a,u)] for a in A) for u in V}
 fixm={u:sum(1<<IX[add(a,u,-1)] for a in A) for u in V}
 ALL=(1<<243)-1
 for j,(D,w) in enumerate(maps):
  R=[u for i,u in enumerate(X) if i not in D];RS=set(R)
  if not (w and len(R)==20-d):raise AssertionError
  B=quadratic_rows(R);ks=kernel(B,15)
  fs={norm(tuple(sum(c*x for c,x in zip(co,v))%3 for v in zip(*ks))) for co in product((0,1,2),repeat=len(ks)) if any(co)}
  assert orig in fs and len(ks) in (1,2)
  qstats[len(ks)]+=w
  for f in sorted(fs):
   vv=tuple(V0) if f==orig else quadric_extension(f)
   if not vv:continue
   n=len(vv);assert n in (72,81),(typ,D,f,n)
   VI={u:i for i,u in enumerate(vv)};F=(1<<n)-1
   Wp=[fixp[u] for u in vv];Wm=[fixm[u] for u in vv]
   need=28+d
   T=[[1<<VI[t] if (t:=scale(2,add(u,v))) in VI else 0 for v in vv] for u in vv]
   E=[sum(1<<j for j,v in enumerate(vv) if u!=v and norm(add(u,v,-1)) not in RS) for u in vv]
   def color(P):
    ns=[];cs=[];k=0
    while P:
     k+=1;Q=P
     while Q:
      b=Q&-Q;i=b.bit_length()-1;P^=b;Q&=~(b|E[i]);ns.append(i);cs.append(k)
    return ns,cs
   def go(P,L,k,H0,H1):
    nonlocal tot
    tot+=1
    if P.bit_count()<k:return
    if k==0:
     c["alien subsets"]+=1
     io=[vv[i] for i in L]
     masks=Counter()
     for q in (1,2):
      mm=[0]*243
      for i,a in enumerate(A):
       for b in io:mm[IX[add(a,b,q)]]|=1<<i
      masks.update(w for w in mm if w.bit_count()<=rem)
     U={0}
     for w in sorted(masks):
      U|={v|w for v in U if (v|w).bit_count()<=rem}
     x=max(sum(v for w,v in masks.items() if not(w&~u)) for u in U)
     c["max holes"]=max(c["max holes"],x)
     if x>=lim:counter.append((typ,D,f,io,x));c["raw"]+=1
     return
    ns,cs=color(P)
    for i,cc in zip(reversed(ns),reversed(cs)):
     if cc<k:return
     P^=1<<i;ban=0
     for a in L:ban|=T[i][a]
     go(P&E[i]&~ban,L+[i],k-1,H0&~Wp[i],H1&~Wm[i])
   def one(t):
    for i,u in enumerate(vv):
     Wp[i]=fixp[u] & (~(1<<IX[add(A[t],u)]) if t>=0 else ALL)
     Wm[i]=fixm[u] & (~(1<<IX[add(A[t],u,-1)]) if t>=0 else ALL)
    if f!=orig:
     go(F,[],need,ALL,ALL)
     return
    A0=sum(1<<VI[a] for a in A)
    A1=sum(1<<VI[scale(2,a)] for a in A) if typ=="D" else A0
    L=F;other=F&~(A0|A1)
    for i in bits(other):
     L^=1<<i
     go(L&E[i],[i],need-1,ALL&~Wp[i],ALL&~Wm[i])
    if typ=="D":
     for a in bits(A0&~A1):
      for b in bits(E[a]&A1&~A0):
       go((A0|A1)&E[a]&E[b]&~T[a][b],[a,b],need-2,ALL&~Wp[a]&~Wp[b],ALL&~Wm[a]&~Wm[b])
   one(-1)
   c["original" if f==orig else "other"]+=1
  if j%20==19:print('PROG',typ,j+1,'nodes',tot,'c',c,flush=True)
 assert not counter and c['other']==0
 assert c['alien subsets']==(2 if typ=='D' and d==1 else 0)
 if typ=='D' and d==1:assert c['max holes']==38
 print('ALIEN LOW DONE',typ,'nodes',tot,'counts',c,'rank stats',qstats,'raw examples',counter[:3],flush=True)
if __name__=="__main__":
 import sys
 bound_search(sys.argv[1],*map(int,sys.argv[2:]))
