from math import comb
from itertools import combinations
from functools import lru_cache
def C(n,r):return comb(n,r) if 0<=r<=n else 0
checks=0
for k in range(4,15):
 for n in range(1,(k-2)//2+1):
  petals=[3<<(2+2*i) for i in range(n)]
  cnt=[0]*(k+1)
  for S in range(1<<k):
   if S&3==3 and any(S&z==z for z in petals):cnt[S.bit_count()]+=1
  for h,val in enumerate(cnt):
   assert val==sum((-1)**(i+1)*comb(n,i)*C(k-2-2*i,h-2-2*i)for i in range(1,n+1));checks+=1
  assert cnt[k-1]==k-2-2*(n==1) and cnt[k-2]==C(k-2,2)-(2*k-7)*(n==1)-4*(n==2)
# Enumerate every labelled graph up to order four and every feasible candidate outdegree.
# The plain Hall test is exactly feasibility of assigning distinct incident edges to required tails.
from itertools import product
nh=0
for k in range(1,5):
 pairs=list(combinations(range(k),2))
 for mask in range(1<<len(pairs)):
  E=[e for i,e in enumerate(pairs)if mask>>i&1];deg=[sum(t in e for e in E)for t in range(k)];ok={tuple([0]*k)}
  for e in E:
   ok|={tuple(x+(i==v)for i,x in enumerate(o))for o in ok for v in e}
  for r in product(*[range(v+1)for v in deg]):
   L=len(E)-sum(r);p=q=True
   for S in range(1<<k):
    es=sum((S>>i&1)and(S>>j&1) for i,j in E)
    p=p and es<=L+sum(r[t]for t in range(k)if S>>t&1)
    q=q and es<=sum(deg[t]-r[t]for t in range(k)if S>>t&1)
   assert (r in ok)==p==q;nh+=1
print('PASS',checks,'deletion bins;',nh,'graph/outdegree Hall checks.')
