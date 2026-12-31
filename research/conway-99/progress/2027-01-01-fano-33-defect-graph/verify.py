from pathlib import Path
import json
from itertools import combinations_with_replacement,combinations,product
from functools import lru_cache
from math import comb as C
from collections import Counter
def cases():
 for h in range(9):
  for i in range(9-h):
   for j in range(9-h-i):
    for z in range(7):
     k,r=divmod(33-i-2*j-5*z,3)
     if not r and k>=0:yield h,i,j,k,z
def comps(t,n):
 if n==0:
  if t==0:yield ()
  return
 for a in range(t+1):
  for s in comps(t-a,n-1):yield (a,)+s
def prices(w,ws,cap):
 if not ws:
  if w==0:yield ()
  return
 for a in range(min(w//ws[0],cap[0])+1):
  for s in prices(w-a*ws[0],ws[1:],cap[1:]):yield (a,)+s
pair=[(a,b) for b in range(2,-1,-1)for a in range(b,-1,-1)]
def selfcap(n):return n*(n-1)//2
def beta(a,n):
 if not n:return 100000 if a else 0
 q,r=divmod(a,n);return n*C(q,2)+r*q
def seek(c):
 h,i,j,k,z=c; ns=(i,j,k,z);w=33-4*(i+j+h);odd=i+k+z;M=sum(ns);ng=99-M
 cap=[selfcap(ns[a])if a==b else ns[a]*ns[b]for a,b in pair]
 for low in prices(w,[(a+1)*(b+1)for a,b in pair],cap):
  for zz in comps(z,4): # 31,22,211,1111
   if any(zz[t] and any(x>y for x,y in zip(((1,0,1),(0,2,0),(2,1,0),(4,0,0))[t],ns[:3]))for t in range(4)):continue
   a,b,d,e=zz; e1=a+2*d+4*e;e2=2*b+d;e3=a
   x=[[0]*4 for s in range(4)]
   for num,(a,b) in zip(low,pair):x[a][b]+=num;x[b][a]+=num
   for a,v in enumerate((e1,e2,e3)):x[a][3]=x[3][a]=v
   Ts=[sum(v*d for v,d in zip(row,(1,2,3,5)))for row in x]
   if any(t%2 for t in Ts):continue
   I1=6*i+Ts[0]//2;I2=4*j+Ts[1]//2;I3=2*k+Ts[2]//2
   N=33-2*h-I2-I3
   if N<0 or (i<3 and N) or I1!=2*h+I2+3*N or(j and not i) or(h and not i):continue
   # e(O): local even degree with SRG A²
   v=sum(x[a][b]for a in (0,2,3)for b in (0,2,3))//2
   m=odd*(odd-8)-v
   if m<0 or m%4:continue
   cost=sum(x[a][b]for a in range(4)for b in range(4))
   outside=[14*n-sum(x[t])for t,n in enumerate(ns)]
   if min(outside)<0:continue
   if any(sum(beta(x[t][g],ns[t]) for t in range(4))+beta(outside[g],ng)>2*selfcap(ns[g])-x[g][g]//2 for g in range(4)):continue
   yield low,zz,tuple(tuple(q)for q in x),(I1,I2,I3,N)

def canon(G,blocks):
 def ref(P):
  while True:
   ms=[sum(1<<i for i in l)for l in P]
   Q=[]
   for l in P:
    parts={}
    for i in l:parts.setdefault(tuple((G[i]&s).bit_count()for s in ms),[]).append(i)
    Q.extend(parts[k]for k in sorted(parts))
   if len(Q)==len(P):break
   P=Q
  for a,l in enumerate(P):
   if len(l)<2:continue
   s=l[0]
   if all((G[s]^G[t])&~(1<<s|1<<t)==0 for t in l):continue
   return min(ref(P[:a]+[[t],[s for s in l if s!=t]]+P[a+1:])for t in l)
  I=sum(P,[])
  return tuple(sum(((G[v]>>p)&1)<<j for j,p in enumerate(I))for v in I)
 return ref([list(l)for l in blocks if l])
def legal(G):
 return all((G[i]&G[j]).bit_count()<=2-(G[i]>>j&1)for j in range(len(G))for i in range(j))
def augment(G,ed):
 A=list(G)
 for i,j in ed:
  if i==j or (A[i]>>j&1):return
  A[i]|=1<<j;A[j]|=1<<i
 return tuple(A)if legal(A)else None
def roots(c,low,zz):
 h,i,j,k,z=c; ns=(i,j,k,z);M=sum(ns);bs=[list(range(sum(ns[:g]),sum(ns[:g+1])))for g in range(4)]
 sa={(0,)*M}
 for ne,(a,b) in zip(low,pair):
  if not ne:continue
  es=[(u,v)for u in bs[a]for v in bs[b]if a!=b or u<v]
  for R in range(ne):
   nb=set()
   for G in sa:
    adj=set()
    for uv in es:
     H=augment(G,[uv])
     if H is None:continue
     H=canon(H,bs)
     if H not in adj:adj.add(H);nb.add(H)
   sa=nb
  if not sa:return
 t=0
 for count,typ in zip(zz,[(1,0,1),(0,2,0),(2,1,0),(4,0,0)]):
  for _ in range(count):
   nb=set()
   for G in sa:
    q=next(v for v in bs[3]if not G[v])
    groups=product(*(combinations(bs[i],x)for i,x in enumerate(typ)))
    for g in groups:
     H=augment(G,[(q,w)for w in sum(g,())])
     if H is not None:nb.add(canon(H,bs))
   sa=nb
   if not sa:return
   t+=1
 O=sum(1<<v for p in (0,2,3)for v in bs[p])
 for G in sa:
  if not any((g&O).bit_count()%2 for g in G):yield G
def rows(c,G):
 h,*vals=c
 w=sum(([d]*q for d,q in zip([1,2,3,5],vals)),[]);n=len(w)
 P=[(a,b)for b in range(n)for a in range(b)]
 Z=[];meta=[]
 for sz in (1,2,3):
  for U in combinations(range(n),sz):
   cost=sum(w[i]for i in U)
   if cost not in (1,3):continue
   for signs in product((0,1,2),repeat=sz): # 0 blind, positive/negative
    if 2 in signs and(1 not in signs or signs.index(2)<signs.index(1)):continue
    e=[-1]*n
    for i,t in zip(U,signs):e[i]=t
    if any(e[a]==0 or e[b]==0 or e[a]==e[b] for a in U for b in U if a<b and (G[a]>>b)&1):continue
    BF=[sum(1<<i for i,t in enumerate(e)if t==k)for k in range(3)]
    if any(e[i]<0 and ((g&BF[1]).bit_count()>1 or(g&BF[2]).bit_count()>1 or(g&BF[0]).bit_count()>3)for i,g in enumerate(G)):continue
    # Same-shore two S-sites have both their common neighbors in opposite S (ext or int).
    if any(e[a]==e[b]in(1,2) and G[a]&G[b]&~BF[3-e[a]]for a,b in P):continue
    Z.append([1,cost==1]+[t>=0 for t in e]+[t>0 for t in e]+[int(e[a]>0 and e[b]>0)for a,b in P]);meta.append(e)
 A=list(zip(*Z))
 rhs=[33,2*h]+[8-2*d+sum(v for j,v in enumerate(w)if G[i]>>j&1)//2 for i,d in enumerate(w)]+[5-d for d in w]
 # For two supports a,b, <=2 if physical edge; for nonedge same sign can come from several axes.
 ub=[2 if (G[a]>>b)&1 else min(5-w[a],5-w[b])for a,b in P]
 return [list(r)for r in A],rhs,ub

def domains():
 for c in cases():
  if c[0]<4:continue
  for low,zz,X,I in seek(c):
   for G in sorted(roots(c,low,zz)):yield c,G
def replay():
 L=json.loads(Path(__file__).with_name('prices.json').read_text());T=Ct=Ct1=0;ncols=0;gaps=[]
 for i,(c,G)in enumerate(domains()):
  cc,gg,Y=L[i]
  assert tuple(cc)==c and tuple(gg)==G
  A,r,ub=rows(c,G); R=r+ub
  assert all(0<=j<len(R)and(isinstance(v,int))and(j<len(r)or v>=0)for j,v in Y)
  assert len({j for j,v in Y})==len(Y)
  col=[sum(A[j][k]*v for j,v in Y)for k in range(len(A[0]))]
  pay=sum(R[j]*v for j,v in Y)
  assert min(col)>=0>pay
  ncols+=len(col);Ct+=1;Ct1+=len(Y);gaps.append(-pay)
 assert Ct==len(L)==14
 print('PASS graphs',Ct,'columns',ncols,'price terms',Ct1,'minimum strict gap',min(gaps),'F33 implies h<=3')
if __name__=='__main__':replay()
