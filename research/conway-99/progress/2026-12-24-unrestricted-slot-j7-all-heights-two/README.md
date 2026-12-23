# A norm-22 difference gives at most two 018 collision tickets per blind root

Zhang, Yongxian

Fix an actual, unoriented neutral norm-22 line in a hypothetical SRG(99,14,1,2). Choose its sign once, writing w. A ticket is an unordered pair of actual neutral norm-18 fields sharing a slot (p,Q) and having difference ±w. There is at most one choice of the root for a fixed pair. At each blind root p (w vanishes on its closed neighborhood) there are at most **two** tickets. No missing types, graph rank, optimizer, or modular-rank test are assumed. If there are b blind roots for this particular w, the total is at most 2b. In particular the all-root bounds by the number e of edges on either shore, e=0,1,2, are 22,12,2 respectively. This does not say every line has just one blind root.

## Four-parent equations and all shapes

Use the accompanying `complete-four-parent-equations` note, derived from the [rank-free norm-22 equality](https://github.com/mxym/math/commit/9f9132db5b9b66960ab7e454562da1a9de362627), and the [height moment](https://github.com/mxym/math/commit/d57e4ef1c13d267a8f5f9e7427a1ecb2b0df463e). For z outside the support h(z) is its number of positive (equally, negative) w-neighbors, and d(x) is the same-shore degree at a support site. The moment is

    Σ_zero (h−1)(h−2)/2 = 11−5e−Σ_support binom(d,2).

In particular all summands are nonnegative and a blind costs one. It is safe to keep p and its fourteen neighbors on the left and replace the right-hand side by 11.

The seven edges of N(p) form the mate matching M. Every *nonmate* pair in N(p) has exactly one common neighbor besides p, necessarily outside N[p]. Conversely each of the 84 far vertices has exactly two such parents, so this is a bijective labeling of all 99 vertices. Encode the 22 support sites of w as a simple graph L on the 14 parents, each edge signed by w. Each parent i has degree 2h_i, half each color. Every realizable Q is nonmate, of size four, spans four L-edges (two of each color), and satisfies

    (L−I−M)1_Q = h−1.

Within Q each vertex has L-degree h_i. Among the six possible pairs exactly two are absent; up to permuting Q they form a matching or meet at a vertex. The respective L-graphs on Q are C4 (2222) or triangle-plus-pendant (1223); these are the two initial cases. For two different proposed slots put n=|Q∩R|, m=1_Qᵀ M1_R. Necessarily 6≤4+2n+binom(n,2)+m≤10. An unoriented difference line is not counted twice: fixing the sign chooses f−g=w in every source. There is exactly one such ordered pair once p and Q are given.

## Exhaustive finite cover

Root the first slot at Q0={0,1,2,3}, with their mates 4,5,6,7, and split the last six into three mate pairs. Every Q0-labeling is equivalent under the full stabilizer of the star before any edges are placed. With the induced Q0 graph now fixed, row i of its cross block must contain exactly h_i of the ten external parents and cannot contain i's mate. Enumerate all four rows. The canonical representative uses each automorphism of the labeled C4 or triangle-plus-pendant together with the simultaneous permutation of its four mates, and every flip/permutation of the last three free pairs (sorting the two entries of each pair, then the pairs). This gives 7,362 and 16,761 cross blocks. For each outside parent with c neighbors in Q0, its h_i is c if its mate lies in Q0, else c+1; hence its remaining degree is c or c+2. The height budget and possible outside rows leave 7,328 and 16,663 respectively.

Try all 560 independent four-subsets. Check their four completely known equations and intersect the allowed 10-bit rows in all ten remaining equations. A joint family must admit a symmetric choice of the ten rows (undirected simple L, mate edges forbidden). The DFS branches over all compatible row masks, and the only family cutoff is the number of untried Qs plus the current size (an upper bound). Maximal *attainable sizes of this necessary relaxation when including Q0* have histograms (0,1,2,3) = (348,6387,589,4) and (601,15187,872,3); no larger family. Do not infer host existence from positive entries. For each of the seven possible triple blocks, explicitly try every pair of other masks and enumerate **all** symmetric row completions; 9 mask triples yield 18 graphs. Try all ± colors on their 22 edges with exactly h_i positive at each vertex and two positive among the four internal edges of every mask. This gives 240 fully signed boards. No other local test is needed to obtain 240.

For the signed isomorphism normalization each of the three Qs in turn is sent to {0,1,2,3} in all 24 orders; their mates follow, the last three pairs are permuted and flipped in all 48 ways, and exchanging the signs of w is allowed. The key is the sorted triple of Q masks followed by the two sorted sets of occupied pairs (sorted also between the two color sets). This equivalence preserves the physical assertion and covers all 240 signed boards in 21 classes. We use one generated representative of each.

## Terminal certificates: genuine adjacency is a single symmetric matrix

On a far site represented by mask m with w(m)≠0, reconstruct f_Q(m)=1[m∩Q≠∅]−1[w(m)<0]; on any remaining far site its value is 1[m⊂Q]. Its star is +1 at p and −1 on Q; g_Q=f_Q−w. Form the four known vectors V=(w,f_Q0,f_Q1,f_Q2). The six individual 018s and any neutral f_Q−f_R of norm at most 18 have independent shores: the norm-14 Fano, norm-16 C8, and norm-18 independent-support theorems. Therefore delete any candidate edge joining two vertices with the same nonzero sign in any such vector. Nothing about the other edges is assumed.

Let x_ab=x_ba∈[0,1] for each not-forbidden pair of distinct far sites. For each far a, and each of the fourteen parents i, the sum of x_ab over b containing i is 2−1[i∈a]−1[M(i)∈a]. Indeed a and parent i have one common neighbor when adjacent, otherwise two; amongst N[p] only the mate of i can already contribute. For each field v∈V we also have Σ_b x_ab v_b=−4v_a−Σ_{i∈a}v_i, from Av=−4v. These are the 18 integer right sides at every a. The coefficient of one undirected pair includes its contributions at *both* ends. For any signed integer row multiplier y we must have y·b ≥ Σ_j min(0,(yᵀA)_j) because each variable lies in [0,1]. All 21 generated representatives have a strictly negative discrepancy (17 admit a one-vertex certificate). No optimizer result is used in verification; the prices are small enough for exact integer binary64 arithmetic (maximum coefficient magnitude <1000, 1512 rows, fewer than 3500 columns; the script uses only integer additions/products in that range). Thus no triple is possible.

Run `node conway99-unrestricted-slot-j7-all-heights-two-verify.js`. It regenerates every domain and orbit and checks all 21 exact prices and both histogram assertions.

**Independent replay.** The entire standalone script was run in a fresh cloud directory. All 7,362+16,761 shapes, the retained 7,328+16,663 cross blocks, 240 signed boards and 21 orbits were reproduced, all 21 prices had strictly negative discrepancies, and the process ended with the stated PASS and exit code 0.
