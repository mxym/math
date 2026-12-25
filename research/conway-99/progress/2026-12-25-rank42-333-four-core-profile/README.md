# Four actual 333 marks through a 17-core: the only surviving colour, edge, and outside-height profile

Zhang, Yongxian

Assume the same selected rank-42 determinant-49 three-type face as the [five-core theorem](https://github.com/mxym/math/commit/96765ad9ef9c2c95fdb3f3d53c76020c6620bc08). If four different genuine equitable 33-sets contain a 17-set K, then their signed labels are two copies of one direction and two of a second: within the pairs the intersections are 19, between them 20. K has **exactly one edge**. Among the 82 exterior sites, 32 are covered once, 16 twice and 34 not at all. Every covered site has exactly two neighbours in K. Of the 34 uncovered sites, exactly three have three K-neighbours, twenty-four have four and seven have five. No other profile is possible. We do not exclude the surviving profile or assert that it has a graph realization.

## Colour and edge domain

No three marks contain 18 common sites, hence outside K no site is covered more than twice. Let δ_ij=|T_i∩T_j|−17, B=Σδ_ij and e=|E(K)|. The surviving 17-triples from the high-core theorem allow just four distance matrices up to relabeling. For the four patterns 1111,1112,1122,1134 write δ=2 for equal symbols, δ=1 between symbols 3,4 in the last pattern and δ=3 between different symbols otherwise. Their B are 12,15,16,15. The eight signed residues are enumerated by the checker, comparing the **full** distance matrix under every relabeling, not just its total. The same four-mark projection inequality as previously gives (160+2B)(748−18e)≥8092·16. This gives 16 colour/edge cases.

Fifteen are strictly impossible by the first certificate file. For each, group some mark labels such that δ_ij depends only on their groups. Construct K, the exterior empty class (size 18+B), the singleton group classes and pair group classes exactly as in the five-core proof, with four marks and 16 outside sites per mark. Enumerate the whole integer neighbour histogram of every possible vertex by the group equations: total 14 and neighbour sums in group a equal 6n_a−4w_a. Counts in K are at most six, and at most e for a vertex in K. The totals, edge reciprocity, actual K-edge count 2e, and A²=12I−A+2J for every cell pair give the equations. The integer Farkas combination in regular.jsonl for each of the 15 cases has nonnegative values at every possible histogram and strictly negative required right side. The last case is 1122,e=1; no untested colour case is omitted.

## One actual edge, and a nearly forced height distribution

There are 32 singleton, 16 double and 34 empty exterior sites. For any one of the four marks T, since K has one edge and every internal degree of T is two, exactly 32 edges run from its 17 core sites to its other 16 sites. These sixteen outside sites are independent in T and each has exactly two K-neighbours. This works for every mark. Define h(v)=|N(v)∩K|. On K itself h is one on its two edge endpoints, zero elsewhere. On the 48 occupied outside sites h=2. On the 34 empty sites O:
```
Σ_O h = 14·17−2−2·48 = 140,
Σ_O binom(h,2) = 2·binom(17,2)−1−48 =223.
```
Here a pair in K has two common neighbours, except the one edge with only one, and no K vertex contributes a pair. Each empty-site height is at most six because a mark containing K has exterior degree six. The two identities give Σ_O(h−4)(h−5)/2=3; in particular no height is below two. Writing the histogram from height 2 to 6, the only possibilities are (0,1,30,1,2), (0,2,27,4,1), (0,3,24,7,0), (1,0,27,6,0).

Separate the two real K-edge endpoints from its 15 isolated sites. Keep the four outside singleton cells and six pair cells physically labelled; split O by its five heights. At a vertex x with γ neighbours among the two K-edge ends, ρ among the 48 occupied exterior vertices, and η_j amongst the empty sites of height j, the **vertex-by-vertex** equation A²1_K says
```
Σ_{j=2}^6 j η_j = 34+12[x∈K]−h(x)−γ−2ρ.
```
Also Ση_j is the old number of empty neighbours. Enumerate all splits satisfying both equations and every finite cell capacity, removing the vertex itself. Inside K the only internal neighbours are the partners of its two endpoints. This covers all actual graphs. The reduced cell population, edge reciprocity and A² equations have integer coefficients, including when some cell is empty. The two certificate rows in heights.jsonl exclude the first and second histograms completely (1,168 and 2,375 eligible columns).

## One height-two outside site cannot occur

For histogram (1,0,27,6,0), the refined system has 1,062 possible vertex columns. Each count of any individual column is a nonnegative integer. The file leaves.jsonl gives a complete 29-node binary tree with 15 leaves; every split is at a single labelled histogram population in one of the six double cells, occupied by only two or three real sites. At each node the alternatives are x≤v and x≥v+1 for the same integer count, so they exhaust the realizable populations. For a path convert the latter inequality to −x≤−v. Each of the fifteen leaves has an exact signed sum of the original equations and nonnegative multipliers on those upper inequalities, yielding nonnegative coefficients on all 1,062 columns but a strictly negative upper right side. The checker verifies each cut against an actual regenerated column, all sibling covers, root coverage and every integer inequality. Consequently the only remaining height profile is (0,3,24,7,0).

Run `python3 -I -B verify.py`. All cells and all columns are reconstructed; all 32 certificate rows are checked in exact integers using only the standard library. No external model, LP status, floating tolerance, or stored graph is relied on.
