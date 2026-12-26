# +230: physical five-source square pencils bound the one-edge 024 differences

Zhang, Yongxian

On the rank-38 fourth exact-eight +230 face, let D be the number of unoriented true 016 lines, g the naturally oriented true 121 count, and q1 the number of actual shared-square angle-four source pairs with one internal edge in each shore of their 024 difference. We prove
     
    q1 <= min(30 D, 20 D + 4158) <= 12818,
    g >= 2098.

This is a whole-face necessary condition, not exclusion. The earlier whole-face g minimum was 2070. The new bound strengthens to 2098; its conditional upper-stock tradeoffs and other branches should not be identified with this conclusion.

## A square has only forty singly attached seats

Let Q be a literal alternating four-cycle. Orient each 016 using it with the same positive and negative diagonals. In the graph, the two opposite vertices have already used their full quota of two common neighbors within Q. Any outside vertex adjacent to two Q sites therefore meets an adjacent pair, and these four pairs have four distinct outer triangle caps. Counting the 4(14-2) external adjacency incidences gives exactly 40 one-neighbor seats. In a 016 deck each of the four Q vertices has two opposite-sign private neighbors (four total negative or positive neighbors, two in Q). Thus each source occupies eight such seats, with the sign determined by the root. Two distinct sources at the same square have only their four Q agreements: each common sign cell has size <=2 at the possible signed products 0,1,2,4; for 0 and 1 shared squares were already excluded, at 2 and 4 the square exhausts both cells. The angle spectrum on this face is only 0,1,2,4 by [the eight-support theorem](https://github.com/mxym/math/commit/2fa8e0fe167ac22bffd9a4dc53928810f51823a8). The eight seats are consequently disjoint across sources. There can be at most five such lines on Q.

In each 016 there are also two private positive and two private negative dark stations, anticomplete to Q. For any two sources on Q either the ordinary signed angle is 4 with no disagreement stations, or 2 with exactly two disagreements, one of each sign, both dark. In all cases no dark station can be used by more than two sources: two uses of the same sign would make a fifth agreement. These facts also show a given pair cannot be charged to two different squares.

Suppose the pencil has five sources f_i. Their eight-seat sets saturate the forty seats. Write s=1_{Q+}-1_{Q-}, d=3I-A, Z=sum_i f_i - d s. At Q both summands equal 5s; at a singly attached point d s equals the private sign of its unique source; d s vanishes at every other point. The remaining dark sites are thus either singly owned, carrying that sign in Z, or doubly owned and cancelled. Let t count the pencil's angle-two pairs. There are exactly 2t doubly owned sites, so Z is an ordinary neutral signed-unit field of norm 20-4t. A nonzero neutral field has square at least 14; Z can vanish only if t=5. Therefore t=0,1,5. A normalized 016 deck is the [unique classified bipartite 16-site graph](https://github.com/mxym/math/commit/627e3543f39e7630d2c93a9ab7dd6c4420c6aadd), whose eight row masks are reproduced by verify_five.py. Checking each of its twenty four-cycles, its two dark sites per shore induce either a perfect matching (12 cycles) or a path of length three (8 cycles).

When t=0, Z has norm 20; its shores are independent here because an edge pq on a shore would give charge-two norm 28 via d_p+d_q-Z, while charge-two norm 28 is always genuine 228 by [the station-shift proof](https://github.com/mxym/math/commit/1f3afbe584908fc5f84e2191c09770fc3b5ebb56). Thus Z has 40 cross-shore edges by AZ=-4Z. At most 15 lie inside single source dark groups. For two different groups all dark opposite-sign edges charge to the same-shore edges of their genuine 024 difference: at most e in each direction, e either 1 or 2. If m pairs have e=1 amongst ten, their total capacity is 40-2m, so 25<=40-2m and m<=7. When t=5 only five of the ten pairs even have angle four.

When t=1 the single angle-two pair accounts for exactly two dark stations of opposite signs which cancel. Both of those sources retain exactly one positive and one negative dark station apiece, while the other three retain two of each. Hence Z is a true 016; in its two shores of size eight, partition the vertices into groups of sizes (1,1,2,2,2). Group indices are shared between the shores, not permuted independently. The three two-by-two internal blocks are literally the dark blocks of the three unaffected 016 sources, thus must be perfect matchings or three-edge paths. Between any two different groups except the two singletons, both directions have at most e<=2 Z-edges, since one direction lies in either same-sign shore of their 024 difference. If one direction has two edges this pair must have e=2. To check the exact finite question, enumerate all 5040 labelled partitions on each shore. Simultaneously rename the two singleton groups and the three double groups using the positive shore's increasing first labels; the negative shore remains wholly unrestricted. There are 420 times 5040=2116800 choices after this harmless relabeling, no graph automorphisms and no optional restrictions. The 60776 compatible partitions have the following numbers of necessarily two-edge pairs among the nine possible:

| necessarily e=2 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| partitions |520|6920|16272|20356|12856|3380|456|16|

In particular at most seven pairs can have e=1. This is a bound over every compatible actual five-source pencil, not a claim each listed partition extends.

## From pencils to the graph

A square of occupancy m<=4 has at most binom(m,2)<=3m/2 one-edge pairs. At m=5 there are at most 7=(3m-1)/2. Write n5 for the number of five-source squares. The D sources each contain 20 squares (checked directly in the canonical deck), and the whole graph has 2079 squares. Hence q1 <=30D-n5/2. Moreover 20D<=4*2079+n5, which gives q1<=20D+4158 even when the latter is the weaker of the two bounds. The known D<=433 implies q1<=12818. Combined with the [previous actual tradeoff](https://github.com/mxym/math/commit/e4f95fa0eaa4178a6ac9a8e6bb86445bc50dbd72), this already gives g>=2092.

The stronger original-coordinate price uses q1<=20D+4158 in the same physical row before optimizing: 2E123+21G014+E024/2-140D+45738 is nonnegative. The exact 221-coordinate proof yields g >= 1286766140036575383677513182569454369235866183864968691743 / 613467285058713081929950803114285598022429795506593202, which rounds up to 2098. The stronger row q1<=30D was allowed but is unnecessary in this certificate.

## Replay

    python3 -IBu verify_five.py
    python3 -IBu verify.py SOURCE_ZIP PINNED_BASE_PY PINNED_REPLAY_TAR_GZ PINNED_JOINT_B64

The four source arguments are identical to [the previous whole-face proof](https://github.com/mxym/math/commit/f10faed62283369ace2f059e252dc5b7dc97808e). Only Python's standard library and integer/rational arithmetic are used.