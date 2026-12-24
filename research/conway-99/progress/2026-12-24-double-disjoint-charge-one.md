# An adjacent-root charge-one receipt for every disjoint-quartet double pair

Zhang, Yongxian

This applies to every pair of distinct genuine unit 337 fields b,b' that share both positive-root slots P={p,q}; write r for their half squared distance. By [the double-cell theorem](https://github.com/mxym/math/commit/1c50ad8b3c6048c0c7547229ec19ca0a866ffcb1), 10<=r<=17 and the two positive roots are nonadjacent. The present theorem is for the i=0 branch: the two independent quartets of near zeros Qp,Qq are disjoint; both common neighbors of p,q are negative in b and b'. No other absence, rank, triangle, or prescribed J,h assumption is imposed.

Let d_x=(3I-A)e_x. A field u of charge a has (A+4I)u=-2a*1, sum u=-11a, and d_x.u=7u_x+2a. From [the physical sum receipt](https://github.com/mxym/math/commit/607ff35ffa1a72e777563ba2252f907e25692acd), gamma=b+b'-d_p-d_q has charge four, cost 94-2r, value -1 at the roots, +1 at precisely the eight quartet sites, no other positive value, and 0 at the two common negative neighbors. The remaining twelve private neighbors at each root have +1 at their four zeros and -1 elsewhere. (Thus the ten near negatives at a root include the two common sites on which gamma is zero.)

For each choice p of one of the two ends form the physical field
```
 Vp=d_p+sum_{x in Qp} d_x-gamma .
```
It has charge one and cost 71-2r. In detail, sum_{Qp} d_x has square 4*23+2*6*2=116, and gamma has dot 15 with each summand. Hence g=gamma-sum_{Qp}d_x is neutral of cost 90-2r. Its value at p is -1+4=3, so ||g-d_p||²=90-2r+23-42 as claimed. At p the field Vp is zero. On N(p), its values are as follows (the near graph is seven disjoint edges):
* at the four selected Qp entries the value is exactly +1;
* at their four mates it is -1 on private sites and -2 on common negative sites;
* on the six seats on the three other matching edges it is zero on private sites and -1 on common negative sites.
Thus Qp is exactly the set of positive neighbors of p. Also Vp(q)=+1: no point of Qp is adjacent to q, since that would be a common zero.

Given an actual pair (V,p) in this image, recover Qp from the positive neighbors, then gamma from the display, then Qq from the complementary four +1 entries of gamma. The vertex adjacent to all four Qq is unique, since two distinct graph vertices have at most two common neighbors. This recovers P, so gamma recovers the original **unordered** source pair by the same-cell distance argument of 607ff35f (different partitions of the switch support would give two distances >=10 summing to r<=17). Each original pair contributes two distinct rooted records. This is a graph-wide injection on *ends*, even across different cells.

For an actual V let n be its number of genuine +1 entries; it may have other nonunit entries. The nonnegative integer sum_{x} V_x(V_x+1)/2=(71-2r-11)/2=30-r bounds n. Each qualifying root uses six distinct unordered pairs of its four positive neighbors. Each pair of +1 sites permits at most two common neighbors in the entire graph, so there are at most floor(n(n-1)/6) qualifying p per V. In particular writing D_r[0] for the number of physical unordered double pairs of this radius with i=0, we obtain
```
 12 D_r[0] <= (29-r) H[-1,71-2r; +1],
  2 D_r[0] <= H[-1,71-2r; 0] .
```
Here H[-a,t;h] counts all physical charge +a, cost t fields with a distinguished site of value h in the entire graph. The second inequality uses only Vp(p)=0 and injectivity; the two bounds must be combined by minimum, not addition. Roots with identical V need not be equal, which is why a whole marked incidence, not one field per pair, is used. The first inequality follows by summing n(n-1)<=n(29-r); H counts sum n, not a field count. For r=17,16,15,14 the native charge-one costs are 37,39,41,43. The unrounded coefficients multiplying H[+1] are respectively 1,13/12,7/6,5/4. At smaller radii 13,12,11,10, the identical proof gives costs 45,47,49,51, but these charge-one rows are not explicit coordinates of the original chart.

On the rank-38 marked chart [single-station normalization](../2026-12-22-rank38-single-station-mod4/README.md), H[-1,t;h]=99(344 W(-1,t,-h) - 343 C(-1,t,-h)) for 9t-11=0 mod 7, and 99*344 W(-1,t,-h) otherwise. Of t=37,39,41,43, only 37 is isotropic. These rows include nonunit physical fields too; no primitive/unit-only stock identity is asserted. At r17 the preceding true-460 price H[-4,60;+1]/4 remains available for exactly the same pairs, so one can also take the minimum with it. These are actual pair supplies, not an exclusion of any rank.