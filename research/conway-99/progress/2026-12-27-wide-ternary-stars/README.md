# Large-norm ternary stock in the 022 and 024 banks: all fibers are stars

Zhang, Yongxian

Assume Seidel rank 38 with neither an 018 nor a true signed-unit 026. We count unordered triples of distinct neutral sources with the **same actual root and four independent negative neighbors** (p,Q), as in [the exact inverse-fiber setup](https://github.com/mxym/math/commit/896dec9c2d4678501ccedda564ccb2cc8e802cb5). Write F=a+b+c, V=F+D_Q, n=V²=F²−52. Each marked field (V,p) determines Q. For both size banks every nontrivial fiber in the indicated high range is a star: all actual owner triples share a source f. The following are upper bounds, not realizability claims:

| allowed sizes | n | actual owners per (V,p) |
|---|---|---:|
| 016,020,022 | 68 | 3 |
| | 70,72,74,76 | 2 |
| | ≥78 | 1 |
| 016,020,022,024 | 86 | 4 |
| | 88 | 3 |
| | 90,92,94 | 2 |
| | ≥96 | 1 |

There is also a graph-stock price for the fourth owner at 86, without assuming every physical field has a decomposition.

## Why testing stars and loose triangles suffices

The cited disjoint-pair theorem says distinct triples intersect for n≥68 in the first bank or n≥86 in the second. A pair cannot share two sources without coinciding, by their common sum. If a pairwise-intersecting family has no common source, take two members meeting at a and a third missing a. These form a loose triangle, with three different vertices of intersection. List the six physical sources as a,b,d,F−a−b,F−a−d,F−b−d. Thus it suffices to test the displayed six; if no such triangle survives, every family is a star, irrespective of the number of owners.

Within a star put S=F−f. Distinct owners correspond to disjoint pairs (a,b) with a+b=S. With sizes i_x=x², let d(x,y) denote squared distance. The common-slot conditions give even distances 14≤d(x,y)≤2(i_x+i_y)−50, excluding 18, with at most one size-16 source. For a group (a,b), `d_ab=2(i_a+i_b)−S²` and `d_fa+d_fb=3i_f+i_a+i_b+S²−(n+52)`. Two groups (a,b),(c,e) have cross distances d_ac=d_be=u and d_ae=d_bc=v, with u+v=(d_ab+d_ce)/2, by equality of their vector sums. Sort the two endpoints by size (then by distance to f when equal). Enumerate all groups, all nondecreasing lists of groups including repeats, and every possible u for each pair of groups. This is a superset of all physically possible lists, not a matching graph inferred from pair counts. Every short difference is an actual 014 or 016 invisible at p, so the cited short-angle tests apply jointly to all pairs of short sides, retaining signed coincidences.

For the loose-triangle test, each of a,b,d is shared. Thus its squared norm and its product with F must occur among the exact two-group lists just built: F·a=(F²+i_a−(F−a)²)/2. Enumerate all unordered choices of these three profiles; choose their three pair distances. Compute the other three norms and all six-by-six scalar products by the displayed linear formulas, using the four-by-four Gram of F,a,b,d. No distinct physical triple is lost by sorting profiles. Apply all physical pair/angle tests. The counts before and after the final six-source tests are 326/0, 103/0, 40/0, 4/0, 1/0 at norms 68…76 for the first bank and 840/0, 381/0, 84/0, 32/0, 1/0 at norms 86…94 for the second. The still higher singleton bounds were already proved in the cited theorem.

The maximum remaining named star has three groups at 68, two at 70…76; at 88 it has three, and two at 90…94. At 86 the short-angle tests on up to five groups leave nine named four-group tables and seventeen five-group ones. At rank 38 each Gram of neutral fields comes from the [six-dimensional nondegenerate F7 space of square determinant](../2026-12-21-rank38-fano-upper-support/README.md). All seventeen five-group Grams have rank seven. Five four-group tables have rank six and nonsquare determinant; the other four survive. The checker obtains the determinant on a principal column-basis submatrix of the symmetric Gram; full rank six requires that basis to span the ambient space. Every larger family contains five groups and is impossible. Synthetic surviving tables need not come from a graph.

## A fourth 86-owner costs one distinct physical 456 field

Each surviving four-group profile has i_f=24, S²=52, and consists of three (024,024) pairs at distances (14,20) from f, and one (022,024) at (16,16). The reflected field h=S−f is a neutral integral −4 eigenfield of norm `2S²+2i_f−F²=104+48−138=14`, and is therefore a true Fano, with value +1 at p and −1 on all four Q. This Fano is unique at that slot: two different lines have supports intersecting in at most four places by the [actual pair table](../2026-12-21-fano-endpoint-injections/no026-fano-small.md), and opposite signs of a single line disagree at p. This does not restrict the number of distinct V at one Fano slot.

Map such an exceptional (V,p) to Y=S+D_Q. Here Y has charge four, norm 56, value −2 at p, +1 on Q, −1 at their four link mates and zero elsewhere in N(p). In fact **Y alone recovers p**: its total defect sum Y_i(Y_i+1)=56−44=12. If two eligible −2 roots each saw four positive neighbors, the roots would have at most two common neighbors, hence at least six distinct positive sites, requiring defect ≥2·2+6·2=16. Once p is known, its four positive link sites give Q and Y gives S. The unique genuine slot Fano gives h, and then f=S−h, F=S+f, V=F+D_Q. Consequently the fourth-owner bonus never spends one such physical Y twice, even across V.

Writing H86 for the number of eligible (V,p), the total count at n=86 is at most `3H86+min(H86,J56)`, where J56 counts physical 456 fields with the indicated admissible double root. If E,W,T,U are physical marked edge (−2,+1), centered induced wedge (+1,−2,+1), triangle (−2,+1,−1) and triangle (−2,0,0) inventories at 456, then `J56≤min(E/4,W/6,T/4,U/3)`. These four witnesses have a unique distinguished center, with exactly 4,6,4,3 at any eligible root. The physical inventories are respectively 1386,8316,1386,693 times the true single-position station frequencies (multiply by 344W; norm 56 is nonisotropic). The companion checker reconstructs original station labels 702,3329,3986,3904. Distinguish this charge-four Y of norm 56 from the V norm 86 whose fourth owner it pays. Overlapping allowed-size banks are not additive. These constraints do not give a full nonexistence proof.

Reproduce with `node verify.cjs` and `python3 -IB marks.py station-atlas.tar.gz` (atlas in ../2026-12-21-rank38-five-support-54/).