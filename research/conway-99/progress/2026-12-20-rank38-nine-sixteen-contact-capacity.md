# Norm 28 in the −4 eigenspace: a one-point contact capacity

Zhang, Yongxian · 2026-12-20. This note gives necessary conditions on a hypothetical simple strongly regular graph with parameters (99,14,1,2). No assumption is made about automorphisms, modular rank, grid counts, or the presence of prisms.

## An integral field of squared length 28

Let A be its adjacency matrix, and f an integer column with Af=−4f, ∑fᵢ²=28. Positive and negative masses coincide, say m, since A is regular of degree 14. Then

    2m = 28 − Σᵢ |fᵢ|(|fᵢ|−1).

If |fᵢ|≥3, then m≤11. At that point the eigen-equation demands at least 12 units of opposite-sign mass among its neighbors; impossible. Hence |fᵢ|≤2. Write a=#(+2), b=#(−2). Then m=14−a−b. If two points both have value −2, each needs at least eight units of positive neighbor mass (any negative neighbors only increase this requirement). Their common positive neighbor mass is at least 16−m=2+a+b by inclusion-exclusion, but at most four: any two vertices have at most two common neighbors, each of weight at most two. This forces a+b=2 and b=2, so in fact each positive neighbor has weight one and the common positive mass is at most two, a contradiction. Replacing f by −f handles +2. Thus **a≤1 and b≤1**. The complete list of permitted marginal profiles (#(+1),#(−1),a,b) is (14,14,0,0), (11,13,1,0), (13,11,0,1), or (10,10,1,1). These are necessary profiles, not existence claims.

## No same-sign neighbor of a doubled site

Suppose f(j)=−2, and put a=#(+2)∈{0,1}. The total positive mass is 13−a and every positive site has weight at most 1+a. If exactly t of the neighbors of j are negative (all are −1), its positive neighbor mass is 8+t. For any such negative neighbor v, the eigen-equation at v demands at least six positive mass, because j contributes −2. Since v and j are adjacent, v has at most one positive neighbor in N(j), of weight at most 1+a. Outside N(j) there are only (13−a)−(8+t) units of positive mass. Together this is at most 6−t, impossible for t>0. Hence a doubled site has **no same-sign neighbor**; its opposite-sign neighbor mass is exactly eight. The positive case follows on replacing f by −f. In particular an exterior triple-contact point of a sixteen-edge nine-set cannot touch any of its internal sites of degree at least five, and cannot be adjacent to any other exterior point with at least two contacts. A degree-two internal site cannot be adjacent to an internal site of degree at most three. If i∈S has degree two and an exterior j has three contacts, then i~j: otherwise replacing i by j creates a forbidden nine-set with seventeen edges (previous general theorem, not a new rank-specific obstruction).

## A single doubled sign: at most one edge among ordinary negatives

Suppose j is the sole −2 and there is no +2. Put P={f=1}, N={f=−1}, Z={f=0}, of sizes 13,11,74. Write H=N(j)∩P, of size eight; the other six neighbors of j are zeros. Let e_P,e_N count edges induced in the two sets. If C counts P−N edges, summing Af=−4f yields C=36+2e_P=44+2e_N, hence e_P=e_N+4. For z in Z let h_z count its P-neighbors. Degree counting gives Σh_z=138−4e_P. All pairs in P have total common-neighbor allowance 2·binom(13,2)−e_P. The vertex j accounts for 28; each ordinary negative has 4+d_N positive neighbors, and positive vertices account by their own degrees. Thus

    Σ_{z∈Z} binom(h_z,2)=62−e_P−8e_N−D,
    D=Σ_{p∈P}binom(d_P(p),2)+Σ_{n∈N}binom(d_N(n),2).

Combining with binom(h,2)≥h−1 gives 5e_N+D≤10. If e_N=2, then e_P=6 and D=0. P induces a six-edge matching with just one isolated site, so Σ_{p∈H}d_P(p)≥7. But j has total common-neighbor count 2·13−8=18 with P; its six zero neighbors each have at least two positive neighbors (j alone has negative weight two). Thus Σ_{p∈H}d_P(p)≤6, a contradiction. Consequently e_N≤1 and e_P∈{4,5}. With a single +2, reverse signs. The earlier signed-unit norm-28 edge inequality is a different case, with no doubled site.

## Both signs doubled: at most three edges on either ordinary side

Let f(u)=2, f(v)=−2 and c=[u~v]. Now the ordinary sign sets P,N both have size ten, with 77 zeros. Neither heavy site has a same-sign neighbor. H=N(u)∩N has size 8−2c; N(v)∩P has the same size. Each heavy site has 6+c zero neighbors. Summing the pointwise equation over P and over N shows their internal edge numbers are equal, say e: the P−N crossing-edge number in either count is 24+4c+2e. Let h_z be the ordinary positive neighbor count at a zero, D the two ordinary same-sign degree binomial sum, and s=Σ_{n∈H}d_N(n). Then

    Σ_Z h_z = 108−2c−4e,
    Σ_Z binom(h_z,2) = 70−10c−binom(8−2c,2)−9e+2s−D.

Indeed each ordinary negative n has 4+d_N(n)−2[n∈H] ordinary positive neighbors, v contributes binom(8−2c,2), and the total allowance of all ordinary positive pairs is 90−e. Applying binom(h,2)≥h−1 gives 5e+D−2s≤11 for c=0, ≤16 for c=1. Next the total common-neighbor allowance between u and all ordinary negatives is 12+2c. At a zero neighbor z of u the ordinary negative neighbor count is at least 2−2[z~v]. The two heavy sites have only zero common neighbors, exactly 2−c. Thus s≤(12+2c)−[2(6+c)−2(2−c)]=4−2c. For c=0 this implies e≤3. For c=1 it implies e≤4, and at e=4 would force D=0. But N would then have a four-edge matching with only two isolates, forcing degree sum at least four on the six sites H, exceeding s≤2. Therefore e≤3 in both cases. This is only a necessary bound, not a classification of induced graph types.

## Every nine points spanning exactly sixteen edges

Use M=3I−A+J/9. The strongly regular identity A²=12I−A+2J gives AM=−4M and M²=7M. For any nine-set S with e(S)=16 the column f=M1_S is integral and its squared length is 7(3·9−2·16+9²/9)=28. On S the value is 4−d_S(v); off S it is 1−d_S(v). Consequently all induced degrees of S lie between 2 and 6, with at most one of degree 2. Every external point has at most three contacts with S, and

    #{outside points with three contacts} + #{inside points of degree six} ≤ 1.

This applies to **every** such nine-set independently of its induced isomorphism type. If T=Σ_{s∈S} binom(d_S(s),2), c is the number of external triple contacts, and n_j the number of external points with j contacts, ordinary first and second incidence moments sharpen to n₂=56−T−3c and n₀=52−T−c (and n₁=90−n₀−n₂−c). Indeed the degrees out of S sum to 94; the total over all common neighbors of pairs from S is 16·1+20·2=56. 

## Locally aligned six-site ladders around any triangle

Fix a triangle root, with its three 12-site wings and 60 remaining far sites. The standard root decomposition follows from λ=1, μ=2: in each wing there is a mate matching, each pair of different wings has a matching, and a far site meets exactly two sites of each wing, never both ends of a mate pair. Select one mate pair from each of the three wings, such that P↔Q and Q↔R carry the chosen pairs to each other. Only these two **local** bridges must be aligned. Let S be the root plus the six sites. It spans 16+k edges, k=0,1,2 the number of terminal R↔P links among these six. For k=0, root and Q sites have degree four, the two pairs of P/R sites degree three. Each of the four outgoing terminal endpoints in other P/R sites is distinct; their field values are −1 and all 26 other old sites off S have value zero. Write n for a far point's number of contacts with the six sites; 0≤n≤3. Its field value is 1−n. The four +1 and four −1 old values leave squared norm 20 on the far part, and the latter sums to zero. Thus the far contact histogram (n₀,n₁,n₂,n₃) is either (10,40,10,0) or (9,43,7,1); in particular **at most one far point three-hits this local axis**. The two other terminal cases must not be conflated: k=1 gives the [already excluded nine-point seventeen-edge pattern](https://github.com/mxym/math/commit/748dd7e7232be197563801b2de4aa4627f92a008), while k=2 yields M1_S=0, so every far site meets exactly one of these six sites. These assertions do not assume any such local alignment occurs at every root.

**The local ladder is actually stronger for a purely elementary reason.** If a far site x sees opposite signs in the chosen P,Q pair then these two vertices are opposite corners of the old aligned square, which already supplies their two common neighbors. Hence contacts in P and Q must have the same sign. The same holds in Q and R. If x made three contacts, then the P,Q,R contacts would all have the same sign, and the adjacent pair x,Q would have the P and R contacts as two common neighbors, contradicting λ=1. Thus the six-site open ladder has exactly the one actual required contact histogram **(10,40,10,0)**; the alternate profile above is only what the norm argument allows before the old square constraints. This uses only the two local alignments. The corresponding single-word triple test supplies no new exclusions on a standard two-aligned M364 shell whose basic near-pair bounds have already been applied.

Independent finite check of that limitation: in coarse M364 endpoint masks 2, 6, 8, 62 each initial bank has 73,802 words. Enumerating all exact sixteen-edge nine-sets wholly within the old 39 sites (eight such sets per mask), or with one proposed word plus eight old sites, the coordinate multiplicity test and same-sign-neighbor prohibition by themselves rejected zero single words on each of the four inputs. There were respectively 16,820, 16,820, 16,820, 16,772 incidence-compatible ways (over all proposed words) to form the latter kind of nine-set. Counts are of partial configurations, not complete graphs. No general conclusion about other nine-sets or more than one new word follows; the eigenfield theorem and the one-doubled-side edge cap above make no alignment assumption.

## A prism-free eleven-site pattern for which the triple bound is decisive

This is a forbidden *partial graph*, not a claimed 99-vertex graph nor a proof that any hypothetical graph must contain it. Number vertices 0 through 10 and take the following upper-neighbor lists:
```
0: 1 2 3 4
1: 2 5 6
2: 7 9 10
3: 5 7 8
4: 6 8 10
5: 6 8
6: 7
7: 9
8: 9 10
```
The first nine vertices span sixteen edges; the two omitted vertices meet them in {2,7,8} and {2,4,8}. All 55 presently known common-neighbor upper bounds hold. There is no pair of disjoint triangles with three crossing edges, and every 7-, 8-, and 9-set in this pattern has at most 11, 13, and 16 edges respectively. Both real spectral forms restricted to the eleven sites are positive definite by exact leading minors. The degree and pair-contact budgets of the first nine sites alone can all be filled with ninety exterior contact words if the two triple contacts are permitted. But the new bound on a sixteen-edge nine-set forbids the simultaneous two triple contacts. The [companion standard-library check](2026-12-20-rank38-nine-sixteen-eleven-replay.py) constructs the edge list and naive contact relaxation, verifies all of these comparisons directly, and can be run with Python 3.8+.
