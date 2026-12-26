# Ten oriented nonedge slots for true 016s, and the external high-point imbalance

Zhang, Yongxian

Take a graph with the Conway parameters. Count each true 016 line once. At a nonedge {p,q}, normalize any 016 whose shores separate the two vertices by declaring p positive. Write n6,n7 for their numbers according as there are six or seven three-edge walks from p to q *within its induced 16-vertex core*. Then
```
2 n6 + 3 n7 <= 10.
```
Thus at most five 016s separate any fixed nonedge, and if there are five then all five have six core walks. This does not require an octad or a color absence. On a face with no true 018, add 4 times the number of true unoriented Fano lines separating this pair, and add the maximum of the two ordered external charges defined below; the total is still at most ten.

**The ten slots.** The two common vertices c,d are not adjacent (otherwise their edge has two caps). Each has a different mate in the matching on N(p). Among the 12 vertices of N(p) other than c,d, the two mates have exactly one neighbor in N(q) outside the common pair; the other ten have exactly two, x,y. Indeed each such vertex i is nonadjacent to q, so it has two distinct common neighbors with q, and the only possible contacts inside the common pair are as specified by the matching. For each of these ten i, the three vertices p,x,y are independent neighbors of i: x,y are not adjacent since they already share i and q; neither x nor y is a common neighbor of p,q. The ordered slot is (i;{p,x,y}), with i and p distinguished. No two genuine 016s use this rooted triple; see [the rank-independent triple chain](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca). A separating 016 uses four neighbors i of p on its negative shore and four neighbors of q on its positive shore. None is c,d. The row degree into the other chosen wing is one or two for each of these four i. Consequently the number of doubly used rows, and hence slots charged, is exactly the core walk count minus four, namely two or three. The column calculation is identical. These facts can be checked directly from the canonical positive-to-negative binary row masks (53,77,83,106,154,166,169,212), using the short integer check attached. A separating Fano charges precisely four slots: for every positive neighbor of q and the point p, their two common neighbors are both in the negative Fano shore, yielding eight three-edge walks, and each row has two. Fano-Fano disjointness and Fano-016 disjointness on no true 018 follow from the [physical Fano hole lemma](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba).

**Charges to external roots.** For ordered p,q define h(p,q) as the number of 016s occupying some one of the ten triples with q outside the 016 (count actual occupied slots; if one source were to occupy several, count the slots). On each individual 016 these charges are exactly 32 distinct ordered-slot occurrences across the graph. Fix its orientation. Every pair x,y on the same shore has one or two common neighbors *in the core*. From the fixed 8-by-8 board there are eight pairs per shore with only one core common neighbor i. Their other actual common neighbor q must be outside; q is a height-two exterior station by the known 016 exterior inventory (neighboring two sites of each shore). There are two choices of p from the remaining two neighbors of i within the 016, all different from x,y. p cannot be adjacent to q, as q and i would then have three common neighbors. Conversely every slot occupied with q exterior arises exactly in this way. Thus 2 shores times 8 times 2 gives 32. Each Fano has no exterior charges, since a same-shore pair already has both common neighbors in the Fano.

Both ordered directions of a nonedge have the same separating 016 and Fano charges. Hence, writing m for the unoriented Fano count on that nonedge, the sharpened bound is
```
2 n6 + 3 n7 + 4m + max(h(p,q), h(q,p)) <= 10.
```
Summing over all 4,158 nonedges, using 16 separating pairs of each type per 016 and 21 separating pairs per Fano, gives
```
96 D + 84 L + (1/2) sum_{unordered nonedges} |h(p,q)-h(q,p)| <= 41580.
```
where D and L both count unoriented lines. Without no018 one can omit the Fano term. The unsigned projection is the earlier physical hole price; the new term records obstruction from an asymmetric distribution of actual external height-two slots. No lower bound on this asymmetry, and no additional full palette exclusion, is asserted here.

Independent core replay PASS: both orientations have 16 six-walk and 16 seven-walk nonedges, and eight pairs per shore with one common neighbor versus twenty with two. The cited transversal-triple chain is rank-free; applying the Fano combined inventory to rank38 no018 is sufficient for current work.
