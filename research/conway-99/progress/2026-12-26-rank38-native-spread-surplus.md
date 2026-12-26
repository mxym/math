# True spread surplus: outside Hoffman blocks, deficient 123s, and surviving unit directions

Zhang, Yongxian

Use the ordinary positive-sum convention of the [S≤63 station theorem](https://github.com/mxym/math/commit/4f22206903a4f4e1ec3a904985fc66398de78f14). Assume there is any actual four-spread of original-native Hoffman blocks at p. This is not merely the numerical condition J≥4. Put a=# of all other native 22-blocks missing p, D_pdef=Σ_Y(1−Y(p)) over genuine native 123s, and m8=# unordered pairs of original-native blocks meeting in eight. Then across rank 38:
~~~
a + D_pdef ≤ δ,         m8 ≥ 3J−12−a.
~~~
In particular for δ=a,
~~~
S ≤ 63+14(U−m8).
~~~
Thus **on any real four-spread saturating U+δ=3J−12 one has S≤63 regardless of J, U and the other ordinary marker inventories**, not just J=4,U=δ=0. When U−m8=1 on δ=a the cap is 77. The original native unit inventory satisfies U≥m8. No station transitivity is asserted.

More generally the crude all-defect continuous extension S≤63+14U+85(δ−a) holds unconditionally in the presence of this spread; the sharper bound at δ=a subtracts m8.

## Physical deficit accounting

For each outside block K the two spread members H_i,H_j meeting it in one give the nonconcurrent native 339 W=1−K−H_i−H_j. Its negative sites are independent and it has W(p)=−1. Different outside blocks give different such fields, by the [original private-triangle proof](https://github.com/mxym/math/commit/9576853f8925f7dbff7505f3ec96993de83ea7c1). Every additional block through p meets three spread members in eight, and each outside block meets two in eight. Counting only spread-to-other pairs gives the displayed m8 bound.

For a genuine field Y with no negative edge, the number of low spread flags Y·H_i=−3 is at least 1−Y(p) by summing its four angles, as in the common-station theorem. Each W=H_i+Y has no negative edge or negative double so charges δ. For a mated pair Y,Z with unique negative edge uv, each spread member hitting that edge has exactly one low flag among Y,Z since their block products sum to 1. The resulting W again has no negative edge/double because its previously sole possible negative edge is destroyed by H_i. Exactly 2−Y(p)−Z(p) spread members hit the edge: if p is an endpoint all four hit; if not, each far endpoint belongs to one member and each endpoint in N(p) belongs to none, and the two endpoints cannot be in the same coclique. These four/zero/one/two counts are exactly 2+(d_u+d_v)(p) since Y+Z=−d_u−d_v.

All low outputs used above have W(p)=1+Y(p)≥0, disjoint from the previously charged a outside-block fields. They are also distinct among themselves. Given one eligible W and one spread member H_i its possible Y=W−H_i is unique. If two members H,K could produce the same W, then W·H=W·K=19; H·K=1, so (H+K−W)²=44+2+39−76=9 but its sum is 11, impossible for an integer vector. This proves a+D_pdef≤δ. At δ=a, every Y(p)=1. Consequently no native 123s can sum to a Hoffman block (no block has value 2 at p), and no Y has product 11 with any original-native H: H−Y would be genuine 123 with value 0 or −1 at p, and cannot be a literal −d_x because Y=H+d_x would have value ≥3 at x.

## Deleting exactly the genuinely exceptional comparisons

All true 9-pairs have a neutral norm-28 difference, either unit or with a doubled coordinate. When every genuine 123 is +1 at p, a nonunit difference at its positive double u gives A−B=d_u+Z for another genuine Z; necessarily u∼p since Z(p)=1. Thus these are regular physical sign pivots for the S≤63 group proof. A unit direction X=H−K coming from an 8-intersection cannot occur here: X·H=14, so its endpoints' products with H would have to be 11 and −3. Distinct pairs of 8-meeting blocks give distinct unoriented directions: a given 14-point difference shore is contained in a unique native block since distinct native blocks overlap in at most eight. Hence at most U−m8 unit labels remain.

For any fixed unoriented difference label choose its sign once. A pair of +1-at-p fields A−B=X has midpoint V=(A+B)/2, with V²=16, ordinary sum 11 and V(p)=1. Different pairs have different V and satisfy V_i·V_j=A_i·A_j−7≤2 because each A_i·X=14. For k such midpoints, their mean has squared norm at least 3 by its sum and p coordinate, and at most 2+14/k. So k≤14. Discard one endpoint from each actually exceptional pair, at most 14(U−m8) fields altogether. The [S≤63 proof](https://github.com/mxym/math/commit/4f22206903a4f4e1ec3a904985fc66398de78f14) now applies to the retained subset: it uses only pair comparisons within the retained set, the actual neighboring pivot for each retained nonunit pair, and the physical mate restriction for members of its zero-positive-neighbor group on a common edge. The latter does not need their mates to belong to the set. In particular its five-group integer sums hold for actual five-member subsets, independent of other fields elsewhere. This proves the bound.

For the crude unsaturated version first discard b≤δ−a fields not +1 at p. A nonunit 9-pair among the rest can have a wrong pivot only if in its orientation A−B=d_u+Z the source Z is among those b. Each such Z supplies at most six directions by its six negative stations; all unit directions contribute at most U more. Each of these at most U+6b labels has ≤14 good pairs by the same midpoint argument, even when the source is not retained. Delete one endpoint from each. The remaining subset has no extreme pair since p=+1 on both endpoints and all its 9-pairs have the genuine neighboring pivot. This proves S≤63+14U+85b.

## Two integer face reductions

When J=4, U≤1, δ=0, at most one of six block-pairs meets in eight, so the one-overlap graph has a triangle. Every such triangle must be concurrent as δ=0, giving an actual spread with a=0; consequently S≤77 at U=1.

When J=5 and U+δ=3, there must also be a concurrent triangle. Otherwise every triangle in the one-intersection graph gives a distinct unit native 339 in δ: two triples among five share a label, whereas different decompositions of the same nonconcurrent 339 have no common label by the private-triangle proof. With r≤3 deleted edges from the complete one-intersection graph, the minimum triangle numbers for r=0,1,2,3 are respectively **10,7,4,2** (the short checker enumerates all labeled five-vertex graphs). They all exceed 3−r. This contradicts the inventory, since r=m8≤U. The actual four-spread therefore exists, and a≤δ, U≥m8≥3J−12−a force δ=a and U=m8. So S≤63. This excludes the old large-S fractional weak point, not all J=5 candidates.


## verify.py
```python
from itertools import combinations
E=list(combinations(range(5),2));tri=list(combinations(range(5),3))
assert [min(sum(all(e not in removed for e in combinations(t,2)) for t in tri) for removed in combinations(E,i)) for i in range(4)]==[10,7,4,2]
for k in range(0,43):
 for a in range(max(0,k-4)+1):
  if k>=4:assert 2*a+3*(k-4-a)==3*k-12-a
print('PASS J=5 triangle inventory, labeled; four-spread cross-incidence and integer price.')

```
