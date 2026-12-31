# At most thirteen genuine 018 splits per 026, allowing ordinary 016

Zhang, Yongxian

**Theorem.** In a hypothetical Conway graph of station rank 38 fix an oriented neutral integral field h of squared norm 26. Write its distinct unordered decompositions into signed genuine 018 fields as h/2 ± p_i. There are at most **13**, with no missing-marker assumptions. A nonunit h admits none by the [angle-five theorem](https://github.com/mxym/math/commit/57fc6cf06ec17515ad3cf1c3b2c071cc56e03244). For a unit h let e count internal edges on one thirteen-site shore. For e=0,1,2,3,4 the respective bounds are **13,13,13,12,2**. These are upper bounds, not constructions.

Let a₅ count unordered genuine 018 line pairs at absolute product five, T the number of unoriented genuine 026, and B,Y,V the physical box counts (16,26,30), (22,24,26), (20,26,26) respectively. By [the box correspondence](../2026-12-24-rank38-thirteen-physical-boxes/), in the full rank-38 inventory
~~~
 B ≤ a₅,       a₅ ≤ 13 T,       2B + 2Y + 4V ≤ 12 a₅ .
~~~
The last two statements sum n and n(n−1) over owners with n splits, each owner oriented once. A box with two axes of norm 26 contributes to both. This does not require the two transverse axes of a split pair to be signed-unit.

## 1. Red pairs cannot outnumber the splits

Use **any subset** of n splits. We have p_i²=23/2 and p_i perpendicular to h. Two distinct splits have no common daughter line (the sign of a daughter is determined by its product 13 with h). The daughter cross-products are integers 13/2 ± p_i·p_j, of sum 13, at most ten and [never nine](../2026-12-24-018-A2-twelve-edge-excluded/). Thus d_ij=2p_i·p_j lies in ±1, ±3, ±7. Join i,j by a red edge for absolute value seven; equivalently their transverse axes have costs 16 and 30. These axes are integral as sums or differences of daughters. The red edges are exactly the B incidences at h. All integral cost-16 axes are signed-unit, and [different such lines have absolute product only 0,1,2 or 4](https://github.com/mxym/math/commit/bce96ee6a79bbb6c0ac0e139ce2a58f793a319e2).

At vertex i orient its red neighbors j with d_ij=7. For two neighbors j,k the two ordinary 016s p_i−p_j and p_i−p_k have product (9+d_jk)/2. Hence d_jk must be −7 or −1 (even allowing equality up to sign). If d_jk=−7 then p_j+p_k is an ordinary 016. For a third neighbor l its product with p_i−p_l is (14−d_jl−d_kl)/2, one of 8,11,14, all impossible. Thus every red triangle is an isolated component. With at least three neighbors, all their mutual d values in this orientation are −1.

In the [mod-seven reduction](../2026-12-20-rank38-337-seven-common-pair.md), twice the scalar product has square determinant in dimension six. Half-integral p_i are legitimate since 2 is invertible. Four neighbors would give a six-vector Gram on h, the center and the four neighbors, reducing to blocks 52, 23 and 3I−J. Its determinant is 6 modulo seven, nonsquare. Degrees are at most three.

A degree-three center cannot have an arm extending one step further. In a red path i,j,k,l on four different vertices, orient successively at +7. Then d_ik=d_jl=−1 since triangles are isolated. The ordinary 016s p_i−p_j and p_k−p_l have product (−9−d_il)/2, leaving d_il=−7 or −1. The former is impossible since reorienting l at i gives d between j and the reoriented l equal to +1. Thus d_il=−1. In particular there are no four-cycles. For a degree-three center, its three neighbors and an extension at the first neighbor, the matrix of twice the form, in that order, is therefore
~~~
 23   7   7   7  −1
  7  23  −1  −1   7
  7  −1  23  −1  −1
  7  −1  −1  23  −1
 −1   7  −1  −1  23 .
~~~
Adjoining the orthogonal h gives determinant 5 modulo seven, also nonsquare. The component of a degree-three vertex is an isolated three-leaf star. Every other component has maximum degree at most two. In particular the red edge count b is at most n.

## 2. Paying for overlap of the private sites

Use the [five-private-site and height identities](../2026-12-29-026-compatible-split-height-budget/). Each split has five private sites outside the 26-site support of h. On these p_i has entries ±1, with two of one sign and three of the other. Orient it to have two positives there. On h each daughter owns one part of each shore. Define U_i,V_i on the positive and negative shore respectively to be +1 for ownership by h/2+p_i and −1 for ownership by h/2−p_i. Their sums are +1 and −1. At an exterior vertex x let j(x) be its number of neighbors on either shore, equal on the two. On the 73 exterior points,
~~~
 Σ j = 130−4e,     Σ binom(j,2) ≤ 78−9e,       0 ≤ j ≤ 7.
~~~
Within a private pool j is four minus the internal degree in that pool. This subgraph of the bipartite 2-by-3 graph is not complete by the common-neighbor bound, hence has at most five edges and at least one vertex with j≥3.

At a nonred pair both transverse axes have cost at most 26. Those of cost 20,22,24 are unit by a station shift; a cost-26 one is unit by the angle-five theorem. Therefore the two private pools cannot intersect. At a red pair reorient temporarily so d_ij=7. On each shared site the signs agree since p_i−p_j is unit. No site occurs in three pools: orient all three positively there, forcing three mutual +7 products, impossible by Section 1.

Write k for the overlap size of a red pair. Each shared site is a double of the neutral cost-30 field p_i+p_j in the temporary orientation. Two doubles of one sign, after reversing both fields if necessary, would allow subtraction of their two station columns. This gives charge two up to sign and squared norm 30+46+4−56=24 at a nonedge or 10 at an edge. Both are impossible by the [cost-24 obstruction and mass bound](https://github.com/mxym/math/commit/b3473df27d5fa911ff15e51291e3d7a51465dfe9); this calculation does not forbid cost 22. Thus k≤2. The total K of twice-used sites is exactly the sum of the k over red pairs. In particular K≤2n.

Summing (j−1)(j−2)/2 gives at most 21−5e. Each pool uses at least one site of height at least three, and a site is used at most twice. Hence e≤4 and n≤2(21−5e), settling e=3,4.

## 3. Energy for fourteen hypothetical splits

For e≤2 it suffices to test n=14 by heredity. Let J be the sum of j over all pool occurrences and H the sum over the K twice-used sites, counting each such site once. Then J is even and 10n≤J≤20n, since J=20n−2L for the total L of internal edges of the selected private pools, counted with multiplicity. Also K≤H≤4K. Groups of sites used twice, once and never have respective (size, height sum)
~~~
 (K,H),    (5n−2K,J−2H),    (73−5n+K,130−4e−J+H).
~~~
In each group minimize the sum of binomial heights by taking two adjacent integer heights bracketing the mean. The three minima must sum to at most 78−9e.

Let M=UᵀV and C=Σ M_xy². For any two distinct splits write z=U_i·U_j, w=V_i·V_j. Both belong to {−11,−7,−3,1,5,9,13} because each binary shore ownership has the same size in all rows. At a nonred pair |z+w| is 2 or 6; at a red pair it is 14−4k since the private contributions to p_i·p_j have the same sign as d_ij. Maximizing 3zw+z+w gives 21 on nonred pairs and 149,85,21 on red pairs with k=0,1,2. For ordered pairs, the off-diagonal sum of z+w is at least −26n because both full sums are nonnegative. Consequently
~~~
 3 C ≤ 3·169n + 21 n(n−1) + 26n + 256b − 128K
     ≤ 3·169n + 21 n(n−1) + 282n − 128K.
~~~
This uses the row-Gram identity C=Σ_ij (U_i·U_j)(V_i·V_j).

Let A be the actual 13-by-13 cross-edge indicator of the two shores. It has E=52+2e ones. By counting the two daughters' 72 cross-edges per split (subtract twice the private edges and twice the private heights), the sum of M on A is S=(12−2e)n+4L=(52−2e)n−2J. Its sum off A is −n−S. The entries of M belong to D={−14,−12,…,14}. Taking the two nearest allowed values bracketing the mean on each part gives a first lower bound for C.

## 4. A two-edge refinement on opposite shores

If e=1 or 2, choose one internal edge on each shore. The corresponding two rows of M are opposites since their endpoints cannot be in the same daughter; likewise for the two columns. The two row degrees in A sum to u, the column degrees sum to v. Each endpoint has cross degree four plus its internal degree, so u,v are both 10 for e=1 and each is 10 or 11 for e=2. Exchanging shores only transposes M. The central 2-by-2 square contains s=0,1 or 2 cross edges: three would give a cross edge with two common neighbors.

For integers a,b' weight the entries on A by a and those off A by b'. Put c(d,t)=min over x in D of d x²−t x. A starting lower bound is
~~~
 C ≥ a S + b'(−n−S) + E c(1,a) + (169−E)c(1,b').
~~~
On each of the eleven two-entry strips of the chosen rows outside the central square the entries have form x,−x. With r=0,1,2 edges its contribution in place of the two separate minima is c(2,0), c(2,a−b'), c(2,0), respectively. Account for every possible count i of two-edge strips: the other two counts are 11−(u−s)+i and u−s−2i. Repeat on the eleven disjoint column strips using v. On the central square the entries are a checkerboard of x and −x; the absolute coefficient of x is at most s|a−b'|. Thus c(4,s(a−b')) is a valid lower bound there, by symmetry and monotonicity in the absolute coefficient. Minimize over the possible s and strip counts. The verifier uses just eight consecutive integer weights near twice each part's mean. Each choice gives a rigorous bound; no optimality is assumed.

For each J the smallest K passing the height test gives the largest energy allowance. Over all such J the minimum gap between our lower bound and the floored upper bound is:
~~~
(e,u,v)       (0,−,−)  (1,10,10)  (2,10,10)  (2,10,11)  (2,11,11)
gap             363       320          27          19          11
~~~
All gaps are strictly positive. Run `python3 -IB verify.py` (standard library) for the two determinant obstructions, the scalar maxima and the complete integer gap calculation. No numerical optimizer or stored table is needed.
