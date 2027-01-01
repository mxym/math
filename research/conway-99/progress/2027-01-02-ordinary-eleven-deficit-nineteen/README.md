# Eleven through-axes force at least eleven tips and a deficit of nineteen

Zhang, Yongxian

In station 7-rank 38 **without ordinary light pairs**, fix a physical edge pq carrying exactly eleven ordinary 016 axes. Let y count the peripheral occupants, s the number of distinct full square labels, and cⱼ the number used j times. Write δ=Σj(4−j)cⱼ. The following are necessary:

| y | s | least required δ |
|---:|:---|---:|
|0|11 or 12|23|
|1|10|20|
|2|10|19|

At either end these axes therefore use at least eleven of the twelve exclusive tips (s+y≥11), with a full twelve when y=2. This does not assert that any listed type can occur.

The [three-peripheral exclusion](../2027-01-02-ordinary-eleven-two-peripheral/) gives y≤2, and the [pentad bound](../2027-01-02-fivefold-ordinary-ten-occupants/) gives c₅=0. At y=1 the [two-shore private-label rule](../2027-01-02-ordinary-coedge-deficit-nine/) forbids s=11. The full upstream [scalar domain](../2027-01-02-ordinary-no-uniform-four-edge/) before taking any minima now leaves exactly the following five ranges at s≤10, each having a fourfold square.

## Full-label designs

We use the [complete missing-graph, pair-block and signed four-anchor enumeration](../2027-01-02-ordinary-coedge-cap-thirteen/), pinned by digest. The s full labels give y pairs and 11−y triples, no pair of labels repeated. The unused graph has binom(s,2)−33+2y edges and degrees at least max(0,s−9), since each label is used at most four times. A matching of size s−6 exists there by the six physical mate classes. Nothing requires the two shore matchings to coincide. Every pair of axes intersecting at a full label has product 4, all disjoint pairs product 0, 1 or 2. We retain any decomposition with even one finite lift, with no assertion that the lift is physically achievable.

| y,s | unused graphs | pair assignments | designs | signed test survivors by δ : count |
|:---|---:|---:|---:|:---|
|1,9|25|1|18|none|
|2,9|148|146|582|none|
|0,10|9,777|67|402|none|
|1,10|55,703|4,016|5,786|20:36, 22:34, 24:10|
|2,10|213,590|151,761|60,344|19:56, 21:57, 23:93, 25:153, 27:20|

## Forgetting singleton labels

The last two rows bound **abstract** block systems with the stated matching, occupancy and signed conditions. In particular the test on these rows uses no physical peripheral hypothesis beyond the shape of the blocks. Erasing a singleton from a triple converts it into a pair and leaves all block intersections unchanged. The finite lift persists; restricting the mate matching to the remaining labels still gives at least s′−6 disjoint unused pairs for the new size s′. The fourfold anchor persists as well. Each erasure decreases the deficit by three.

At y=0 and s=11, every scalar pattern with δ<23 contains a singleton and a fourfold label. Erasing the singleton would give the fourth row with deficit below 20, impossible. At y=0 and s=12 the only patterns below 23 have δ=21 and three or four singletons. Erase two from different triples to contradict the last row with δ=15. The only exception to this choice would have exactly three singletons on one triple. Dropping that triple entirely would give ten central triples on nine labels with δ=12, but the scalar check gives δ≥16 there. Equivalently the original profile in this exception would be 1³2³4⁶: on the nine remaining labels the unused graph would have degree four at just three vertices and degree zero elsewhere, impossible.

**Replay.** Run `python3 -IBu verify.py` in the repository layout with Python 3.10+ and a C++17 toolchain. For separate checkouts, supply the thirteen-occupant directory with `--up` and the nonuniform-edge directory with `--prior`. All design lists and residual tests are generated from the pinned sources, not from preselected candidates.
