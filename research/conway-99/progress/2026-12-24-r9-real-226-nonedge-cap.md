# Actual inverse prices for half-distance-nine same-positive 337 slot pairs

Zhang, Yongxian

Continue the blind-seven common-slot theorem (commit b97b9f65f4ac55c5eeb4fa015961ffa61cf7c36c). Fix a physical unoriented 018 difference line δ. Let U be its 18 signed sites, and Z,O,H the exterior sites of heights 0,1,2. Put t in {0,1} for the height-three count, e for the number of edges inside Z and n=9−t,o=54+3t. A ticket below is an unordered physical pair of genuine 337s with the SAME positive pair and a common good slot (p,Q), of half squared distance 9 and difference ±δ. The other positive q cannot be blind, so there is only one such root. These are upper counts for all physical tickets even before selecting a forest.

The previous theorem assigns a genuine 226 W to every ticket. On U it vanishes. On Z its sole negative is p and there are a≤2 positives. W and δ recover p and the unordered source pair, without an orientation or root multiplier. Away from U and Z the only possible positive sites of W occur at q if h(q)=1 or at a member of Q of height one. Indeed off N[p] its value is b+1−h and on N(p) it is b+2−h, with b(p)=b(q)=1, both roots nonadjacent and all neighbors of p outside Q original negatives. In particular all the positives outside Z belong to O. When neither positive is blind, p is an isolated vertex of the induced blind graph (every blind neighbor of p is W-positive) and at least one of the two positives is a height-one neighbor of p.

**Physical cap per positive nonedge.** On a fixed positive nonedge X with opposite hats h,z there is at most one genuine 226 having both hats zero, by the [unconditional clean theorem](../unpublished-neighbor-sieve/shared-norm-18/norm16-height-two-edge.md) using [its midpoint](../unpublished-neighbor-sieve/shared-norm-18/u226-pair-midpoint.md). There are at most three for each named single negative hat, by the [equal-single-hat certificate](./2026-12-21-226-equal-single-hat-cap/README.md). Finally, the [two-negative-hat exchange certificate](./2026-12-21-226-two-negative-hats-unique/README.md) gives a common dark ground set of at most nineteen sites containing ten dark negatives of each double-hat field, with exactly seven exchanged between any two distinct fields. As every two ten-sets thus intersect in three, any three would have union at least 30−9=21. There are at most two. This gives at most nine actual 226s in total per physical positive nonedge, before taking any absences; the global shell size need not be substituted for this local cap.

**Prices.** For e=7 previous energy forces a=2, so the positive pair is a nonedge inside Z. This gives at most 261 tickets per δ at t=0, and 189 at t=1: in symbols 9 times (binom(n,2)−e). For e=6, energy gives a≥1. Each positive nonedge is either inside Z or across Z,O. A blind vertex of degree d in Z has 4+d−2s neighbors in H and 10−2d+s in O, where s is its incidence to the lone height-three site (zero if absent), by the height-sum row 18 in a blind link. The height-three site, if present, sees exactly five blinds. Thus there are 10n−4e+5t edges Z,O; the combined cap is
```
9*(binom(n,2)−e+n*o−10*n+4*e−5*t)
= 4050 if t=0,e=6; 3753 if t=1,e=6.
```
In both lines the price is the minimum of this number and the actual graph-wide 226 supply. For e≤5 the same expression still bounds tickets with a≥1. Those with a=0 use a nonedge in O meeting the union L of the O-neighbors of the isolated blind vertices. If ℓ=|L|, add at most 9*(binom(o,2)−binom(o−ℓ,2)), optionally removing the actual O edges that meet L. Thus no multiplication by the global 226 supply is needed even on the remaining directions. For e≥8 the supply is zero by the previous theorem. Nothing here bounds non-nine half-distances or establishes a graph contradiction.

**Refinement within e=7.** W+V, with V from the energy proof, has charge 2−t and norm 40−13t. At a W-positive blind site of internal degree d it takes 3−d. A positive triple would translate by its station to charge 1 cost at most 13 for t=0 or neutral cost at most 4 for t=1. The latter cannot be zero since 27 is not the station norm 23. Thus neither positive can be an isolated blind. Every isolated blind other than p is now a positive double in W+V, as is each W-positive blind leaf. At t=1 there can be at most one positive double: subtract two stations for cost at most 27+50−64=13 at charge −1, impossible. At t=0 any two positive doubles must be nonadjacent (adjacent would give a neutral of cost at most four; the computed cost for two exact doubles is four), and there are at most two (subtract three independent stations for cost 40+81−108=13 at charge −1). In particular two W-positive blind leaves cannot be paired when t=1. These are optional reductions of the explicit positive-nonedge prices above.

For refinement with actual local geometry, every 226 is negative at all four square-edge caps for its positive diagonal (see the three physical cap sources). If two or more lie in Z, that nonedge is excluded, since p is the only W-negative blind. If a cap lies in Z, it must equal p; all blind hats then have to be zero. With m of the two hats blind, such a candidate pair costs at most 1+3(2−m)+2*[m=0]. Without a blind cap but with both hats blind, its cost is at most seven, since the two hats cannot both be negative. No absent type, rank, or no-negative-triangle hypothesis enters.

```python
from math import comb
for t in (0,1):
 n,o=9-t,54+3*t
 p7=9*(comb(n,2)-7)
 p6=9*(comb(n,2)-6+n*o-10*n+24-5*t)
 assert (p7,p6)==((261,4050),(189,3753))[t]
assert 3*10-3*3>19
print("PASS actual 226 inverse and both height profiles")
```