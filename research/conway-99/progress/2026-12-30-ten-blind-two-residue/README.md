# Two nonzero residue values on the 31 blind vertices force a real cubic-shore eigenvector

Zhang, Yongxian

Let O be a binary kernel word on ten vertices with 12 induced edges in an SRG(99,14,1,2). Its two hubs, eight arms, 31 blind exterior vertices B and 58 exterior two-hits D are as in [the ten-word classification](https://github.com/mxym/math/commit/d937b530112328e58fce44bb1b79363815ffbefa). Let y be nonzero, vanish off B, and satisfy Ay=3y modulo 7 on the **whole** graph. If y takes at most two distinct nonzero residue values, then up to scaling they are +1 and −1 and the lift by these integers is a real +3 eigenvector. Its two anticomplete shores induce connected cubic graphs of the same size m=8 or 10. In particular a space of such modular eigenvectors of dimension at least two has a member with at least three distinct nonzero values (prescribe 1 and 2 at a pair of independent evaluation coordinates). No complete exclusion of a ten-word or its blind graph is claimed. The classification is rank-free; [rank 38 forces dimension at least two](https://github.com/mxym/math/commit/db69e7a24d540ba801b4d218525e0da9ac249dbf).

**Geometry.** B is connected 4-regular of odd order and hence not bipartite. The D-neighborhood of each exterior two-hit is not needed; its number of B-neighbors is exactly 5+h, where h is the number of its two O-neighbors that are hubs. Indeed Q=2·1+(3I−A)1_O has values 1 on the hubs, 3 on the arms, 2 on B and 0 on D. The strongly regular identity A²=12I−A+2J gives AQ=16·1−4Q. At a two-hit, this is 16=2d_B+6−2h. Exactly two sites in D see two hubs: the hubs are nonadjacent, have no common neighbor on O, and have precisely two common neighbors. Every other D site sees an arm. On the real sum-zero space the largest eigenvalue of A is 3.

One nonzero residue (normalize it to 1) cannot work: a zero in B must see no nonzero, so connectedness makes B all ones, not an eigenword at 3. For two values there are only three ratios up to scaling and inversion.

**Ratio two.** Normalize to 1,2. At least one zero occurs in B, since at a one with all four neighbors nonzero the integer neighbor sum is 4..8, not 3 modulo 7. A zero has neighbor sum 0 or 7; for 7 it sees three twos and one one. Zeros with sum 0 would thus form a union of isolated components. At a one the sum is 3 and at a two it is 6. With counts x,y,z of ones,twos,zeros, 4-regularity gives x+2y=7z. Each two sees at most one zero, so 3z≤y. But y=8z−31 and x=62−9z force z≥7 and z≤6.

**Opposite values.** If a positive sees integer sum −4, all four neighbors are negative. Any negative neighbor seeing a positive must then be exceptional too (its ordinary sum −3 is incompatible with even one positive). Apply symmetrically and propagate across B, which would be bipartite. Thus every nonzero vertex has three of its own sign and one zero neighbor. A zero sees equally many of the two signs. Summing the exact B equation shows the shores have equal size m. The lift extended by zero has sum zero and Rayleigh quotient 3, hence really is a global +3 eigenvector. In either cubic shore every component has even order at least six since a K4 violates λ=1; thus m is even and at least six. Let z_i count B-zeros with i neighbors on each shore, i=0,1,2. Then z_1+2z_2=m, z_0=31−3m+z_2, and 2m≤4(31−2m). The z_0 sites have at most 2z_1 edges leading out of their set. Its average internal degree cannot exceed 3: the set is anticomplete to one cubic shore, and disjoint constant weights on them, chosen with zero sum, would give a Rayleigh quotient strictly exceeding 3 otherwise. Hence z_0≤2z_1. Also each z_1 site needs two other distinct zero sites among z_0+z_1. These conditions give exactly
```
(m,z_0,z_1,z_2) = (8,7,8,0),(8,8,6,1),
                  (10,1,10,0),(10,2,8,1),(10,3,6,2),(10,4,4,3).
```
Both shores are connected because 8 and 10 are less than twice six. The list records necessary populations, not realizations.

**Remaining ratio.** Take the integer lift y with values 1,−2,0. In the following table a profile counts neighbors with these three integer labels, in that order, *within B*. Enumerating four neighbors modulo 7 gives exactly
```
own label   variable:profile(s)
 1          a:(3,0,1), b:(0,2,2)
−2          c:(0,3,1), d:(1,0,3), e:(3,1,0)
 0          z:(0,0,4), t:(2,1,1).
```
By incidence, 2b=d+3e, a+2b=2t, c+3d=t. Thus q=(sum y)/7=(d−e)/2 is integral. Globally F=(3I−A)y/7 is integral by the modular hypothesis; sum F=−11q and AF=−4F−2q·1. Its Euclidean squared norm is
```
||F||² = y·F + 2q² = b+2(d+e)+2q²
```
by (3I−A)²=7(3I−A)+2J. On B, F=1 on the b sites, −1 on the d,e sites, and zero elsewhere; F=0 on O. A D site with h≤1 has at most six B-neighbors, so F is 0 or 1 there (integer neighbor sums may be 0,−7). On the two special D sites F can also be −1 or 2. At any arm of O, the neighbor sum of F is nonnegative, hence k=−q≥0. Write e=d+2k, b=2d+3k. Subtracting the B contributions from total mass and squared norm gives
```
sum_D F = 10k,       sum_D F² = 2d+2k+2k².
```
Consequently j=d+k²−4k is the number of special sites with F=−1 or 2, 0≤j≤2. In particular k≤4. Substituting d=4k−k²+j and testing the nonnegative *integer* populations summing to 31 uses just k,j,c: t=c+3d, a=2t−2b, z=31−a−b−c−d−e−t. For positive k the only possibilities, in order (k,j,a,b,c,d,e,z,t), are
```
(1,0,0,9,0,3,5,5,9), (1,0,2,9,1,3,5,1,10).
```
In the first, the five e sites each have one negative neighbor; those neighbors must themselves be e since c=0 and d sees no negatives. An odd number of vertices cannot induce a perfect matching. In the second, each of the two a sites needs three neighbors from those same two a sites (b sees no ones).

When k=0 every nonspecial D site must have F=0: it is adjacent to an arm, where the neighbor sum is zero and all summands are nonnegative. The two specials have sum zero and values in {−1,0,1,2}, so their total squares are at most two. It follows d≤1. At d=1, F is a real neutral signed unit vector of squared norm six: b=2,d=e=1, and the two specials are 1 and −1. A positive needs at least four negative neighbors but there are only three. At d=0, also b=e=0 and F=0. Now a=2c, t=c, z=31−4c, and the c negatives induce a cubic graph, so c is even, at least six, and at most seven. Thus c=6, t=6, z=7. Those seven z vertices have no active neighbors, and collectively send at most six edges to the t vertices (each t has only one zero neighbor). Their induced average degree is at least 4−6/7>3, while they are anticomplete to the cubic negatives. The same sum-zero Rayleigh contradiction finishes the proof.

Run `python3 -IB verify.py` for the residue pair and four-neighbor classification, all pigment populations, and the D-site integer residue check. No local profile here is presumed to extend to a graph.
