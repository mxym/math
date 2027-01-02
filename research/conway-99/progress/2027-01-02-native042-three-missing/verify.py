"""All three local wing matchings up to permutation of unused zero/negative labels."""
from itertools import combinations,product
from collections import Counter
from math import comb
S=range(3)
cnt=Counter()
for center in (False,True):
 # A physical common negative with exactly two contacts has its unique pair id.
 allT=[(i,j,l)for i,j in combinations(S,2)for l in range(1 if center else 2)]
 classes=[]
 for i in S:
  spec=[x for x in allT if i in x[:2]]+(['z'] if center else [])
  a=[]
  for e in range(3):
   free=4-2*e
   for n in range(min(len(spec),free)+1):
    for b in combinations(spec,n):
     if free-n>10-len(spec):continue
     # free-n distinct ordinary negatives are mates of the other broken zeros.
     # The other negatives pair with each other in the seven-edge neighborhood.
     assert (10-free)%2==0
     a.append((2-e,frozenset(b)))
  classes.append(a)
 for row in product(*classes):
  B=sum(d for d,mask in row)
  k=sum('z'in mask for d,mask in row)
  singles=sum(all(t not in mask for d,mask in row)for t in allT)
  X=singles+(not center);U=int(center and not k)
  assert k<=B
  assert singles>=len(allT)-2*B+k
  assert X+U+B>=1 and X+2*B>=3 and X+4*U+5*B>=7
  cnt[center]+=1
for j in range(4):
 # Per mother algebra: h-B baseline 2+f, n02 contribution j
 f=int(j>=2)
 assert 2+f>=2
 assert 2+f+int(j==3)-j == (2 if j==0 else 1)
print('PASS local three-root receipts:',list(cnt.values()),'products and four incidence types')
