from itertools import permutations,combinations,product
from functools import lru_cache
from collections import Counter
R=[53,77,83,106,154,166,169,212]
A=[v<<8 for v in R]+[sum((v>>j&1)<<i for i,v in enumerate(R))for j in range(8)]
bits=lambda m:(j for j in range(m.bit_length())if m>>j&1)
def mov(m,p):return sum(1<<p[i]for i in bits(m))
@lru_cache(None)
def autos():
 out=[];nr=[a for a in A[8:]];ind=set(nr)
 for pp in permutations(range(8)):
  nn=[mov(s,pp)for s in nr]
  if set(nn)==ind:out.append(tuple(pp)+tuple(8+nr.index(m)for m in nn))
 return tuple(out)
@lru_cache(None)
def root(k):
 result=set()
 for ps in permutations(range(8),2):
  for ns in permutations(range(8,16),2):
   seq=ps+ns
   if sum((A[p]>>q&1)<<(2*i+j)for i,p in enumerate(ps)for j,q in enumerate(ns)) != (9 if k==0 else 11):continue
   result.add(min(tuple(z[i]for i in seq)for z in autos()))
 return sorted(result)
@lru_cache(None)
def eligible(k):
 X=root(k);ans=[]
 for a,b in combinations(range(len(X)),2):
  tmp=[X[a],X[b]];rs=[set(pt)for pt in tmp];sr=list(range(4));ok=True
  for i,j in combinations(sr,2):
   c0=(A[tmp[0][i]]&A[tmp[0][j]]).bit_count();c1=(A[tmp[1][i]]&A[tmp[1][j]]).bit_count();shared=sum((A[tmp[0][i]]>>tmp[0][u]&1)*(A[tmp[0][j]]>>tmp[0][u]&1)for u in sr)
   if c0+c1-shared>2-(A[tmp[0][i]]>>tmp[0][j]&1):ok=False;break
  if ok:ans.append((a,b))
 # retain pairs of identical distinct nuclei with the same rooted form
 for a in range(len(X)):
  rr=X[a]
  if all(2*(A[rr[i]]&A[rr[j]]).bit_count()-sum((A[rr[i]]>>u&1)*(A[rr[j]]>>u&1)for u in rr)<=2-(A[rr[i]]>>rr[j]&1)for i,j in combinations(range(4),2)):ans.append((a,a))
 return sorted(ans)
if __name__=='__main__':
 print('each-shore automorphisms',len(autos()))
 for k in (0,1):print(k,len(root(k)),len(eligible(k)))
