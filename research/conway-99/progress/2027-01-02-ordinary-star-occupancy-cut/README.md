# A cut bound on colors of the ordinary star

Zhang, Yongxian

Consider an SRG(99,14,1,2) with station rank 38, **assuming no ordinary light pair**. Thus whenever two ordinary 016 axes share a full square their absolute product is four. Let D count ordinary axes and b₄ their unordered pairs at absolute product four. At each vertex x let m count the ordinary axes through x, k the number of their active tips, and P the number of pairs sharing a full square through x. Then
~~~
    23 P ≤ 140 m,        23 b₄ ≤ 560 D.
~~~
The second assertion follows because the sums of P and m are 4b₄ and 16D: each heavy pair determines a unique square. These bounds strengthen the respective 152 and 608 coefficients in the [nonuniform edge estimate](../2027-01-02-ordinary-no-uniform-four-edge/). No field palette is assumed missing. This is not an exclusion of rank 38.

## Colors on the k active tips

Use the [ordinary star and its peripheral labels](../2026-12-31-second-active-star-tariff/), [fivefold packing](../2027-01-02-fivefold-ordinary-edge-packing/) and [deficit-nine theorem](../2027-01-02-ordinary-coedge-deficit-nine/). The active tips are the neighbors of x traversed by at least one of these m axes. There are j complete mate pairs among them, max(0,k−7)≤j≤⌊k/2⌋. At x each axis uses four nonmate tips. Of the six pairs on this four-set exactly one is private, joining the two peripheral tips; each other pair corresponds to a full square. The other two tips are central. No triple of tips can be reused. If a pair occurs twice, its square is full in every occurrence. These are the ordinary core and same-shore rules; in particular a private pair never occurs in any other axis.

Give each unordered pair of different active tips exactly one color: private, full in 1,2,3,4,5 axes, or unused, in that order. Mates count as unused. At a tip, write v=1 if its mate is active and 0 otherwise. The edge from x to this tip has t occupants, y peripheral roles, d distinct full labels and cᵢ full labels of occupancy i. Its seven color degrees are
~~~
   (y, c₁, c₂, c₃, c₄, c₅, k−1−y−d).
~~~
In particular each union of colors gives the degrees of a *single simple graph* on the active tips. Counting at both ends is essential: the edge domains alone need not ensure this.

Use every scalar row of the nonuniform edge theorem, before minimization at fixed (t,y). We keep a superset by imposing only the following extra necessary tests. Write δ=Σ i(4−i)cᵢ. The deficit-nine theorem gives δ≥9 unless (t,y)=(1,1); y≤2 at t=12, and y=0 at t≥13. Also t≤m and d+y≤k−1−v. If c₅>0 then k−1−v≥11: the other endpoint of that color and ten distinct additional tips are necessary. The t four-sets using this tip each use three distinct pairs of the d+y remaining labels, no pair twice. Just on the d full labels they use 3t−2y pairs. Among r such labels there are at most k−j−1 mate groups, so at most
~~~
   binom(r,2)−max(0,r−(k−j−1))
~~~
available nonmate pairs. Apply this with r=d+y and r=d. Finally Σd≤168−4m−2[binom(14−k,2)−(7−k+j)] by the cited private-positive label count.

## Subset and cut inequalities

For any i active tips put
~~~
   B = max(0,i−(k−j)),       A = binom(i,2)−B,
   U = 4A+⌊i/2⌋,             V = binom(i,3)−B max(0,i−2).
~~~
There are at least B mate pairs among the chosen tips. If the m four-sets meet this subset in r₁,...,rₘ tips, then Σ binom(r,2)≤U: each nonmate pair is used at most four times except for the fivefold pairs, a matching by fivefold edge-disjointness. Also Σ binom(r,3)≤V since the triples never repeat and a triple cannot contain two mate pairs.

The subset sums of t, t−y and y are therefore bounded respectively by
~~~
   C(i) = min(4m, m+U, ⌊(3m+U)/2⌋, ⌊(6m+U)/3⌋, 2m+V, ⌊(8m+V)/3⌋),
   R(i) = min(2m, m+U),       S(i) = min(2m, m+A).
~~~
Indeed the t sum equals Σr. For r=0,...,4, binom(r,2) dominates each of r−1, 2r−3, 3r−6; binom(r,3) dominates r−2 and 3r−8. For the central and peripheral sums each four-set contributes at most one plus the indicator that both corresponding tips lie in the subset. The central pair may repeat on a full label, whereas the private pair cannot recur. For each quantity u and bound F use Σ max(0,u−p)≤max_i(F(i)−pi), p=1,...,14, by choosing the subset where u>p.

In 34 of 41 cases these tests without a cut suffice. For the other seven select the subset H of tips traversed by **at least four** ordinary axes and condition on *all* possible cardinalities h=0,...,k. Write ε for membership of the current tip. For any union of colors let w be its degree at this tip. Count directed incidences ending in H:
~~~
   Σ εw ≤ Σ min(w,h−ε).
~~~
The left side counts their heads; the right side bounds choices at the tails, never using a loop. At h=0 a row with ε=1 cannot actually occur, and likewise for an excluded row at h=k. We also bound t on H and its complement by C, and use the central and peripheral bounds with the mate deduction dropped on each side.

## Exact finite proof

The edge theorem gives 13P+18k≤93m. The published active-star caps for k=4,...,14 are 1,0,3,6,8,11,15,19,23,23,23. The empty star needs no test. For the 41 triples (k,j,m) not already covered by rounding the edge inequality, assume P≥⌊140m/23⌋+1. The equalities and the resulting upper bound used here are
~~~
 Σ(1,v,t,y)=(k,2j,4m,2m),     Σ δ = 30m−4P ≤ 30m−4(⌊140m/23⌋+1).
~~~
The deficit identity holds because Σ i cᵢ=3t−y at an edge and each square through x is charged twice. The checker regenerates the full necessary tip domain and checks each supplied integer price. Each price takes a signed combination of equality rows, including Σ ε=h when applicable, and a nonnegative combination of upper-bound rows. Its value on every candidate column is nonnegative, but it is strictly negative on the target. No feasible multiset can have these totals.

In a threshold certificate the statistic indices start at zero in (t,y,t−y,c₄,c₃+c₄+c₅,d+y); membership means at least the indicated threshold. Color unions are numbered by nonempty proper masks in the displayed color order, private in the low bit. Price indices start at zero. The proof uses no assertions of realizability of individual tip rows. The 136 prices use 754 nonzero terms in total.

Run `python3 -IB verify.py` with Python 3.10+ and its standard library, beside the upstream nonuniform-edge directory, or pass its directory as a positional argument. The checker pins the upstream scalar generator and extends its dictionary key to keep every occupancy vector. Numerical linear programs were used only to discover the integer multipliers.
