# A thirteen-tip star at maximum load must saturate its 84 nonneighbors

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38, assume **no ordinary light pair**. Suppose a vertex x has m=23 ordinary 016 axes and k=13 active tips. Then the number s of distinct full pairs among the active tips is **exactly 38**. In particular all 84 nonneighbors occur with x on the same shore of an ordinary axis. On its sole unused edge the vertex sends exactly twelve ordinary height-two transfers. We do not exclude s=38, or the different situation with fourteen active tips.

## Edge test

At each active tip use the notation of the [nonuniform edge theorem](../2027-01-02-ordinary-no-uniform-four-edge/). Write t for the number of blocks through the tip, y for the number of peripheral occurrences, d for the number of distinct full partners, cⱼ for their load histogram, δ=Σ j(4−j)cⱼ, and v=1 if the physical mate of the tip is also active (0 otherwise). Only twelve of the thirteen tips have v=1. The following **single integer inequality** holds on the star:

    3δ ≥ 154 + 14v + 49t − 27y − 66d − 40[t≤2].

The checker tests all 2,083 remaining scalar rows, allowing repeated use of a row. Specifically take every row of the nonuniform theorem before minimization, require d+y≤12−v, and use:

* [Deficit nine](../2027-01-02-ordinary-coedge-deficit-nine/), except at (1,1), and its prohibition of y=1 with d=11. Also [t+y≤14](../2027-01-02-ordinary-coedge-cap-thirteen/) except at (8,7).
* [t≤12, with only central occupants, δ≥24 and no fivefold at twelve](../2027-01-02-ordinary-coedge-cap-twelve/); [the three cases at eleven](../2027-01-02-ordinary-eleven-deficit-nineteen/), including the fivefold exclusion.
* The [two-peripheral](../2027-01-02-ordinary-ten-two-eight-endpoints/) and [three-peripheral](../2027-01-02-ordinary-ten-three-eight-endpoints/) endpoint theorems: (t,y,d)=(10,2,8) or (10,3,8) would give m≤19 or m≤21.

One more scalar case is removed here. At (10,0,9) all ten blocks are triples on nine labels. The unused graph has six edges and a matching of size at least three. Each scalar profile has maximum occupancy four. The same pinned [complete pair/triple generator](../2027-01-02-ordinary-coedge-cap-thirteen/) and [finite Gram enumeration](../2027-01-02-ordinary-eleven-two-peripheral/) yield 63 unused graphs, one eligible graph and 18 decompositions. **No** compatible Gram lift meets the remote cancellation requirements. These include at least 8·10−72=8 cancellations overall and at most eight per axis. No larger endpoint assumption enters this last exclusion.

## Sum at the center

At most one active tip can have t≤2. Deleting the blocks using two such tips would leave at least nineteen blocks using at most eleven tips. This contradicts the [eleven-tip cap](../2027-01-01-ordinary-eleven-four-cap-eighteen/) and the [smaller-star bounds](../2026-12-31-second-active-star-tariff/). These through-block bounds apply to a retained family: one keeps the actual full and private designations, distinct triples, mate restrictions and private positive labels of that family, not any condition of extending it to a maximal family.

Sum over the thirteen tips. Then Σt=92, Σy=46 and Σd=2s. For P the sum of binomial(j,2) over the full pairs of load j, we have Σδ=30m−4P by counting every full pair twice. It follows that

    2070 − 12P ≥ 154·13 + 14·12 + 49·92 − 27·46 − 132s − 40
                = 512 + 132(37−s).

At s=37 this implies P≤129, contrary to the independent [130-collision theorem](../2027-01-01-ordinary-thirteen-37-130/). At s≤36 the upper bound is at most 118 but P≥3·115−6s≥129 by binomial(j,2)≥3j−6 and total full load 5·23. Thus s≥38. The [same-shore slot count](../2026-12-28-rank38-ordinary-016-cap142/) gives s+2m≤84, proving equality and saturation. Exactly twelve nonmate labels contain the one inactive tip. None can be a full label; all are therefore used by the extra positive sites of the through blocks, one per sending tip, as in the [marked singleton count](../2027-01-01-ordinary-thirteen-singleton-marked-edges/). Each corresponds to a height-two transfer on the unique unused edge.

Run `python3 -IBu verify.py` with Python 3 and a C++17 compiler. For a different local layout supply `--gen`, `--up` and `--prior` for the thirteen-cap, eleven-axis two-peripheral and nonuniform-edge source directories, respectively.
