# Two unmatched tips of the 23-line twelve-tip star cannot both reach twelve

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), choose any vertex carrying 23 ordinary 016 lines with twelve active negative tips, five complete mate pairs and 37 distinct full tip pairs. Write u,v for the two unmatched **active** tips. There are two other, inactive tips, the mates of u,v. On every palette the through-line counts satisfy

    10 ≤ a_u,a_v ≤ 12,     a_u + a_v ≤ 23.

Thus the unique remotely uncovered positive label d (the second common neighbor of the two inactive tips) is in at least one ordinary line, negatively when the positive sign is at the given vertex. This does not exclude the 23-line star itself. The finite exclusion below is independent of the separate collision minimum at s=37.

## A simple remainder graph for any through-star

Use the [full-pair rules](../2027-01-01-ordinary-star-full-edge-23/README.md): the four tips of each block span five full pairs and one private pair. Private pairs cannot recur; no triple repeats; no block contains mates. At tip t write a for the number of incident blocks, b for private endpoints there, c for its degree in the full graph H with s edges, e for the indicator of an active mate and g for its gap count. Then b+c=k−1−e−g. Delete t and all full pairs amongst the three remaining corners of each block through t. Those corner pairs do not recur amongst the t-blocks. A private-at-t block removes three full corner pairs, a central block two. The simple graph K_t left over has exactly

    R_t = s−c−2a−b = s−(k−1−e−g)−2a

edges. At another tip w its degree is c_w for a mate or gap tw, c_w−2 for a private tw, and c_w−1−2n+x_w for a full tw of load n, where x_w is the number of these n blocks private at w. For the last assertion the full edge tw was removed, and in each of its blocks exactly two full edges to the other corners are lost at w, except that a private w loses only one. In particular every degree is ≤R_t and the sum of degrees over any subset S is ≤R_t+binom(|S|,2).

## Shape at a tip of load twelve

At 12/5/23/37, the 37 full plus 46 private positive labels cover precisely 83 of the 84 remote vertices. The remote pair of the two inactive tips cannot carry a positive. Each inactive tip thus receives all eleven eligible extra positives. Every active t must supply its 1+e eligible sends to inactive receivers, so b≥1+e. For either unmatched active t the above high-use lower bound a≥10 follows from the no-opposite-triple label bill: the negatives at the twelve labels on its mate total 23+11−a, each label contributing at most two. Removing label d gives the further estimate l(d)≥12−a. These are exactly the remote-negative-label counts, and follow directly from [no opposite triple](../2027-01-01-ordinary-no-opposite-triple/README.md).

Every active t has a≥5: otherwise deletion of its blocks leaves ≥19 on ≤11 tips, violating the [eleven-tip cap](../2027-01-01-ordinary-eleven-four-cap-eighteen/README.md) or the [ten-or-fewer cap of 15](../2026-12-31-second-active-star-tariff/README.md). Every one of the a distinct anchored triples consumes at least one different pair of full neighbors, hence c≥4.

Let t be unmatched and a≥12. Only one gap exists in the entire star; thus g≤1. At t the 3a−2b distinct pairs among the c full neighbors must avoid mates. There are at most six mate groups available, whence

    3a−2b ≤ binom(c,2)−max(0,c−6).

Substitute b≥1, c=11−g−b≥4: this leaves g=0 and b=1 or 2. Since R_t=26−2a and every private partner w has degree c_w−2≥2 in K_t, necessarily a=12 and R_t=2. Two private partners would require two vertices of degree two in a simple two-edge graph, impossible. There is precisely one private partner x, c_t=10, c_x=4, and K_t consists of a two-edge path with center x. All blocks through x are private at x: its full-neighbor pairs give 3a_x−2b_x≤6 with a_x≥5 and b_x≤a_x. If a_x=5 this forces b_x=5; if a_x=6 then b_x=6, and a_x≥7 is impossible.

Suppose both unmatched tips have load twelve. They are full neighbors (neither can be the other's degree-four private partner). Write x,y for the respective private partners of u,v; both are paired active tips. For n the load of uv, the degree at v in K_u is 9−2n+x_v and lies in {0,1}, with x_v in {0,1}. As n≤5 (its other 2n corners must be distinct on the ten paired tips), either n=4 with x_v=0 and degree one, or n=5 with x_v=1 and degree zero. The reversed statement holds too. When n=4, v is joined to x in K_u and therefore in H, so x≠y, and every one of the four uv blocks is central at u and v. Its other corners are the private pair; the four pairs exhaust all sites except x,y. When n=5 all ten corners occur, and the line through uv and x has private ux; analogously for vy. The private partners must be distinct and in different uv blocks, or there would be two private edges on the same block.

## Unlabelled front, fully labelled checks

Number the five physical paired-tip classes (0,1),…,(8,9). Put u=10,v=11. Up to permuting the five classes and exchanging the two tips inside any class, the ordered distinct private partners can be taken as (0,1) or (0,2). The other two corners of each uv block form a nonmate pair. In the fourfold case enumerate all perfect matchings on the eight nonprivate partners; in the fivefold case enumerate matchings on all ten, excluding a pair xy. The subgroup preserving the *set* {x,y} is valid: when it exchanges x,y, also interchange u,v. The subset of representatives is 17 and includes all physical cases.

Each resulting labelled board allows arbitrary full/private/gap status on the sixty-one active nonmate pairs, subject only to the fixed statuses, 37 fulls and one gap. A selected four-tip block has exactly one private edge and five fulls, contains no mates, and each private is selected exactly once. Forbid repeated triples; require every full to occur. All uv blocks and their roles are fixed as above. Impose exactly 23 blocks, twelve at each u,v, at least five at every other tip, b≥1+e, degree four and all-private at x,y. For a full pair not touching t or its private partner, at least one block through t must contain this pair: it is not an edge of K_t. This last condition is used at each of t=u,v. Some weak inequalities could be sharpened, but the stated relaxation already has no model.

Run `python3 -IBu verify.py` (GNU C++17 and python-sat with Glucose4), or add `--pysat-path DIR` for a local installation. Optional `--workdir DIR --keep` preserves all input CNFs and generated proofs. The 17 formula hashes are checked against ledger.tsv; each unsatisfiability proof is separately verified by an integer reverse-unit-propagation checker. The cold run generated 806,769 clauses in total and checked 43,477 RUP additions. A recomputed solver trace can differ in length, but the generator must reproduce the same CNF and the checker must reach the empty clause in every case.
