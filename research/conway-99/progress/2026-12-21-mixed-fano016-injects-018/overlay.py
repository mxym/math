from itertools import combinations,permutations,product
from collections import defaultdict,Counter
from functools import cache
from importlib import import_module
from pathlib import Path
import json
from cores import data
pp=(6,7,8,9,19,20,21,22,23);nn=(10,11,12,13,14,15,16,17,18);zz=(0,1,2,3,4,5)
GG=list(data())
def fullcanon(Z,A,C):
 a0=tuple(i for i in A if sum(Z[i]>>j&1 for j in C)==2);c0=tuple(j for j in C if sum(Z[j]>>i&1 for i in A)==2)
 if len(a0)!=1 or len(c0)!=1:return
 a1=tuple(i for i in A if i not in a0);c1=tuple(j for j in C if j not in c0);B=tuple(i for i in pp if i not in A);D=tuple(i for i in nn if i not in C)
 if any(sum(Z[i]>>j&1 for j in C)!=1 for i in B) or any(sum(Z[j]>>i&1 for i in A)!=1 for j in D):return
 PB={i:tuple(j for j in B if Z[i]>>j&1)for i in C};PD={i:tuple(j for j in D if Z[i]>>j&1)for i in A}
 best=None;cols=[]
 for a,c in product(permutations(a1),permutations(c1)):
  a=a0+a;c=c0+c
  F=tuple(sum((Z[i]>>j&1)<<k for k,j in enumerate(c))for i in a)
  if best is not None and F>best[0]:continue
  for bs,ds in product(product(*[permutations(PB[i])for i in c]),product(*[permutations(PD[i])for i in a])):
   b=sum(bs,());d=sum(ds,());K=tuple(sum((Z[i]>>j&1)<<k for k,j in enumerate(d))for i in b);h=(F,K)
   # b and d are determined by F, ordered by original f neighbor. Couplings to f blocks are canonical.
   if best is None or h<best:best=h;cols=[]
   if h==best:cols.append(a+b+c+d)
 return best,cols
def canonsem(ts):
 # common root P/N fixed by degree 3; exchange both lower branches together
 return min(tuple(ts),tuple(ts[k]for k in (0,2,1,3,5,4)))
def inverses(Z):
 for a in combinations(pp,4):
  A=sum(1<<i for i in a);C=tuple(j for j in nn if (Z[j]&A).bit_count()!=1)
  if len(C)!=4 or sorted((Z[j]&A).bit_count()for j in C)!=[2,3,3,3]:continue
  if len(set(a)&set(pp[:4])) not in (1,2):continue
  u=set(a)&set(pp[:4]);v=set(C)&set(nn[:4])
  if len(u)!=len(v)or not all(Z[i]>>j&1 for i in u for j in v):continue
  if any(sum(Z[i]>>j&1 for j in a)>1 or sum(Z[i]>>j&1 for j in C)>1 for i in zz):continue
  yield a,C
def templates():
 panels=defaultdict(set)
 for Z in GG:
  K,vs=fullcanon(Z,pp[:4],nn[:4])
  for v in vs:panels[K].add(canonsem([sum((Z[i]>>j&1)<<k for k,j in enumerate(v))for i in zz]))
 return panels
def combine(Z,a,c,new):
 p0=set((0,1,2)+pp[:4]);n0=set((3,4,5)+nn[:4]);A=set(a);C=set(c);alloc=[0]*6
 z0=Z.copy()+[0]*6
 for i,m in enumerate(new):
  for j in range(24):
   if m>>j&1:z0[j]|=1<<(24+i);z0[24+i]|=1<<j
  for j in range(i):
   if Z[i]>>j&1:z0[24+i]|=1<<(24+j);z0[24+j]|=1<<(24+i)
 def prange(z,A,C):
  ap=sum(z>>j&1 for j in A);an=sum(z>>j&1 for j in C)
  return [(h-ap,h-an)for h in range(max(ap,an),2)]
 # For a station in one private six, require Fano unit exterior degree and norm16 h<=2 for the other chart.
 sides=[tuple(range(3)),tuple(range(3,6))]
 def opts(i,ori):
  if ori==0:z=Z[i];aa=A;cc=C;t=24
  else:z=new[i];aa=p0;cc=n0;t=0
  h=sum(z>>k&1 for k in pp)
  for u,v in prange(z,aa,cc):
   # ht = old d-negative (not F-negative) contacts + shared positive neighbors u
   if h-sum(z>>k&1 for k in cc)+u>2:continue
   for p in combinations(sides[0],u):
    for n in combinations(sides[1],v):yield sum(1<<j for j in p+n)
 if any((z0[i]&z0[j]).bit_count()+(z0[i]>>j&1)>2 for i in range(30)for j in range(i)):return
 row=[list(opts(i,0))for i in range(6)];col=[set(opts(i,1))for i in range(6)];joint=[set(sum(1<<i for i in range(6)if x>>i&1 and y>>i&1)for x in opts0 for y in range(64))for opts0 in col]
 # Reject W/H2 violations and any exhausted pair quota
 def dfs(i,z):
  if i==6:
   if any(sum((z[24+j]>>h&1)<<h for h in range(6)) not in col[j]for j in range(6)):return
   yield z;return
  for r in row[i]:
   zs=z.copy();zs[i]|=r<<24
   for j in range(6):
    if r>>j&1:zs[24+j]|=1<<i
   if any(zs[24+j]&63 not in joint[j]for j in range(6)):continue
   if any((zs[k]&zs[j]).bit_count()+(zs[k]>>j&1)>2 for k in range(30)for j in range(k)if j==i or k==i or j>=24 and r>>(j-24)&1 or k>=24 and r>>(k-24)&1):continue
   yield from dfs(i+1,zs)
 yield from dfs(0,z0)
