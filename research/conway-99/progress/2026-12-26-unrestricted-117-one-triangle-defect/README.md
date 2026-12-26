# Positive square defect at the 117-edge one-triangle 35-site endpoint

Zhang, Yongxian

**Theorem.** Suppose that 35 vertices of an SRG(99,14,1,2) support seven independent real −4 eigenfields. If the induced graph B has e=117 edges and T=1 triangle, then its total square defect is strictly positive. This applies at every rank and with no residue or symmetry assumptions. It does not exclude the entire (117,1) layer.

## Genuine local quantities

For an edge vw of B let τ be 1 when its triangle is in B, else 0, and ℓ the number of squares on vw. Its defect is h(vw)=min(d_v,d_w)−1−τ−ℓ≥0. Indeed in N_B(v), the pairs of distinct nonadjacent neighbours that have no second common B-neighbour give a simple graph: the degree of w in that graph is (d_v−d_w)_+ + h(vw). An adjacent pair in N(v) is omitted. There are no diamond diagonals since λ=1. Let s_v be this graph's number of edges and F_v the sum of the B-degrees of v's neighbours. R joins **nonadjacent** pairs having exactly one common neighbour in B. With M=Σd², c the square count, and r=|E(R)|, counting length-two paths gives
```
deg_R(v) = F_v−d_v²+2s_v,
r = (M−2e−6T)/2−4c,
2r = Σ_edges |d_v−d_w| + 2Σ_edges h(vw).
```
For the first identity, the number of squares through v is choose(d_v,2)−s_v−t_v where t_v counts incident triangles. Sum degrees of the missing-pair graphs for the last one. Suppose all h vanish. Then
```
deg_R(v) = Σ_{w~v}(d_w−d_v)_+.
```
In particular all maximum-degree vertices are R-isolated. Let Θ consist of the three triangle edges and D mark the odd B-degrees on the diagonal. Over GF(2), B²=D+R+Θ; hence B commutes with that matrix.

Using the [two-sided four-walk criterion](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) and [degree-mixing/odd-cut inequalities](https://github.com/mxym/math/commit/8267d12a57c72d8e3e551a1b1da9f563be211a97), at (117,1) the 173 moment rows give 168 compatible degree histograms counted with their moments, 125 after the walk test, 508 edge-mixing arrays and 350 surviving the odd-cut. These are necessary boards, not graphs. The checker regenerates them and selects exactly those with 2r=Σ|d_v−d_w|. All these have minimum degree ≥3 and maximum 7 or a unique maximum 8.

## Maximum seven and a lower degree

Put δ_v=(6−d_v)_+, D₀=Σδ_v. The number of vertices of degree <7 is 11−D₀ since Σd=234. Take a vertex v of minimum degree d. Its R-neighbours and its B-neighbours of degree <7 are disjoint among the other 10−D₀ lower vertices. Their combined number is d(7−d)−Σ_{w~v}δ_w, at least d(7−d)−D₀+6−d. Hence 4≥d(6−d), impossible for d=3,4,5.

## A unique eight-degree hub

Write u for that vertex; N_B(u) contains the unique triangle edge fb, since in the full SRG the 14 neighbours of u split into seven edges. All degree-seven vertices outside N_B(u) are R-isolated, odd, and unmarked. At such a vertex w, commutation evaluated in row u gives B_wf=B_wb modulo two (B_wu=0, and u has no R-neighbours). Adjacency of f,b and λ=1 imply both are zero. Thus f,b have no degree-seven neighbour outside N_B(u). Every degree-seven v inside N_B(u) has just one R-neighbour p, necessarily inside N_B(u): in the missing-pair graph at u it has degree one. Evaluating the same commuting column w at row v cancels the odd diagonal contribution, leaving B_wp=0: if v itself is marked, the other triangle vertices u and f or b have already been dealt with. Thus p too has no outside seven-degree neighbour.

Let L be all degree ≤6 vertices, of size 12−D₀; let h be their number in N_B(u), and k the number of degree-seven vertices among f,b. The vertices f,b use disjoint sets of a total 8+k−δ_f−δ_b outside low neighbours. If an unmarked p in N_B(u) also has no outside seven-degree neighbour, all its d_p−1≥5−δ_p outside neighbours must be low. Its intersection with each of the previous two sets is at most one: it already shares u with f and b. So it has at most
```
(12−D₀−h)−(8+k−δ_f−δ_b)+2 ≤ 6−h−k−δ_p ≤ 4−δ_p
```
such neighbours, because h+k≥2 and f,b,p are distinct. Impossible. Consequently all the degree-seven vertices in N_B(u) must have their missing partner at u in {f,b}. Neither f nor b can itself have degree seven, since they are adjacent and cannot be a missing pair.

This gives a particularly short integer screen: enumerate the unordered positions of f,b in the eight neighbours (class counts fixed by actual edge mixing). They must both be low, the low-low edge between their classes must be available, and d_f+d_b−4 cannot exceed |L|−h. The g=8−h high neighbours consume one missing degree each, all directly from f or b. Put U=(N_B(u)∩L) minus {f,b}, q=|U|. The degrees of U in the missing-pair graph must be paid through U or through the marks, so
```
Σ_{z in U}(8−d_z)−q(q−1) ≤ (8−d_f)+(8−d_b)−g.
```
The checker tries these on **every** zero-defect upper-eight board. The only board left is index 185, with both marks of degree five, their own unique mutual 5–5 edge, no 5–6 edges and no degree below five; but all their outside neighbours must be low. That is impossible.

## The two-degree sector

There are eleven low vertices of degree 6 and 24 high ones of degree 7. Let X count low/high edges; a_h=|N(h)∩L| and r_v=|N(v)∩H| for low v. R is carried solely by L, with degree r_v. At each high center its missing-pair graph on its low neighbours is a perfect matching (degree one for every low, zero for every high), so a_h is even. The three spectral boards are (X,min ΣF²,max ΣF²)=(60,70806,70824),(52,70892,70962),(44,70996,71050).

The three marked vertices are all low. If at least two were high, take any unmarked high w adjacent to a marked vertex. Applying commutation in the high coordinates to its column forces w's adjacency to the marks different from each marked high to have even parity. Since w can neighbour at most one mark, and there are at least two high marks, no such w is possible. But the disjoint outside-neighbour sets of the three marks need at least 14 low vertices, and there are only eleven. If exactly one marked vertex z is high, let f,b be the low marks. The same parity constraint at z forbids all unmarked highs from N(f) or N(b). Their two sets of four outside neighbours are disjoint lows; including f,b accounts for ten of eleven lows. Since a_z is even and z already sees f,b, these must be its only low neighbours. Now take each of the four outside neighbours x of f. Commutation in row x, column z says R_xf+R_xb=1, as B_xf=1 and B_xb=B_xz=0. But R_xf=0, and the R-degree of b is only one. Contradiction.

On L define Q=R+Θ, an ordinary graph (disjoint union of the two edge sets, not necessarily disjoint vertex sets). If C' denotes B induced on L with the three marked edges removed, each low v has degree s_v'=6−deg_Q(v) in C', and Σs_v'=2((66−X)/2−3). A high center only sees one mark at most. Its low neighbour indicator y satisfies (Q+I)y=0 by commutation; R restricted to that set must be *exactly* a perfect matching, since each R-edge has only one possible common center and the missing pairs at low centers are empty. A two-low high center therefore pays a distinct edge between vertices with identical closed Q-neighbourhoods. It cannot pay a pair of marks.

Enumerate the true-twin classes (identical closed Q-neighbourhoods). Write (m,s,k) for their size, common 6−Q-degree, and number of marks. We have m≤7−s. All the C'-neighbour sets of members in a class are pairwise disjoint: any Q-edge is either a marked pair (its only common B-neighbour is the third mark, whose two marked edges were removed) or an R-edge (its unique common B-neighbour must be high). Also all these sets lie outside their common closed Q-neighbourhood. Thus ms≤4+s. A class containing marks has s≤4. The class weights sum to 11, the marks to 3. If n_j counts high centers with j low neighbours, then j=0,2,4,6; Σ jn_j=X and n_2≤Σ(choose(m,2)−choose(k,2)). The actual moment range uses F_low=36+r_v,F_high=49−a_h; Σr_v²=Σ[m(6−s)²−4k(5−s)].

The program enumerates all sorted class triples with these counts, then all simple quotient adjacencies. The quotient is complete or empty between any two true classes, all marked classes form a clique, weighted closed row sums are 7−s, and distinct classes must have different closed quotient rows. For every remaining graph, try all 2-, 4- and 6-member possible low-neighbour sets of a high: at most one mark, (Q+I)y=0, and an induced perfect R-matching. Every R-edge must be covered by at least one of those sets. Output (X, candidate class partitions, labelled quotient graphs, all R edges payable):
```
60   52       0     0
52   2414     0     0
44   55       5     0
```
(The five are permissive labelled quotients, not five graphs embedded in an SRG.) This closes all zero-defect boards. No LP search is used.

## Reproduction

From the repository checkout, supply the directories containing the two earlier verify.py files from the linked four-walk and degree-mixing results:
```
python verify.py PATH_TO_FOUR_WALK PATH_TO_35SITE_115_FIBER
```
NumPy is used by those earlier exact-integer checks. No external solver is required. A true graph on this endpoint, if it exists, must still spend at least one positive defect; other endpoints/entire ranks are not ruled out.
