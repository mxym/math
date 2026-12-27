#!/usr/bin/env python3
"""Exact signed-board test for one and two successive positive-edge reflections. No dependencies."""
from itertools import combinations,product
from collections import Counter
# Physical row bit masks of the canonical 25-site T boards, as in 4095b4ee.
AB={101:[8064,942472,1541664,15239682,18949248,30429444,129024,2067,32803,16397,8213,201,65633,1106,610,332,4180,6,6,10,36,24,40,40,48],160:[8064,942468,7505410,11610272,21055744,25989640,128000,32779,1043,8229,325,16409,65633,586,2130,228,4184,6,34,34,12,12,20,40,48],211:[135040,291200,3846160,29397664,13190404,20253704,125440,2059,8211,16457,32817,225,65550,326,594,1100,4208,5,34,20,36,36,24,24,40]}
def pop(s):
 while s:
  t=s&-s;s-=t;yield t.bit_length()-1
def colors(A,e):
 Y=[1 if i<7 else -1 for i in range(25)]
 R=[3*(e>>i&1)-(A[i]&e).bit_count()-Y[i] for i in range(25)]
 P=[i for i,v in enumerate(R)if v==1]
 assert set(R)<=set((-1,0,1)) and len(P)==7
 edges=[(1<<i)|(1<<j)for i,j in combinations(P,2)if A[i]>>j&1]
 assert len(edges)==2 and e in edges
 f=next(s for s in edges if s!=e)
 X=[Y[i]+3*((f>>i&1)-(e>>i&1))-(A[i]&f).bit_count()+(A[i]&e).bit_count()for i in range(25)]
 assert set(X)<=set((-1,0,1))
 result=[]
 for order,C in enumerate((R,X)):
  S=[i for i,t in enumerate(C)if t!=0]
  adj=[sum((A[i]>>j&1)<<k for k,j in enumerate(S))for i in S]
  col=[(Y[i]+(3*(e>>i&1)if order else 0),C[i]+(3*(f>>i&1)if order else 0))for i in S]
  result.append((adj,col,S))
 return f,result
def isos(U,V):
 g,c,s=U;f,b,t=V
 cls=sorted(set(c))
 sig=lambda row,colors:(tuple(sum(1 for j,v in enumerate(colors)if v==k and(row>>j&1))for k in cls))
 b=[v[::-1]for v in b];cc=[(k,sig(row,c))for k,row in zip(c,g)];bc=[(k,sig(row,b))for k,row in zip(b,f)]
 if Counter(cc)!=Counter(bc):return
 pos=[tuple(k for k,d in enumerate(bc)if d==e)for e in cc]
 o=sorted(range(len(c)),key=lambda i:len(pos[i]));tup=[]
 def rec(k,m):
  if k==len(o):
   yield tuple((s[a],t[u]) for a,u in zip(o,tup));return
  i=o[k]
  for j in pos[i]:
   if m>>j&1 or any((g[i]>>a&1)!=(f[j]>>u&1)for a,u in zip(o,tup)):continue
   tup.append(j);yield from rec(k+1,m|1<<j);tup.pop()
 yield from rec(0,0)

def merge(I,J,iso):
 A=AB[I[0]];B=AB[J[0]]
 ix={b:a for a,b in iso};off=25
 for j in range(25):
  if j not in ix:ix[j]=off;off+=1
 F=list(A)+[0]*(off-25)
 for j in range(25):
  for k in pop(B[j]):F[ix[j]]|=1<<ix[k]
 return F,ix

tables=[{},{}]
for k,A in AB.items():
 assert len(A)==25 and all((A[i]>>j&1)==(A[j]>>i&1)for i in range(25)for j in range(25))
 edges=list((i,j) for i,j in combinations(range(7),2)if A[i]>>j&1);assert len(edges)==2
 for p,q in edges:
  _,res=colors(A,(1<<p)|(1<<q))
  for o,C in enumerate(res):tables[o][k,p,q]=C
for o,table in enumerate(tables):
 counts=Counter();keepers=Counter()
 for (i,s),(j,t) in product(table.items(),repeat=2):
  assert len(s[2])==(9 if o else 13)
  for iso in isos(s,t):
   F,_=merge(i,j,iso)
   assert len(F)==(41 if o else 37)
   m=max((F[u]&F[v]).bit_count()+(F[u]>>v&1)for u,v in combinations(range(len(F)),2))
   counts[m]+=1
   if m<=2:keepers[i[0],j[0]]+=1
 if o:
  assert counts=={2:288,3:96} and keepers=={(101,101):72,(160,160):72,(101,160):72,(160,101):72}
 else:assert counts=={3:32} and not keepers
 print(('two steps' if o else 'one step'),dict(counts),dict(keepers))
print('PASS: no B-B edge, no B-X-B path through 211')

steps=tables[1]
from functools import lru_cache
@lru_cache(None)
def diags(i,k):
 if i[0]!=k[0]:return []
 e=bm_(i[1:]);u=bm_(k[1:]);A=AB[i[0]];Sa=list(range(25))
 t=[1 if l<7 else -1 for l in Sa]
 uu=[(t[l]+3*(e>>l&1),t[l]+3*(e>>l&1))for l in Sa]
 vv=[(t[l]+3*(u>>l&1),t[l]+3*(u>>l&1))for l in Sa]
 return [dict(m)for m in isos((A,uu,Sa),(A,vv,Sa))]
def bm_(xs):return sum(1<<u for u in xs)
def canon(i,j,v):
 vals=[]
 for a,u in product(steps,repeat=2):
  for L in diags(i,a):
   for R in diags(j,u):
    s=tuple(sorted((L[x],R[y])for x,y in v));vals.append((a,u,s));vals.append((u,a,tuple(sorted((y,x)for x,y in s))))
 return min(vals)
def reps():
 out={};n=0
 for (i,U),(j,V)in product(steps.items(),repeat=2):
  for v in isos(U,V):
   F,ix=merge(i,j,v)
   if max((F[a]&F[b]).bit_count()+(F[a]>>b&1)for a,b in combinations(range(41),2))>2:continue
   key=canon(i,j,v);out.setdefault(key,[]).append((n,i,j,v));n+=1
 return out

def bm(xs):return sum(1<<a for a in xs)
def mergecols(i,j,iso):
 F,ix=merge(i,j,iso);n=len(F)
 e=bm(i[1:]);f=bm(ix[x]for x in j[1:]);Z=[3*(e>>u&1)-(e&F[u]).bit_count()-(1 if u<7 else -1 if u<25 else 0)for u in range(n)]
 pp=list(a for a in range(n)if Z[a]==1);nn=list(a for a in range(n)if Z[a]==-1);P=bm(pp);ee=list(pop(e));ff=list(pop(f))
 from itertools import permutations
 assert pp==[1,3,10,12,16,20,24] and len(nn)==10
 assert all(Z[u]==3*(f>>u&1)-(f&F[u]).bit_count()-(1 if u in {ix[v]for v in range(7)} else -1 if u in set(ix.values()) else 0)for u in range(n))
 assert sum(Z[u]==0 and(P&F[u]).bit_count()==2 for u in range(n))==2
 def need(a,b):return 2-(F[a]>>b&1)-(F[a]&F[b]).bit_count()
 assert all(need(a,b)==2 for a in ee for b in ff)
 assert all(need(a,b)==1 for a in ee+ff for b in (20,24))
 assert all(need(a,10)==0 for a in ee+ff) and need(20,24)==0
 counts=Counter()
 for ma,mb in product(permutations(range(2)),repeat=2):
  bags=[set(pop(F[v]&P)) for v in nn]
  for a,b in product(range(2),repeat=2):
   core={ee[a],ff[b]};tags=[t for t,mat in [(20,ma),(24,mb)]if mat[a]==b]
   bags+= [core|{t} for t in tags]+[core]*(2-len(tags))
  B=[];All=[]
  for p,q in combinations(pp,2):
   sig=[s for s in bags if p in s and q in s]
   if len(sig)==2:All.append((p,q))
   if len(sig)==2 and min(map(len,sig))==2:B.append((p,q))
  assert len(B)==(2 if ma==mb else 4) and all(set(q)&set(ee) and set(q)&set(ff)for q in B)
  counts[len(B)]+=1
 assert counts=={2:2,4:2};print('two-step centre',counts)
for k,rr in reps().items():
 n,i,j,iso=rr[0]
 if n==0:
  assert len(rr)==4;mergecols(i,j,iso)
