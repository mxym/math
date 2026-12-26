# A transversal triple parity bound propagates station deficits to distance two

Zhang, Yongxian

On a hypothetical Conway graph let D denote the number of real unoriented 016 axes, d_x the number containing x, and r_xy the number using an actual edge xy. The following counting argument uses only the published graph-wide packing of the 016 four-tip blocks at each root into the 280 transversal triples of its seven matched pairs, without repeats. Write s_x=70−d_x, ell_xy=20−r_xy, and S=sum s_x=6930−16D. Then all are nonnegative and sum_{y~x} ell_xy=4s_x. 

**Tip bound.** For any edge xy, ell_xy≤s_x, and likewise at y. At x, among the 60 transversal triples containing y precisely 60−3r_xy are missing. Take the other two tips a,b in such a missing triple. They lie on distinct axes different from the axis of y. There are exactly ten possible third tips for the pair a,b. Each occupied four-tip block through a,b accounts for exactly two such triples, with no overlaps. The number missing on a,b is therefore even, so at least one further missing triple through a,b does not contain y. A given missing triple not containing y can cover at most three of the pairs a,b. Consequently there are at least (4/3)(60−3r_xy)=4 ell_xy missing triples, out of 4s_x.

**Both tips of an axis.** At x, if y and t are the paired tips, no transversal triple contains both. Each has exactly 3 ell_xy or 3 ell_xt missing incident triples. Thus 3(ell_xy+ell_xt)≤4s_x.

**Full two-neighborhood bound.** Fix x. Put T=sum_{a~x}s_a≥sum ell_xa=4s_x. The 14 neighbors of x induce a matching. At each a there its only neighbor in this matching, a′, and x are a matched pair of tips in the link of a. Removing the edges ax and aa′ leaves at least 4s_a−(4/3)s_a=(8/3)s_a total edge deficit toward the 84 nonneighbors of x. Each nonneighbor has exactly two links back to N(x), each with deficit at most its own s_z. Therefore the sum of the 84 outside deficits is at least (4/3)T. We conclude
[
 S\ge s_x+(7/3)T\ge (31/3)s_x.
]
Also S≥11s_x−140: the matching edges inside N(x) cost at most 280 in the oriented sum, giving outside sum ≥(4T−4s_x−280)/2. Either bound may be used. The first gives d_x≥70−floor(3(6930−16D)/31) for every physical graph vertex simultaneously.

**Consequence for both rank-38 fourth no-125 supports.** Here N=C123−99 counts genuine native fields, the nonstation ones; write e=sum(m−1) over oriented 016 residue bucket sizes m. From [the N-price](https://github.com/mxym/math/commit/d248be7dbd0306cb2e57b7a76a648d500af5b9b5) and [the exact bucket spectrum](https://github.com/mxym/math/commit/cfbf482d53957049e2f0f8959b8e109fdf704f90), (N,Dmin,e_max) equals (7,402,9) or (8,410,8). Hence d_x≥22 or 35, respectively, greater than both 2e and 20. For orientation, (9,422,7) gives d_x≥53, but the full N=9 case is already independently excluded. The local inequalities themselves do not assume any 123 fields. For any other layer with given D,e, the same test works if the displayed universal lower bound exceeds both 2e and 20.

For clarity the two relevant corollaries are as follows.

1. All genuine native Y of charge one and norm 23 are exactly orthogonal to all 016. Indeed the [bucket cancellation proof](https://github.com/mxym/math/commit/c96649e239f385a01f03122d2772531d4a6b07f6) never needed N=9 except to rule out a physical station centered in the orthogonal complement W of all bucket means. Each such station would avoid every singleton 016 and hence lie on at most 2e axes. That is impossible at the new station bounds. The existing cancellation and station-shift identities apply unchanged. In particular no ordinary station is in W or in the common 016 kernel.
2. E=0: none of the N true native Y has an internal edge pq in its six positive points. If one did, the ordinary reflection Y′=d_p+d_q−Y is native, has charge one, norm 23 (d_p+d_q has norm 36 and inner product 18 with Y), and value +1 at p and q. Thus it cannot be an ordinary station, and is a genuine native 123. Both Y and Y′ are orthogonal to all f; hence every supporting f at p has f(q)=−f(p), and actually uses the edge pq. The edge carries at most 20 axes, contradicting the new guarantee d_p>20. This is not an exclusion of the N=7 or N=8 layer.

The argument uses integer incidences and the two SRG parameters lambda=1, mu=2, not a numerical optimization. The [earlier four-tip packing](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca) supplies the root packing hypothesis.
Independent integer evaluation yields the quoted lower bounds 22, 35, 53 at D=402,410,422 respectively; the local missing-triple parity and two-neighborhood incidence proof were checked.
