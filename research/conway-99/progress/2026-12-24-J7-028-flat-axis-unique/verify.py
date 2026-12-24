"""Check the new C8 full-parent identity and the short role counts. Python 3; no dependencies."""
from itertools import combinations, permutations, product
from collections import Counter

X=(53,77,83,106,154,166,169,212)
I=range(8);T=tuple(sum(((x>>j)&1)<<i for i,x in enumerate(X)) for j in I)
def mask(it):return sum(1<<k for k in it)
hs=Counter()
for P0 in combinations(I,3):
 for N0 in combinations(I,3):
  P=mask(P0);N=mask(N0);dp=[(X[i]&N).bit_count()for i in P0];dn=[(T[j]&P).bit_count()for j in N0]
  if sorted(dp)!=[2,2,3] or sorted(dn)!=[2,2,3]:continue
  if any((X[i]&N).bit_count()!=1 for i in I if not P>>i&1):continue
  if any((T[j]&P).bit_count()!=1 for j in I if not N>>j&1):continue
  a=P0[dp.index(3)];b=N0[dn.index(3)]
  for A,Q,R,full,reverse in ((X,P,N,b,T),(T,N,P,a,X)):
   fs=[i for i in I if not Q>>i&1 and A[i]>>full&1]
   assert len(fs)==1
   y=fs[0]
   for n in (i for i in I if Q>>i&1 and (A[i]&R).bit_count()==2):
    cn=A[y]&A[n];assert (cn&R)==1<<full and (cn&~R).bit_count()==1
    x=(cn&~R).bit_length()-1
    assert (reverse[x]&Q)==1<<n
  hs['J']+=1
assert hs=={'J':8}
cats=(1,2,4,3,5);need=Counter({1:4,2:4,4:4,3:1,5:1})
for px,py in product(permutations((2,4)),repeat=2):
 D=Counter()
 for i,dc in enumerate((3,5)):
  D[dc,px[i]]=1;D[py[i],dc]=1
 for i,j in product((1,2,4),repeat=2):
  D[i,j]=2-sum(k for (a,b),k in D.items() if a&i and b&j)
 assert min(D.values())>=0
 assert Counter({a:sum(D[a,b]for b in cats)for a in cats})==need
 assert Counter({b:sum(D[a,b]for a in cats)for b in cats})==need
 assert all(sum(k for(a,b),k in D.items() if a&i and b&j)==2 for i,j in product((1,2,4),repeat=2))
assert 69-40-40+(72-14-36-8)==3
assert all((10-d)-2*(3-2*d)>3 for d in (0,1))
print('PASS 8 all-flat C8 cores, both shores and both bivalent sites; 4 saturated tables; 3 < 4+3d')

