# The 231 true triangle prices are coupled to the station frame and to actual equitable 33-sets

Zhang, Yongxian

Work on the selected rank-42, determinant-49, no-Fano N333=412, (M,S)=(0,1) face under its [integral frame hypotheses](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a). This is a simultaneous necessary test at **every physical price**, not an exclusion of an entire price, the face, or the graph. Let D=3I−A, F the sum of 110 unoriented actual 022 outer products, Δ=F−8D−J, K=Δ²−D² and e_x=K_xx, E=sum e_x. We use AΔ=−4Δ−2J, AK=−4K, D²=7D+2J, ΔD=7Δ+2J and K≡ΦΦᵀ modulo seven from the cited frame theorem. The row φ_x of Φ has two residues. Here a **paired** site x belongs to an actual mutual pair Δ_x=d_y and Δ_y=d_x, allowing x=y, where d_x=D e_x^{std}. Let L contain all such sites, let f be their actual involution, and let C be the complement of size n. The distinction matters at high E: merely seeing a station in one column does not establish its reverse. The proof needs no upper bound on E. On L, f preserves the induced graph by symmetry of Δ; K e_x^{std}=0 since Δd_y=7Δ_y+2·1=7d_x+2·1=D²e_x^{std}.

## A physical frame on all the triangles

Write B for the 99-by-231 vertex/triangle incidence matrix. Every edge has precisely one triangle and every point lies on seven, so BBᵀ=7I+A. For each triangle T put g_T=Δ1_T and c_T=||g_T||²−39. This is an **actual integral charge-three field**, a sum of three genuine station-frame columns. The triangular field D1_T is +1 on T, −1 on its outer neighborhood V_T (size 36), zero elsewhere: no outside site can touch two corners. Its norm is 39. Consequently
```
 c_T=1_TᵀK1_T,   c_T≡||Σ_(x∈T)φ_x||² (mod 7),   Σ_T c_T=3E,
 Σ_(T containing x) g_T=3Δ_x−2·1.
```
The last equality follows by multiplying ΔBBᵀ; the total price uses tr(K(7I+A))=3tr K. Equivalently every actual ordered area price can be stored as a nonnegative integer ticket M(T,y)=g_T(y)(g_T(y)+1)/2. Its row sum is 3+c_T/2 and its column sum is 7+3e_y/2: for h=Δ_y, sum_T (1_Tᵀh)²=hᵀ(7I+A)h=3||h||²+22, and sum_T 1_Tᵀh=−77. At paired sites M(T,f(y))=1 exactly for y∈T, zero otherwise. Indeed g_T(f(y))=(D1_T)(y) exactly.

Let p(j) for j=0,1,…,6 be (0,8,2,10,4,12,6), the least nonnegative even value with that residue. The raw charge-three floor is 33, and 335/337 are absent. Thus a negative c_T can **only** equal −6, with residue one and g_T=−1_U a true equitable 33-set. This requires T⊂C by the paired-site formula. For a triangle with exactly one exceptional x its price equals e_x exactly, since the other two lie on zero columns of K. Triangles with no exception cost zero. In particular a full-domain inequality, with j_T=||Σ φ_x||² mod seven, is
```
3E ≥ Σ_T p(j_T)
     + Σ_(T with exactly one exceptional x) [e_x−p(j_T)] −14 N₋ .
```
N₋ is the number of genuinely negative triangles. It may be safely replaced in this lower bound by any upper bound below. This does not assume that every residue-one triangle turns into a 333.

## Every negative triangle consumes a dominating set in a real cubic graph

For T=(x,r,s), split V_T into three 12-site parts according to its unique neighboring corner. Every u in the x part has one neighbor in the x part (its mate in the matching on N(x)), one in the r part, and one in the s part: u,r already share x, their unique other common neighbor must lie in the r part. Likewise for s. In particular V_T induces a cubic graph. If g_T=−1_U then U∩L=f(V_T∩L) **as sets**. Because U induces valency two, the hidden set S=V_T∩C dominates the cubic graph: each vertex of V_T outside S needs a neighbor in S. Hence h=|S|≥9, in addition to the three corners of T. In fact
```
h−15 ≤ edges(S) ≤ 2h−18,  |U∩C|=h−3,
edges(U∩C)=15−h+edges(S).
```
Indeed V_T has 54 edges, so V_T minus S has 54−3h+edges(S). Counting the remaining two-valent edges in U proves the assertions. In the 12-site part at a corner v we have h_v=deg_C(v)−2. The closed neighborhoods of S cover that part at most h+h_v times, giving 12≤h+h_v. In particular if h=9 then h_v=3 at all three corners, each has degree five in C, S is an independent efficient dominating set, and its 27-site complement already forms closed cycles of U in L. The six remaining U sites in C induce a two-regular graph.

There is a second simultaneous cap at **each** x∈C. Let d=deg_C(x), t the number of entirely exceptional matched pairs of the seven pairs in N(x), and b_x the number of negative triangles through x. Then
```
b_x≤t,     b_x(14−2d+2t) ≤ n−1−d,     Σ_(x∈C)b_x=3N₋.
```
The coefficient is the number of neighbors y that belong to an all-paired (both ends in L) matched pair at x. For a negative triangle xrs, r,s form a completely exceptional pair. Both y and its mate are in V_T∩L. The other two neighbors of y within this cubic are remote sites indexed by the pairs {y,r} and {y,s} of N(x), one of which must be in C. Here every pair of nonpartners in N(x) has x and exactly one remote common neighbor; every remote vertex has exactly two neighbors in N(x), so these indices are distinct. Distinct choices of y or of a negative triangle through x cannot reuse a paid remote site: its unique neighbor in L of the two indices determines y, and its neighbor in C determines the exceptional matched pair. Only n−1−d remote sites are available. In particular if n≤30, d=8 and t=4, at most three of those four triangles can be negative.

## Triangle fields are distinguishable away from any 41 sites

For two different actual triangles the Hamming distance of their raw fields D1_T is 44 if they meet; if disjoint it is 42+8k where k=0,1,2,3 is the number of edges crossing between them. Crossing edges form a matching. For a=1_T−1_V, the squared distance is 7 aᵀDa since a has zero sum. In the meeting case a has four occupied sites in two noncrossing edges; squared distance 56, with four magnitude-two discrepancies. In the disjoint case ||a||²=6 and aᵀAa=12−2k; squared distance 42+14k with precisely 2k doubled discrepancies. Subtract three per double to obtain each Hamming distance. Thus when n≤41 the 231 physical images g_T are pairwise distinct, by their values on f(L). In particular negative images are then distinct true 333s with their actual intersection spectrum, not repeated uses of one abstract father.

Finally, if g_T=D1_V is itself a triangular 339, symmetry gives g_V·D1_T=7 g_T·1_V+18=39. Hence ||g_V−D1_T||²=c_V. The difference is an actual neutral integral field, so either g_V=D1_T or c_V≥22 by the native minimum on this face. In the mutual case K1_T=K1_V=0 by ΔD=7Δ+2J and D²=7D+2J. This provides a second mutual pairing test on triangles without assuming Δ itself permutes the triangles.

Run `python3 -I -B verify.py`. The argument uses the original graph parameters and physical symmetric frame; the script checks the local remote indexing, all petal pattern counts, boundary arithmetic, and Hamming distances. No candidate graph or global exclusion is asserted.

Independent exact replay: PASS (16,384 marked-neighborhood patterns; 84 remote sites; cubic and Hamming identities).
