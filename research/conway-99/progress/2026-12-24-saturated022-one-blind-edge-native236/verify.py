"""Complete seven-site positive 3-eigenvector shore classification for norm 14."""
from itertools import combinations,permutations
from collections import Counter
E=[(i,j) for i in range(1,7)for j in range(1,i)]
def all_shores():
 for d in range(3,7):
  for z in range(1<<len(E)):
   A=[0]*7
   for i in range(1,d+1):A[0]|=1<<i;A[i]|=1
   for k,(i,j) in enumerate(E):
    if z>>k&1:A[i]|=1<<j;A[j]|=1<<i
   ds=[a.bit_count() for a in A]
   if min(ds)<3 or max(ds)>d:continue
   if all((A[i]&A[j]).bit_count()<=2-(A[i]>>j&1) for i,j in combinations(range(7),2)):yield tuple(A)
rep=(30,81,73,37,35,88,38)
def ren(A,p):
 G=[0]*7
 for i,j in combinations(range(7),2):
  if A[i]>>j&1:G[p[i]]|=1<<p[j];G[p[j]]|=1<<p[i]
 return tuple(G)
stab=[(0,)+s+t for s in permutations(range(1,5)) for t in permutations((5,6))]
gen=set(all_shores());orb={ren(rep,p)for p in stab}
assert gen==orb and len(gen)==12
left={(i,j) for i,j in combinations(range(7),2) if 2-(rep[i]>>j&1)-(rep[i]&rep[j]).bit_count()}
assert len(left)==7 and max(2-(rep[i]>>j&1)-(rep[i]&rep[j]).bit_count() for i,j in combinations(range(7),2))==1
assert not any(all((i,j) in left for i,j in combinations(tr,2))for tr in combinations(range(7),3))
print('PASS: 12 labeled shores form one orbit; unique degree-4 site; 7 residual pairs, no triangle.')
