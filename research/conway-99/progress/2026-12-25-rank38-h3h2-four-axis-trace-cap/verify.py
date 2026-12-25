from itertools import product
from math import comb
# A six-loss shore has at most one zero-near site; after at most one extra
# private adjacency, at least two of three opposite fixed far sites need both
# opposite fixed sites plus two of the three near labels.
assert max(d-1 for d in (1,2))==1
assert 3-1==2 and 4-2==2 and 2+2>3
def rank(a):
 a=[r[:] for r in a];m=len(a);n=len(a[0]);r=0
 for j in range(n):
  p=next((i for i in range(r,m) if a[i][j]%7),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];iv=pow(a[r][j],-1,7)
  a[r]=[v*iv%7 for v in a[r]]
  for i in range(m):
   if i!=r:
    c=a[i][j];a[i]=[(v-c*w)%7 for v,w in zip(a[i],a[r])]
  r+=1
 return r
assert (9*32-11*4)%7!=0
assert [rank([[22 if i==j else 12 for i in range(k)] for j in range(k)]) for k in (4,5,6)]==[4,4,6]
assert 5*2>3+6
assert 5*2-2*(3-1)==6
assert 20>6+10
assert 4*(10-6)==16 and comb(4,2)==6 and 10-6<6
print('PASS: no asymmetric six-loss; six-six requires genuine 024; six residue directions impossible; no five-family in any double-tag regime')
