# Genuine 230 roots: physically gluing the two native 016 source decks

Zhang, Yongxian

Use the complete 148/43/1 necessary single-230 populations and their [four-anchor root histogram projection](https://github.com/mxym/math/commit/1b2bf664be89e4b9047cccfbb0303ac5eef51a0c). We now identify the **same physical vertices** of the two signed 016 sources, retain all their native edges **and nonedges**, and enforce propagation on their union. The stricter root table has the following size (j is the number of edges among the four 230-positive sites):

|j|previously root-eligible populations → now|previously allowed root slots → now|remaining slots of types b20,b21,b22|
|---:|---:|---:|---:|
|0|94 → 42|322 → 162|97,52,13|
|1|26 → 11|60 → 17|1,6,10|
|2|1 → 1|4 → 4|0,0,4|

In particular, **a 230 with four independent positive sites and any actual 016 root has at least two and at most four isolated negative stations**. This is no longer restricted to pure b20 or double roots. In the one-positive-edge stratum the b20 class can use only one population row and it has exactly two isolated negative sites. A row here is a single-field mask population, not an actual graph, and its allowed slots are necessary conditions, not constructions. None of the bounds excludes an entire fourth branch.

**Exhaustive gluing.** For each previous candidate (single-field population, nonadjacent positive root pair ab, negative-agreement count i) generate every pair of actual labelled native-deck placements verifying its prior histogram. Fixing the four named stations specifies on each 16-site deck the full adjacency to all four anchors; a named exterior uses all 113 physically possible neighbour masks subject to the already established tests. As previously, reduce placements of the native anchors only by genuine checked deck automorphisms. Native interior stamps in this calculation carry physical station identities (not just the aggregate counts).

Both sources are +1 at a,b, and all common named anchors in the two decks must be the same stations. An unnamed shared site must have the same four-bit neighbourhood in both decks. Write t for the number of neighbours among a,b. For t=0 any shared site is an opposition; every unnamed negative entry in either source with t=0 must engage an opposite positive of the other. For t=1 no site can be shared: all nonzero entries are single negative signs. For t=2 only negative–negative coincidences can occur, and exactly z_S of them are required at mask S. These are precisely the disjoint possibilities proved in the signed histogram projection. Enumerate all partial bijections with these multiplicities and no reuse, fixing the named sites. Conflicting known edges/nonedges on the shared sites exclude a gluing. The unmerged private points of distinct parents are given distinct vertex names; all their unspecified cross edges remain **unknown**, not declared nonedges.

The physical relation w=D_ab−f−g fixes w on this entire named union. Recheck all signs and 16 mask quotas; enforce each named or internal edge/nonedge, the graph degree, the exact negative-neighbour degree of each station (4w+4+positive degree), and the graph codegree maximum. Whenever the common-neighbour cap of a pair is filled, any further known neighbour of one end is forced not to touch the other. An unknown pair with two known common neighbours is a nonedge. For every vertex outside one native deck, take *all* of that deck's 113 exterior masks consistent with the known incidences, reject empty domains, and fix bits shared by every remaining choice. Iterate these necessary conditions until no further bit changes, retaining any undecided edges.

For a slot whose first gluing survives these necessary tests, stop just that slot and mark it eligible. For a rejected slot, **every** admissible physical placement and every sign/anchor-consistent partial bijection is exhausted. Thus early exit changes neither the exclusion proof nor the eligible-slot over-approximation; it deliberately means that raw counts are not full counts of graph extensions or surviving boards. The standard orientation gives 1,369 histogram banks, 76,730 native source records, 386 initial root slots, 781 admissible histogram pair records and 279,355 potential board-pair visits before early exits. The verifier actually visits 146,220 board pairs and 187,113 common-site choices to the station propagation; 183 slots retain their first witness. A second run reverses the two endpoints and interchanges the two residual positive labels, changing physical search order (151,899 and 204,976 visits), with all 386 individual yes/no results identical. The code has no floating-point or solver dependency.

**Reproduce.** Place rooted_population.py and rooted_population.json from the preceding linked package beside the three files below (the JSON can also be regenerated there); no local samples or databases are needed.
```
c++ -std=c++17 -O3 rooted_join.cpp -o rooted_join
python3 -IB rooted_join_input.py | ./rooted_join > join.log
python3 -IB rooted_join_input.py --reverse | ./rooted_join > join-reverse.log
python3 -IB rooted_join_check.py join.log --reverse join-reverse.log --dump rooted_join.json
```
The output lists surviving root slots by the row index of the old per-field population and keeps empty rows.

