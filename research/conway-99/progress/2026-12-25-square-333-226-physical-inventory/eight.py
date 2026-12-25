from itertools import combinations,permutations,product
from collections import Counter
F=[53,77,83,106,154,166,169,212]
a=[v<<8 for v in F]+[sum(1<<i for i,w in enumerate(F)if w>>j&1)for j in range(8)]
def sel():
 L,R=([tuple(t)for t in combinations(s,2)if(a[t[0]]&a[t[1]]).bit_count()==1]for s in (range(8),range(8,16)))
 C=len(L);assert C==len(R)==8
 match=[I for I in combinations(range(8),4)if len(set(sum((L[i]for i in I),())))==8];assert len(match)==2
 for pi in permutations(range(8)):
  M=Counter({(1<<i)|(1<<j):2-((a[i]>>j)&1)for i in range(8)for j in range(8,16)})
  hh=[];ok=True
  for i,j in enumerate(pi):
   zz=L[i]+R[j];h=sum(1<<k for k in zz)
   if any((a[k]&h).bit_count()>1 for k in zz):ok=False;break
   hh.append(h);M[h]+=1
   for p,n in product(L[i],R[j]):M[1<<p|1<<n]-=1
  if not ok or min(M.values())<0:continue
  M[0]=11;M=+M
  assert sum(M.values())==83
  for I in match:
   S=[hh[i]for i in I]
   if len(set(sum((R[pi[i]]for i in I),())))<8:continue
   S0=Counter(S);out=M-S0
   for opp in (1,2,3):
    ts=[sum(1<<j for j in range(4)if j not in (i,i^opp))for i in range(4)]
    core=[z+sum(1<<(16+i) for i,f in enumerate(S)if f>>k&1)for k,z in enumerate(a)]+[x+(y<<16)for x,y in zip(S,ts)]
    yield pi,I,opp,core,out
