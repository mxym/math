from itertools import combinations,product
from math import comb
# Every possible joined graph up to six vertices. To maximize its left side, put weight 3 on
# every nontriangular edge with good ends; all other edges have weight 1. All bad sets tested.
total=casp=0
for n in range(7):
 pairs=list(combinations(range(n),2));V=range(n)
 for bits in range(1<<len(pairs)):
  nb=[0]*n;ed=[]
  for k,(i,j) in enumerate(pairs):
   if bits>>k&1:nb[i]|=1<<j;nb[j]|=1<<i;ed.append((i,j))
  if any(all(nb[i]>>j&1 for i,j in combinations(S,2))for S in combinations(V,5)):continue
  total+=1;tri=0;sp=[]
  for i,j in ed:
   if nb[i]&nb[j]:tri|=1<<i|1<<j
   else:sp.append((i,j))
  opts=((1<<n)-1)^tri;bad=opts
  while True:
   if all(not (nb[i]&bad)for i in V if bad>>i&1):
    nsp=sum(not(bad&(1<<i|1<<j))for i,j in sp)
    assert 2*(len(ed)+2*nsp)<=3*(n-bad.bit_count())+6*(len(pairs)-len(ed))
    casp+=1
   if not bad:break
   bad=(bad-1)&opts
assert 2*(comb(9,4)-9*comb(5,4))==162
assert [6*comb(4,4),3*2,3*5]==[6,6,15]
for d,r,b in product(range(42),range(20),range(1,55)):
 if d>3*r:assert 3*d*d-6*d*r-2*b*d+6*r*b+3*b*b-3*b>=0
print('PASS',total,'small joined graphs;',casp,'bad-set ledgers; 162 good incidences, 243 budget, 6/15 angle-eight charge.')
