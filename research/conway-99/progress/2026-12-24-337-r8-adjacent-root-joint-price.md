# Graph-wide weighted actual radius-eight receipts, and the blind footprint of a cube triangle

Zhang, Yongxian

Let E8 count actual unordered pairs of different 337 fields of half-distance eight in a common good slot; E8adj counts just those whose two other positives are adjacent. A same-positive pair cannot have this radius in a common slot (its charge-two cost-30 midpoint would have a positive double), so every pair has different secondary positives and a unique common root and slot. In the exact notation of the [physical r8 inverse theorem](https://github.com/mxym/math/commit/68720c6a) the following are simultaneous necessary inequalities at every rank:
```
E8 + E8adj ≤ 275 U131 + 709 N022 + 1350 U230,
E8adj      ≤ 100 U131 + 242 N022 +  480 U230.
```
Here U is a count of true positive-charge signed-unit fields, N022 counts both orientations of true neutral fields. For the first row write E8=(nonadjacent secondary pairs)+(adjacent secondary pairs): it charges each adjacent pair twice while retaining all nonadjacent pairs. These replace the old separate anchor prices on the very same physical inputs, not another set of tickets to add. The [original product caps](https://github.com/mxym/math/commit/68720c6a) on the 022/230 classes can still be imposed separately for their unweighted input counts. No full-rank contradiction follows from these prices.

**Why a rooted quartet is enough.** Write g for the physical charge-one cost-31 midpoint of an edge whose secondary positives are u,v. For a fixed actual g and oriented norm-16 switch δ, g is +1 exactly at u,v on the switch support, which otherwise has g zero. The unique g-negative on its 11 blind sites recovers the common rooted slot's vertex, and g and δ recover its two 337s. At either secondary root u, orient δ positive there; its four neighbours on the opposite switch shore determine δ uniquely by the genuine C8 star lemma in the cited proof. If v is not adjacent to u, the four entries are all zero. If it is adjacent to u, it belongs to the quartet (opposite switch shore) and the other three are zero. There is no arbitrary multiplicity over candidate v: once the actual quartet is chosen the switch and the unfolded pair are already fixed.

If g is unit, anchor in g. If its sole nonunit feature is a +2 at x, use the oriented genuine 022 F=g−d_x. The pivot x is blind to the switch, F has exactly the same two positive singles and the other fourteen zeros on it, and F and δ recover g without another x multiplier (x is F's unique negative on the switch-blind set). Otherwise use its negative double y, including when it also has a +2. The genuine positive charge-two cost-30 unit W=g+d_y has four positives; fix the actual positive pivot y in W and compute g=W−d_y. If l is the number of other W-positive neighbours of y, necessarily l≤1. Its admissible positive single anchors in g include at most 3−l non-neighbours and 6−2l neighbours of y. The former are W-positive and the latter W-zero at those neighbours; any W-positive neighbour would be g=+2 and is not an anchor. See the cited proof for the reversible pivot argument and signed-double trichotomy.

**One matching for both kinds of recovery.** At a root u let k be its number of positive neighbours in the paying field (only +1s can be adjacent to the pivot u in g: a +2 is switch-blind), Z the number of zero neighbours. In unit g, Z=8−2k; at the negative-double reconstruction in g it is 8+ε−2k where ε=[u∼y]; in F it is 10−2k. The seven mate pairs in the real 14-neighbourhood of u give the generating function
```
    product over pairs j of (1 + p_j s + z_j t).
```
Here p_j,z_j are the positive and zero counts in that matched pair. No independent quartet can use two of its members. Its coefficients N=[t^4] and B=[s t^3] count, respectively, the two permissible shapes above. This is an upper bound on actual switch recoveries, not realizability of the shapes. The exact maxima over the seven pairs at given Z=m−2k are
```
m                    8       9       10
max (N+2B)           55      85      129
max B                20      30       44
```
For example for m=9,k=1, if the positive's mate is zero then B≤20, N≤35. Otherwise seven zeros on at most six remaining axes include a full pair, so N≤25 and B≤30. At m=10,k=1, the same split gives N≤55,B≤35 if the mate is zero; otherwise eight zeros on six axes include two full pairs so N≤41 and B≤44. The integer verification below covers all k, including k=0 and high positive degree.

Sum N+2B over the anchors (or B only for the second row), dividing by two because there are two genuine secondary roots for every input. There are ten positive anchors in true unit g; eleven in F. For each W there are four possible pivots with at most (3−l,6−2l) far/near anchors, respectively. This proves both rows including the floor 709. Instance-specific counts from the displayed generating function may be used instead of its maxima.

**Additional genuine 131 graph restriction.** In any actual charge-one cost-31 field a, its +1 vertices induce isolated vertices, isolated edges and two-edge paths only. If it also has a +2, the +1 graph is a matching. For an actual +1 edge xy set a'=d_x+d_y−a; it again has charge one and cost 31 (d_x·d_y=−5, d_v·a=7a(v)+2). A charge-one cost-31 field cannot have a negative triple or two negative doubles: a single negative triple shifts with +d_v to charge two below its floor; two negative doubles shift to charge three of cost 33−14[adjacent], and even at the floor both pivot values would be +1. A common +1 neighbour of x,y would become −3, and each other +1 neighbour of either end gives a distinct −2. Hence their positive degrees sum to at most three, forbidding a triangle, any degree≥3 and any four-vertex path. If a has a +2 at z, a−d_z is a genuine signed-unit 022, so z is adjacent to no +1. It already turns into a'=-2 and no further +1 neighbour at either endpoint is possible. In the e(X)=1 branch of a [common-slot radius-eight triangle](https://github.com/mxym/math/commit/8e615505ef386c1183023387f31f865aee34a131), that edge consequently provides an additional distinct charge-one cost-31 reflection with value +1 at the common q rather than the original −1. This last observation is not a claimed globally injective second payment.

**Geometry independent of all markings.** Every frame of three genuine matched 4+4 cubes has at least three exterior vertices blind to all three. The [seven-value shadow count](https://github.com/mxym/math/commit/8e615505ef386c1183023387f31f865aee34a131) gives c=|L_0| and |L_3|=7−c; this formula itself does not use a root. Each v∈L_3 belongs to the independent height-two set of every pair's genuine 016, so is adjacent to no L_2 or L_3 vertices. It meets six cube stations. Its numbers of E+ and E− neighbours agree, say h. The total degree row and A²1_U with U the cube union (d_U=5 at its own points) now give d_{L1}(v)=6−3h and d_{L0}(v)=2+h. Thus c≤1 is impossible and c=2 would give five distinct L_3 common neighbours of the same two L_0 points, contrary to codegrees at most two. In a marked 337 triangle the shared root is among these c∈{3,...,7} blind vertices, but that alone does not eliminate the remaining e(X)=0,1 cases.

```python
from itertools import combinations_with_replacement
from collections import defaultdict
types=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
D=defaultdict(list)
for H in combinations_with_replacement(types,7):
 p=sum(a for a,b in H);z=sum(b for a,b in H)
 F={(0,0):1}
 for a,b in H:
  G=F.copy()
  for (i,j),w in F.items():
   if i<1:G[i+1,j]=G.get((i+1,j),0)+w*a
   if j<4:G[i,j+1]=G.get((i,j+1),0)+w*b
  F=G
 A,N=F.get((1,3),0),F.get((0,4),0)
 D[p,z].append((N,A,N+2*A))
for m in (8,9,10):
 out=[]
 for k in range(1+m//2):
  if D[k,m-2*k]:
   out.append((k,*[max(x[i] for x in D[k,m-2*k])for i in range(3)]))
 print(m,out)

for m,w,a in ((8,55,20),(9,85,30),(10,129,44)):
 vals=[v for k in range(1+m//2)for v in D[k,m-2*k]]
 assert max(v[2]for v in vals)==w and max(v[1]for v in vals)==a
assert (10*55//2,11*129//2,4*(3*55+6*85)//2)==(275,709,1350)
assert (10*20//2,11*44//2,4*(3*20+6*30)//2)==(100,242,480)
print("PASS")
```
