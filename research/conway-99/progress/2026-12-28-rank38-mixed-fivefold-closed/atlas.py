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
    if not(edges[0]and edges[-1]):continue
    lab=(*sq,*X);blocks=[tuple(y for y in tips if A[x]>>y&1)for x in sq];assert all(len(block)==2 for block in blocks)
    st=None
    for perm in product(*(permutations(t)for t in blocks)):
     li=(*lab,*(x for t in perm for x in t));cc=tuple(sum((A[x]>>y&1)<<i for i,y in enumerate(li))for x in li)
     if st is None or cc<st:st=cc
    B[st]=edges

from collections import Counter
from itertools import permutations,product,combinations
def source():
 s=[str(len(B))]
 for row in sorted(B):
  P=[0,1,4,7,12,13,14,15];N=sorted(set(range(16))-set(P));W=[]
  for k in range(3):
   for sp,sn in product(combinations(P,k),combinations(N,k)):
    tt=sp+sn;m=sum(1<<v for v in tt)
    if any((row[i]&m).bit_count()>2-(m>>i&1)for i in range(16)):continue
    if any((row[i]&row[j]).bit_count()>1-(row[i]>>j&1)for i,j in combinations(tt,2)):continue
    W.append(m)
  assert len(W)==113
  s.append(' '.join(map(str,[*row,len(W),*W])))
 return s
s=source()
T=sorted(B);perm=[]
for flip,px,nx,reverse in product((0,1),repeat=4):
 z=[((1-(i//2))if flip else i//2)*2+((i%2)^(px if i<2 else nx))for i in range(4)]
 zz=[4,5,6,7] if not reverse else [7,6,5,4]
 if flip:zz=[xx^1 for xx in zz]
 m=[]
 for row in T:
  best=None
  for bits in product((0,1),repeat=4):
   u=z+zz+[8+2*z[q//2]+(q%2^bits[q//2])for q in range(8)];inv=sorted(range(16),key=lambda j:u[j]);row2=tuple(sum((row[inv[k]]>>inv[j]&1)<<j for j in range(16))for k in range(16))
   if best is None or row2<best:best=row2
  m.append(T.index(best))
 perm.append((reverse,m))
N=20**5;can=bytearray(N);nums=[]
def enc(tt):
 n=0
 for k in tt:n=20*n+k
 return n
for n,tt in enumerate(product(range(20),repeat=5)):
 if can[n]:continue
 nums.append(str(n))
 for r,m in perm:
  t=tuple(m[x]for x in tt)
  if r:t=tuple(reversed(t))
  for j in range(5):can[enc(t[j:]+t[:j])]=1

assert len(B)==20 and len(nums)==40596 and all(can)
print('\n'.join([*s,*nums]))

