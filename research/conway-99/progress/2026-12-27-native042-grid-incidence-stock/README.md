# A physical good-grid collision bound and at least 1,767 distinct literal native 042 lines

Zhang, Yongxian

This is a necessary **whole-graph** inventory theorem, independent of Seidel rank, symmetry, and missing fields. It is not an existence decision. Write G for the number of actual induced nine-point rook grids, P for the number of induced triangular prisms, d(T) for the number of grids containing the triangle T, and Dg=sum_T binom(d(T),2). Then

    Dg <= 5G, or even 2Dg <= 10G - 14 n6,

where n6 is the number of degree-six triangles. In particular at least **1,767 different unoriented literal native 042 lines** (equivalently at least 3,534 signed fields) occur. A literal line is ±(D1_A−D1_B), D=3I−Adj, from two anticomplete host triangles. It has a whole triangle component on each shore.

## Good-grid collisions

Sum W(Q)=sum_{T in Q}(d(T)−1) over all grids Q, taking its six lines (not its nine points). This gives exactly 2Dg; Dg is also the number of unordered same-image pairs of grid prisms. The following rank-free inputs are summarized in [the 64-grid proof, §1](../../grid-bound-64/pairs.md): all line degrees lie in {0,1,2,3,4,6}; if one parallel family of a grid has no private (degree-one) line, the opposite family is entirely private; a grid with exactly two private lines has one per family and, if it has a marked corner, exactly two marks on one line with the two marked perpendiculars of degree two. A mark at the crossing of two grid lines means those two axes have a common neighbour in the simple clean graph on the seven axes through their crossing. On a degree-six line this clean graph is a six-edge star with at most one extra edge.

If Q has no degree-six line and has three or more private lines, W<=9. Otherwise it has two private lines and four shared lines, two in each parallel class. A degree-four row and a degree-four column would give adjacent degrees 4,4 in the seven-vertex clean graph; each has three other neighbours among the same five, hence the corner is marked. But at any marked corner on this two-private grid one of its two lines has degree two. So all degree-fours are in a single direction; the four shared lines contribute at most 3+3+2+2=10.

For each degree-six line T, total W over its six grids is at most 46. The six copies of T itself contribute 30. The twelve other parallel faces have sum of degrees at most 22 by [the rank-free matching argument](../2026-12-20-six-prism-private-faces.md), hence contribute at most ten in total. For each of the three points x on T the six perpendicular lines used by its six grids are the six other axes at x, each once. Their total excess d−1 at that point is twice the number of edges outside the central clean star, at most two. Thus the perpendicular contribution totals at most six. When summing the bound on W−10 over such marked-line neighbourhoods, a grid counted more than once has two degree-six lines and W>=10. Dropping repeated nonnegative terms is safe. All remaining grids have W−10<=0 by the previous paragraph. This proves the claimed sum bound, without assuming that distinct degree-six lines have disjoint six-grid neighbourhoods.

## Count actual orientations and record the remaining nonliteral 339 stock

Use the [physical collision bijection](../2026-12-22-literal042-marked-r21-and-prism-collisions.md); its earlier three-representation bound follows already from the [eight-fibre cube](../../rook-array-exclusion/cube-eight-fibers.md). Denote the number of literal lines by l, and the number with exactly three physical representations (orient the line once) by H3. There are 3696−P unordered anticomplete pairs of triangles and therefore

    l = 3696−P−2(Dg+b2)+H3,

where b2 counts the pairs of distinct same-image *bad*, that is, nongrid, prisms. Each nonliteral image has at most two prisms: [old proof forbidding three equal bad prisms](../2026-12-20-no-three-equal-bad/README.md) and [equivalence of the two mark normalizations](../2026-12-27-native042-transfer-no-petersen/README.md). Write b1 for the number of nonliteral images with one prism. Then b1+2b2=P−6G. The 2V prisms from nongrid squares supporting both directions have one-positive-edge images of multiplicity one, so b1>=2V by the [native prism census](../2026-12-22-native-C339-prism-fibers.md). These counts are not all nongrid squares, nor all squares in the graph. From [P<=839](../2026-12-20-crossing-bound-1641/README.md), [G<=63](../../../theory-2026-12-13/conway-99/grid-bound-63/README.md), and integrality,
    
    l >= 3696 − P − 10G − 2 floor((P−6G)/2) + 14 n6 + H3 + 2V
      >= 1767 + 14 n6 + H3 + 2V.

For the first inequality we used b2<=floor((P−6G)/2)−V. In original rank-38 notation let L=C339−231−22J, J=C222: subtract the 231 literal triangles and the 22J unique-double original Hoffman shifts; hence every used nonliteral unit image is counted in L and b1+b2<=L. Since b1+4b2<=4L−6V this gives the second **rank-wide** price

    l >= 3696−16G−4L+6V+14 n6+H3
      >= 2688−4L+6V+14 n6+H3.

In rank 38 with no genuine 018,026,125, [L<=74](../2026-12-26-rank38-fourth-unique-hoffman/README.md). The whole subface therefore obeys **l>=2392+6V+14 n6+H3** and **P<=526−2V**, including both possibilities for 228. These do not prove the subface impossible.

## Three originally unrestricted 221-coordinate cover prices

In the [physical 042 tariff](../2026-12-25-rank38-unique-042-stock/README.md), the old constant 5107 was 4158 nonunit triple-coordinate axes plus 949 genuine literal triangle axes; all other inventories have already been proved disjoint from the literal lines. In particular the other potentially unit stock, a difference of intersecting Hoffman cocliques with independent shores, contains no monochromatic triangle. Thus globally replace 5107 with 5925, and also separately with 6846−4L. On the above no-125 subface it can be replaced by at least 6550. Discarding n6,H3,V is optional.

As a direct application with no absent families whatsoever, the [three unrestricted rank-38 221-coordinate prices](../2026-12-26-rank38-global-024-026-337-prices/README.md) improve as follows. Let X be the number of positively charged genuine 337s, Y the unoriented genuine 026 inventory, and Z the unoriented genuine 024 inventory:

    X + Y + 200 Z >= 604       (formerly 594),
    X + 25 Y + 350 Z >= 993    (formerly 967),
    X + 30 Y + 100 Z >= 638    (formerly 621).

For each archived nonnegative rational dual, only its one positive multiplier on newNeg8 or newNeg16 changes the constant. The new row is the old row minus 818 times the constant column, so add 818 times that multiplier to its certified objective before ceiling. No float or reoptimization. For example Z=Y=0 forces X>=993. Run python3 -I verify.py (optionally supply the path to the archived certificates.json as its first argument to read the three multipliers directly). The price identities themselves were already checked in all 221 coordinates by the cited standalone verifier; this package gives a transfer of those exact identities, not a replacement for their underlying certified atlas data.