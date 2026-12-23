# Thinning remote marks and paying actual Fano wedges in the 337 short-pair inventory

Zhang, Yongxian


No rank assumption is used in the thinning or the Fano wedge lemma. For every subset of actual fields in each (p,S) bin, 2798927e gives the same weighted short-edge inequality with W(r)=(20−r)(29−r)(30−r) on r≤19. If each of B fields has f_b≥k actual doubly remote zero triangles, retain any k of those triangles, using each for both of the field's positive roots. A bin is simply replaced by a subset, so all its inequalities still apply. Let M=2kB be the total remaining memberships. An unordered actual pair with h=1 or 2 common positives occurs in at most kh selected bins, not 31h. Under T=0 use k=14, and without a restriction on T one may always use k=8 (01c20b03); a sharper k can be used on any restricted population where it is valid. Summing that certified inequality and applying Cauchy to the 13860 bin sizes gives in either setting
```
 sum_bins sum_{edges,r≤19} W(r) ≥ D(M) := 17400 M (M−124·13860)/(2·124·13860).
```
Negative lower bounds are simply vacuous. At rank38 on the pure four-cover 337 face (N016=N018=N026=0), B≥89420 by cbf6355e. For T=0 and B=89420 the ceil of D is 9950916333. Thus even before wedge payments there must be ≥1512758 short flags and ≥54028 actually different pairs. This is not a matching size.

**Real inverse for Fano wedges.** Draw an edge for each half-distance-7 pair of true 337s sharing a positive root. Orient two incident edges from their common field b and write d_i=b−c_i; these are true 014s on Fano shores by the cost-14 theorem. The two Fano lines are different: d1=d2 gives equal leaves; d1=−d2 is impossible as b·d_i=7. Use the rank-independent first paragraph of research/conway-99/unpublished-neighbor-sieve/rank36-one-original-fano.md: different Fano lines have absolute dot at most four, because three consistent same-shore contacts recover the entire Fano. Also d_i can be negative at a coordinate with b≥0 only if that coordinate is the new secondary positive of c_i, with b=0. This happens at most once, or never if that edge keeps both roots. Hence the two possible opposite overlaps between d1 and d2 give d1·d2≥−2 (or ≥−1, ≥0 if one, respectively both, edges keep both roots). Their leaf half-distance is r(c1,c2)=14−d1·d2, therefore 10≤r≤16, with upper 15 or 14 in the sharper cases.

For a FIXED unordered pair of leaves these wedges have at most one intermediate b except that at r=14 there can be two. Indeed c1−c2=−d1+d2 has cost 2r≥20. Two decompositions into pairs of signed Fano directions must agree up to order. Otherwise, if any oriented term is shared, cancellation recovers the other; if an opposite term is shared, take the dot with the common sum, positive and equal to half the sum's norm on each participating signed term, a contradiction. If no unoriented term is shared, the dot between the two sums is at most 4·4=16, impossible. So the only possible second middle point is b′=c1+c2−b. It has norm 37+2d1·d2, hence it can occur as another 337 only at r=14. This argument applies on the entire physical graph and on any selected bin or subgraph. In a single selected bin the leaves automatically share both its root and its remote triangle: the shortcut is genuinely marked. No claim that shortcut edges of wedges in distinct bins have the same marks.

**New joint density, not a sum of independently counted matchings.** In the chosen bins let X be the total number of r7 edges, Y all other edges of r≤19, and Z the r14 edges (included in Y). Unordered Fano neighbor pairs at one middle are counted by C(d,2)≥d−1 for every integral d≥0. The real inverse gives
```
 2X−M ≤ sum_bins sum_b C(d_7(b),2) ≤ Y+Z .
```
This also works with 2X minus just the number of bin vertices with any r7 edge, if measured. On the pure face no half-distance 8/9 occurs: cost16/18 neutral fields are always unit and these populations vanish. W7=6578, W10=3800, W14=1440 and W decreases through the interval. Consequently
```
 D(M) ≤6578X+3800Y−2360Z
      ≤4726(X+Y)+926M−1434Z,
 D(M) ≤3289M+7089Y+929Z ≤3289M+8018Y.
```
The two lower bounds (D−926M)/4726 and (D−3289M)/8018 increase for M≥28·89420. In the pure/T=0 rank38 sector they force, on the SAME chosen set of flags,
```
 X+Y ≥ 1614989,     Y ≥ 214025.
```
Dividing by at most 28 shared labels per genuinely different pair gives ≥57679 actual short pairs of which ≥7644 have r≠7. More precisely, summing E_one+2E_same over the real pairs multiplies by at most 14, not 28. Retaining the actual radius weights or zero-shell counts in place of the displayed relaxations can only strengthen the comparison. No full rank exclusion follows yet.

Exact arithmetic checker (Python standard library):
```python
from fractions import Fraction as Q
from math import ceil
m=28*89420
d=Q(17400*m*(m-124*13860),2*124*13860)
assert (ceil(d),ceil(d/6578),ceil(d/6578/28))==(9950916333,1512758,54028)
a=(d-926*m)/4726;b=(d-3289*m)/8018
assert (ceil(a),ceil(b),ceil(a/28),ceil(b/28))==(1614989,214025,57679,7644)
```
Independent exact integer evaluation gave M=2,503,760, D-ceiling 9,950,916,333, and the four final incidence/real-pair counts 1,614,989 / 214,025 / 57,679 / 7,644. The restriction to chosen bins preserves the physical two marks when taking each shortcut.
