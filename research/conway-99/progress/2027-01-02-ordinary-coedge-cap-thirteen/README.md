# A common ordinary edge has at most thirteen occupants

Zhang, Yongxian.

Let the hypothetical SRG(99,14,1,2) have station rank 38 and **no ordinary light pair**: no ordinary 016 axes sharing a full square have absolute product two. No other field family is assumed absent. Let t be the number of ordinary axes through a physical edge, and y the number for which this edge is peripheral (two full squares there rather than three). Then

* t≤13, and t≥12 implies y=0.
* t+y≤14, with the sole possible exception (t,y)=(8,7). This exception is not asserted realizable.
* The subgraph of physical edges with t≥12 is a disjoint union of paths, cycles of length ≥5, and isolated vertices. In particular at most two incident edges at any station have load ≥12.

These conclusions do not exclude the graph or any individual field family.

## Enumerating common-edge designs

Use the complete scalar domain from [nonuniform fourfold edges](../2027-01-02-ordinary-no-uniform-four-edge/README.md) and the exclusions, including the two-shore private-label rule, from the [nine-unit deficit theorem](../2027-01-02-ordinary-coedge-deficit-nine/README.md). For t=13 the latter treats (y,s)=(1,10) explicitly; here s denotes the number of full labels. A physical axis gives a triple on the s full labels if central and a pair if peripheral. No two blocks share more than one label. Write G for label pairs in no block, H for the y pairs used as peripheral blocks. Write j_i for the number of blocks using i. Then G and H are disjoint and

    deg_G(i) = s−1−2j_i+deg_H(i).

There is a matching of size at least s−6 in G, by restricting the six physical mates. The triples exactly decompose the complement of G∪H. We do not require a representation to extend to an actual graph. The scalar part of the verifier reads the complete upstream routine **before** minimizing at fixed (t,y). It applies previously proved exclusions and checks which cases actually require new work.

For the seven central cases s=12. Here are t, all occupancies other than 4, the number of viable induced regular-part graphs, the number of initial attachments after symmetry pruning, the number of distinct full missing-graph templates after completing their exceptional vertices, and the resulting triple decompositions.

|t|exceptions|bases|attachments|templates|designs|
|--:|:--|--:|--:|--:|--:|
|15|3,3,3|527|72357|12038|53974|
|14|2,2,2|83|9485|782|1964|
|14|1,2,3|83|15677|1228|5152|
|14|1,3,3,3|80|114221|5505|18136|
|14|2,2,3,3|80|415045|29673|55431|
|14|2,3,3,3,3|98|643502|140238|187594|
|14|3,3,3,3,3,3|62|69520|125689|116315|

If there are a exceptional labels, the graph on the 12−a regular labels induced by G has maximum degree 3 and minimum degree max(0,3−a). The bounded-degree augmentation in the nine-unit proof generates this graph up to isomorphism. Number the exception vertices with their prescribed occupancies. Attach each regular vertex to the required number of distinct exceptions and complete missing exception–exception edges by trying all admissible neighbor subsets, one distinguished vertex at a time. To justify the two simultaneous symmetry tests in central.cpp, take an attachment for which the sequence of regular-to-exception neighbor masks is lexicographically least under automorphisms of the base and permutations of equal-occupancy exceptions. Exact-twin regular vertices then have nondecreasing masks. Also two interchangeable exception columns coincident on the preceding rows cannot have the higher-numbered one, but not the lower, in the current row; a swap would decrease its mask. Thus both tests retain a representative of *every* orbit, even together. After completion the program recomputes a canonical signature under the full product group; necessary matching and degree tests are exact.

The other five cases do not fix the non-four occupancies in advance. edgegraphs.cpp generates all G with order s and edge count binom(s,2)−3t+2y, with degrees between max(0,s−9) and s−1. It adds the last vertex with all eligible neighbor subsets and deduplicates by ordered partition refinement and exhaustive individualization: two adjacency strings identified by this operation are relabelings of the same graph. The positive lower-degree bound is required only when the remaining number of vertices cannot supply it. At a fixed G try all candidate H-degrees d at each label: for u=s−1−deg_G(i), require 0≤d≤min(y,u), 2≤u+d≤8 even and Σd=2y. Reconstruct every disjoint H with this degree sequence and at least one label of occupancy four. These conditions hold in each domain as checked on the entire scalar list. Choosing an uncovered pair and trying each remaining triangle containing it enumerates every possible decomposition. Different H on the same G need not be quotiented out.

|t|y|s|candidate G|eligible H|designs|
|--:|--:|--:|--:|--:|--:|
|12|1|10|3507|318|1866|
|12|2|10|24543|19053|26559|
|9|6|6|1|120|120|
|10|5|7|1|200|240|
|11|4|8|5|202|460|

For (12,1) the eleven-label option is excluded by the two-shore private-label rule; for (12,2) the nine-label option was already excluded by the nine-unit proof. Scalar rows previously excluded are not enumerated again.

## Finite signed test

Orient all axes alike on the common edge. Block intersections have product +4, while disjoint blocks have products 0,1,2. Apply the signed four-anchor proof of the nonuniform-edge theorem to each design, anchoring at any label of occupancy four. In F₇ the residual ternary form after the first three anchors is 2ab+c², and for the fourth residual both 0 and (1,0,0) are tried. maskgram.cpp precomputes all candidates for the three initial products and ternary residual, splitting the candidate lists by which of the four anchor products are +4. It precomputes the exact intersect/disjoint Gram lookup and uses integer bit masks to filter remaining lists. Every residue in the lists is tried; the minimum-domain tie order is not an exclusion. All twelve rows have zero finite lifts and no untested designs. An optional replay uses the original plain gram.cpp instead.

## High edges in the physical graph

At any site a through-axis has precisely two central and two peripheral edges. Its two central edges there belong to one common full square. No ordinary square has all four edges central: direct inspection of the fixed 8-by-8 ordinary core (independently evaluated at the end of the verifier) proves all these local facts.

Suppose three edges pi,pj,pk of load ≥12 meet at p. There are at least 36 incidences with at most 23 different ordinary axes at p. Every such incidence is central, so no axis is counted three times. Thus the three sums of pairwise intersections total at least 13. An intersecting pair of rays lies on a unique square: they cannot be mates, and two distinct nonneighbor tips have just two common neighbors, one being p. The overlap is exactly the occupancy of that square. By [fivefold edge-disjointness](../2027-01-02-fivefold-ordinary-edge-packing/README.md) the three overlap counts total at most 5+4+4=13 (at most one pair can attain five). Equality is necessary, and all three overlaps are positive. Name the fivefold pair i,j. At edge pi all five sources on its square are central. Besides j, their other two full labels on the p side of pi are ten distinct tips: reuse would make two of the five sources share another tip with the same one at i. These ten labels avoid j and its mate (a through-axis cannot contain both). The twelve p-side labels comprise j, its mate, and these ten. Since both i,k and j,k have positive overlap, k differs from j and its mate and is among the ten. One of the five sources therefore traverses all three pi,pj,pk. That would give it three central edges at p. This contradiction proves degree ≤2.

Even just two incident high edges must have a common occupant: 12+12>23. Their tips cannot be adjacent, so no triangle consists entirely of high edges. If a physical four-cycle consisted of high edges, a common occupant at one vertex would contain the unique square using its two central tips. This is the given cycle by codegree two, so all four edges would be central in that same axis. The ordinary core forbids this. No assertion about longer cycles follows.

**Replay.** Python standard library, C++17 compiler; no graph-generation package, LP solver, or precomputed designs. Place the two linked upstream directories beside this one and run `python3 -IBu verify.py`, or pass `--prior PATH --nine PATH`. Optional `--case n` with n=1,…,12 checks a single finite domain (not the full theorem). The full proof checks the complete scalar domain as well. `--direct` substitutes the slower upstream Gram checker.
