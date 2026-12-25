# The 116-edge layer of the remaining 4/5 interface is impossible

Zhang, Yongxian

Work on the same selected rank-42 determinant-49, no-Fano, unique-extra-123, `N=G333=412` endpoint as in the [3/6 exclusion](https://github.com/mxym/math/commit/1485f1a36ae6ace5215da1d5b07dc749c137879c). Let genuine distinct oriented 022 vectors q,w have product 9, two matched edges on each shore, and the same blank center x. Their only possible split, up to simultaneous negation, has four common positives A and five common negatives B. **The induced graph on the union of the two supports (35 sites) has at most 115 edges.** The layer with 116 edges is completely excluded, not the other edge layers, the 4/5 interface, the entire 412 endpoint, rank 42 or the whole Conway problem.

## Field and edge budget

Write X,U for the disjoint positive-exclusive 7-sets, Y,V for the negative-exclusive 6-sets, in the q,w order. There are no opposite-sign overlaps; z=q−w is a true unit 026, its shores X∪V and U∪Y matchings with at most four edges each ([two-axis theorem](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac)). Except for x, every exterior site of q or w has equal positive/negative height 1 or 2, by the e=2 center theorem. Station vectors are d_i=3e_i−1_{N(i)}, and D_K denotes their sum for i in K. Native charge-a forms have sum −11a and d_i·g=7g_i+2a. Here neutral positive norm is at least 22, charge ±1 at least 23, ±2 at least 28, ±3 at least 33, ±4 at least 46, with 024,125,127,335,337 absent. True 123s are stations or the unique extra 123 with independent positives, and actual 228s have three independent positives; see the cited endpoint results.

For K=A∪B∪X∪U∪Y∪V and E its number of undirected edges, the true charge-two field

    F = −D_K − 4·1 + d_x

has norm 1660−14E, since D_K²=2·35²+21·35−14E and D_K·d_x=70. Thus E≤116. At E=116, F²=36, ∑F=−22, ∑ F_i(F_i+1)=14, F_x=−1 and F·q=F·w=0. On each point i of K, F_i=deg_K(i)−7. This proof rules out this last layer.

## Exhaustive formal domain

Let d_A,d_B be the respective internal edge counts. Let t,u count the q,w matched positive endpoints in A, and v,w₀ the corresponding matched negative endpoints in B. Let C=E(A,B), and p the *directed* number of incidences from P_q to P_w (common internal edges counted twice). The analogous negative count is p−4, by A_graph q=−4q and the 4/5 overlap. The optional cross counts are

    E(X,V)=p+C−20−u−v,       E(Y,U)=p+C−20−t−w₀.
    e_z = 4−t−w₀+d_A+d_B+E(X,V).
    E   = 60+4p+C+d_A+d_B−2(t+u+v+w₀).

For example E(X,U)=p−t−u+2d_A; E(Y,V)=p−4−v−w₀+2d_B. E(A,Y)=16+t−C and E(B,X)=20+v−C follow by counting four more opposite- than same-shore neighbors of each marked site. All nine-sector counts including x, its 14 neighbors and the other 49 are given explicitly in `domain.makeE`; each K-site is at distance two from x, so has exactly two near neighbors. Enumerate d_A,d_B=0,1,2, t,u∈[2d_A,2+d_A], v,w₀∈[2d_B,2+d_B], C∈[0,20], and solve the last display for integer p. Require both optional counts to fit unused endpoints in the two z matchings. Summed opposite heights of X,U range from 7 to 14, and of Y,V from 6 to 12. All directed sector incidences must be nonnegative. This deliberately broad enumeration, which **does not** assume the exploratory 22-row reduction, gives **169** tuples.

For each tuple form the true integral sources q,w,D_A,D_B,D_{Pq},D_{Pw},d_x and constant 1. The sector sums and every dot product are fixed by the nine-sector matrix. `joint45field.cpp` tests the displayed finite integer combinations and charge normalizations g+k·1, whose charge is a−9k and norm is g²−22ak+99k². On a sector of size n and value sum S, the least integer squared sum is obtained at floor(S/n),ceil(S/n). For **157** tuples this lower bound exceeds the true norm; **six** more fail a genuine station shift at x. Six tuples survive. All tests are necessary; no completeness of the short-vector list is assumed.

For any site let m_i be its nine sector neighbor counts. The adjacency equations recount every coordinate of each source. `joint45sites.cpp` and `joint45pairs.cpp` test shifts by actual one/two stations, applying the same norm floors and coordinate-energy bound. For oriented 123 the only +3 case is d_p, so another site's value is −[p~j]; two +1s cannot be adjacent for an extra 123 or a station. The analogous independent-positive test for 228 comes from the unique-extra endpoint. The finite scan need not recognize every valid restriction. `coarse-prices.json` contains four integer separating inequalities. Two use the site histogram and its second moments. For the other two, group edges by the profiles of their endpoints and use

    ∑_{v~u} m_j(v) = 12·[u∈j] − m_j(u) + 2|j|.

Symmetric profile incidence is counted once in each direction when profiles differ; on the diagonal the variable is the number of directed incidences. The verifier multiplies integer columns directly: every surviving nonnegative variable has nonnegative cost and the prescribed right hand side has strictly negative cost. Only

    (d_A,d_B,t,u,v,w₀,C,p,E(X,V),E(Y,U),e_z,E)
      = (0,0,1,2,1,1,10,14,1,2,3,116)

and its q,w interchange remain. No optimization library or numerical feasibility oracle is needed for this proof.

## From nine common sites to both actual supports

The 4×5 common bipartite graph has ten edges and at most two common neighbors for any two same-side vertices. Enumerate all such labeled arrays, quotient by both shore permutations, then place the matching endpoint tags and test all known pair incidences. There are 1,164 tagged rows and 649 colored isomorphism types. Name each of the nine sites separately, leaving seven outer sectors. For a prescribed named profile and a named singleton, enforce adjacency/nonadjacency and the common-neighbor upper bound; two named sites that have exhausted their common tips cannot occur together in a new neighborhood. For the columns m_i of each retained profile, impose population, first moments and

    ∑_v m_i(v)m_j(v) = 12|i|·[i=j] − E_ij + 2|i||j|.

71 types lack a possible singleton profile. For 477 types use the stored integer dual: if b·π < 99·min(0,min_k A_k·π), the requirements cannot hold, since the nonnegative site counts sum to 99. The remaining 101 types are retained without any assumption that they are graph-realizable.

Rebuild all 5,196 single-axis supports and skip only the 759 [previously eliminated](https://github.com/mxym/math/commit/255225aa8c5ebf4b11efc8f82c00cecfa7ec70b6) types. On all 4,437 remaining boards take both shore orientations, all common-site choices with the required matched positions, and every compatible named-core identification on each side. For an exclusive site of one board, its height h on the other axis is 1 or 2; enumerate both wherever permitted. Its coordinate is

    F_i = deg_22(i) − deg_{A∪B}(i) + 2h − 7.

The positive exclusive height sums on the opposite axis are 12 and 13 for X,U; the negative exclusive sums are 9 for each of Y,V. Enforce ∑_{22} F_i(F_i+1)≤14. Project all true fields off the constant direction and use nine times their ordinary Gram. The stationary block on 22 sites plus x is 7(27I+J−9Adj). The opposite-axis block is 198, F block 280, their product zero; their cross-columns to the stations are 63w_i and 63F_i+14. A rejection based on a proposed negative direction must verify a strict **integer** negative quadratic form on the original unregularized Gram. Both signs and all integer checks leave 5,846 and 39,341 marked 22-site records, respectively. There are 88 core types with records on both sides and 4,471,855 ordered pairings.

## Actual cross adjacency

Combine only equal named common cores. Test the 35-site F budget, all common-core tip counts, and all one-site extensions across the other 22-board. Each extension enumerates its required h positive and h negative neighbors, respecting the fixed common core, and applies both the ordinary two-step capacity and the same strict integer Gram test for the new station. The one-sided row and column margin tests leave 79,021 board pairs.

In `glue.cpp` each of the 13+13 exclusive sites chooses its actual neighbor mask on the opposite exclusive 13-set. The opposite directed bits must agree. Every pair of vertices on one side uses at most its remaining 1 or 2 common tips; for opposite-side vertices, count common tips in the nine core, its first exclusive side, and its second exclusive side. Each comparison now depends only on their two masks. Arc consistency discards a row only if no row at another site can coexist with it, and exhaustive branching enumerates every remaining assignment. 46,147 pairs initially supply rows to all 26 sites, 371 pass full arc consistency, and 561 search nodes yield just **one** completed 35-site adjacency assignment. It has a strictly negative integer quadratic form on the centered 36-station Gram including x. The reference run yields **−22,448**. The driver independently reconstructs the matrix from the printed assignment and verifies its actual edge count, every two-site bound, and the negative value with Python arbitrary-precision arithmetic. There is no surviving actual graph.

## Reproduce

Python 3.10+, a 64-bit C++17 compiler named `c++` with signed `__int128`, no Python packages or network required. Supply the output directory of the [5,196-board verifier](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) and the [both-optional proof directory](https://github.com/mxym/math/commit/592a7ba452d40d450b7be4da9536ae43f144cc24). From a clean working directory run:

    python3 -I -B verify.py BOARDS_DIRECTORY BOTH_OPTIONAL_DIRECTORY --jobs 3

Inputs and predecessor code are hash pinned. Floating-point factorizations only suggest certificates; an uncertain spectral test retains a candidate. The dual file stores integers only; `core-prices.json.gz.b64` is an exact Base64 encoding of the original gzip byte stream (SHA-256 `ad4660dfe2bd6fef4da6be0db68e525aff91f1843949b6509ffc803fc40815fe`), verified before decompression by the checker. Search counts are counts of this labeled computation, not nonisomorphic graphs. The only new exclusion is the 116-edge layer of the specified 4/5 interface.
