# Physical inverse at the degree-28 endpoint: at most two minimum-root 026 axes per actual 16-set

Author: Zhang, Yongxian. This is a rank-free, restricted inverse theorem, not a global exclusion.

## Scope

For a signed-unit 026 u with matching shores in the [16-point endpoint theorem](https://github.com/mxym/math/commit/57c21ba444ad5fa3877c1a784360c230f0ffa2c3), assume e=4, X=28, and exactly two eligible roots across both signs. We work in the true opposite-cap regime: every within-shore matched edge has its unique triangle cap in the opposite shore (as for a 026 with 337 absent). An isolated site of a shore sees four opposite neighbors; these four are independent unless it caps an edge in the opposite shore. Thus each sign has at least one eligible singleton, and equality forces the four opposite-edge caps to be four distinct singletons in each sign. The other singleton of each sign is the free root. The eight monochromatic edges on the 16 endpoints E are a perfect matching; the eight caps are all distinct and outside E. A triangle in E would contain a monochromatic edge, so E is triangle-free. The total number of edges in E is 36. Throughout, an axis is unoriented (u and -u count once).

Endpoints of one monochromatic pair versus endpoints of an opposite pair form a matching of size at most two: seeing both opposite endpoints would make an E vertex their unique cap. These 4-by-4 cells contain X=28 edges out of 32 matching positions, leaving total deficit four.

## Distinct axes on E have edge-disjoint monochromatic matchings

Once the two shore signs on the actual set E are given, eight matching caps are fixed with their signs. Only the one free positive and one free negative are unspecified. Two distinct completions would differ by a nonzero neutral integral vector of square at most 8 (two vectors of norm 2 outside the common 24 sites), below the established neutral minimum 14. Thus orientations on E determine the actual axis.

Compare two signings of the same E. Mark a vertex if the signs differ. Call an old monochromatic pair split if just one endpoint is marked. At every vertex the new signing must have exactly one monochromatic neighbor, just as the old one does. Thus the number of incident OLD cross edges with one marked end is exactly one at each endpoint of an old split pair, and zero otherwise. Counting those cross edges from each OLD shore gives the same number a of split old pairs per shore. A cell consisting of one split pair and one unsplit pair must lose at least one of its two matching positions: a full matching would cross the marks at an unsplit vertex. There are 2a(4-a) such cells, and only four positions lost. Thus a=0 or 4. If a=0, the switch indicator is constant across every edge of E, and E is connected: contracting the eight original pairs gives K(4,4) minus at most two empty cells, which is connected (each empty cell costs two). Hence the two signings coincide up to sign. Otherwise all original pairs split, giving disjoint monochromatic matchings. The two signs also have inner product zero on E.

## Three simultaneous axes are impossible

Suppose three distinct actual axes share E. Label each vertex by its three signs. A matching edge of index i preserves exactly sign i, reversing the other two. The three corresponding even-weight flips generate the even-weight subgroup of the binary 3-cube. Each matching is a bijection, so each of the four sign labels of even parity has the same multiplicity, and likewise for odd parity. There are 36-3(8)=12 further edges; they reverse all three signs, so both parities occur. A multiplicity of one creates a K4 on those four labels (the three matchings), impossible in triangle-free E. With 16 vertices total each parity therefore has multiplicity exactly two per label. In particular three distinct endpoints cannot have identical signs in all three axes.

For all 83 vertices z outside E put w_z=|N(z) intersect E|; for i in E put d_i=|N(i) intersect E|. The first two moments, from A^2=12I-A+2J, are
[
 \sum_z w_z=152,qquad \sum_z w_z^2=632-\sum_{i\in E}d_i^2,qquad
 \sum_z (w_z-1)(w_z-2)/2=(342-\sum_i d_i^2)/2\le7 .
]
The last inequality uses sum d_i=72 and the integer minimum 328 (eight fours and eight fives). Each axis has ten singletons on the two shores outside E; its eight caps and two free roots are those ten points. Their total of w_z-2 equals 2(40-28)-20=4. Whenever a singleton sees an E vertex, that endpoint must be opposite its sign, since a singleton has no own-shore neighbors. Hence if w_z>=3, at most two of the three axes can use z as a singleton (three endpoints cannot have the same three signs). In fact whenever z is shared as a singleton by two axes it is a free root in BOTH: if it capped a monochromatic edge of one axis, that edge has opposite signs in the other axis. This argument for sharing does not require w_z>=3.

Let k_z be the number of these three axes using z as a singleton. Among z with w_z>=3 at most three have k_z=2 (the three axes together have just six free flags). For k=0,1,2 and integer w>=3,
[
          k(w-2)\le (w-1)(w-2)/2+1_{k=2}.
]
Discarding nonpositive contributions at w<=2 and summing gives 12=3(4)<=7+3=10, impossible. In particular **at most two** actual minimum-root axes u can map to a fixed physical E. This simultaneously excludes any larger family, without enumerating configurations or relying on native-rank hypotheses.

## If two axes survive: they pay a common free root, and their two matchings form four 4-cycles

For two axes the same calculation gives
[
8\le 7-(\sum_i d_i^2-328)/2+s,
]
where s counts shared free roots with w>=3; s<=2. Thus s>=1, and no two axes share E when the degree-square excess is >=4. At each such root the actual charge-minus-two field g=D1_E+2 has g_z=2-w_z<0, and w is either 3 or 4 (by the preceding endpoint theorem). If w=4, both axes oriented positively at this common root use literally the same quartet of E neighbors; w=3 alone does not imply the same quartet. Their inner product on E is zero and they share exterior support only at free roots. They have one free singleton of each sign, so if they have both free points in common the local products there have the same sign. Consequently their full absolute product is 1 or 2, according as one or both free points coincide.

Split E by the two signs into four sets A=(++), B=(+-), C=(-+), F=(--), of size four each. The two monochromatic matchings give perfect bijections AB, AC, BF and CF: along an edge of one matching exactly the other sign reverses. Number the four sets so that AB, AC and CF preserve index, and BF is a permutation pi. All other edges belong either to A--F (matrix K) or B--C (matrix L), and altogether there are 20. In K no row i meets column i or pi(i), by the no-triangle condition. The same holds in L (walk from B_i through A_i or F_pi(i) to C). Thus e(K)+e(L)<=2(8+fix(pi)), and pi has >=2 fixed points. If it is a transposition, both matrices fill *all* their allowed positions. Number the swapped positions 0,1. In every sign group, vertices 0,1 already share both common neighbors (indices 2,3 in the opposite group), and vertices 2,3 already share two (indices 0,1). Any three points of that group contain one of these saturated pairs, so a physical exterior vertex cannot see three of that same sign group. This contradicts s>=1. Hence pi is the identity: the union of the two matchings really is **four vertex-disjoint 4-cycles**, K and L avoid their diagonals and together miss just four of the 24 remaining entries. No claim here that this last endpoint-core class extends or fails to extend.

The result counts distinct axes for a specified E. It is not yet a bound on the number of such E yielding one physical field g, a ban on all two-root axes, or a rank-38 exclusion.
