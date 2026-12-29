from itertools import combinations,product
from math import comb
# Enumerate the population identities and all integer four-source histograms via excess.
for a,b,h,l in product(range(3),repeat=4):
 if a+b+h+l!=2:continue
 assert sum((2+h,8-2*h,h,2,8+l,51-2*l,l))==71
 assert 8-2*h+2*h+2+8+l+2*(51-2*l)+3*l==120
 for d in (a,b):assert (8-2*d)+2*d+2==10
hists=[]
for x in product(range(18),repeat=4):
 z=(17-sum(x),*x)
 if min(z)<0 or sum(i*t for i,t in enumerate(z))!=32:continue
 n=sum(comb(i,2)*t for i,t in enumerate(z))
 if n<=16:hists.append((n,z))
assert set(hists)=={(15,(0,2,15,0,0)),(16,(1,0,16,0,0)),(16,(0,3,13,1,0))}
edges=list(combinations(range(4),2))
tri=tuple(tuple(edges.index(e) for e in combinations(t,2))for t in combinations(range(4),3))
assert max(m.bit_count()for m in range(64)if not any(all(m>>j&1 for j in tt)for tt in tri))==4
print('PASS population identities; 3 exact histograms; r9 graphs on four vertices.')
