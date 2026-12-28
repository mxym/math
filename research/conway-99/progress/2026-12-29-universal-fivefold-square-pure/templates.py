from itertools import combinations,product,permutations
R=[53,77,83,106,154,166,169,212]
A=[r<<8 for r in R]+[sum((r>>k&1)<<i for i,r in enumerate(R))for k in range(8)]
from collections import Counter
# canonical full C8 template with 4 given square roots and e_prev/e_curr signs, wing vertices grouped by physical root
B={}
for p,q in permutations(range(8),2):
 ns=[k for k in range(8,16)if A[p]&A[q]&(1<<k)]
 for a,b in permutations(ns,2):
  sq=(p,q,a,b);root=sum(1<<x for x in sq);tips=[i for i in range(16)if not(root>>i&1)and A[i]&root];bl=[i for i in range(16)if i not in tips+list(sq)]
  if len(bl)!=4:continue
  for cpos in permutations([i for i in bl if i<8]):
   for cneg in permutations([i for i in bl if i>=8]):
    # current e_i=(+,-), previous e_{i-1}=(-,+)
    X=(cpos[0],cneg[0],cneg[1],cpos[1]);edges=tuple(A[X[i]]>>X[j]&1 for i,j in combinations(range(4),2))
    pass
    lab=(*sq,*X);blocks=[tuple(y for y in tips if A[x]>>y&1)for x in sq];assert all(len(block)==2 for block in blocks)
    st=None
    for perm in product(*(permutations(t)for t in blocks)):
     li=(*lab,*(x for t in perm for x in t));cc=tuple(sum((A[x]>>y&1)<<i for i,y in enumerate(li))for x in li)
     if st is None or cc<st:st=cc
    B[st]=edges


if __name__=='__main__':print(Counter((z[0],z[-1])for z in B.values()))
