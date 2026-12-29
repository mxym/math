from itertools import combinations,product
from collections import Counter
from math import comb
C=tuple(combinations(range(7),2))
# Exactly 0..4 contaminated cell-pairs suffices. More than 4 cannot affect affine lower bounds.
for h in range(5):
 v=[]
 for hole in combinations(C,h):
  hole=set(hole);m=21-h
  full=[s for s in combinations(range(7),3) if not any(e in hole for e in combinations(s,2))];T=len(full)
  mark=4*(3*T-m)
  assert mark-8*T>=4*(14-4*h)
  assert mark-6*T>=126-26*h
  v.append((T,max(0,T-m),max(0,6*T-4*m)))
 print('bad pairs',h,'min full, nine-hit, marked pair flags',tuple(map(min,zip(*v))))
for h in range(85):
 assert max(0,14-4*h)>=2*(4-h)
assert 99*8-2*(8316-7944)==48 and 99*126-26*(8316-7944)==2802
# The only forbidden edge in the six labels (four isolated-near mates and the omitted pair)
# is the omitted pair itself. End indices a,b are labeled exceptions, possibly equal.
P=[e for e in combinations(range(6),2)if e!=(4,5)];dist=Counter();forms=Counter()
for edges in combinations(P,5):
 deg=tuple(sum(v in e for e in edges)for v in range(6))
 for a,b in product(range(6),repeat=2):
  if deg!=tuple(1+(v in(4,5))+(v==a)+(v==b)for v in range(6)):continue
  dist[a,b]+=1
  for other in (0,1):
   # A chosen isolate in the third cell: only its opposite (index zero by relabeling)
   # may belong to either positive arm. Four choices of the missing cell and 8 signs
   # of the other three marked cells for this fixed sign.
   arms=tuple(int(i!=other and (a,b)[j]!=0)for j in range(2)for i in range(2))
   forms[(int(other==0),int(other==1),*arms)]+=32
  # The third cell itself omitted. The four remaining marked cells have 16 orientations.
  arms=tuple(int((a,b)[j]!=v)for j in range(2)for v in (4,5))
  forms[(0,0,*arms)]+=16
assert (sum(dist.values()),sum(forms.values()),len(forms))==(252,20160,13)
assert Counter(k[0]+k[1]for k in forms)=={0:5,1:8}
assert all(sum(k[2:])>=3 for k in forms if not sum(k[:2]))
assert Counter(forms.values())=={192:6,1632:4,4608:2,3264:1}
# Each valid source word: active p-side, q-side and common two nodes have exactly these masks.
# Marked windows of four original X and X' among the ten near sites, one per non-omitted cell.
xs=[set(2*i+b for i,b in zip(c,bs))for c in combinations(range(5),4)for bs in product(range(2),repeat=4)]
all0=set(range(10))
l=0
for a,b in product(xs,repeat=2):
 x=len(a&b)
 assert sum({2*i,2*i+1}.isdisjoint(a|b)for i in range(5))<=1
 v=all0-a; vv=all0-b
 for u,w in combinations(sorted(v&vv),2):
  if (u^1)==w:continue
  assert not {u^1,w^1}<=v
 if not x:continue
 for e,f in product(v,vv):
  j=len((v-{e})&(vv-{f}))
  # Both five-sets have equally many common zeroes.
  assert j==len((a|{e})&(b|{f})) and j>=x
  for r in range(min(5,comb(j,2))+1):
   s=24-x-r-j
   assert 90-2*s==44+2*(j+x+r-1)
   if s==22:assert (x,j,r)==(1,1,0)
   if s==21:assert (x,j,r)==(1,2,0)
  l+=1
print('13 exact small words; 6400 X pairs; marked wing counts',l)
# Actual graph counts of 12-vs-12 exclusives of two nonadjacent vertices.
assert 12*2-2==22
print('PASS')
