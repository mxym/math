# Two-edge 343 census with all genuine 226 present or absent

Zhang, Yongxian

In this note an actual 127 is a positive-charge signed-unit field with charge 1 and squared norm 27. Write A_i for the number with exactly i edges in its eight positive sites (0 ≤ i ≤ 3), A for their total and E for their edge total. For actual charge-two 226 fields, write G for their number, C for the sum of c (the number of common negative neighbors of their positive pair), and M for the sum of m (the number of negative mate pairs internal to **one** exclusive positive-root neighborhood, equal at the two hubs). N is the number of **unoriented** 018 axes. For positive-charge **raw** 343 fields H count an edge only if both endpoint values equal **+1**, not +2. Let B_i count these fields with exactly i such edges.

For every rank and palette, B_i=0 for i>2, and the exact census is
~~~
P = A_2 + 3 A_3 + 2M + C − 2G,
B_2 = P + 36N.
~~~
Here P counts the raw fields whose nonisolated +1 vertices form an induced 2K2; negative values of the correction alone are allowed. This removes the no-226 hypothesis in the [previous census](https://github.com/mxym/math/commit/ff7fca5456fd287861a2a64e52a7ff0de64f4e50), rather than treating all raw 127s as genuine. In original rank-38 coordinates,
~~~
2P + 72N ≤ 693·344 (a558 − a3729),    4P ≤ 49896·344 a1841,
C = 8316·344 a2857,    M = 693·172 a3808 − C.
~~~
For linear inequalities using only original coordinates, replace A_2+3A_3 by any of 0, E−A or 2E−3A (the integer tangents to binom(i,2)). Use the [genuine, not raw, E reconstruction](../2026-12-29-genuine127-three-matching/README.md). These are necessary count constraints, not nonexistence of a complete support.

**343 classification at +1.** Put D_X=∑_{x∈X}(3I−Adj)e_x. A 343 field satisfies ∑H(H+1)=10. A positive double consumes 6, so leaves at most two positive singles, hence cannot contribute to B_2. With at least three singles, only +1,0,−1,−2 can occur, with p=5−m' singles for m'=0,1,2 doubles. The previous 343 proof's common-neighbor estimate applies without using absence of any shell once these coordinates are fixed: if the positive graph has e edges and w wedges, p=5 gives 3e+w≤8; at p=4, writing a for the number of positive neighbors of the one double, 3e+w≤7+2a−binom(a,2)≤10. A positive triangle is impossible since subtracting its three columns gives a nonzero neutral norm 4. At p=4 three triangle-free edges already give at least two wedges; p=3 is immediate. Thus e≤2, and the two-edge types are exclusively a path or a matching.

**The raw matching inverse.** There is a bijection from all raw 127s Y equipped with an induced 2K2 of four +1 vertices X to the raw matching 343s H above. Set H=D_X−Y. Its charge is three and its squared norm 88+27−2·36=43; it equals +1 throughout X. Those two edges are all its positive-single edges by the preceding classification. Conversely the four nonisolated +1 vertices recover X, and Y=D_X−H is integral, charge one, norm 88+43−2·52=27, equals +1 on X, and has that marked induced 2K2. This inverse is **raw** and needs no assertion that Y is unit.

For a unit 127, a positive induced P3 gives an actual 226 with positives the two endpoints, via the three path columns minus Y. Its center is zero in the 226, its other common neighbor negative (the image is unit, and that station sees both ends and not the center). The [converse switch](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md) at the unique common zero of each c=1 field recovers the marked P3. Write n_c for the number of 226s of subtype c. There cannot be both a positive P3 and another edge in a true 127: e=3 forces a matching. Therefore genuine Y contribute A_2+3A_3−n_1 marked matchings.

The nonunit 127 census is the [single-site classification](../2026-12-29-genuine127-three-matching/README.md). Positive triple or worse is impossible; with a positive double the other five positive singles are independent. Each remaining nonunit 127 is uniquely b−d_p, for the marked positive p of a true 226 b, giving two such fields per b. If q is its other positive, the +1 singles are q and the six former zero neighbors of p. On these seven vertices, q is joined exactly to the 2−c common zeros, each mated to a **negative** neighbor at p. The remaining edges are a disjoint matching of c+m−1 pairs among the other former zero sites. All five physical subtypes are (0,1),(1,0),(1,1),(2,0),(2,1). Exactly in the last m=1 cases with c=1,2 is there a marked induced 2K2, one per choice of p. This contributes 2(M−n_0); the total correction is 2M−(2n_0+n_1)=2M+C−2G. This distinguishes a count over actual marked fields from a count of abstract shapes.

**Paths, caps and prices.** Any +1 path in a raw 343 is recovered from a true 018 with signs (+1,0,+1) on the path, by subtracting H from its three columns. Conversely each such marked 018 produces a raw 343 and one path. Each oriented 018 gives 2 binom(9,2)−9 binom(4,2)=18 choices, so the number of path fields is 36N, with no 226 correction. The cap of either edge sees exactly two of the path sites (the middle neighborhood is a matching). Its value in the image is at most −2+1=−1.

For the raw matching images a cap sees at least two members of X. For genuine Y its value in H is therefore ≤−1. For a nonunit contributing Y the only potential exception is its unique negative double, the marked hub p of b. In the (1,1) case p sees three vertices of X (both ends of the zero mate pair and the common-zero neighbor of q); in (2,1) it sees all four. It therefore still has negative value in H. This proves the cap inequality using the total raw (++) edge stock minus its (++0) triangle stock. Every matching on X also contributes at least four one-edge positive triples to the (T1,+++) stock. The two necessary inequalities are independent upper payments, not a claim that their right sides can be added. All original rows are regenerated exactly from the pinned rank-38 archive.

Run `python3 -IB verify.py` from a full repository checkout, or pass the original six-type `replay.tar.gz` as its one argument. No optimizer is required.
