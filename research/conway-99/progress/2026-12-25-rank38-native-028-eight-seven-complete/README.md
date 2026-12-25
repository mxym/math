# Complete exclusion of the native (eight, seven) minimum-crossing 028 corner

Zhang, Yongxian

On the rank-38 seven-family face 016,020,121,125,127,226,337, consider a true originally native 028 used for a co-positive 337 exchange, with four edges in each sign shore. Suppose one shore has eight isolated stations and the other seven. Then **there are at least eight edges between the two sets of isolates**: the former threshold seven is impossible, whether or not a nonstation native 123 exists. This concerns the whole graph and not one root pair. It does not exclude nonnative 028s, eight or more crossings, all four-edge 028s, or rank 38.

The proof combines two physical reductions already established and a small exact integer certificate for all 88 footprint types. The data and checker contain no solver call, graph lists, random samples or numerical threshold tests. The greater-than-seven claim for native fields is stronger than the earlier reflection packing bound; we do not infer the existence of any axis at eight.

## The real 123, its roots, and the three locations

Orient f=1_S−1_T, where the eight S-isolates form X and the seven T-isolates form Y. Suppose E=e(X,Y)=7. Write D=3I−A and z=D(1_X−1_Y)−4f. By the [odd-cut/isolate transfer and station exclusion](https://github.com/mxym/math/commit/b3eba2ff2c5900cf509a6a367ddc71546a8833ce) this is a nonstation native signed-unit 123 of mass −11 and z·f=−7. If there is no such 123, this already closes the case. In the other branch z has six independent positive sites H and seventeen negative sites. In particular (A+4I)z=−2·1. Every positive has six negative neighbors, and each negative has two positive neighbors plus its number of negative neighbors. The total of these last numbers is 6·6−2·17=2, so exactly one edge lies among the negatives. There are at most four positive neighbors at any zero site: the fifteen pairs of independent positives have a total of 30 common points counted with multiplicity. On negative sites they already use 15 binom(2,2)+2 binom(3,2)=21. Five positive neighbors of any zero would require ten of the remaining nine pairs.

The [four-shape theorem](https://github.com/mxym/math/commit/785f0c9e02391ab2ad8f50b850730a2b52b392f7) and [P4 exclusion without true 026](https://github.com/mxym/math/commit/2909e416f609e28a9d1df6af9147060db8a46b10) show that the six S-nonisolates are two disjoint three-point paths, and the seven T-nonisolates are one three-point path and two isolated edges. From the [native 123 reflection](https://github.com/mxym/math/commit/5c28b9f07410a37ba7ba59740e981e95f337d671), H meets S in zero or one point; in the latter case its unique point p is adjacent to all z-negatives on T, and all its own-shore neighbors have z negative.

On the four parts X, S outside X, Y, T outside Y the z-values are respectively

    d_Y−1,    d_Y−4,    1−d_X,    4−d_X.

The z-sums on them are respectively −1, −3, 0, +3. Each isolate has four opposite-shore neighbors; this gives the last three sums from E=7, and directly the first. On any of the remaining 71 sites, z=d_Y−d_X. Let k=|H∩T|. The last sum gives k≥3. The independence number of the seven T-nonisolates is four. If k≥5, there is a positive T-isolate, and since the Y-sum is zero, a negative T-isolate as well. This negative has no T neighbor but requires at least two H neighbors, more than the 6−k≤1 points outside T. Thus **k=3 or 4** in all three S-location classes, including the two hit classes.

Write eta for the number of negative T-nonisolates; there must be 3+eta positives there, so eta is 0 or 1. The counts of positive and negative T-isolates are both B=k−3−eta. The three S-location classes are:
- no hit: zero positive S-sites, with one negative on X and three on the two paths;
- isolate hit: one positive on X, with two negatives on X and three on the paths;
- path hit: one positive on a path, with one negative on X and four on the paths.

## Exact mother footprints and local columns

The checker explicitly marks signs in every way on the six and seven labeled nonisolates with the above counts. It rejects a positive-positive edge, more than one negative-negative edge, or the proved path-hit neighbor violation. Permutation of the isolates within each of their signs is immaterial at this stage. For every station on S or T retain its shore, z-value, sorted list of z-values of its own-shore neighbors, and the required number of its neighbors that lie in the opposite isolate set. The four displayed formulas give that last number exactly. Identify footprints with identical multisets of these source types: the following necessary model depends on nothing else about the labels. In particular multiple underlying labeled arrangements producing one row get the same certificate, not just an example checked on their behalf.

For neighbor targets partition the graph into cells by shore S, T or exterior, isolate status on the two shores, and z-value. Their sizes n_i are determined; outside there are the remaining totals among 6 positives, 17 negatives, 76 zeros. For each required source type enumerate all nonnegative vectors t=(t_i) of neighbor counts in these cells, subject to the following necessary constraints only.

1. Total degree is fourteen; a cell contributes at most its size minus one when it contains the source. A shore vertex of own degree h has h+4 opposite neighbors. An exterior vertex has equal S and T heights h=0 through 7. On a shore the own neighbors have the already assigned signs and none is an own-shore isolate. Split the opposite height according to the exact required opposite-isolate count.
2. An S-isolate cannot meet a z-positive T-isolate (such a T-isolate has zero X-neighbors). A T-isolate cannot meet a z-negative S-isolate (this S-isolate has zero Y-neighbors). On the exterior impose d_Y−d_X=z.
3. The total positive-neighbor count minus the negative-neighbor count is −4z−2. Impose independence of H, at most one negative neighbor at a negative, and the four-positive limit at a zero. If the unique negative edge is already consumed in a known shore, all negative vertices have exactly the number of negative neighbors already indicated in their own shore (zero for exterior vertices).
4. For a hit there is a unique positive S-site. Its T-negative count must equal k−3, the total negative population on T. Conversely every T-negative neighbor list must include that unique positive site.

The profiles are tested at all vertices (including the 71-site complement); permitting all neighbor arrangements with the given counts is a relaxation. No fixed entry in a profile is an assumption about missing graph data.

## The integer contradiction

Hypothetically each profile has a nonnegative multiplicity. For each source type their multiplicities sum to its population. If C_i and C_j are target cells, the number of directed adjacencies from i to j equals the reverse. Finally, A²=12I−A+2J gives for every i≤j

    Σ_v t_i(v)t_j(v) + Σ_{v in C_i} t_j(v) = 2 n_i n_j + 12 n_i [i=j].

For each footprint either a positive-population source type has no profile, or the included integer row prices y satisfy y·col≥0 on **every** profile column while y·required<0. This contradicts even real nonnegative multiplicities. The replay reconstructs every source type and possible column from first principles and uses integers only.

| k | location of H on S | complete footprint types | empty required type | enumerated columns |
|---:|---|---:|---:|---:|
|3|none|12|0|12,493|
|3|isolate|12|0|21,010|
|3|path|9|0|9,297|
|4|none|20|0|41,003|
|4|isolate|20|2|65,292|
|4|path|15|5|26,937|
| |total|88|7|176,032|

Columns on the empty-source footprints are also counted in the last column. There are 81 strict integer duals. Run `python3 -B verify.py` in this directory (Python standard library). The manuscript does not require trusting the numerical search that originally found the row prices.
