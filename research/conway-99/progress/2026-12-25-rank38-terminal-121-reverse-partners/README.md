# One true 337 and one terminal 121: the reverse partner graph has no native-042 triangle

Zhang, Yongxian

Fix an actual 337 field b and an actual charge +11 signed-unit 121 c. Count only physical 028 exchanges from b whose five-edge mother is precisely c in the [unoriented exchange transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5). Let m be the number of such records; the starting endpoint b is fixed. No symmetry is assumed. We first work at any rank. For the triangular and numerical prices we assume the entire graph has **no true signed-unit 026**; absence of every ordinary 026 vector is not needed.

## Exact inverse, with distinct difference axes

Write N, Z for the 35 negative and 62 zero sites of b. Every record has f=1_S−1_T for S contained in N, T contained in Z, both of size 14; its other endpoint is b+f. Orienting from the fixed endpoint specifies f uniquely. With D=3I−A, reconstruction gives
$$
 A1_S=2{\bf1}+b-c+3 1_T, 
 A1_T=2{\bf1}+b-c+4 1_S-1_T .
$$
Thus S determines T. For two records put u=1_S−1_{S'}, v=1_T−1_{T'}. They have disjoint supports; Au=3v, Av=4u−v, so 3||v||²=4||u||². The numbers exchanged in each shore are 3k and 4k, k=1,2,3. At k=1 each of the four positive sites of v sees at least three of the three positive sites of u. These three sites have only three unordered pairs, each with at most two common neighbors, too few for the twelve used wedges. Thus k=2,3 only.

The difference h=f−f'=u−v is an actual signed-unit neutral eigenfield of cost 14k, i.e. a true 028 or 042, even where a general field of that norm need not be signed-unit. It is original-native: 3h=Du, an integral sum of original station vectors with total coefficient zero, and three is invertible in the original quotient modulo seven. Both b and c are orthogonal to h, since b·f=−14 and c·f=0 for every record. Every unordered pair of records uses a **different unoriented physical h** within this fixed (b,c). Indeed all f have norm 28. Two distinct edges of the same difference line can be parallel oriented so their first endpoints differ by a nonzero vector perpendicular to h. A shared endpoint is impossible for distinct equal-length parallel edges on a sphere. The longer diagonal of the resulting parallelogram has half squared distance at least 14+14=28, exceeding the just-proved maximum 21. We have not asserted distinct axes across different (b,c) pairs.

## Two root wings forbid a triangle of radius 21

In absence of true 026, the two positive roots p,q of b and of every b+f are nonadjacent, and their two common hats are negative in every such field ([337 transport](../2026-12-20-unit-26-37-transport.md)). Each root has ten negative and four zero neighbors in b. Its exclusive neighbors therefore include eight negatives and four zeros. The two root-private wings are disjoint; the far block contains exactly seventeen negatives and fifty-four zeros. No S can contain a common hat, since the hat is negative in both endpoints. Write a=c_p and d=c_q in {-1,0,1}. At root p each S and T selects exactly 3−a private negatives and zeros, respectively; the analogous margin at q is 3−d.

Make an edge L between two records precisely at k=3. Then |S∩S'|=5 and |T∩T'|=2. The two four-site zero wings alone give |T∩T'|≥4−2(a+d). If a+d≤0 there is no L edge. If a+d=1, the root values are 0 and +1. The zero root's three-of-four subsets must overlap in at least two, so the other two-of-four subsets must be complementary for every edge. There cannot be an L triangle; in fact the entire graph is bipartite by the three complementary pairs of two-subsets.

For a=d=1, both root wings avoid every c-positive site because c's positive shore is independent. Write H=N∩{c=1}, h=|H|. Every S and every T has at least four c-positive sites: its five internal edges form either 5 isolated edges or one three-point path and three isolated edges away from its isolated stations, hence 4 or 5 isolates and c=1 there ([junction theorem](https://github.com/mxym/math/commit/8d1d62d875340f2e2c2cfde8c10696f8ef29d793)). In particular h≥4. There are only 14−h positive sites of c in Z, all outside the root wings. Suppose that three mutually L-adjacent records exist. On each four-site zero wing their three two-subsets give total pair intersections at least two (six incidences on four sites); the two wings spend at least four of the total 3·2=6 units. On c-positive zero sites they have at least twelve incidences among 14−h sites, costing at least 12−(14−h)=h−2 pair intersections. Hence h=4. Their S sets must all contain these four H sites, all on the seventeen-site far negative block. Each S uses ten far negatives, so besides H the three sets choose six each from thirteen sites, costing at least 18−13=5 pair intersections. Yet their total remaining intersection budget across the whole graph is only 3(5−4)=3. This contradiction covers the last root type. It neither excludes every individual 042 nor asserts that all remaining formal types occur.

## Rank-free physical capacity and seven-face inventory

Let U(b,c) be the actual number of unoriented original-native signed-unit 028 lines perpendicular to both specified fields. Every nonedge of L costs one distinct such line. By the preceding triangle obstruction and Mantel,
$$
 \binom m2-\lfloor m^2/4\rfloor \le U(b,c).
$$
If a+d≤0 replace the left side by binom(m,2). If (a,d)=(-1,-1) not even one record is possible: the height t at both roots would be four, exceeding the total terminal defect 4−J ([height identity](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5)). In type (-1,0) all T contain the whole first four-wing and three sites of the other four-wing; no two may choose the identical triple on that wing, since their intersection must be six. Thus m≤4 in that type.

Here is a further absolute bound on any subset of mutually short pairs, also applicable to each neighborhood in L. The induced 35-site adjacency A_N has seventeen degree-two, sixteen degree-three and two degree-four vertices, the last being the two common hats. Indeed a negative vertex of b has 2 plus its number of positive neighbors as its degree within N. Therefore tr(A_N²)=90, sum deg²=244, and there are 77 wedges. If C counts its four-cycles, the number of wedges not in any four-cycle is 77−4C, since any given pair has at most two common neighbors. For an edge ij the number of four-cycles using it is at most min(deg_i−1,deg_j−1), because two such cycles cannot share the same wedge. Therefore twice the number of uncovered wedges is at least the sum over edges of |deg_i−deg_j|. The degree-four hats are nonadjacent (they already share both roots), and each hat has at most one neighbor from each private negative wing because the neighbors of each root induce a matching. Each hat consequently has at least two degree-two neighbors and all its four neighbors have degree ≤3. These eight distinct incident edges alone give degree-difference sum ≥12. Thus C≤17, whence
$$
 \mathrm{tr}(A_N^4)=2\sum d_i^2-90+8C\le534, 
 \mathrm{rank}_{\mathbb R}(A_N)\ge\lceil90^2/534\rceil=16 .
$$
All differences of the S-indicators belong to ker A_N (Au=3v on disjoint support and v vanishes on N). Their affine dimension is at most 19. Every set of mutually short records has S-indicators with constant pairwise distance, hence is an affine simplex on at most **20** sites. Consequently every vertex of L has degree at most 20, and
$$
 \binom m2-\min(\lfloor m^2/4\rfloor,10m)\le U(b,c).
$$
The rank-free bounds are m≤20 if a+d≤0 (with the earlier small exceptions) and m≤40 if a+d=1, by the bipartition. On the rank-38 seven-family face the certified [physical original-native 028 ceiling](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a) is 466, hence **m≤42 for all three cases together** (43 would require 473 distinct true native axes). The exact local U(b,c) is the right budget; one cannot sum local budgets over b and c as if the same physical line could not recur elsewhere. Actual incidence summed over all b,c counts each physical terminal exchange twice, once at each endpoint, with its unique mother.

Run `python3 -B verify.py` for the short exact arithmetic. This is an inverse bound on a real incidence class, not a global rank exclusion.
