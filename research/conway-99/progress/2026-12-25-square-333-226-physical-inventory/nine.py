from itertools import permutations,product,combinations
from collections import Counter,defaultdict
A=(0,1,2);B=(3,4);C=(5,6,7);D=(8,);groups=(A,B,C,D);sm=B+D
def boards():
 S=tuple(permutations(range(3)))
 for k in product(S,repeat=4):
  t,u,v,w=k
  aa=[0]*22
  def edge(i,j):aa[i]|=1<<j;aa[j]|=1<<i
  for i in A:
   for j in A:
    if j!=i:edge(A[i],9+C[j])
    if j!=t[i]:edge(C[i],9+A[j])
   edge(A[i],9+A[i]);edge(C[i],9+C[i])
   edge(A[i],9+sm[i]);edge(C[i],9+sm[u[i]])
   edge(sm[i],9+A[v[i]]);edge(sm[i],9+C[w[i]])
  for i in B:
   edge(i,9+i);edge(i,17);edge(8,9+i)
  for i,G in enumerate(groups):
   for x in G:edge(x,18+i);edge(9+x,18+i)
   edge(18+i,18+(i+1)%4)
  assert all((aa[i]&((1<<18)-1)).bit_count()==4 for i in range(18))
  bad=any((aa[i]&aa[j]).bit_count()>2-((aa[i]>>j)&1) for i,j in combinations(range(22),2))
  yield k,aa,not bad
