# A double-contact vertex sees at most four lows in three uniform islands

Research: Zhang, Yongxian.

Assume a hypothetical SRG(99,14,1,2) contains the following uniform three-island configuration. Each of three disjoint seven-islands has edges 01,02,03,04,12,34,56,15,35,26,46. 0 is the high, 1–4 are mids, 5 and 6 are lows. The three highs form a triangle T, with no other between-island edges. Outside these islands the 11 zero sites Z, 60 single sites S and seven double sites D have respectively 0,1,2 neighbors on **each** island. The D contact pairs in each island are precisely 14,15,23,26,35,46,56, one of each. Everything below follows under these assumptions without any rank assumption. It neither forces these islands to occur nor rules out all such configurations.

**Lemma.** Each d in D touches at most four lows in total. Equivalently if it touches both lows on each of two islands, its contact on the remaining island must be 14 or 23.

Let W_i be the neighbors of high i outside T. No vertex outside T can touch two highs, since their edge already has its third high as its unique common neighbor. Members of W_i are the four mids on island i and eight S. A member x of W_i has precisely one neighbor in W_j for each j different from i: x and high j are nonadjacent, one common neighbor is high i, and precisely one more is in W_j. Also the neighborhood of every vertex is seven disjoint edges, because its fourteen incident edges each have one common neighbor with that vertex.

Let k_i be the number of d's low neighbors on island i and k their sum. The two common neighbors of d and high i consist of 2−k_i mids and k_i sites in S in W_i. In particular k is the number of near singles adjacent to d. If k≥5, two islands contribute 56 and the third contributes 56 or one mid and one low (15,26,35,46). Each is a genuine edge, so in N(d) the six marked island vertices already form three complete pairs. No near single in N(d) can therefore touch any of these six. Any two near singles in the same wing cannot be adjacent: their common neighbors already include d and their high. For two in different wings, at least one is on a 56 wing W_i. The other, being a single, has an island-i contact; it cannot be the high or either low and so it is a mid. This is its unique neighbor in W_i and rules out adjacency to the other single. Thus the k near singles form an independent set in the remaining four edges of N(d), forcing k≤4, a contradiction.

## Finite catalogue and intersections

Rows are the collaborator's normalized island contact labels with explicitly labelled choices of old D edges; they are not graphs or pairwise inequivalent full structures. Let e count edges induced by D (0≤e≤3). The raw catalogue (by e=0,1,2,3) has 3270,5760,2704,307 rows. The lemma alone removes 420,839,422,36 (1717 total). The two additional relaxations below overlap the hand bound:

| Gate | e=0 | e=1 | e=2 | e=3 |
|---|---:|---:|---:|---:|
| Raw |3270|5760|2704|307|
| Raw + hand bound |2850|4921|2282|271|
| D/Z residual only |3270|5760|2566|54|
| D/Z plus single-star groups |3270|5760|2566|40|
| All three gates |2850|4921|2180|31|

The hand bound therefore rejects another 1654 rows after these other gates; 9982 rows satisfy this combination of necessary conditions. In the e=3 slice the hand bound rejects 11 among the 54, two already rejected among the 14 single-group rejections, thus nine more among 40. No survivor represents an extension.

For details of the three-edge degree identity see [the preceding three-edge note](../2026-12-20-three-island-dz/README.md): each d has degree 2+deg_D(d) in Z and 6−2deg_D(d) in S, and Z vertices have the same D and Z degrees. For all e, general_dz.cpp distributes each old D-pair common-neighbor deficit as unit clique contributions from S and Z; group sizes are capped by remaining vertex degrees. In particular D incidences at the eleven Z sum to 14+2e, so multi-D Z groups must save at least 3+2e sites compared with one site per incidence. The recursion pivots on an uncovered pair, tries every allowed clique of size at least two containing it, then both kinds of outside vertices. Singleton and zero groups have been relaxed; if the relaxed recursion fails the old table cannot extend.

At e=3 the D graph must be three disjoint edges, nine Z vertices have D degree two and two have degree one, and each S has at most one D. Hence their D contacts are prescribed up to permutations of identically labelled Z columns. three_dz_full.cpp fills a Z graph of the required degrees subject to known common-neighbor caps. It then separately checks each d: fill all 6−2deg_D(d) of its single neighbors, each with one island contact per arm, and with the two necessary Z contacts (three if a near S, i.e., touching one high). These numbers follow also from u=(A−3I)1_B, Au=14·1−4u: for an S with one D, k_Z=2+number of its neighboring highs. Pairs of S adjacent to this d can share at most one additional old site. The row search exhausts the residual common-neighbor quotas of (d,old site), and only requires the seven groups to be separately possible on one and the same Z-graph. Among the 54 old tables the test inspects 214136 full Z assignments, 890379 Z-search nodes and 6085257 single-group recursion nodes, and finds a relaxed witness on 40 rows.

## Reproduce (GCC C++17, Python standard library)

    g++ -O3 -std=c++17 uniform28.cpp -o uniform28
    ./uniform28
    g++ -O3 -std=c++17 general_dz.cpp -o general_dz
    ./general_dz < double14-A2uni28.tsv > general.new
    g++ -O3 -std=c++17 three_dz_full.cpp -o three_dz_full
    ./three_dz_full < double14-A2uni28.tsv > group.new
    diff general_dz.log general.new
    diff three_dz_full.log group.new
    python3 count.py double14-A2uni28.tsv general.new group.new

The two text logs are bundled for quickly reproducing the intersection with count.py. The raw labels are zero-based lexicographic permutations of the seven old contacts. The only action used by the hand-bound postfilter is to count the six marked contact vertices for each d. The group test does not use the low bound or rank.
