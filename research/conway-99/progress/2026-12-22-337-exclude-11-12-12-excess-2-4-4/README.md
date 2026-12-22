# No (11,12,12) negative components with excess (2,4,4) and girth at least six

Zhang, Yongxian.

Let a genuine 337 occur in a hypothetical SRG(99,14,1,2), with no genuine unit026 in the applicable scope. Its negative shore cannot have components of orders 11,12,12 and respective edge excesses 2,4,4, all of girth at least six. This is an exact exclusion of one whole size/excess case from the [three-component classification](../2026-12-22-337-three-components-seventeen-hexagons/README.md). The other excess split on 11,12,12 is not excluded here. No rank restriction, no unit121 absence, and no numerical solver are used.

## Physical labeled cores

The cited classification proves each 12-site excess-four component is an eight-cycle of degree-three negatives, with each of the four antipodal pairs joined by a two-edge path. Both negative common neighbors of the positive roots must be in the remaining 11-site component. Suppressing its degree-two sites gives the two common-neighbor hats joined by four paths of lengths 3,3,3,4, as in the same classification.

In each 12-site core, the eight degree-three sites have one positive-root contact and the four low sites have none. Each root meets at least two high sites. In fact the split is 4:4. To see this, if the smaller wing has a≤3 highs and the larger b≥5, there is an antipodal pair wholly in the larger wing. Take W to be all eight highs plus the low point on that antipodal path. It has 9 sites and 10 edges. The two four-site near-zero decks meet W in total 18−3a and 16−3b incidences respectively: each expression subtracts the common witnesses at old negative neighbors of its root, which have W-degree two except the selected large-wing pair of degree three. The latter sum is negative for b≥6. For (a,b)=(3,5) the sums are 9 and 1, and the 54 far-zero sites receive 82 incidences. The pair budget left for all zeros is
```
2 binom(9,2) − 10 − 13 − 3 − (binom(3,2)+binom(5,2)) = 33.
```
The subtractions after 10 are the witnesses inside W, the three omitted degree-two sites, and the roots. The first near deck alone contributes at least 2·9−3·4=6, and the far-zero deck at least 82−54=28, totaling at least 34. This contradiction proves balance.

Because no unit026 occurs, both near-zero decks are disjoint and no positive root is the cap of an edge between two zeros (see [the underlying 337 census and transfers](../2026-12-20-unit-26-37-transport.md)). Each positive root has ten negative and four zero neighbors; its fourteen neighbors induce a perfect matching. Thus the four zero neighbors each pair with a negative, leaving three edges between negatives at that root. There is no such edge in the 11-site component (only its two nonadjacent hats see either root). On either eight-cycle no three consecutive high sites can receive the same root label. Enumerate all 4:4 binary necklaces up to reflection: representatives as bit masks are 43,45,51,85, each with complement in its own dihedral orbit. The total of same-root edges across the two cycles must be three per root, leaving exactly the unordered pairs (43,51) and (45,51). Independent relabeling neither requires nor asserts physical graph automorphisms.

## Four near-root zero sites give a contradiction

For one root p in each surviving layout, and each negative site x, write
```
k_x = 2 − [x adjacent to p] − |N(x)∩N(p)∩negative|.
```
This is exactly the number of near-p zero sites adjacent to x, by the graph's common-neighbor law, since the two roots are nonadjacent. Each actual near-p zero z has seven negative neighbors S, exactly one in the negative neighborhood of p and at most two in that of the other root q. The seven follows from the field row, and the one follows from the p–z link matching, as no two near-p zeros are adjacent. The candidate S uses only sites with k_x>0. For any two sites in S, after accounting for all old negative and root witnesses their pair budget must have room for z. Finally, for every negative x the witness bound on the pair x,z gives `|N(x)∩S|+[x adjacent to p]≤2−[x∈S]`. These are only necessary tests and may retain unrealizable S.

The standard-library checker enumerates every such candidate seven-set. For (43,51) it uses root p and covers 7,246 candidates; for (45,51) it uses root q and covers 8,566. In each case there is an explicit integer weight vector w on the 35 negative sites. Every candidate has sum of weights at least zero, but summing weights over the four actual zero sites gives exactly `Σ_x k_x w_x`, equal to −6 and −10 respectively. This proves that neither core labeling occurs.

Run `python3 verify.py`. The checker reconstructs all label orbits and all candidate seven-sets before checking each integer weight inequality. Independent replay verified both candidate counts and margins.
