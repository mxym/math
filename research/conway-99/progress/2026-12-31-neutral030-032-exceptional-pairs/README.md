# The exceptional pairs of genuine 018 splits at neutral 030 and 032

Zhang, Yongxian

At station rank 38, a neutral 030 admits at most **nine** unordered splittings into two signed genuine 018s. A neutral 032 admits at most **five**. This holds with ordinary 016 present, with no palette restrictions, and without requiring the owner to be a signed-unit field. At 030 the exceptional pairs form a matching; at 032 they are disjoint unions of cliques of order at most three. These are necessary bounds, not attainability claims.

## Conventions and global consequences

All costs denote squared norms. Count owners up to simultaneous reversal of signs. Write a_j for the number of unordered pairs of genuine unoriented 018 lines with absolute scalar product j. For the physical boxes of four genuine 018 lines write
~~~
G30 = # (20,22,30)      B30 = # (16,26,30)
G32 = # (20,20,32)      B32 = # (16,24,32).
~~~
Each box is counted once, including a box with two axes of cost 20. These are the original 221-coordinate box counts (second index zero). Then
~~~
2 B30 ≤ a_3,     G30 + B30 ≤ 4 a_3,     8 G30 ≤ 20 a_3 + 19 B30;
  B32 ≤ a_2,     G32 + B32 ≤ 2 a_2,     2 G32 ≤  3 a_2 +  3 B32.
~~~
In particular if ordinary 016 is absent the bounds on the numbers of splittings are six and four respectively, and 2 G30 ≤ 5 a_3, 2 G32 ≤ 3 a_2.

For an oriented owner H of cost h write its m splits as H/2 ± p_i. Then p_i is perpendicular to H, with squared length 18−h/4. Distinct splits share no daughter line: the sign of a daughter is fixed by its positive product h/2 with H, and fixes its partner. The two cross-products h/4 ± p_i·p_j are integers at most ten and cannot be nine, by the [genuine 018 angle bounds](../2026-12-31-neutral030-six-splits/). Both transverse axes p_i ± p_j are integral by sums or differences of daughters. Each unordered pair of splits supplies a box, with the two transverse costs determined below. Conversely its unique h-axis recovers this pair. Each absolute-three pair of lines gives exactly one split on an unoriented cost-30 owner by choosing the shorter of their sum and difference. The analogous product for cost 32 is two. Thus the sum of m is a_3 or a_2.

We use two inputs. All neutral integral cost-16 fields are ordinary signed-unit 016s, and the absolute products of distinct such lines belong to [0,1,2,4 only](https://github.com/mxym/math/commit/bce96ee6a79bbb6c0ac0e139ce2a58f793a319e2). Also [the nondegenerate mod-seven reduction](../2026-12-20-rank38-337-seven-common-pair.md) has dimension six and square determinant. Fractions with denominator two are valid there. Since h=30 or 32 is nonzero modulo seven, the Gram of the p_i has rank at most five modulo seven. This is not an upper bound on its real rank.

## Cost 30

The cross-products sum to 15, hence are 7,8 or 5,10. The transverse costs are 20,22 in the first case and 16,26 in the second. Color the latter pair bad. Equivalently 2p_i·p_j is ±1 on good pairs and ±5 on bad pairs, with diagonal 21. If i had two bad neighbors j,k, choose signs so 2p_i·p_j=2p_i·p_k=5. The ordinary 016s p_i−p_j and p_i−p_k have product
~~~
(21−5−5+2p_j·p_k)/2 ∈ {3,5,6,8}.
~~~
None is possible, even allowing coincident or opposite lines. Thus bad pairs form a matching.

We give a short finite test which also works for singular leading blocks. Write b for the matching size. Choose one representative of each bad pair and every singleton to obtain m−b pairwise good splits. There are at most six by the [seven-vector obstruction](../2026-12-31-neutral030-six-splits/), which only needs goodness of the selected pairs. In fact, with six representatives no mate can be added, and with five representatives one cannot add all five mates.

To see both assertions, order k representatives first, putting those with mates first; then append mates in order. Build twice the Gram modulo seven, with zero diagonal. From each new vertex the entry to its earlier mate is ±2 (the residues ±5); all other earlier entries are ±1. Arrange a positive first-row entry, 1 or 2 as appropriate, by reversing that p_i if needed. Keep precisely the leading blocks of rank at most five. At each successive order the numbers of retained matrices are
~~~
k=6, through order  7:  1  1  2  8  64   90    0
k=5, through order 10:  1  1  2  8  64  170  318  248  96  0.
~~~
Every excluded block is a principal submatrix obstruction; no nonsingularity assumption is needed. Hence m≤9. For m=7,8,9 at least m−5 pairs are bad. For g=binom(m,2)−b this gives 8g≤20m+19b, including m≤6 by direct substitution. Also 2b≤m and g+b≤4m. Summation gives the first line of bounds.

## Cost 32

Here p_i²=10. The cross-products are 8,8 or 6,10. Thus p_i·p_j is zero or ±2, giving transverse costs 20,20 or 16,24. Again call the latter pair bad.

At a vertex i with bad neighbors j,k orient p_j,p_k to have product two with p_i. The ordinary 016s p_i−p_j and p_i−p_k have product 6+p_j·p_k. Only four is possible, so p_j·p_k=−2. Thus all neighbors are mutually joined by bad edges, each connected component is complete, and by reversing its chosen central vector we orient the whole component to pairwise product −2. A component of order four or more would give two ordinary 016s p_1+p_2 and p_3+p_4 of product −8, impossible.

The Gram therefore splits into blocks 12I−2J of sizes s≤3. The determinants 12^(s−1)(12−2s) are 3,5,3 modulo seven, all nonzero. Consequently m≤5. At five the perpendicular space has square determinant because 32 is a square modulo seven. Multiplying block determinants leaves just (2,1,1,1) and (3,2), with one and four bad pairs respectively. For m≤4 the component bound gives b≤m and the elementary bound 2g≤3m. The two possible profiles at five both obey b≤m and 2g≤3m+3b. Summing gives the second line, with g+b≤2m.

## Reproduction

Run `python3 -IB verify.py` using only the Python standard library. It enumerates both signed extension trees, checks the component arithmetic and verifies the inequalities on all the indicated integer ranges. No graphs or solver traces are assumed.
