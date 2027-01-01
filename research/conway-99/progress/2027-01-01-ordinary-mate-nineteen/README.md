# Total mate load nineteen already rules out a 23-line star

Zhang, Yongxian

At station rank 38 in a putative SRG(99,14,1,2) let m be the number of ordinary 016 lines through a vertex, k its number of active tips, and s its number of distinct full pairs. A tip has load equal to the number of through lines containing it. On every palette, if two active mates have **sum of loads at least 19**, then

* m≤22 and s≥38;
* s≥39 when k≥13 or m≥22.

There is at most one such pair for k≤13 unless m=22 and s=40. There are always at most four. The [previous two-sided theorem](../2027-01-01-ordinary-heavy-partners-60-641/) required **both** loads to reach ten and still gives a stronger s bound in part of its domain. The new test includes 10+9, 11+8, and all more uneven splits.

## One pair and its remaining graph

Use the local block rules and notation of that theorem. Each four-tip block has five full edges and one private edge. A private pair is used only once; no triple occurs twice. Blocks cannot use both members x,y of a mate pair. Hence 19≤m≤23 and k≥12 by the [eleven-tip cap](../2027-01-01-ordinary-eleven-four-cap-eighteen/). Write

    a,b    their loads (a≥b>0);
    c,d    their full degrees;
    r,t    their private degrees.

Delete x,y. On the remaining k−2 vertices the full graph H has h=s−c−d edges. Every vertex of H has degree at least one: in a block using it the vertex has at least two full edges, of which at most one can lead to x or y. Put
```
    L(n) = binom(n,2)−max(0,n−6),
    D = L(c)−3a+2r,   g = k−2−c−r,   u = h−2a−r,
    E = L(d)−3b+2t,   f = k−2−d−t,   v = h−2b−t.
```
Indeed the partners belong to at most six mate classes. At x we have 2≤c, 0≤r≤a, g≥0 and 3a≤L(c+r) by counting pairs on the other three tips of each block. Pairs within its c full partners used this way number 3a−2r, so D≥0 bounds the number of missed possible nonmate pairs there. The x-blocks use 2a+r distinct edges of H. The g vertices not partnering x have all their H edges among the u remaining ones, hence g≤2u. The other side is identical. The checker enumerates the full integer ranges 19≤a+b≤23 and these inequalities. There are no cases for s≤37. For s=38 the initial screen leaves nine rows at each k.

## Gaps and private partners

Consider the g vertices not partnering x. If d−2−E≥3, each has H-degree at least two. Indeed one full to y appears with y in at least two blocks, since at least three different pairs containing it are used among the d full partners, and each block supplies at most two. These blocks provide different incident H edges. One private to y has two H edges in its y-block, and one not partnering either side has two in any block using it. Consequently for g>0

    u ≥ max(2, g, 2g−binom(g,2)).

If g=2 and u=1, both vertices must instead have H-degree one, being the endpoints of the sole edge. Each must be full to y and occur with y only once. Each thus misses at least d−4 potential nonmate companions among the full partners of y. Allowing one double count gives E≥2(d−4)−1. Apply the reversed inequalities too. The numbers of rows remaining for k=12,13,14 are 7,2,2.

At least R=max(0,r−2u) private partners of x avoid all u remaining edges. Each such vertex has H-degree exactly two: it occurs in just one x-block, with its two H neighbours. **It cannot occur in any block avoiding both tips**, since that would need its two H edges again, repeating a triple. It cannot be private to y either, for the same reason. It occurs with y at most twice since each such block uses a distinct incident H edge. Define S=max(0,t−2v) symmetrically.

For k=12 each remaining row has R+S>0 or some nonpartner with H-degree one (g>0,u=1 or f>0,v=1). In the first case a tip has load at most three. In the latter case it has load at most one, since every block using it has to contain the other mate and use its sole H edge. If m≥22 this is impossible: deleting the tip would leave at least 19 blocks on at most eleven tips.

For k≥13 all remaining rows have g=f=0. The R private partners are therefore full to y and each misses at least d−6 nonmate companions among those d partners (two blocks provide at most four). Thus R(d−6)≤2E and S(c−6)≤2D. Just one row survives, at k=13:

    (a,b,c,d,r,t)=(10,9,9,7,2,4),    u=v=0.

Here the two sets of private partners are disjoint, of total size six, and each has H-degree two. No two of these six are adjacent in H. For partners private to the same side this follows because every H edge occurs in a block on that side, which cannot use two private partners. For opposite sides, a vertex private to x occurs in any y-block containing it as an endpoint of the block's private edge: otherwise the other two tips in H would be its two H neighbours, repeating a triple from the x-block. The other endpoint of an incident H edge in that y-block must therefore be full to y. Since v=0 all H edges occur in y-blocks. This proves the assertion.

The other five vertices consequently carry h−12=10 edges, a clique. The b−t=5 blocks in which y is not private must each use a private partner of x: their three remaining vertices are full to y and cannot all lie in that clique, since one pair must be private. But the two private partners of x have at most four appearances with y in total. This contradiction finishes the s=38 case. Since s≤84−2m, the claimed bound m≤22 follows.

## Simultaneous pairs and a transfer consequence

At most four such pairs fit in total tip load 4m≤88. For k≤13 two qualifying mate pairs would require at least 38−m≥16 blocks meeting both. Each of the four cross pairs occurs at most four times: remove both mate pairs, and each occurrence needs two fresh tips. Thus m=22, all four cross pairs are full and used four times each. The x-blocks meeting the two other mates need sixteen further corner incidences. At most 2(c−2) use a further full partner of x by triple uniqueness, and at most r use a private partner. Therefore 2c+r≥20 and similarly 2d+t≥20. These conditions are impossible at s≤39 in the initial screen, so s=40.

In particular, consider an unused edge joining two vertices of ordinary multiplicity 23. If the two directed transfer counts add to at least 21, the [third-vertex inequality](../2027-01-01-ordinary-triangle-price-59-630/) puts loads summing to at least 19 on their tips at the unique common neighbour (each transfer count is at least nine). That neighbour cannot itself have multiplicity 23.

Run `python3 -IB verify.py` with the Python standard library. No optimisation or external data are used. A pair of active mates is essential here; the theorem does not give a cap of 22 for every star.
