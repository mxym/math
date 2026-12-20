# Rank 38: 65 of the 300 labelled A+A+B current charts cannot occur

Zhang, Yongxian. Research progress, 2026-12-20.

**Update:** [Two additional symmetry orbits](extension.md) raise the number of excluded charts from 65 to 69. A [further five orbits](five-more.md) raise the exact union to 79; [nine more checked star representatives](seventeen-more.md) raise it to 96. The [further exact star and real Schur checks](107-covered.md) raise the total to 107. The [next nine original chart exclusions](116-covered.md) raise the total to 116. The [next ten](126-covered.md) raise it to 126.

**Scope.** This is a conditional triangle-wing result for a hypothetical SRG(99,14,1,2) at mod-seven Seidel rank 38. The wing has exactly two copies of component A and one of component B below. There are 300 normalized scalar-current charts for this one wing; no realizability is asserted for any other chart, and this is not an exclusion of the whole wing or of rank 38. The labels count relative current identifications, not 99-graphs.

**The 300 charts.** Label physical wing sites inside a component by 4h+i (h=0,1,2 and i=0,1,2,3). Internal mate matchings in the three physical wings are (01)(23), (02)(13), (01)(23). The transfers P→Q→R are identity; the return R→P is [0,2,1,3] for A and [0,3,2,1] for B. The physical wing order is not a missing choice: first globally place B’s zero-current shore in Q, then independently relabel each A by its automorphisms realizing all permutations of its three shores, as in the [three-A enumeration](../2026-12-20-rank38-three-a/README.md). Their respective centered mod-seven harmonic bases are
```
u=(1,4,3,6, 6,4,3,1, 0,0,0,0),
v=(1,4,3,6, 0,0,0,0, 6,3,4,1);
b=(2,1,5,6, 0,0,0,0, 5,6,2,1).
```
For the marking form M=3I−A_graph+J/9, the [two-A independence result](../../unpublished-neighbor-sieve/triangle-wing-aa-direct.md) gives two disjoint A evaluation planes. The [A–B comparison](../../unpublished-neighbor-sieve/triangle-wing-twelve-currents.md#comparing-currents-of-two-twelve-components-without-knowing-the-whole-graph) is rank-independent: the B evaluation is nonzero and its line intersects each A plane trivially (252 incompatible histograms and 36 parity obstructions). The three images are mutually orthogonal. In the rank-38 nine-dimensional residual space they generate a totally isotropic space of dimension at most four, so the B line belongs to the direct sum of the two A planes, with nonzero projection on each. A far label selects one pair of sites in each component and exactly two sites in each physical wing. The current on such a pair is the sum at its two sites. Every selected word therefore satisfies
```
D1·(u,v)(e) + D2·(u,v)(f) + b(g)=0 (mod 7).
```
Negating each A is induced by its physical-wing preserving automorphism, so each nonzero F7² covector is taken modulo sign. Order the resulting 24 vectors lexicographically by the smaller signed representative. Sort D1,D2 (the two copies may be exchanged); the 300 unordered pairs with repetition are numbered from zero in lexicographic order. No additional GL2 re-identification is silently applied. A simultaneous physical-wing permutation and actual component relabellings identify further charts: the supplied orbit check gets 165 orbits, 30 of size one.

**First 63 exclusions.** For two sites in a component, their required common far-neighbor multiplicity is 2−[adjacent]−[same physical wing]−number of common wing neighbors. Across different components it is 2−[same physical wing]. This gives 54+54+50 within-component positive pair rows and 432 cross-component rows. Each allowed footprint hits 15 rows. For a 590-by-N zero/one incidence matrix C and its prescribed right side b, existence requires Cx=b for nonnegative integer x. Thirty-five integer rows y certify Cᵗy≥0 and bᵗy<0, and their actual chart orbits cover 62 original charts. The GF(2) column-span test excludes twenty charts, nineteen already in the first 62; chart 2 alone is additional. The replay makes the original set union, not a sum of overlapping statistics. Its certificate records are zlib-compressed little-endian signed int32 row vectors indexed by the replay's fixed order; verification is integer-only and does not call an LP solver.

**New star obstruction.** Chart 73 corresponds to D1=(1,0),D2=(1,4) and has 3,200 allowed footprints. Choose w=1 in the first A. Its ten far neighbors use the ten distinct individual A-pair rows containing w. Its two transverse wing neighbors are not adjacent; each has a unique far cap with w, which consequently has no mate among the other nine far neighbors of w. The remaining eight must induce four disjoint edges: the complete neighborhood of w is seven disjoint edges, w already pairs its own physical mate with its triangle root. Thus the real induced star is precisely 4K2+2 isolated vertices, and the two isolated groups are known. The two cap group domains have 68 and 70 candidate footprints. The other 24 old sites (second A and B) must occur once for each of the eight in the same physical wing as w and twice for the other sixteen. Selected words may not share a unit-quota row or three old neighbors; an edge cannot overspend an old vertex's common-neighbor allowance. Retaining only these necessary conditions is safe: a search failure rules out the chart, while a successful star is not a 99-graph.

**Rank test and exhaustive search.** On the 36 wing-site principal matrix over F7 the diagonal is zero and off-diagonal is 4 minus adjacency. Exact elimination splits off dimension 29 of determinant 6, nonsquare. Rank 38's ambient marking determinant is square, so its residual dimension nine is nonsquare. The four independent A currents give a maximal isotropic four-space U in this complement. The anisotropic quotient U-perp/U is one-dimensional and has nonsquare class (splitting four hyperbolic planes changes determinant by (−1)^4). Choose its norm coefficient 3. After projecting off the 29 known coordinates, write K for the residual Gram of the selected far sites: use the known footprint p_i of pairings with that basis and subtract p_iᵗG⁻¹p_j from 0 on the diagonal and 4−[edge] off-diagonal. The four pairings of row i with U are known, namely minus its A current sums. On *all* linear relations among these pairing rows, K must have form 3ttᵗ. This holds even if the currently selected rows have current rank below four: every such combination is in U-perp.

The replay adds one footprint from each group, tries every permitted matching of its eight open rows, enforces integer occurrence bounds, and computes this restriction after each choice. A newly independent current row enlarges the basis. A dependent row with coefficients c is replaced by itself minus c times the previous basis; its residual diagonal must be 3t². If a nonzero line coordinate has already been fixed, the cross pairing determines t; otherwise its sign can be chosen once since simultaneous negation fixes all the pairings. All computed cross entries of dependent rows are checked. With both cap-index flags −1 and node-limit zero the entire chart is traversed without cutoff. Full count of visited nodes: **23,966,552**; there is no complete star. Nodes by depth 0..10:
```
1 68 3899 60871 874814 13292536 9687129 47204 30 0 0
```
A separately coded JavaScript implementation also excluded the complete first-cap-0 slice; local controls with prescribed current ranks 0,2,4 and bona fide nonsquare-line Gram all pass, while one false diagonal in the rank-zero control rejects.

**The other chart and the positive control.** Chart 114 has D1=(1,2),D2=(1,6). Map old first A to new second A and old second A to new first A; on each old A use the physical-wing reversal [8,9,10,11,4,5,6,7,0,1,2,3]; on B use [10,11,8,9,6,7,4,5,2,3,0,1]. Direct substitution preserves all edges and the scalar relation. It sends chart-73 w=1 to w=9 in the **second** A of chart 114. The same w in the **first** A of chart 114 instead has a local star passing the rank test, with footprint IDs and 0-based mate indices in the displayed order:
```
1373:-1 2382:-1 3177:3 3167:2 2714:6 278:7 902:4 1849:5 2037:9 2942:8
```
This is a positive control for the local criterion, not an actual 99-graph or evidence of its survival. Counting the 62 dual, one extra parity chart, and two extra star charts gives **65 distinct original charts**.

**Replay (zero external packages).**
```sh
node charts.js certificates.txt
c++ -O3 -std=c++17 star.cpp -o star
node make-star.js 73 1 0 | ./star -1 -1 0
for m in 0 1 2 3; do python3 control.py "$m" | ./star -1 -1 0; done
# The four synthetic receipts have witness counts 1,1,0,1.
```
The generator's three arguments are original chart ID, within-A site (0..11), and a 0/1 choice to exchange the ordered A copies. Keep assertions enabled. C++17 with GCC/Clang integer bit-count intrinsics; tested on Linux. The optional JS subcase comparator is slower, and a first-cap-index is a slice, not a proof of the full chart.
