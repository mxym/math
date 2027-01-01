from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
V=range(6);per=tuple(permutations(V));tr=tuple(combinations(V,3));edges=tuple(combinations(V,2))
def new(t,p):return tuple(sorted(p[i]for i in t))
def shape(r,p):return tuple(sorted(new(a,p)for a in r))
def singles():
 seen=set();ans=[]
 for r in combinations(tr,8):
  if r in seen:continue
  count=Counter(x for a in r for x in a)
  if len(count)<6 or max(count.values())>4:continue
  c=Counter(t for a in r for t in combinations(a,2))
  if max(c.values())>2:continue
  L=tuple(e for e in edges for _ in range(2-c[e]));assert len(L)==6
  seen.update(shape(r,p)for p in per)
  ans.append((r,L))
 assert len(seen)==225 and len(ans)==3
 return ans
def joined():
 T=singles();masks=[tuple((sum(1<<i for i in t)for t in r))for r,_ in T]
 E=[tuple(sum(1<<i for i in e)for e in L) for _,L in T]
 auts=[[p for p in per if shape(r,p)==r]for r,_ in T]
 print('shapes',list(map(len,auts)),flush=True);rez=[]
 for i in range(3):
  for j in range(i,3):
   def ep(p):return {sum(1<<k for k in e):sum(1<<p[k]for k in e)for e in edges}
   mapsA=list(map(ep,auts[i]));mapsB=list(map(ep,auts[j]))
   def orbit(r):
    for f,g in product(mapsA,mapsB):
     a=tuple(sorted((f[x],g[y])for x,y in r));yield a
     if i==j:yield tuple(sorted((y,x)for x,y in a))
   B=set()
   for K in set(permutations(E[j])):
    L=tuple(sorted(zip(E[i],K)))
    if any((s&t).bit_count()+(u&v).bit_count()>2 for (s,u),(t,v)in combinations(L,2)):continue
    if any(sum(bool(a>>p&b>>q&1)for a,b in L)>2 for p,q in product(V,repeat=2)):continue
    B.add(L)
   k=len(B);n=0
   while B:
    r=min(B);S=set(orbit(r));assert S<=B
    B-=S;n+=1;v=[*masks[i],*(a<<6 for a in masks[j]),*(a|(b<<6)for a,b in r)];rez.append(tuple(v))
   print('pair',i,j,k,n,flush=True)
 return rez
def check():
 a=joined();assert len(a)==32 and len(set(a))==32
 for A in a:
  mixed=[]
  for i,j in product(range(6),range(6,12)):
   n=2-sum((t>>i)&(t>>j)&1 for t in A)
   assert n>=0;mixed+=[(1<<i)|(1<<j)]*n
  assert len(mixed)==48
  allrows=list(A)+mixed+[0]*17
  assert len(allrows)==87
  assert all(sum(t>>i&1 for t in allrows)==14 for i in range(12))
  assert all(sum((t>>i)&(t>>j)&1 for t in allrows)==2 for i,j in combinations(range(12),2))
 # local 8-vertex degree lower bound, not a design existence claim
 for e in range(13):
  for L in range(29):
   if 2*max(0,2*e-8)+2*e+2<=20-e-L:assert e<=4
 print('PASS',len(a),'common-neighbour/degree rows for 32 fixed 12-point traces, e<=4')
if __name__=='__main__':check()
