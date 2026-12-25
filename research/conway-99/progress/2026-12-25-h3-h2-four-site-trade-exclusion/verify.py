"""Arithmetic and labelled-degree audit of the blind-center four-swap theorem."""
from itertools import product,combinations
from math import comb
from collections import Counter
def bal(n,total):
 q,r=divmod(total,n);return (n-r)*comb(q,2)+r*comb(q+1,2)
assert 16*2==8*4 and 64+8+11==83
assert [bal(11,32+2*e) for e in range(3)]==[31,36,42]
assert all(bal(11,32+2*e)>40-e for e in range(2,29))
assert min(sum(x) for x in product(range(4),repeat=3) if all(a+b>=2 for a,b in combinations(x,2)))==3
rows=Counter()
# Common base contains p=0, t=1; optional exceptional q=5,6.
for a in range(3):
 base=set(range(5-a))
 for q,r in product(range(len(base)+2),repeat=2):
  if q in (0,1) or r in (0,1):continue
  E=base|{q};F=base|{r}
  if not 5<=min(len(E),len(F)):continue
  for x0,x1 in product((2,3),repeat=2):
   options=[]
   for z in (x0,x1):
    A=[]
    for f in combinations(E,8-z):
     for g in combinations(F,8-z):
      if all(int(v in f)-int(v in g)==int(v==q)-int(v==r) for v in E|F):A.append((set(f),set(g)))
    options.append(A)
   for (u,v),(z,w) in product(*options):
    h2=u&z&v&w;j=len(h2);c=2*({0,1}<=h2)
    # c is a lower bound; the complete proof uses the actual endpoint count.
    if 4*j+c>16:continue
    if j==4 and 3 in (x0,x1):continue
    for k in (1,2,3):
     # Each of three H2 centers must be paired outside the six signed near
     # points; at most j-2 can pair to blind points. Other endpoints cost one
     # unit each, except pairing two H2 gives exactly two counted endpoints.
     if j==3 and 2*(12-k-3-2)+2>22-4*j:continue
     rows[(a,len(E),len(F),q==r,x0,x1,j,k)]+=1
assert set(rows)=={(0,6,6,False,3,3,3,3)}
print('remaining four-change signature:',sorted(rows))
print('PASS blind sixteen-site moments, signed reach, distinct origin labels, complete mate and outside-H2 tag budget')
# In the sole signature, three near H2 sites have no near-signed mate;
# at most one is mated to the only near-blind site. The remaining two
# charge endpoint counts c or additional incidences at nonsigned H1 sites.
j=3
for k in (1,2,3):
 for dplus,dminus in product(range(3), repeat=2):  # active stable far near-neighbor counts
  s=18-2*k-dplus-dminus
  if s>22-4*j-2:continue
  assert(k,dplus,dminus)==(3,2,2)
  far=24-k-2*(9-k)
  blind_far=far-((3-dplus)+(3-dminus))
  assert (far,blind_far)==(9,7)
  assert blind_far>5+1 # H2 has at most one edge
print('PASS: final distinct-origin cube signature forces seven blind edges; whole blind graph has at most six.')
