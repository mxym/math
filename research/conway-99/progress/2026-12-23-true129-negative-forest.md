# The 20 negative vertices of a true 129 form a forest

Zhang, Yongxian.

Let A be the adjacency matrix of a putative SRG(99,14,1,2), and let f be any true 129: it has integral entries in {−1,0,1}, charge 1, norm 29 and sum −11, with (A+4I)f=−2·1. (Here and below norm denotes squared norm.) Thus P={f=1} has 9 points, N={f=−1} has 20, and Z={f=0} has 70. No rank, short-shell absences, automorphism assumption or centered-angle assumption is used.

Write e=e(P). At each negative vertex x, d_P(x)=d_N(x)+2; at each positive x, d_N(x)=d_P(x)+6. Counting cross edges gives 40+2e(N)=54+2e, hence e(N)=7+e.

Suppose there is a shortest negative cycle X of order m. It is induced. Since e(N)≥m, e≥m−7. Every vertex on X sees at least four positives and any other negative at least two. Over all pairs of positives, the common-neighbor stock is exactly 2·binom(9,2)−e=72−e, by λ=1, μ=2. Counting their negative common vertices alone uses at least 6m+(20−m)=5m+20. Thus 5m+20≤72−e≤79−m, or m≤9.

Across all unordered pairs of X, the graph supplies 2·binom(m,2)−m common neighbors with multiplicity. Internal witnesses use exactly m (each cycle vertex sees its two cycle neighbors, including when m=3). Hence exterior witnesses have exactly m(m−3) pair incidences. The nine positives have at least 4m incidences with X in total. By integer convexity of binom(d,2), their pair incidences are at least the balanced distribution on nine vertices:
  
|m|outside budget|positive contact minimum|minimum positive pair incidences|
|---|---:|---:|---:|
|3|0|12|3|
|4|4|16|7|
|5|10|20|13|
|6|18|24|21|
|7|28|28|30|
|8|40|32|42|
|9|54|36|54|

The first six rows are impossible. In the last row equality forces exactly four contacts at each positive and exactly four positives adjacent to each member of X (every member had ≥4). Thus d_N(x)=2 on X; it has no negative neighbor outside the cycle. The 9 cycle vertices must send 9·(14−2−4)=72 edges to the 70 zeros, but no zero can meet two cycle vertices because all 54 pair incidences are already consumed by positives. Contradiction. Thus N is a forest, with exactly 20−e(N)=13−e components.

## Strengthening: each tree has at most ten vertices
If T is a negative tree component on m≥2 vertices, then e≥m−8. The total of d_P over T is 4m−2; by convexity the minimum of ∑_{x∈T} binom(d_P(x),2) is 6m−6 (two endpoints with 3, the rest with 4). Add ≥20−m from the other negatives and compare with 72−e to get m≤11. For m=11 equality is forced throughout: e=3, the tree is an eleven-point path, other nine negatives are isolated, and every pair of positives uses its entire common-neighbor quota within N. For each positive vertex p, summing the quotas for its pairs with the other eight positives gives
 ∑_{x∈N, x~p}(d_P(x)−1)=16−d_P(p).
Subtract the 6+d_P(p) neighbors in this sum to get ∑_{x∈N, x~p}d_N(x)=10−2d_P(p), even. The only odd-degree negatives in the whole graph are the two path endpoints, so each p sees both or neither. Both endpoints have three positive neighbors, so they have three common neighbors, contradicting μ≤2. Therefore m≤10.


## Strengthening: every negative tree is subcubic and a caterpillar

For a negative vertex x put a=d_N(x). Its positive neighborhood has a+2 vertices and the other 7−a positive vertices are nonneighbors of x. The sum of the positive degrees of its a negative neighbors is at most a+2(7−a)=14−a: each negative neighbor y can have at most one common positive neighbor with x, while each positive nonneighbor p of x can meet at most two neighbors of x. Since d_P(y)=d_N(y)+2, it follows that

    sum_{y in N, y~x} d_N(y) ≤ 14−3a.

The left side is at least a, so a≤3. If a=3 the sum is at most five, and at least one of the three neighbors is a leaf. Deleting all leaves once leaves maximum degree two, and, by the forest theorem, each nonempty component of that remainder is a path. Thus every negative tree is a caterpillar (including the small degenerate paths). If two degree-three negative vertices are adjacent, at each one the remaining two neighbors must have degree one: the neighboring degree three and the two leaf degrees already sum to the upper bound five. Their whole component is therefore the six-vertex double star. Again no rank or family-absence assumptions are used.


## Uniform consequence for smaller genuine charge-one fields

For a genuine signed-unit charge-one field with p≤9 positive and p+11 negative vertices, the same row equations give e(N)=e(P)+2p−11. If a negative shortest induced cycle has order m, its vertices consume at least 6m positive-pair incidences while other negatives consume at least p+11−m. Therefore 5m+p+11≤p(p−1)−e(P), and e(P)≥m−2p+11, so 6m≤p²−22. In particular m≤9. The nine-slot convexity table above is a lower bound for p≤9 positive vertices as well (append empty slots). It rules out m≤8; m=9 requires p=9 and was already contradicted. Thus the negative shore is a forest in every such field.

For a negative tree on m≥2 sites, the positive incidence count is 4m−2. Convexity gives at least 6m−6 positive-pair incidences from that tree, plus p+11−m from all other negative sites. Since e(P)≥m+10−2p, the pair budget gives 6m≤p²−15. Also the proof of the neighbor-degree sum now gives

    sum_{y in N, y~x} d_N(y) ≤ 2(p−2)−3d_N(x).

Consequently every genuine 127 (p=8) has negative components that are paths of at most eight vertices or isolated K1,3 stars (a degree-three vertex forces all three neighbors to be leaves). For 125 (p=7) all components are paths of order at most five, for 123 (p=6) at most three, and for 121 (p=5) the negative shore is independent. The latter small-shell cases may also follow from specialized prior arguments; this uniformly derives them without ranks, missing-shell hypotheses or key selection.


## Final short-field branching restriction

At a negative vertex x let Y=N(x)∩N be its a negative neighbors. A positive vertex outside N(x) has at most two contacts in Y. At most binom(a,2) such positive vertices can have two contacts, because any pair of Y already has x as a common neighbor and can have at most one additional one. The positive neighbors of x contribute at most a contacts in total (one for each y∈Y). Thus the bound above can be sharpened to

    sum_{y in Y} d_N(y) ≤ p−2−2a + min(p−a−2, binom(a,2)).

For p=9 and a=2 or 3 the bound is four. In particular a degree-three vertex has at least two leaf neighbors and its remaining neighbor has degree at most two. If that last neighbor has degree two, its other neighbor must be a leaf, by applying the bound at the degree-two vertex adjacent to the degree-three vertex. A pair of adjacent degree-three vertices is therefore impossible (strengthening the earlier conditional double-star description). Every negative component of a genuine 129 is either a path of order at most ten, a four-vertex claw, or its five-vertex single-edge subdivision. No rank or absent-type assumption is used.


For the shorter fields the strengthened neighbor-sum inequality immediately improves the earlier path-size bounds. With a=2 and p≥5 its right-hand side is p−5. For a genuine 127 (p=8), a degree-two negative vertex therefore cannot have two degree-two negative neighbors, so a path component has order at most four (the isolated claw remains the only branching shape). For a genuine 125 (p=7), both neighbors of any degree-two vertex are leaves, giving only P1, P2, and P3. For a genuine 123 (p=6), the bound is one, which is smaller than the minimum two for two negative neighbors; all components are P1 or P2. These supersede the weaker path bounds for these smaller shells in the earlier paragraphs.
