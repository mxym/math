# An empty octad forces 22 native 123s; effective codimension at least 21 without 127 and 226

Zhang, Yongxian

Consider a putative rank-38 SRG(99,14,1,2) with eight distinct original-native Hoffman 22-sets, all meeting pairwise in eight sites and with indicator sum zero modulo two. Call the labels borne by a graph vertex its mark. Then **at least 22 sites have a four-label mark**, hence there are at least 22 genuine native 123 fields. No marker is assumed absent here. If genuine 127 and 226 are both absent then the real span of the genuine 018s has **codimension at least 21** in the 44-dimensional centered negative eigenspace. This is not a lower bound of 21 on the span of the native labels themselves.

## Notation and actual neighbors

Use the [octad population theorem](https://github.com/mxym/math/commit/7b37b027c94b308e53a6388173d49a2573383890) and the [nineteen bound](../2026-12-31-empty-octad-effective-nineteen/). Write a,h,b for the numbers of six-, eight- and four-sites. Thus b=34−3a−6h≥19. The missing pairs of the six-sites form a simple graph on the eight labels; write d_i for its degrees. If B_i denotes the four-sites bearing i, then |B_i|=17−2a+2d_i−3h. At a missing edge ij, |B_i △ B_j|=28−2a−4h. Four-marks are distinct, and complementary four-marks are adjacent by the genuine native 123 assignment at each four-site. Adjacent marks are disjoint since the labels are independent.

Suppose a four-site has a complementary four-site. Let M be its four omitted labels. Each of the four sees this site from exactly four neighbors by Hoffman equality. One neighbor, the complement, contributes once to each label; no other neighbor can have mark of size four or more. Thus there must be six distinct two-site neighbors with labels in M. Their marks, counting repetitions, form a three-regular multigraph on M.

## Why b=19 is impossible

Here a+2h=5, so h=0,1,2. Every missing pair ij has exactly one exceptional four-mark not choosing precisely one of i,j. With e=|B_i∩B_j| equal to zero or one, the size identities give
~~~
                    d_i+d_j=2−h+e.
~~~
At h=2 the endpoints cannot both have positive degrees. At h=0 each nontrivial component is an edge or a two-edge path. Five edges on eight vertices require exactly two such paths and one single edge. At most eight marks are transversal on every edge (two possible alternating assignments per component); at least 19−5=14 must be.

At h=1 the three missing pairs are disjoint and each has e=1. The marks transversal on all three pairs choose one of the two isolated labels as well. There are at least 16 such marks and exactly 16 choices, so every choice occurs. The three other marks each violate exactly one pair, by taking both its endpoints, and take one from each other pair.

Choose three labels L from a single exceptional four-mark, one from each matched pair. Two labels of L already occur together at the eight-site, the one six-site missing the third pair, four transversal sites, and at least one exception. At most one two-site can bear that pair. A label of L and an isolated label also have at most one two-site: there are one eight-site, two six-sites and four transversal sites containing both. Consider the two transversal four-sites omitting L and respectively one of the two isolated labels. Both have complementary neighbors. Each must therefore use all six available label pairs as two-site neighbors, since each pair has capacity at most one. They share the three two-sites on L, contradicting the common-neighbor bound. This proves b≥22, since b≡1 modulo three. The earlier injection gives the stated native 123 count.

## The critical b=22 case

Let k count complementary pairs of four-sites and u=b−2k. If u=2, the two unmatched marks would have the same parity of combined membership at every label: it is |B_i|−k, of parity independent of i. The two marks would be identical or complementary, impossible.

Suppose k=11. Now |B_i|=11 for every label and a+2h=4, giving 2d_i=2−h. Thus h=1 is impossible. If h=0 the four missing pairs form a perfect matching. Each pair has two exceptions since its symmetric difference is 20. A nontransversal four-mark violates at least two pairs, so at most four marks are nontransversal. This requires at least 18 transversals, more than 16.

It remains to exclude h=2,a=0 with all eleven complementary pairs. Think of a complementary pair as a partition into two four-sets. Among the 35 possible partitions join two when one side of each meets in an odd number of labels. This does not depend on sides. Let t_i be the degree of a selected partition within the selected eleven. For two labels r,s, let c_rs count selected partitions putting them together. Then the number of sites marked exactly {r,s} is 6−c_rs, since the two eight-sites and the c_rs four-sites account for the other common sites.

For a four-set M that is one side of partition i, sum 6−c_rs over its six unordered label pairs. The result is 10−t_i: partition i contributes six to the sum of c_rs, each other partition contributes two in a 2:2 split or three in a 3:1 split. Thus t_i≤4, and the four-site omitting M skips precisely 4−t_i of the available two-sites. For two omitted sides M,N of distinct partitions i,j, the total availability within M∩N is therefore at most
~~~
                     2 + (4−t_i) + (4−t_j),
~~~
since each shared two-site not skipped gives a common neighbor. At M itself the required three-regular multigraph has equal multiplicities on opposite pairs (add and subtract its four degree equations). Across the three perfect matchings of M, the sum of the smaller availability in each opposite pair must therefore be at least three.

To enumerate, at least one odd intersection must occur: otherwise the eleven four-sets and their complements would lie in a self-orthogonal binary subspace of length eight, of size at most 16, not 22. Relabel this pair as masks 15 and 23 (choose intersection three). Represent every partition by its side not containing the last label. Try all increasing selections of nine more partitions from the remaining 33, pruning only when some odd-intersection degree exceeds four. There are 23,989 selections. Nonnegative two-site availability leaves 17,010, the common-neighbor inequalities leave 1,104, and the opposite-pair tests leave zero. This argument uses no automorphism of the hypothetical graph.

## Effective dimension

When 127 and 226 are absent the [physical orthogonality and residual Gram bound](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd) give codimension at least
~~~
              8+k+max(ceil(2u/3),ceil(16u/(u+15))).
~~~
At b=22 all k=0,…,9 give at least 21, and k=10,11 were just excluded. At b≥25 use 8+b/2>20. This concludes the proof.

Run `python3 -IB verify.py` with Python 3 and a GNU C++17 compiler. The small missing graphs and full matched enumeration use integer arithmetic only.
