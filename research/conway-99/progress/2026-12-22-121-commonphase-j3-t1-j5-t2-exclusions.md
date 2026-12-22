# Four signed cross budgets and the loss of the j=3, t=1 and j=5, t=2 cases

Rank-free; no absence assumptions. Let genuine 121 fields on pq and pr have the same centered phase s_i on the twelve vertices X_i of their common active wing, and suppose their respective signed six-cycles C,D are disjoint. The other wings are Y_i at q and Z_i at r, indexed by their X mate. At every X the dark neighbors on the two cycles have the same sign; at Y the active C-dark has sign i and at Z the active D-dark has sign k, where i,k here denote the raw ±1 signs of their respective matched X labels. Thus the active wing signs at Y and Z are respectively −i,−k. The perfect matching Y to Z has j of each of the two sign-reversing choices (i,k), and 6−j of each equal-sign choice.

Let e_ab be the number of cross edges between C darks of sign a and D darks of sign b. Write t=e_+−+e_−+, s=e_+++e_−−=6−j+t by the signed cross identity, and U_ab for the total product of the two signed subsets’ unsigned neighbor counts over the 48 far sites outside both cycles. All four U_ab are nonnegative integers. Exactly:
 U_+−=j−t−3e_+−, U_−+=j−t−3e_−+,
 U_++=12−t−3e_++, U_−−=12−t−3e_−−.
For example three C positives and three D negatives have total pair-codegree 18−e_+−. The contributions from the two dark cycles equal 2s because each dark touches exactly two opposite-signed darks in its own cycle. X contributes zero. For a C-positive dark the number of its two Z parents whose unique D-neighbor is negative equals 2−d_D+ + d_D−: this follows from x=−1 and the D-centered eigenrow d_D+−d_D−=1−r, where x,r are the two parental sign half-sums in X,Z. Summing over those three C-positive darks and symmetrically the three D negatives at Y gives the two wing contributions 12−s+2e_+−. Subtract. For (++), the total is 18−e_++, the two cycles use 2t, X uses 6, and Y,Z use 2e_++−t (replace the expected-parent count by its complement). Simultaneous reflection yields the other two identities. One immediate consequence is 3 max(e_+−,e_−+)+t≤j; in particular the j=3,t=1 case is impossible. Another is that at j=5,t=2, both opposite counts are exactly one.

**j=5,t=2 is impossible as well.** We give a finite check on at most 12 darks and any one of the 24 exterior sites in the other two near wings: the accompanying pure standard Python file conway99-121-commonphase-j5-t2-verify.py (no optimizer). At any C dark of sign s, its signed D contact sum is s−r and d_D≤2; so a dark incident to an opposite-sign cross edge must have precisely two cross neighbors, one of each sign. The symmetric statement holds at D. For j=5,t=2 the total number of same-sign edges is three. Both positive and negative sectors need at least one. After simultaneous reflection suppose the positive sector has two and the negative one. The latter edge must meet the two negative endpoints of the opposite edges. The two positive edges are a matching covering the two positive endpoints: either these endpoints meet directly, in which case the other edge may meet neither (already have two dark contacts), or they are covered by different edges. This accounts for all patterns.

Label each signed C6 by positive 0,1,2 and negative 3,4,5 with nonedge/antipode i↔i+3, and similarly the second. Identify their first opposite edge as (0,3) by the independent S3 relabelings. There are 3² choices for the other opposite edge, 2² for the two other positive endpoints and 2 for their pairing: 72 labeled cores, 18 orbits. For each core form the literal symmetric 12×12 A0 (the second six-cycle is numbered 6..11). A core pair u,v has precisely c_uv=2−A0_uv−(A0²)_uv common neighbors required outside the core. Sixteen orbits already have c_uv<0. The remaining two are carried by some renumbering to the explicit five-edge lists in the script. Only for these, encode one possible Y (or Z) site together with its four-way matched sign type (i,k) and complete set Q of dark neighbors. Y has exactly one C contact of sign i. Its D-contact signed sum (k−i)/2 is either zero (no neighbors or one of each sign) or ±1 (one contact, or two of this sign and one of the opposite sign). Z satisfies the mirror (i−k)/2, with one D contact of sign k. These alternatives enclose *all* passive dark contacts, including triples: four contacts would require simultaneous opposite W or three same signed darks, excluded by the public six-exceptional-witness theorem. For necessary filtering keep only Q whose internal adjacency is a matching (neighbors of a host vertex have induced maximum degree one), and whose dark pairs have c_uv>0.

In the first remaining core the required total over all 24 wings of the fee [i=k=−1]−|Q∩{3,9}| is −6. For each of its 144 possible individual wing masks the fee plus the number of present pairs among (0,9),(2,9),(3,6),(3,8) is nonnegative. The total available exterior pair capacities for these costs is only 4, hence −6+4<0. In the second core use the per-site fee [Z and i=k=−1]+[Y and i=−1]|Q∩{9,10,11}|−[10 in Q]. Its total is −3: the middle term counts, at the three D negatives d, the number of Y parents of positive active sign, 1+y=−Σ_{h∈N_C(d)} sign(h). The compensating two pairs are (1,10),(2,10), with only 2 available slots; all 160 individual wing masks check termwise, yet the sum would be −3+2<0. Other outside sites can only consume this pair capacity, never enlarge it. These rational inequalities are simple integer counts; no numerical-infeasible status is used.

Independent controls: each initial sign cycle is verified symmetric 2-regular and its same-sign pair has one internal common neighbor before cross edges are added. This matters: an exploratory graph with the lower off-diagonal incorrectly entered made false apparent exclusions; the corrected model has many fractionally feasible controls at e.g. j=0,t=0 (42 distinct core types not closed by that station model). Neither its fractional witnesses nor the present two closed cases prove the whole same-phase branch.

Independent enumeration in a separate JavaScript implementation reproduced 72 labeled cores, 18 sign-preserving orbits, 16 over-codegree exclusions, and the last 144/160 mask sets with minimum row slack zero and required totals −2 and −1. The standard-library Python replay is below.

```python
"""Rank-free 121 common-phase, disjoint C6: the j=5,t=2 extremum is impossible."""
from itertools import permutations, combinations, product
from collections import Counter
from functools import lru_cache
P=lambda i: 1 if i%6<3 else -1
def pair(x,y):return tuple(sorted((x,y)))
def raw():
 # choose simultaneous reflection with e++=2,e--=1. At each endpoint of opposite cross edge
 # the eigenrow forces another like-signed neighbor. The two + edges form a matching:
 # both distinguished + endpoints need one, and cannot have two like neighbors as well.
 # CAUTION: they can be common to a single + edge; any other + edge then misses both.
 for i,j in product(range(3),repeat=2):
  for k in [1,2]:
   for l in set(range(3))-{j}:
    for flip in (0,1):
     yield tuple(sorted([(0,3),(3+i,j),(3+i,3)]+([(0,j),(k,l)] if not flip else [(0,l),(k,j)])))
per=list(permutations(range(3)))
def image(e,p,q):
 return tuple(sorted((p[i%3]+3*(i>=3),q[k%3]+3*(k>=3)) for i,k in e))
def canon(e):return min(image(e,p,q) for p,q in product(per,repeat=2))
def table(e):
 adj=[set() for _ in range(12)]
 def link(i,k):adj[i].add(k);adj[k].add(i)
 for d in (0,6):
  for i,k in product(range(3),repeat=2):
   if i!=k:link(d+i,d+3+k)
 assert all(len(a)==2 for a in adj) and len(adj[0]&adj[1])==1
 for i,k in e:link(i,k+6)
 assert all((i in adj[k])==(k in adj[i]) for i,k in product(range(12),repeat=2))
 cp={pair(i,k):2-int(k in adj[i])-len(adj[i]&adj[k]) for i,k in combinations(range(12),2)}
 return adj,cp
def masks(adj,cp):
 for axis,i,k in product('YZ',(1,-1),(1,-1)):
  active=i if axis=='Y' else k
  base=0 if axis=='Y' else 6
  passive=range(6-base,12-base)
  L=(k-i)//2 if axis=='Y' else (i-k)//2
  for c in range(base,base+6):
   if P(c)!=active:continue
   for size in ([0,2] if L==0 else [1,3]):
    for ps in combinations(passive,size):
     if sum(map(P,ps))!=L:continue
     Q=set(ps)|{c}
     if any(not cp[pair(h,h2)] for h,h2 in combinations(Q,2)):continue
     if any(len(adj[h]&Q)>1 for h in Q):continue
     yield axis,i,k,Q
rep0=((0,0),(0,3),(1,1),(3,0),(3,3))
rep5=((0,0),(0,4),(1,1),(3,1),(3,4))
def final(e):
 adj,cp=table(e)
 if min(cp.values())<0:return 0
 if e not in (rep0,rep5):
  matching=[r for r in (rep0,rep5) if canon(r)==canon(e)]
  assert len(matching)==1
  return final(matching[0])
 if e==rep0:
  pairs=[(0,9),(2,9),(3,6),(3,8)]
  def fee(h,i,k,Q):return int(i==k==-1)-len(Q&{3,9})
  # in each Y/Z axis exactly one of (i,k)=(−1,−1); each marked dark sees 2 Y,2 Z.
  base=2-8
 else:
  pairs=[(1,10),(2,10)]
  def fee(h,i,k,Q):
   return int(h=='Z' and i==k==-1)+int(h=='Y' and i==-1)*len(Q&{9,10,11})-int(10 in Q)
  # at a D-negative dark, x=+1 and signed C contacts l=-1-y.
  # Therefore its two Y parents have (1+y)=−l active positive signs, i.e. i=−1.
  n=sum(-sum(P(h) for h in adj[d] if h<6) for d in (9,10,11))
  base=1+n-4
 rows=list(masks(adj,cp))
 for h,i,k,Q in rows:
  assert fee(h,i,k,Q)+sum(int(set(a)<=Q) for a in pairs)>=0
 # X and 48 far outside darks do not incur any fee and can only add nonnegative pair incidences.
 # A real geometry would have the following sum >=0. Both exact right hand sides are negative.
 total=base+sum(cp[z] for z in pairs)
 assert total<0
 return (1 if e==rep0 else 2, len(rows),base,total)
G=list(raw());U=set(map(canon,G));assert len(G)==72 and len(U)==18
result=Counter(map(final,U));print('72 labelled, 18 orbits:',result)
assert result[0]==16 and sum(result.values())==18

```
