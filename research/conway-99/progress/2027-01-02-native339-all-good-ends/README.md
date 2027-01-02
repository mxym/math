# Good ends of all partial blocks: fifteen five-mates on nine receipts

Zhang, Yongxian

Use the hypotheses of [the two-middle theorem](../2027-01-02-native339-two-middle-triangles/): station 7-rank 38, no ordinary 016 or genuine 026, 121, 230, no original genuine 123 and no original Hoffman set. A five-mate is an unordered reciprocal pair with five matched groups. We count actual five-mates, not presentations. A weak receipt is an independent-positive genuine original 339 with exactly one missing positive pair; a strong receipt has at least two.

**Result.** If the stock Q of negative-double original 339s is zero, fix any n≤9 eligible high receipts with **at most one strong**. There are at most **15** five-mates whose partial-block endpoints all belong to this set. The selected set need not be the whole high population. This sharpens the [nine-weak bound of 18](../2027-01-02-native339-zero-mark-windows/) and also treats a possible strong vertex. The geometric argument below applies to good ends of nonsingleton frames, without assuming that their mirrors obey the singleton-only mark test.

## Geometry at a good end (no restriction on Q)

Number the rim groups 0,…,5 with group 0 broken. In a partial good-good block i,j, call the incidence at i good if the opposite group i+3 modulo six is unbroken. Let Z be its weak receipt, Y the receipt at j, A the triangle at i, T the triangle at j and T′ the triangle opposite i. By the [five-matched fork](../2027-01-02-native339-five-matched-fork/) the positive of Z on T (the unmatched tip) and its positive on T′ (the opposite rim root) are its missing pair. On each of T and T′ the other two values are zero. These triangles are fixed, up to exchange, across all good incidences of Z: at either positive there is at most one edge among the four zero neighbors. Indeed one of the four is a common zero with the third positive of Z, and is already matched to that positive in the positive-single matching after shifting the root. The other three span at most one edge. This step is exactly the [weak-center argument](../2027-01-02-native339-five-single-stars/) and does not require uniqueness of the partial block in the frame.

A is disjoint from the anticomplete T,T′ and has two edges to each, one matching to each. The three contact signatures at A are (1,1),(1,0),(0,1). Also Z vanishes on A; Y vanishes on T and is −1 on T′. These facts follow from the adjacent partial and opposite perfect blocks, and the driver checks them at all 975 good ends of the 313 retained boards, including the 880 good ends outside the singleton boards. The literal relation is Y=D_A+D_T−Z with D_C=(3I−Adj)1_C.

For clarity, the following uses only these local data from the [mirror](../2027-01-02-native339-weak-star-mirrors/) and [two-middle](../2027-01-02-native339-two-middle-triangles/) proofs. Use centered vectors z=(Z+1/3)/√7 etc., so their product is (ordinary product−11)/7. Each has square 4. Two different neighbors in the same orientation have product 1: projection onto z and (D_T−D_T′)/√7 gives the lower bound 0 by integrality, distinct literals give the upper bound 1, and the value zero is impossible by the four-term integer vector of square 14 and product 14 with Z in the mirror proof. For opposite orientations, the difference of middle literals is perpendicular to D_T−D_T′. The product is 1 for identical middles, −2 otherwise (the literal bound gives at most −2 and the joint mass −66 gives at least −2 by integrality). Thus distinct middle triangles are disjoint and anticomplete. Three of them would give the integer vector
~~~
1 + D_A₁ + D_A₂ + D_A₃ + 2D_T + 2D_T′ − 3Z
~~~
with square 39, sum −33 and four entries at most −2, impossible by the same two-middle argument. Its fourth such site is the third positive of Z.

Consequently **all distinct good neighbors** of Z fit in two middle triangles times two orientations, even across frames with more than one partial block. The four positions have four pairs of product 1 and two diagonals of product −2. None has product −1. We do not use the bound of two *neighbors* outside the singleton setting.

## Charging the frames when Q=0

Let B count the selected five-mates, s those with one partial block (singletons), and G the product-four graph of the n receipts, with e edges. Every frame has at least one partial block, since zero-partial frames require two marks. By [partial capacity](../2027-01-02-native339-five-matched-fork/partial-stock.md), two uses of the same edge would require both endpoints strong. Hence every partial block costs a distinct edge, and e≥2B−s.

Designate the possible strong vertex as special; if all are weak, choose any one. The case n=0 is immediate. Count the special vertex by its full G-degree, and each remaining vertex by the number of its different good neighbors. Write C for the sum. A singleton has two good ends by the [mark-free board test](../2027-01-02-native339-five-single-stars/). A frame with at least two partial blocks contributes at least three to C. In fact only group 3 can have a bad end. If both of its incident blocks are partial, its receipt has two distinct missing pairs: the same opposite root paired with the unmatched tips in two different groups. Therefore it is strong and both of its incidences count at the special vertex. Otherwise at most one end is lost. Distinct edge use prevents any double counting. Thus
~~~
3B − s ≤ C.
~~~

The graph S of singleton edges is triangle-free: two weak good centers forbid a triangle, and there is at most one special vertex. Its nonspecial degrees are at most two by the two-middle theorem **for singletons**, since Q=0. If d is the special degree in S, then 2s≤16+d. Every edge of S not incident to the special vertex has at least one end outside its open neighborhood and outside that vertex. Thus s≤d+2(8−d). These give s≤10. For n≤8 we already have C≤5(n−1)≤35 and the result follows.

## Ruling out B≥16 for n=9

Assume B≥16. Then C≥38 and e≥22. Write W for the sum of the nine centered vectors. The [original product bound](../2027-01-02-native339-gram-interval/) gives at most 2 on nonedges and −1 on edges. Hence
~~~
0 ≤ W² ≤ 9·4 + 2·36·2 − 6e ≤ 48.
~~~
Each nonspecial vertex with four good neighbors exhibits a set K of four vertices spanning six nonedges. Relative to the bound just used their loss is 2(4·1+2·4)=24. No two such sets can be disjoint: that would give equality W=0 and force every nonedge outside the two sets of six pairs to have product 2. For any vector in the first set the products with the other three members sum to 1+1−2=0. Its product with W is then 4+0−5+3q for an integer q, which cannot vanish.

If no nonspecial vertex has four good neighbors then C≤8·3+8=32. Otherwise choose K. No nonspecial member of K can itself have four good neighbors since those four would all be outside K, contradicting the disjoint-set obstruction. If K misses the special vertex then C≤4·3+4·4+8=36. If it contains the special vertex, its degree in G is at most five since K spans no G-edge; then C≤3·3+5·4+5=34. Every case contradicts C≥38.

**Replay.** Run `python3 -IB verify.py` next to the published five-matched-fork folder, or pass that folder as the only argument. The standard-library check reads the pinned 778-board register and checks the local identities on every incidence in the 313 retained boards. The small arithmetic and the argument above use no optimization or rank tests beyond the quoted structural inputs.
