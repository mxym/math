# Exact native rank-six thresholds forcing four, five and six orthogonal directions

Zhang, Yongxian

At any fixed nonadjacent positive root pair of any hypothetical rank-38 Conway 99 graph, every mutually long set of sixteen or more real 337s contains four mutually orthogonal native directions. If a long set of seventeen has even one bad source, it contains **all six** orthogonal directions. Six are also forced at sixteen with two bad sources, and at fifteen with at least four. No marking color, automorphism or extension-lattice hypothesis is assumed. These are constraints on the actual set via its original residues, not counts of ambient graph vertices. They do not assert that a long set, a bad source or a graph exists.

## A finite lemma independent of source labels

For m possibly repeated vectors u in F7^6 of ordinary square 4, put g_ij = least residue of 4 u_i·u_j in 0,…,6. The diagonal equals 2. Let A(m,k) be the minimum of W=sum g_ij over i<j, subject to *not* containing k pairwise orthogonal vectors. The following are exact finite minima, not merely real-valued lower bounds. Parentheses count equality Gram matrices up to simultaneous permutation, not realizations in a Conway graph.

|m|no four|no five|no six|
|--:|--:|--:|--:|
|10|17 (2)| | |
|11|22 (5)| | |
|12|27 (4)| | |
|13|33 (7)| | |
|14|39 (3)|28 (1)|26 (4)|
|15|46 (9)|34 (3)|30 (2)|
|16|53 (5)|40 (6)|36 (5)|
|17|61 (9)|46 (3)|42 (7)|
|18|69 (4)|52 (1)|48 (7)|

Here is a constructive exhaustive proof that does not assume a list of graph types or a clique catalogue. At target size s and cost ceiling c_s, remove a vertex of maximum weighted off-diagonal degree. This degree is at least 2W/s, so the cost at s−1 is at most c_(s−1)=floor((s−2)c_s/s). Repeat. In the reverse direction append one row of entries in {0,…,6}, at sum d≤c_s−W_old. The degree of every previous i must remain ≤d, so the new entry is at most d−deg_old(i). Its positive entries must hit every old zero (k−1)-clique; this is precisely the remaining condition against a new zero k-clique. This constructs a superset of all meaningful intermediate matrices, and covers every target after a maximum-degree ordering.

For every generated symmetric matrix G use ordinary Gaussian elimination modulo seven. Rank exceeding six is forbidden. If rank is six, its six pivot columns give a nonsingular *principal* minor: the six selected vectors of the quotient by the radical are a basis, with invertible restricted form. A physical Gram is written (2U)^t(2U); that minor must have nonzero square determinant. This sign test matters: at m=14 the rank bound alone still allows cost 36. At lower rank, do not reject on determinant type.

To merge isomorphic rows, start with one cell and refine by all connection-weight multisets to each current cell. If a cell remains unresolved, individualize a vertex and take the least recursively produced string of lower-triangular entries. The only branches skipped are vertices having literally the same entries to every other vertex except each other: their transposition is an explicit isomorphism. Thus a canonical string determines the unlabelled Gram, and the maximum-degree extension rule does not privilege a chosen original vertex. This is a tiny finite exhaustive schema, not a search through candidate 99-vertex graphs.

For each of the nineteen cells the checker sets the cost ceiling to the printed value, regenerates all representatives from size one, and finds exactly the printed number, all at **exactly** the printed cost. It additionally reconstructs actual six-coordinate vectors for **every** equality matrix: diagonalize by simultaneous row/column operations, normalize square pivots and pair nonsquare pivots using the perpendicular vectors (1,3),(−3,1) whose common square is 3 modulo seven. If rank below six leaves an unpaired nonsquare use a spare dimension. Reverse the basis transformation, rescale by the inverse of two, and directly check every displayed Gram against real F7 vectors and check every k-subset. This proves the matching upper as well as lower finite minimum without invoking a structural classification of orthogonal groups.

## Transfer to actual roots, including the boundary cases

For mutually long sources their true radius satisfies r_ij−19=g_ij (there is a unique long lift). Writing z for the number of bad sources, use the [unrestricted 99-station budget](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02); the table gives upper bounds on the actual sum W:

|m|z=0|z=1|z=2|z=3|z=4|
|--:|--:|--:|--:|--:|--:|
|14|50|48|46|39|29|
|15|51|46|41|33|25|
|16|46|40|34| | |
|17|47|40| | | |
|18|44| | | | |

The checker implements the integer four-pool formula, with no floating-point fit. Taking subsets suffices whenever a smaller threshold count is specified. At m=16 all four-orthogonal-free configurations cost ≥53>46, regardless of color. With two or more bad choose the full sixteen (upper bound ≤34), below the no-six cost 36; similarly for seventeen with a bad use 40<42. In particular the stronger conclusion is a *full six-axis frame* in both these mixed cases, not just a large pairwise independent subset. With one bad at sixteen, avoiding five instead requires exactly W=40 and one of six native equality types.

At fifteen with a bad, avoiding four forces exactly one bad and W=46: at least two bad give W≤41. There are only nine native equality types. The integral shifted field X=sum b_i−7D_P−D_H+3·1 has charge two and square 132−2W−14z=26 at this endpoint. It is signed-unit: a positive double would shift to charge one of square ≤13, and a negative double to charge three of square ≤29. Thus the exception requires a genuine 226, not its mod-seven residue. At fifteen, three bad force at least five orthogonal, and four bad all six.

At fourteen with three or more bad, avoiding four would require z=3 and W=39; more bad give W≤29. Here sum b_i−6D_P−D_H+3·1 has charge one and square 135−2W−14z=15, below the genuine minimum 21. Thus this entire mixed case forces four orthogonal. All uses of D_i=(3I−A)e_i and root products are as in the [weighted station-shift proof](https://github.com/mxym/math/commit/53126edc656ea0b1e871390e23c10d8d6c923ea0). These arguments do not replace true field inventory by the count of finite Gram matrices.

Replay: `python3 -I -B verify.py` with a C++17 compiler and the standard Python library.
