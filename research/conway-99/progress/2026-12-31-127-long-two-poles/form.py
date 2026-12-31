from pathlib import Path
import subprocess as sp,tempfile,sys,os
from collections import Counter
from itertools import combinations, permutations
from math import comb
P=range(8)
def key(row):
 # quotient the four automorphisms of U path/P3, allowing every P relabeling by sorted history and actually accounting for the 2 extras.
 import itertools as it
 B=row[1:8];ee=[divmod(v,8)for v in row[8:]];best=None
 for si in range(2):
  for sj in range(2):
   px=[1,0,2,4,3,5,6]if si else list(range(7))
   if sj:px[5],px[6]=px[6],px[5]
   bits=[tuple(B[j]>>p&1 for j in px)for p in P];oo=sorted(P,key=bits.__getitem__);groups=[list(g)for k,g in it.groupby(oo,key=bits.__getitem__)]
   for perm in it.product(*(it.permutations(g)for g in groups)):
    o=sum(map(tuple,perm),());v=(tuple(bits[i]for i in o),tuple(sorted(tuple(sorted((o.index(i),o.index(j))))for i,j in ee)))
    if best is None or v<best:best=v
 return best

from itertools import product
gu=(10,17,96,1,2,4,4)
def old(r):
 B=r[1:8]
 return [sum(((R>>i)&1)<<(8+j)for j,R in enumerate(B))for i in range(8)]+[b|(gu[j]<<8)for j,b in enumerate(B)]
def ckeys(r,K):
 E=Counter(tuple(sorted(divmod(j,8)))for j in r[8:])
 return {((1<<i)|(1<<j)):2-(K[i]&K[j]).bit_count()-E[i,j]for i,j in combinations(range(8),2)}
def poles(r):
 K=old(r);kc=ckeys(r,K);E=[sum(1<<i for i in divmod(v,8))for v in r[8:]]
 def on(t):return tuple(i for i in range(15)if t>>i&1)
 def opt(e):
  for h in (1,2):
   for us in combinations(range(8,15),4-h):
    x=e+sum(1<<u for u in us)
    if any((x&k).bit_count()>2-(x>>i&1)for i,k in enumerate(K)):continue
    if any(2-(K[i]>>j&1)-(K[i]&K[j]).bit_count()-(kc[(1<<i)+(1<<j)]if j<8 else 0)<=0 for i,j in combinations(on(x),2)):continue
    yield x,h
 for v,w in product(opt(E[0]),opt(E[1])):
  if E[0]==E[1] and v>w:continue
  for edge in range(2):
   N=expand(K,v,w,edge)
   if all((N[i]&N[j]).bit_count()+(kc[(1<<i)+(1<<j)]if j<8 else 0)<=2-(N[i]>>j&1)for i,j in combinations(range(17),2)):yield v,w,edge
def expand(K,v,w,e):
 return [m|((v[0]>>i&1)<<15)|((w[0]>>i&1)<<16)for i,m in enumerate(K)]+[v[0]+(e<<16),w[0]+(e<<15)]
def rows(r,p):
 K=old(r);kc={m:s for m,s in ckeys(r,K).items()if s};v,w,e=p;N=expand(K,v,w,e);pairs=list(combinations(range(17),2))
 rhs=[14-m.bit_count()for m in N]+[2-(N[i]>>j&1)-(N[i]&N[j]).bit_count()for i,j in pairs]
 hcnt=[24,36];nh=[[1]*8+[6-g.bit_count()for g in gu]+[(3 if q[1]==1 else 6)-2 for q in (v,w)]]
 nh.append([4]*8+[6-g.bit_count()for g in gu]+[(8 if q[1]==1 else 4)-2 for q in(v,w)])
 for j,(m,h)in enumerate((v,w)):
  hcnt[h-1]-=1
  for i in range(17):nh[h-1][i]-=N[i]>>(15+j)&1
 rhs+=hcnt+nh[0]+nh[1]+list(kc.values())
 opts=[(m,0)for m in kc]
 for h,d in product((1,2),(0,1)):
  opts.extend((sum(1<<i for i in p+u),h)for p in combinations(range(8),d)for u in combinations(range(8,15),d+2-h))
 cols=[]
 for x,h in opts:
  for t in range(4):
   m=x+(t<<15);A=[m>>i&1 for i in range(17)]
   if any((m&n).bit_count()>2-A[i]for i,n in enumerate(N)):continue
   vcol=A+[A[i]*A[j]for i,j in pairs]+[int(h==v)for v in(1,2)]+[int(h==v)*a for v in(1,2)for a in A]+[int(h==0 and x==k)for k in kc]
   act=[i for i,l in enumerate(vcol)if l]
   if any(rhs[i]<1 for i in act):continue
   cols.append((min(*(rhs[i]for i in act),1 if m.bit_count()>=3 else 82),act))
 return rhs,cols
