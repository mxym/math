# Protect a good fivefold path when deleting unclean pairs

Zhang, Yongxian

In rank 38 without genuine 026 or 125, put D for physical 016s, O for opposite sites of all nonunit acute angular-two 016 pairs, and Zpair for equal **original projective** 016 residue pairs. These are whole-graph counts, not selected witnesses or coordinates called z. Then
```
48D <= 15939 + (17/6) O + (2/5) Zpair.
```
No native-123/Fano emptiness assumption enters this geometric theorem. A separate exact inventory certificate would be needed for any support or stratum exclusion.

## An actual edge can retain a prescribed clean pencil

A good fivefold path p-a-q is carried by five sources that are mutually of ordinary product four after orientation there; these are a clean family. Write G for the number of physical graph edges belonging to at least one good path. The [global path theorem](https://github.com/mxym/math/commit/93463875b79298d868129f617f7344b31e65771f) yields at least 96D-33264-2O good fivefold paths: the 2O correction is the direct opposite-site count from its proof, before replacing O with U+E_ord. Each path meets two edges and each edge belongs to at most 24 possible paths (twelve other tips at each endpoint, excluding its mate). Hence
```
12 G >= 96D - 33264 - 2O.
```
Do not instead assume that an arbitrary deletion preserves the path. On *each* of these G edges choose one witnessing path and retain all five of its sources. For any offending nonunit angular-two pair through the edge, at least one member is outside those five. Delete one such outside member. This costs at most one deletion per offending pair and leaves a clean family with the *chosen* five intact. On the other edges delete in the previous way. Across the whole graph the number of deletions summed over edges is at most 5O/2 by the [physical two-/five-edge bill](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174).

## A saturated family costs earlier than an arbitrary clean family

On a retained clean edge having this fixed fivefold tip, the guaranteed original equal-residue prices are

| retained sources m |14|15|16|17|
|----|---:|---:|---:|---:|
| minimum price proved |3|6|8|10|

The last two entries are from the [saturated tax](https://github.com/mxym/math/commit/c3d180cb4106f946ecdc3f053bb08a78268a8d19). For 14,15 the same exhaustive 225-clique classification and disjoint-triple integer ledger gives the following minima over groups with 7,8,9,10 total residue types:
```
m=14: 9,6,7,5;    m=15: 11,7,9,7.
```
The included verifier regenerates both independent pivot presentations and every integer capacity. For a 14-type *ambient group*, keep the notation c from the saturated-tax proof (number of extra triples of central-anchor or exceptional type). If c=0 there are m-1 noncentral triples in four disjointness classes of size at most four, so at least m-13 classes are full. Each full class costs at least three equal pairs by separately covering both private central tips with the noncentral anchor's own type. This costs at least 3 and 6 for m=14 and 15. If c=1, at most four remaining nonanchor triples can occur on the six free tips. At least m-6 sources are thus in the four noncentral anchor buckets, yielding by convexity at least 4 or 6 collisions. If c=2 or 3 there are at most 1 or 0 remaining nonanchor triples, respectively; at least m-4 sources are in those same four buckets, costing at least 8 or 10. This establishes both new entries.

Let z_e count the equal-residue source pairs in the clean family chosen for e. At any protected edge its size is at most 13+(2/5)z_e by this table, the clean cap 17 and triviality at sizes up to 13. At the other edges its size is at most 15+(1/5)z_e, using the [universal regular/saturated edge price](https://github.com/mxym/math/commit/11699bb15a23e41bf7dc3db49a7dbadec87b5c3f). A paid equal pair in a clean family of edge sources has ordinary product two, is unit, and shares just the two vertices of its one physical edge. Thus sum z_e<=Zpair irrespective of the independently chosen protected families. Summing gives
```
32D <= 693*15 - 2G + (2/5) Zpair + (5/2) O.
```
Combining with the lower bound on 12G gives the stated inequality, even when that lower bound happens to be negative. In all applications keep the geometric theorem separate from the shell inventory needed for numerical exclusion. Run `node verify.js`.