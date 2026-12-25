# No four positive pairs share a co-positive exchange-25 support

Zhang, Yongxian

At every rank, with no marker absent and no cleanliness assumption, an unsigned fifty-site support U used in a genuine co-positive 337 exchange of radius 25 has **at most three distinct positive pairs**. This is a local occupancy theorem; it does not bound the total number of occupied supports or exclude an entire global branch. The four large entry ceilings are **3,3,3,2**, with 018/026 respectively both present, only 018 present, only 026 present, or both absent. The three-pair limit does not assert that three can coexist.

## A true-support frame and an exact zero-site inequality

Suppose four pairs P inhabit U. Choose any one true signing of U for all four, using the [Cartesian exchange property](https://github.com/mxym/math/commit/b75034cf507e2a372fe411aca49d301b9ad67a56). All eight roots are distinct and anticomplete. Write C_P for P's ten stationary negatives outside U, exactly the union of the roots' off-U neighborhoods. H_P, the two common hats, is contained in C_P. The green/difference-016 graph of the four pairs has no two triangles sharing an edge and has no independent triple (three red 018 links). Its five possible unlabeled graphs are two disjoint edges (2K2), a path P4, a cycle C4, a triangle plus an isolated vertex, or a triangle with a pendant edge. The integer checker verifies the list over all 64 labeled graphs. No cleanliness-dependent exclusion of a green triangle is used here. Previous five-pair closure: [full pentagon theorem](https://github.com/mxym/math/commit/abfcfd27f6017c28c60dbc168956890e3edb9ea8).

For any named zero-side frame W lying off U, assume all roots under discussion are in W and that the full stationary set of at least one of the pairs is named. This determines each v's exact n_U(v) from the source sum equation. Put C=C_P intersect W (the union of the P-root traces in W), c=10−|C|, z=14−n_U(v)−d_W(v), and s=49−|W|. Among these s unnamed sites outside U precisely c belong to the full C_P and precisely z neighbor v. The number in both sets is exactly

    x = 6 + d_P(v) + 4(1_P(v)−1_C(v)) − n_U(v)/2 − d_C(v).

Consequently max(0,z+c−s) ≤ x ≤ min(z,c). This follows directly from (A+4I)(2·1_P−2·1_(C_P)−1_U)=−12·1. When c=0 it is an exact equality x=0, not a relaxation.

## Twenty-site frames and four-root traces

Anchor a green edge on pairs A,B. Their 016 deck and four stationary negatives F=C_A intersect C_B give exactly the [previous exhaustive twenty-site frame generator](https://github.com/mxym/math/commit/abfcfd27f6017c28c60dbc168956890e3edb9ea8), including the two shore orientations, both physical root hats, all four sorted F footprints and all 64 edge sets within F. Obtain the same 48,504 labeled frames from 40 rooted deck choices. To avoid repeatedly comparing isomorphic pairs of frames, retain 2,915 representatives: enumerate all 8! bijections from the first shore to the canonical deck rows, accepting one exactly if the column neighborhoods map bijectively to those of the canonical deck. The full key stores the transported A and B root masks, all four transported F footprints and their six internal edge bits; minimize over valid deck maps and all 4! F permutations with nondecreasing footprint masks. Equal keys imply isomorphism because this key determines every named adjacency and both marked pairs in the fixed deck. Roots within a pair are not ordered.

The two remaining pairs X,Y are outside the frame and U. Regenerate all possible single and double root traces as in the pentagon proof, including all trace equalities of distinct roots; the respective union and intersection are the restrictions of stationary and hat sets. The anchored green/red tests require precisely zero/one hat of either pair in the other's stationary set and four/three common stationary sites, respectively. For a green link the named part of the 016 stationary-height rule is also enforced. Keep all four-root traces fitting residual degree and pair-codegree budgets. Name the four new roots, making W of size 24 and s=25; the external roots are mutually nonadjacent. For the two newly introduced stationary sets C_X and C_Y we also know exactly the size of their **unnamed** intersection (total four/three less their named overlap). Their two membership bits partition the 25 sites into four known cell sizes. At each v, test that some choice of z neighbors in these four cells realizes both demanded x counts; reuse of sites at different v is neither required nor prohibited in this relaxation.

Each shape uses one canonical green-edge presentation. For 2K2 both outer pairs miss A,B in green and are green to one another. For P4 and C4 they each see a different one of A,B in green, with a red or green edge between them, respectively. For triangle+isolated one sees both A,B in green and the other neither. For the pendant shape choose the pendant edge as A,B: both other pairs see A only and are linked in green. These descriptions supply a labeling of every actual instance.

| green shape | passing four-root traces | after two separate stationary budgets | after joint four-cell test |
|---|---:|---:|---:|
| 2K2 | 6,856 | 2,422 | 1,673 |
| P4 | 35,483 | 0 | 0 |
| C4 | 35,483 | 0 | 0 |
| triangle + isolated | 94,996 | 43,017 | 21,004 |
| triangle + pendant | 6,150 | 0 | 0 |

## Triangle + isolated

Instead anchor its full three-pair triangle, not just an edge. The [rank-free physical covering of 589 twenty-six-site frames](https://github.com/mxym/math/commit/3732b0d0a9d39e817c2461ea78ab00ca00763ccc) applies independently of the rooted-cleanliness test; only the frames themselves, not their conditional exclusions, are used. The included generator regenerates all 589 from the matched eight-cube description. Enumerate the two outer roots, permitted equal traces, using the [rank-free three-cube outer station tests](https://github.com/mxym/math/commit/931636f38fab0ef3e93b259dbfddf0d0ee2136b0). Both directions of the true red hat test apply to each of the three green-triangle vertices, since **all three** links out of the isolated vertex are red. This gives 198,925 outer pairs. Now W has size 28 and s=21. The one separate stationary-set budget above, for the isolated pair, excludes **all 198,925**. The known x=0 equalities for all three anchored pairs are also asserted at every vertex for every candidate.

## 2K2: overlap of its two physically realized green edges

Every one of the 1,673 residual traces on the first 20-frame must place the other edge in **another actual 20-frame**. Neither disjointness nor a complete union is assumed. A first-frame vertex is in the second frame exactly if some second root sees it: a common vertex cannot be a root, every nonroot in the second frame sees one of its four roots, and all their off-U neighbors are named there. For each shared vertex its four-bit second-root incidence and n_U(v) agree on both frames. Compare against all 2,915 second frames and all four orderings of the two pairs' constituent roots. The second edge may be oriented with the chosen X first because both shore deck orientations were generated. Demand an injection of the shared vertices preserving their two attributes and **all adjacencies and nonadjacencies** between them. Every remaining second-frame vertex is assigned a new index.

On the resulting union, put in all edges from either frame and no still-undetermined edge. Overlap preserves all common adjacencies. The only undecided edges lie between unshared, nonroot vertices exclusive to opposite frames: new neighbors of a root must be in its own frame by definition of its complete C. Each of the four actual stationary sets is now **entirely named**. All n_U and all root-neighbor counts of named vertices are known exactly. At each v and each P the required extra number of C_P neighbors beyond the currently known ones is therefore

    d(v,P) = 6 + d_P(v) + 4(1_P(v)−1_(C_P)(v))
               − n_U(v)/2 − (already named edges from v to C_P).

Filter impossible new edges only when a named vertex's available degree or a pair's common-neighbor capacity would be exceeded by that single addition. Check d(v,P) between zero and the number of still eligible neighbors in C_P; then check existence of an individual admissible row meeting all four demands at v. For a simultaneous completion enumerate **every** admissible subset of further edges incident with each first-exclusive vertex; enforce the exact deficits at every opposite endpoint too and check every named degree and pair-codegree. This is complete for a necessary condition, with no assertions about undetermined outside vertices. The successive numbers of initial traces having any qualifying comparison are:

| step | traces with some realization of this necessary test |
|---|---:|
| matching color/height multiplicities | 604 |
| shared induced adjacency embedding | 252 |
| merged mandatory degrees and codegrees | 188 |
| available cross-edges cover each individual deficit | 14 |
| a row can cover all four deficits simultaneously at each vertex separately | 14 |

There are **138** labeled injective glue maps attaining the last stage across these fourteen traces. Exhausting every still-undetermined cross-edge row yields **zero** consistent unions, so 2K2 is impossible as well. These are counts of necessary combinatorial data, not labeled graphs.

Run `python3 -B verify.py` from this directory with Python's standard library and a C++17 compiler. Every source deck, auxiliary twenty-six-site triangle frame, candidate trace and row completion is regenerated. Neither solver dependencies, precomputed dual certificates nor a rank assumption are needed. Cases with one, two or three pairs are not decided by this exhaustion.
