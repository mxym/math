# Every vertex on no full triangle has deficit at least six; the graph has at most 130 grids

Zhang, Yongxian

In every hypothetical SRG(99,14,1,2):
* At **every site not lying on a six-grid triangle**, the sum of the ordinary deficits of its seven triangles is at least six.
* There are **at most 130** induced nine-site rook grids. If there is **no six-grid triangle anywhere**, there are at most **121** grids.
* At 130, there must be five triples of matched full triangles and either no other full triangle or exactly one isolated full triangle. This is a necessary inventory, not a construction or an exclusion of the graph itself.

## One remaining local shape, including its entire 16-site star

Use the previous no-full deficit-four classification and exclusion of the subdivided K₄ in the accompanying grid-134 checker. It remains to rule out precisely the following nine missing pairs at a vertex on no full direction:
```
01 03 04 05 12 16 23 24 56 .
```
The three actual independent-coordinate tile fields (a set of generators, allowing a singular actual Gram) have the following coefficients on these nine tiles, in the same order:
```
(1,1,1), (−1,0,0), (0,−1,0), (0,0,−1), (−1,−1,0),
(0,0,−1), (1,0,0), (0,1,0), (0,0,1).
```
Reconstruct every positive semidefinite integral Gram of the three fields divided by seven, including singular possibilities, from the exact tile-norm and cross-edge intervals as before. There are 341 labelled choices in 188 template orbits. No symmetry of the entire graph is assumed.

The new feature is direction 0, incident with four missing tiles. Their 16 actual sites consist of two eight-point shores (the two bits on direction 0). On each shore the induced edges give a perfect matching, and the across-shore edges a bijection, by the same true common-neighbour argument as for the two- and three-direction stars in the preceding proof. Index both shores 0,…,7, grouping consecutive labels into the four missing tiles; label i on one shore and i on the other have the same bit on their other near direction. Write a,b for the within-shore matching involutions and v for the bijection from the first shore to the second.

There are 105 perfect matchings per shore. The simultaneous action of a permutation of the four tiles and a bit swap in any subset of those four, together with interchanging the two shores, leaves 57 ordered-pair representatives of the 11,025 matching pairs. This is a relabelling of this one star: we deliberately restore all 24 permutations of its tiles before joining to the rest. Within-bit flips and shore reversal do not change any sorted four-corner projected multiset. Each representative is combined with **all 8!** bijections v, giving 2,298,240 records. Necessary further conditions are:
1. The two copies of i share a true near endpoint; the number of their common neighbours inside the star is [v(a(i))=i]+[v(i)=b(i)]. It must not exceed 1−[v(i)=i].
2. A site has at most one internal neighbour in its own tile on the opposite bit of its other near direction: that opposite near endpoint already has the incident near endpoint as a common neighbour. Thus it cannot have simultaneously a(i)=i xor 1 and v(i)=i xor 1; impose the reverse-shore counterpart as well.
3. In each of the four missing tiles its field norm divided by seven is 8 minus twice its internal edge count, in {2,4,6,8}.

For every actual site its two neighbours in this star determine its four projections: twice the own-tile indicator minus the two neighbours' tile multiplicities. Retain all sorted four-corner multisets and all four projected tiles together. There are 1,591,950 passing named records and 111,145 footprints before restoring tile order. Restore all 24 permutations, transforming the neighbour tile names as well as the four sources. The recovered 4-by-4 tile Gram is the sum of the four projections in each row; match the whole labelled matrix to the Gram induced by each of the 188 candidate full field Grams. In total 15,652 ordered projected footprints remain on these 188 keys. No representative is used in place of the actual exterior conditions.

## All 99 actual sites and the last short shore

Apply the preceding checker unchanged for all other two/three-direction stars, four-site coordinate multisets, corner possibilities, exact sum of the site outer products, simultaneous compatibility at each actual star, and signed near-endpoint totals for tested square-14 fields. This reconstructs **89,164** complete tile-multiset boards in 60 Gram groups. The distinct-neighbour site/eigen-equation screen leaves **2,442**. Apply the exact bounded integer edge search (a feasible integer assignment or budget stop is always retained). The 256-node pass leaves 27 boards; the 8192-node pass leaves **one**, after **47,575** nodes together. These counts use no floating-point rejection.

The sole board, Gram 107, board 1299, has the actual third basis field of squared length 14. Its seven + and seven − sites are unit, each shore is independent, and the true bipartite matrix between them has all row and column sums four. Two distinct positives have exactly two common negative neighbours: summing the common-witness count over all positive pairs gives 7·binomial(4,2)=42, their whole SRG upper budget. No design is assumed up to isomorphism. For each of the seven named positives try every one of the 35 possible four-subsets of the actual negatives, and conversely. Keep any target assignment compatible with the source's exact degree to each tile. In each target tile all neighbours not chosen in the opposite shore must be distinct zero sites, excluding self and disallowing reverse zero-degree or same-sign edges of another short field. This is an upper-bound relaxation on available zero sites, not a forced assignment of them. Simultaneously require consistency of row and column choices and exactly two common negatives per pair of positive rows. A complete search yields **no** bipartite matrix. This closes the last board. Local deficits are even, hence the claimed jump from four to six follows.

## Integer global consequence

Write n for the number of full triangles, h for the actual number of double-full sites, G for the number of actual nine-site grids and D for the ordinary triangle deficit sum. There are at most two full triangles at a site. All single-full sites have deficit at least four, and double-full sites already have deficit at least six. The new result supplies six at *each* no-full site. As exactly 3n−2h sites are single-full,
```
6G=924+2n−D,        3D≥594−6n+4h .
```
If n=0 then D≥198 and G≤121 immediately.

For the global bound, write u,v,w for isolated/paired/triple matched-full components, n=u+2v+3w. Reuse the [isolated/remote stock theorem](https://github.com/mxym/math/commit/d483bfb3f3b95d5d682bce517ec743840377992c). With L=20u+30v+30w there are at least L distinct remote-stock triangles on at most three grids, D≥L+6u and N₂≤D−L−3u. If N₂<45 the w triple supports are distinct; otherwise two parallel classes on a common grid would force 45 two-grid triangles. No three such supports are disjoint. Mantel's bound on the disjointness graph gives at least b=max(0,binomial(w,2)−floor(w²/4)) intersecting pairs. Each requires a distinct double-full site (choose any common site; no site can serve two pairs). Use h≥b when N₂<45, and only h≥0 otherwise. Count all u,v,w≥0 with n≤66. The checker gives **no integer inventory for 131≤G≤231**; G≤231 already follows from six triangles per grid and at most six grids per triangle. At 130 only (n,u,v,w)=(15,0,0,5),(16,1,0,5),(18,0,0,6) pass this arithmetic. The last has D=L=180: every triangle contributing deficit is one of the distinct remote ones, each contributing exactly one. No double-full site can then have the required deficit six, since its other five triangles each contribute at most one; but there are at least six such sites. Thus only the first two inventories remain. In the 15-full case the inequality forces h=4, and the total site deficit exceeds the sum of the individual lower bounds by precisely two.

**Reproduction:** run `python3 -I -B verify.py ../2026-12-26-all-rank-grid-134` with the entire preceding checker directory available, Python 3 standard library and a GCC-compatible C++17 compiler. To replay one group append its zero-based index, e.g. `107`. Run `python3 -I -B inventory.py` for just the global sum. The previous checker supplies the unchanged shared geometric and integer edge routines. All new candidate geometries are reconstructed, not read from an opaque search result. These bounds do not prove nonexistence; neither 130 nor 121 is claimed attainable.
