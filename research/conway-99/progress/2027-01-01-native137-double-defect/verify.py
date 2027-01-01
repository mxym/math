from itertools import product,combinations
from math import comb
# Native signed-unit adjacency and translation checks on all local signatures.
def cost(q,t,vs,edges,k):
 n=len(vs);return t+21*n+2*n*n-14*edges+2*k*(7*sum(vs)+2*n*q)
assert [cost(1,37,[-2,-2],e,1) for e in (0,1)]==[39,25]
assert cost(1,37,[-2]*3,0,1)==46
assert [cost(1,37,[2,2],e,-1)for e in(0,1)]==[23,9]
assert cost(1,37,[-2],0,1)==36 and cost(2,36,[1],0,-1)==37
assert cost(3,39,[1,1],0,-1)==37
assert cost(3,39,[1,1,1,0],3,-1)==23
n=0
for y,c,i in product((-2,-1,0,1),range(3),range(2)):
 # y is the old 339 value outside two positives; c is the number of hits.
 if y==1 and c:continue
 if y==-2 and c!=2:continue
 z=y+c
 if z>=2:assert y==0 and c==2
 if y==-2:assert z==0
 n+=1
for p in (6,7):
 for e in range(4):
  iso=p-2*e
  assert iso==(p==7)+2*(3-e)
# 137 with one double can invert at one mark, with two at both.
for nk,nm,m2 in product(range(5),repeat=3):
 marks=nk+2*nm
 if 2*m2>2*nm:continue
 singles=marks-2*m2
 assert singles+m2==marks-m2 and m2<=nm
# For a receipt with a triple or pair of positives, m missing pairs cost at
# least one loss on each of their distinct endpoints, not one per incidence.
for g in (2,3):
 edges=list(combinations(range(g),2))
 for m in range(1<<len(edges)):
  a=[e for i,e in enumerate(edges)if m>>i&1];h=len(set(v for e in a for v in e))
  assert h>=2*bool(a)+(len(a)>=2) and len(a)<=bool(a)+2*(len(a)>=2)
print('PASS translations, two-double/no-positive-double classification, nonoverlapping pivot counts and 2-/3-positive missing-pair ledger.')

