# No empty native octad at rank 38

Zhang, Yongxian

**Theorem.** In a hypothetical SRG(99,14,1,2) of station rank 38 over the field of order seven, there are no eight distinct original-native Hoffman 22-sets such that

* every pair intersects in eight stations, and
* the eight indicator vectors sum to zero over the field of order two.

The term “empty native octad” refers to precisely this combination of properties. The eight sets can be selected from any larger family. No assumption on the presence or absence of other marker types is needed. This does **not** exclude other binary words of length eight or settle rank 38.

## The remaining physical population

Mark each station by the subset of the eight labels containing it. Use the [last-population theorem](../2026-12-31-empty-octad-last-population/) and its dependencies, specifically their physical statements, not the conditional bounds for the span of 018. The station counts at weights 0,2,4,6,8 are respectively 39,36,22,0,2. The 22 weight-four marks are distinct; their induced graph is a matching of complementary marks, with an edge precisely when the marks are complementary. Let k be the number of edges, with 3 ≤ k ≤ 9.

A partition is a four-subset and its complement, with no preferred side. Write P for the k partitions represented on both sides and U for the u=22−2k partitions represented on just one side. All are distinct. For one label there are seven intersections of size eight with other labels. If it occurs at t four-sites, then 56=2·7+3t+(22−2−t). Thus t=11. In U each label occurs in exactly u/2 actual marks.

For a side M put z_M=χ_M−(1/2)·1. Its norm squared is two; the other side negates it. Write J for the all-ones matrix. The same physical projection inequality as in the last-population theorem gives
~~~
 T = (1/4) Σ_P z_M z_Mᵀ + (1/6) Σ_U z_M z_Mᵀ  ≤  I−J/8 .
~~~
A partition contributes **once**, including in P.

## A necessary number of complementary pairs

For labels i,j let L=L_ij be the number of stations marked exactly by this pair. Let D,E count the partitions of P,U separating the two labels. The number of four-sites containing both is c=k−D+(u−E)/2, also the number missing both, by the balanced marginals. Subtracting the two eight-sites from their intersection gives
~~~
 L = 6−c,               2D+E = 10+2L.
~~~
The positive semidefinite matrix Q=48(I−J/8−T) has diagonal k−2. Its ij entry is
~~~
 −6−3k−2u+6D+4E = (k−2)−2(4−4L+D).
~~~
Its two-coordinate principal minor implies 0 ≤ 4−4L+D ≤ k−2. Thus L ≤ 3 since D ≤ 9.

A Hoffman 22-set is independent, and every station outside it sees four of its members (equivalently its centered indicator has eigenvalue −4). Adjacent stations have disjoint marks. At a four-site let M be the **omitted** four labels. For a matched site its paired neighbor covers each label of M once; for an unmatched site there is no four-site neighbor. No eight-site neighbor is possible. The two-site neighbors therefore give a regular multigraph on M of degree three or four respectively, one edge per distinct physical two-site. Thus the number of edges between all four-sites and all two-sites is
~~~
 6·2k + 8u = 176−4k.
~~~

A group of L two-sites on the same label pair has only c=6−L eligible four-sites. Its edge count to these is zero for L=0 and at most 5,6,7 for L=1,2,3 respectively. For L=2 use that the union of the two neighborhoods has size at most four and their intersection at most two. For L=3, eight edges in a 3 by 3 array would give two full rows with three common neighbors. Let N₀ count label pairs of zero multiplicity. Summing 4+L over the positive pairs gives
~~~
 176−4k ≤ 4(28−N₀)+36,             hence k ≥ 7+N₀.
~~~
Only k=7,8,9 remain.

## Two different degree tests on partitions

Two partitions are odd neighbors when their sides meet in odd size; this does not depend on the chosen sides. At a partition write a,b for its numbers of odd neighbors in P,U. For distinct partitions, the squared dot product of their z-vectors is one for odd neighbors and zero otherwise.

* For a member of P, evaluate T on its z-vector. The self term contributes one, so 1+a/4+b/6 ≤ 2, or **3a+2b ≤ 12**.
* For a member of U use the omitted side M at its unique station. The number of available two-sites is
~~~
  Σ_{ij⊂M} L_ij = 36 − Σ_{actual four-marks Y} binom(|M∩Y|,2).
~~~
  Each partition of P contributes two to the subtracted sum, or three on an odd intersection. For U put r_Y=|M∩Y|. The balanced marginals give Σ r_Y=2u. Exactly one r_Y is zero (the mark opposite M), none is four, and the sum of (r_Y−2)² is 4+b. Therefore the U contribution is u+2+b/2. The supply is 12−a−b/2 and must be at least eight. This gives **2a+b ≤ 8**.

For any required regular multigraph on M={i,j,l,m}, equality of degrees forces opposite edge multiplicities to be equal. In particular
~~~
 min(L_ij,L_lm)+min(L_il,L_jm)+min(L_im,L_jl) ≥ required degree.
~~~
Apply this at degree three on **both** sides of every P and at degree four on **at least one** side of every U. This relaxation never commits to an arbitrary orientation of U.

Finally write S(X)=Σ_{ij⊂X} L_ij. For two different actual omitted sides X,Y from the paired sites, their pools of eligible physical two-sites intersect in exactly S(X∩Y) stations. The two sites can skip only S(X)−6 and S(Y)−6 candidates respectively. They cannot have more than two common neighbors, so
~~~
 S(X∩Y) ≤ 2 + (S(X)−6) + (S(Y)−6).
~~~
This last inequality alone kills all remaining candidates, without using any unmatched orientation.

## Reproducible finite check

Run with a C++17 compiler supporting the usual population count and trailing-zero builtins (GCC or Clang):
~~~
 c++ -O3 -std=c++17 verify.cpp -o verify && ./verify
~~~

The 35 partitions are numbered in increasing order of the four-bit side mask omitting the eighth label (bits 0 through 7, least significant first). Since U is nonempty, relabel to put partition 15 (mask 15, index zero) in U. List all increasing choices of the other u−1 partitions. The XOR of the representative masks is zero: the actual oriented marks have equal coverage and hence XOR constant across the labels, complementing any sides preserves constancy, and the representatives omit label eight. Reduce only U by its least integer bitset under the 1,152 permutations preserving the first partition up to complement. Require some balanced orientation of U, fixing one side by simultaneous complementation for this existence test only.

For each retained U choose every k-subset P of the unused partitions in increasing order. Prune only on the two monotone odd-neighbor inequalities, including the immediate b ≤ 6 for a proposed P member. At each leaf recompute the degree bounds, pair multiplicities, two-coordinate inequalities and zero-count bound. Check the regular multigraph tests and then the paired common-neighbor bound. Counting is exhaustive; there is no resource cutoff or floating-point test.

| k | U with fixed partition and XOR | reduced balanced U | P leaves | pair tests | both P sides | U side test | no conflict |
|---|---:|---:|---:|---:|---:|---:|---:|
| 7 | 83,808 | 101 | 10 | 10 | 10 | 0 | 0 |
| 8 | 4,368 | 7 | 5 | 5 | 2 | 2 | 0 |
| 9 | 96 | 1 | 18 | 18 | 2 | 2 | 0 |

The last four (P,U) bitsets are (10247766016,6801), (17936482304,6801), (3098689536,549), (5175001088,549), with 2,2,8,8 conflicting pairs respectively. These are outputs, not inputs to the enumeration. In particular the zero in the last column excludes every possible empty native octad.
