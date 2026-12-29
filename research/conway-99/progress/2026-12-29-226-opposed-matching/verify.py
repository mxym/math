from itertools import combinations,product
from collections import Counter
from math import comb
def F(n,x):
 a,r=divmod(x,n);return n*comb(a,2)+a*r
def mset(A,B):return tuple(sorted(set(A)&set(B)))
# Fix first four-set on the nine physical edges, vary the other four-set and both exceptional common-zero extensions.
X=set(range(4));E=set(range(9));tests=0
for Y0 in combinations(E,4):
 Y=set(Y0); a=len(X&Y)
 for u,v in product(E-X,E-Y):
  i=len(Y-(X|{u}));j=len(X-(Y|{v}))
  assert (i,j)==(4-a-(u in Y),4-a-(v in X))
  assert ((X|{u})-Y)&((Y|{v})-X) == ({u} if u==v else set())
  tests+=1
seen=set()
for a,e,f,k in product(range(5),range(2),range(2),range(6)):
 i,j=4-a-e,4-a-f
 if min(i,j)<0 or k>min(comb(1+i,2),comb(1+j,2)) or 43-2*(i+j+k)<21:continue
 if sum(F(n,2*k) for n in (5,5,1+i,1+j))>k*(k-1):continue
 assert k<=3
 if k==3:seen.add(tuple(sorted((i,j))))
assert seen=={(3,3),(3,4),(4,4)}
for n,want in ((4,[1,1,2,2]),(5,[1,1,1,1,2])):
 nlab=0
 for edges in combinations(combinations(range(n),2),3):
  ds=[sum(v in e for e in edges)for v in range(n)]
  if sum(comb(d,2)for d in ds)!=F(n,6):continue
  assert sorted(ds)==want;nlab+=1
 assert nlab=={4:12,5:30}[n]
for s,l,v in product(range(11,20),range(12),range(12)):
 n=26+(104-2*s)-2*(4+l+v)+50+2*(1-2*22)
 assert n==86-2*s-2*(l+v)
 if n+11>=35:assert s+l+v<=31
 if n>=28 and s in (14,15):assert min(l,v)<=7
print('PASS',tests,'nine-edge marked configurations;',sorted(seen),'three-overlap signatures; label paths and third-field bounds')
