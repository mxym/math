# No matching e=4, X=28 true 026 can attain the minimum two rooted tickets in rank 38

Author: Zhang, Yongxian.

**Theorem.** In the rank-38 Conway problem, suppose a true signed-unit 026 has four disjoint edges on each 13-point shore, and each such edge is capped by a vertex of the opposite shore. Let E be the 16 matched endpoints and X the number of opposite-shore edges with both ends in E. If X=28, there are **at least three** eligible roots counting both signs, rather than two. In particular this applies in the no-337 regime in which the stated matching and opposite-cap conditions hold. This excludes the entire minimum-ticket layer at X=28, not all X=28 axes or the entire e=4 family. X<=27 with just two roots and the unrestricted rank-38 graph remain open.

An eligible root here is one of the singletons on either shore whose four opposite neighbors are independent; it contributes its actual quartet. The [endpoint Hoffman translate](https://github.com/mxym/math/commit/57c21ba444ad5fa3877c1a784360c230f0ffa2c3) gives X<=28 and the [real 236 double-inventory theorem](https://github.com/mxym/math/commit/41c9ee52becc76390972e52bff5c54033517c8b8) supplies the signed bounds used below. The earlier [fixed-E injectivity theorem](https://github.com/mxym/math/commit/76e06a59246463b1b5882c785fd4f56a70378e98) allowed one two-root axis at each E; the present proof excludes even a single such axis at any E. We do not assume multiple axes share a field.

## Why this finite domain covers every minimum-ticket possibility

Work in a putative SRG(99,14,1,2), with adjacency matrix A. Its two nonprincipal eigenvalues are 3 and -4 and A^2=12I-A+2J. Let u be the true neutral signed-unit -4 eigenvector (13 positive and 13 negative). At a site of u the opposite-shore degree is four plus its own-shore degree. In each shore the five singleton vertices are isolated in that shore. A singleton fails to be eligible precisely when it caps an opposite matched edge. At least one on each side is eligible. If there are just two eligible roots total, each of the four matched edges in each shore has a distinct opposite singleton cap, leaving a single free singleton of each sign.

There are four matched pairs per shore. For any pair on one shore, its bipartite adjacency to any opposite pair is a partial matching: an endpoint cannot see both opposite endpoints, since their unique cap is a singleton. Thus the edge count 28 is a deficit of four positions from the 32 of the sixteen possible pair matchings. For every E its actual field g=(3I-A)1_E+2 has squared norm 36, charge -2, and absolute entries <=2. There is at most one positive double and one negative double, and if both occur they are neighbors. On an endpoint with t opposite endpoint neighbors, g_i=4-t>=0, so all t>=2 and at most one endpoint has t=2. At any nonendpoint z, g_z=2-w, w=|N(z) intersect E|.

The 73 zeros of u have equal counts h of neighbors in each shore. Their first two moments are 114 and 198 (the 13 positive sites give 13*14-8-60=114 external edges; use A^2 on the positive indicator and subtract the squared individual degrees on the 26 sites to get 198). Therefore
[
                   \sum_{u_z=0}(h_z-1)(h_z-2)/2=1.
]
All h are 0,1,2,3, and **precisely one zero has h=0 or h=3**. All other zeros have h=1 or 2. This exact uniqueness is what allows the final three fractional relaxation survivors to be split.

## 1. Endpoint frames and first integer prices

The total missing multiplicity four is distributed among sixteen cells with at most two deletions per cell. Simultaneous relabelings of the four pairs in each shore give 29 deficit patterns (no graph assumption). Complete each nonempty cell to a two-element matching with bit H_ij encoding its permutation. An arbitrary swap of the labels inside a pair adds its row bit or column bit to H. The nonempty-cell graph is connected (at most two empty cells in K(4,4)); use a fixed spanning tree to set its matching bits to zero, retaining both possible feet of a one-deletion cell. The remaining simultaneous global flip exchanges all its feet. Enumerating the off-tree bits and feet, quotienting by graph-preserving row-column relabelings keeping the deficit shape, and rejecting endpoint degree failures and vertex pairs that already have over two common endpoints leaves 194 oriented frame representatives. Relabeling or overretaining an orientation cannot lose a physical graph. This complete enumeration is in `frames.py`.

An outside-E vertex chooses at most four neighbors K0 in E and an axis value a. The initial column generator `basecheck.py` uses the 83-point count, residual degrees and residual common-neighbor counts on E. With induced matrix M these are respectively 14-deg_M(i) and 2-M_ij-(M^2)_ij. It also uses five singletons of each sign and their exact boundary equation sum_{z~i, outside E} u_z=(deg_E(i)-6)u_i. A window K0 must induce a matching, cannot use an already saturated pair, and cannot contain two matched cap edges. A zero cannot cap, has at most three sites of each sign; a nonzero singleton sees no same-sign site. The number of exterior w=0 or w=4 columns cannot exceed the as-yet-unused positive/negative double allowance. If a positive double is already in E, a negative-double column must meet it. Integer Farkas prices reject 170 of the 194 frames. No numerical solver is used to make this decision on replay.

## 2. Exhaust all signed 26-site supports of the remaining 24 frames

Number the singletons on each shore by the matched pairs they cap in the opposite shore; index 4 is the unique free point. Each endpoint with t opposite endpoints must additionally see its mandatory cap and a choice of 4-t OTHER opposite singletons. Enumerate all these choices in both directions. Enforce pair capacities (one common neighbor for an adjacent pair, two otherwise) and the actual g double constraints. Each singleton has four opposite neighbors. If an assigned singleton has w endpoints already, choose 4-w neighbors on the opposite five singleton sites; enumerate all five rows and the required column sums. No same-shore singleton edge is allowed. This specifies the whole 26-site adjacency, not a partial match on one shore.

Endpoint-preserving isomorphisms are explicit permutations: first permute the matched pairs and optionally swap their individual endpoints on each shore, accepting only maps preserving the actual endpoint graph. The singleton labels transform by the permutation of the OPPOSITE matched pairs and the free label remains distinguished. Exchanging the shores is accepted only with an actual endpoint isomorphism to the earlier orientation. `extend.py` forms canonical full-board adjacency tuples under these maps. On the retained orientations there are 10,909 boards before taking this finite quotient, and **3,916 distinct full boards** afterwards.

On any such 26 sites, 27I-9M+J must be positive semidefinite. The global operator is zero on the all-one and 3-eigenspaces and 63I on the -4 eigenspace. This exact principal matrix is tested by fraction-free symmetric elimination; a negative pivot or a zero diagonal with a nonzero row falsifies PSD, while an all-zero pivot row is omitted. Every exact division is checked. Exactly **2,755** full boards pass. No floating-point spectrum is used here or for filtering final columns.

## 3. Complete exterior infeasibility certificates

For each board, any one of the remaining 73 vertices takes a subset K of the 26 sites, with exactly h sites per sign. Enumerate ALL h=0,1,2,3. Each K must respect pair capacity, and for every distinguished i it must satisfy
[
        |N_M(i)\cap K|+1_{i\in K}\le2
]
(the common-neighbor upper bound for i and the outside point, including when they are adjacent). Again w=|K intersect E|<=4 and g=2-w, with double counts and opposite-double adjacency enforced with the known 26 sites. The required 354-row target b is: total 73; the 26 residual degrees; the 325 residual pair counts; and the residual positive/negative double budgets. Add nonnegative slack columns to the two budget rows.

For a direct certificate, an integer price y satisfies y.b<0 but y.c>=0 for every possible exterior column and every slack column. For a conditioned certificate, use the unique exceptional vertex proved above: try EVERY allowed K with h=0 or 3 once and subtract its column from b; all remaining physical columns have h=1 or 2. A negative residual target, an uncovered positive target coordinate, or another strict integer price excludes that K. Columns hitting an already exhausted target coordinate are ineligible. The software verifies exhaustiveness of the exceptional masks by reconstructing their exact set from the graph, not trusting a numerical list.

The certificate is a necessary-column contradiction only: it does not reconstruct an SRG, rely on random search, or assume fractional multiplicities are integers other than fixing the one actual exceptional graph vertex. Every successful terminal price even separates all nonnegative real multiplicities on its conditioned domain.

## Independent replay

Run `python3 -B verify.py` in this directory with Python 3.10+ and a C++17-capable GCC/Clang toolchain available as `c++`. Only standard libraries are used. The script reconstructs the frames, all 26-site extensions, their isomorphism images and exact PSD tests, then compiles the integer-only column verifier in a temporary directory. No graph databases, LP packages, or external network access are used. The price files are compressed losslessly. The discovery LP was numerical; only the integer prices and independently enumerated exact domains are used for the theorem.

Scope: in the no-337 matching regime the previous generic e=4 lower bound was two genuine rooted tickets. It is at least three on the X=28 layer. Any deduction for all e=4 would still have to account for the X<=27 layers; this is not a rank-38 contradiction.
