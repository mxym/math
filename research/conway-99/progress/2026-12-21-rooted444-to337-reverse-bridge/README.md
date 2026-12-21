# A conditional reverse bridge from rooted 444 to a same-seed 337

Zhang, Yongxian

Let h be a charge-four norm-44 marking in a hypothetical SRG(99,14,1,2); it is the negative indicator of 44 sites. Let p be one of its negative sites with its four negative neighbors A in distinct matched pairs in the link N(p)=7K2. Let O consist of the four partners and B of the six remaining seats (three matched pairs). This hypothesis holds for the 444 produced by a low same-seed triple of 020s, with O its original negative seed. The reverse bridge itself does not need any type absence.

The 84 far sites are indexed by their two nonmatched parents in N(p). In the twelve far labels whose parents are both in B there are eight three-subsets Q whose three parent pairs form a perfect matching on B. Write r=e(Q), k=# h-negative sites of Q. Put S={p}∪B∪Q and b=h−1−D_S. Then
```
                  charge(b)=3,       ||b||²=65+14(k−r).
```
Indeed S has size ten, 15+r internal edges (6 root-to-B, 3 seat pairs, 6 parent contacts, r in Q), and h-sum −1−k. Thus ||h−1||²=231, ||D_S||²=410−14(15+r), and (h−1)·D_S=183−7k.

On the closed star b is positive at p, zero on O, negative on A∪B. If r−k=2 it is a genuine337 sharing the seed; r−k=3 is impossible by the absolute signed sum. Therefore precisely a Q path all h-zero or a Q triangle with exactly one h-negative site is a successful candidate among the eight. In particular a Q triangle all h-zero is impossible. We do not prove any of the eight succeeds.

The inverse is exact on flagged configurations. Given b with that closed star and one of the eight Q either a negative–zero–negative path or a triangle with one negative and two zeros of b, take h=b+1+D_S. Its charge is four, its squared norm is 100−14r+14Σ_Q b=44, and it has the stated closed star. The two Q color patterns follow directly from the formula b_y=h_y−2+d_Q(y) for y∈Q.

If h comes from a low rooted triple f_1,f_2,f_3 of 020s with all pair products 6, then f_i·h=20+2·6−28=4. The S contribution outside Q to the f_i coordinate sum is one, at p. Thus
```
             f_i·b = −3−7 Σ_(y∈Q) f_i(y).
```
The mixed common-seed angular range −9 to 5 forces each sum on Q to be 0 or −1. Since Q has no O parents, Σ_Q h=Σ_iΣ_Q f_i. Therefore the pure zero path produces angles (−3,−3,−3), and the triangle with one h-negative produces (−3,−3,4), up to order.

A necessary sign count: writing K for the number of h-negative B–B far labels, the three counts B–B, B–other, and other–other among h-negative far labels are (K, 42−2K, K−3). Indeed B requires 42 far negative incidences (seven per seat) and the far negative set has size 39. In particular K≥3.

## A strict countermodel to only the linear seat–far rows

This is a countermodel to a *relaxation*, not an actual graph. The rational weighted far edges below meet all 84 far h-negative-neighbor requirements and all 84×14 exact common-neighbor requirements between a far site and a seat, but all eight Q have zero edge weights. Outer–outer pair codegrees and exterior triangle constraints are not imposed.

Seats O, A, B are 0..3, 4..7, 8..13. The h-negative far labels consist of every O–B label, the equal-foot labels between B axes, the links from each of A seats 5,6,7 to both seats of its assigned B axis, and the three AA edges from seat 4 to seats 5,6,7. These are 39 far negative labels including K=6 in B–B, with exactly 6,3,7 far negative incidences per respective O,A,B seat. The following exact half-integral weights use the symmetry permuting three paired OA/B axes and swapping all B feet; all omitted orbits have zero weight.


[Standard-library replay](verify.py) of the exact half-integer weighting. It independently verifies 84 far-degree rows, 84 negative-neighbor rows, 1,176 seat–far pair rows and that all eight candidate triples are edgeless. The countermodel does not enforce far–far common-neighbor products.
