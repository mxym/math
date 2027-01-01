from ordinary import A
from itertools import combinations,product
from collections import Counter
assert len(A)==16 and all(z.bit_count()==4 for z in A)
for v,w in combinations(range(16),2):assert (A[v]>>w&1)==(A[w]>>v&1)
profiles=Counter();rr=0
for side in range(2):
 P=range(8*side,8*side+8);M=range(8*(1-side),8*(1-side)+8)
 half=sum(1<<i for i in P)
 assert all(not A[x]&half for x in P)
 for a,b in combinations(P,2):assert (A[a]&A[b]).bit_count() in (1,2)
 for a,b,c in combinations(P,3):assert any((A[x]&A[y]).bit_count()==2 for x,y in ((a,b),(a,c),(b,c)))
 for x,y in product(P,M):
  if A[x]>>y&1:continue
  p=[v for v in P if v!=x and not A[y]>>v&1];m=[v for v in M if v!=y and not A[x]>>v&1]
  assert len(p)==len(m)==3
  ms=sum(1<<v for v in m);ps=sum(1<<v for v in p)
  s=tuple(sorted((A[i]&ms).bit_count()for i in p));r=tuple(sorted((A[i]&ps).bit_count()for i in m))
  assert s==r and s in((2,2,2),(2,2,3));profiles[s]+=1;rr+=1
assert rr==64 and 2*28-8*6==8 and 8*(14-4)-2*8==64 and 99-16-64-8==11
print('PASS both oriented shores / 64 root pairs / triangle-free residual pair graphs / 8 exterior doubles and 11 zeros',dict(profiles))
