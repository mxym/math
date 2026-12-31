from functools import lru_cache
from itertools import product
from collections import defaultdict
import sys
@lru_cache(None)
def mult(s,cap):
 if s<0:return []
 if not cap:return [()]if s==0 else []
 return [(x,)+u for x in range(max(0,s-sum(cap[1:])),min(s,cap[0])+1)for u in mult(s-x,cap[1:])]
def atoms(r,b,e):
 p=5*r-9-b;o=7-2*r;v=[]
 def add(k,*z):
  if k:v.append((k,)+z)
 for j in (0,1):
  for s in (-1,1):
   for a,c in ((0,r),(1,8-r-e),(2,e)):add(c,j,s,int(a>0),int(a==1),-1,0,0)
 for s in (-1,1):add(4,2,s,-1,-1,-1,0,0)
 for hf,hg,c in ((0,0,b),(0,1,o-b),(1,0,o-b),(1,1,15-2*o+b)):add(c,3,0,hf,-1,hg,0,0)
 for i,j,c in ((0,0,28+p),(0,1,8-p),(1,0,8-p),(1,1,p)):add(c,4,0,0,-1,0,i,j)
 assert sum(x[0]for x in v)==99;return v
def gen(r,b,e):
 R=atoms(r,b,e);nt=len(R);B=[j for j,z in enumerate(R)if z[1]<4];Z=[j for j,z in enumerate(R)if z[1]==4]
 F=[z[2]if z[1]in(0,2)else 0 for z in R];G=[z[2]if z[1]in(1,2)else 0 for z in R]
 def heights(z):
  n,k,s,a,t,g,p,q=z
  if k==0:return -1,a
  if k==1:return a,-1
  if k==2:return -1,-1
  if k==3:return a,g
  return 2+p,2+q
 ht=list(map(heights,R));K=[[j for j in B if ht[j][a]==0]for a in (0,1)]
 bank=[z[1:3]for z in R];tags=[(0,-1),(0,1),(1,-1),(1,1),(2,-1),(2,1),(3,0)];grp=[[j for j,l in enumerate(bank)if (l[0],l[1])==t]for t in tags]
 # Binary unit field at a named site for the two 022 differences, if r=3.
 deltas=[[R[j][6]-R[j][7]-(j in K[0])+(j in K[1])-int(F[j]==u)+int(G[j]==u)for j in range(nt)]for u in (-1,1)]
 assert all(sum(R[j][0]*y[j]**2 for j in range(nt))==64-14*r for y in deltas)
 for i,(n,bl,sign,a,t,g,p,q) in enumerate(R):
  bd=6 if bl<4 else 10;zs=defaultdict(list)
  for z in mult(14-bd,tuple(R[j][0]-(j==i)for j in Z)):
   u=tuple(sum(v*R[j][6+l]for j,v in zip(Z,z))for l in(0,1))
   if any((sg and h!=2)or (ht[i][ix]==0 and h not in(3,4))or(ht[i][ix]==1 and h>1)or(bl==4 and h>(0 if(p,q)[ix]else 2))for ix,(sg,h)in enumerate(zip((F[i],G[i]),u))):continue
   zs[u].append(z)
  fs=[(ht[i][l],ht[i][l])if not sg else ((4,0)if sg==1 else(0,4))for l,sg in enumerate((F[i],G[i]))]
  cap=[v[0]-(j==i)for j,v in enumerate(R)];vv=[]
  for w0,w1 in product(range(5),repeat=2):
   if bl==3 and (w0+w1) and (a==0 or g==0):continue
   if bl in (0,1)and w0+w1!=t:continue
   if bl==2 and not 2<=w0+w1<=4:continue
   c=(fs[0][0]-w0,fs[0][1]-w1,fs[1][0]-w0,fs[1][1]-w1,w0,w1);c=c+(bd-sum(c),)
   if min(c)<0:continue
   for parts in product(*(mult(k,tuple(cap[j]for j in gg))for k,gg in zip(c,grp))):
    u=sum(parts,());dk=[sum(u[j]for j in inds)for inds in K];yy=(p-(i in K[0])-(F[i]==1),q-(i in K[1])-(G[i]==1))
    dp=tuple(dk[l]+fs[l][1]-2-4*yy[l]for l in (0,1))
    for z in zs.get(dp,[]):
     v=u+z
     if r==3 and any(y[i] and sum(v[j]for j in range(nt)if y[j]==y[i])>1 for y in deltas):continue
     vv.append(v)
  yield vv
