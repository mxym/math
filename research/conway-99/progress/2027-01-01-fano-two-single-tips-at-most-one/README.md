# Five Fano axes with two single tips have at most one strong pair

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station rank 38, select five distinct genuine Fano axes through the same vertex. Suppose exactly two incident edges lie in just one of their supports. **At most one pair of the five has absolute product four.** In particular, if the graph has 32 Fano axes in total, the number h of such strong pairs is at most **32**, with no assumption on which marker types occur. This is not an exclusion of 32 Fano axes.

## Closing the two-strong case

The [two-tip test](../2027-01-01-fano-two-single-tips-34-table/) has already excluded three or more strong pairs. Use its notation and necessary conditions. Nine of the fourteen tips must have multiplicity two. When two pairs of labels are strong they each use two double tips, leaving exactly five label pairs with one double tip each. Enumerate these graphs on five labels, filling degrees to four with singleton tips. The five orbits have sizes 30,60,60,60,120 in the independent ternary enumeration of `count.py`. For each, generate all legal mate matchings and all signed remote supports as in the earlier test. Reduce only by actual permutations preserving the label-pair multiplicities and by allowed tip and mate renamings. Apply the same necessary template and blind-set filters; no unfinished search is accepted as a refutation.

The new test uses the unassigned part of each individual row before solving for simultaneous rows. Let C be the union of the remote positive and negative sites of the selected supports. Each remote vertex u is a nonmate pair of terminals. After choosing all neighbors of u inside C, each terminal t has remaining demand

    d_t = 2 − [t in u] − [mate(t) in u] − # chosen neighbors carrying t.

This follows by counting common neighbors of u and t, including a possible common tip and accounting for adjacency. Every additional neighbor must be a distinct station outside C whose two terminals carry one unit of demand each. On the fourteen terminals put an edge for each still-allowed remote station outside C. This is a simple graph: distinct nonmate pairs index distinct remote sites. The demands must occur as the degrees of a subgraph.

Reject negative demands. Among the terminals with positive demand choose one with the fewest available positive-demand partners. If it needs one neighbor try every one; if it needs two try every unordered pair of distinct partners. Set its demand to zero, decrement the selected partners, and recurse on the remaining positive-demand terminals. This is exhaustive, since in a realizing subgraph those would be precisely its remaining incident edges. In this check required exterior adjacencies may be treated as merely allowed. Solutions for different rows are not required to coincide. Both relaxations only keep extra possibilities.

On the surviving row domains use the same arc consistency, forced blind counts and exact branching as in the preceding test. In particular the row search starts with all vertices active. After fixing a row at a stable node only that changed vertex has to seed the queue; subsequent reductions reactivate the corresponding vertices, and the blind counts are retested across the whole domain. The code treats a node-limit return or a complete compatible row assignment as survival. Neither occurs in the final search.

    mate lists    keys    signed    orbits    templates    blind    row nodes    survivors
        4092        61      4265      2671          610      134           82            0
        3768        59      4506      2289         2000      369          225            0
        3606       108      9016      5600         4663     1352          856            0
        4044       221     16201     10217         8352     2494         1259            0
        4008       112      6884      4182         2639     1125         1086            0

There are 5,474 inputs to the row test. A row domain can already be empty during generation, so there are only 3,508 subsequent recursive nodes. In a separate bit-mask implementation with an initial guard of 80, one case in the last orbit was retained; its complete search took 110 nodes and failed. It was not discarded on timeout.

## Consequence at 32 axes

Write k for station support occupancy, δ=5−k, (a,b,c,d,z) for the counts of δ=1,2,3,4,5, and D=Σδ². Use the [global single-edge counts](../2027-01-01-fano-four-single-edge-34/). We have h≤34 and

    E=331−D−2h ≥ 99+c+d−z,

where E counts physical edges contained in a single support. Every occupied station has even single degree with lower bounds 4,4,2,2,2 for k=1,2,3,4,5. The sum of half the excesses over these bounds is L=E−99−c−d+z.

Let q be the number of strong pairs through a station. At k=0,1,2,3,4 the upper bounds on q are 0,0,1,2,3: for k=3 a strong triangle is impossible, and at k=4 there are at most seven double tips, each strong pair using two. At k=5 the upper bound is now one if single degree is two. If it is larger there are at most eight double tips, so q≤4. Each such exceptional station therefore costs at most three extra strong pairs and uses at least one unit of L. As each strong pair meets at four stations,

    4h ≤ 3a+2b+c+(99−a−b−c−d−z)+3L
       = 99+2a+b−d−z+3L.

For h=34 this contradicts even the population tests of the preceding proof, also directly contradicting the requirement there of at least 23 two-strong pencils. At h=33 apply the exact same deficit-table tests with the new inequality: Σδ=47, Σδw=D−11−4h for blind count w, 2(Σδw−a)≥5z, and 14(D−h)−1090≥6c+30d+72z. The odd-deficit set O has size at least nine, and every axis has odd deficit on its support plus blind set, so Σ_O(k+w)≥32. There remain 13 population lists, 85 choices of the blind totals after these tests, and 29 ordered edge tables after the weighted-row, convex-codegree and odd-set filters. None splits into individually feasible station rows. Thus h=33 is also impossible.

Run `python3 -IBu verify.py` and `python3 -IBu count.py` (Python 3.10+ and GNU C++17). The former needs the two pinned sources in the sibling folder `2026-12-31-fano-seven-light-sixteen` or its path as argument. The latter checks the labeled orbits independently and verifies the global consequence conditional on the local test. Set NATIVE=1 optionally for local compiler tuning. No prior search data are used.

