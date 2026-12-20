# Three of the four possible four-good layouts are impossible in a six-fiber K3,3

Research progress, 2026-12-20. Zhang, Yongxian. This sharpens the *shape*, not yet the number, of the four-good possibility in the [six-fiber K3,3 core](https://github.com/mxym/math/commit/bea976c48709c31be0b9b463fec52291f673604a). Three triangles on each shore are pairwise anticomplete, while each opposite pair is a prism (three matching edges). A good cross edge is one of these prisms contained in a 3×3 rook grid. No putative graph automorphism is assumed.

The earlier five-good theorem proves at most four of the nine cells can be good. The eight-, nine- and ten-fiber forbidden diagrams in its abstract-mark step leave 117 four-bit masks, on four orbits under row/column permutation and transpose. Using the least numeric mask when bit (i,j) has weight 2^{3i+j}, these are

| mask | positions of ones in each row (columns start at 0) | size | current exact status |
|---:|---|---:|---|
| 15 | 012 / 0 / none | 36 | not excluded here |
| 27 | 01 / 01 / none | 9 | impossible |
| 29 | 02 / 01 / none | 36 | impossible |
| 85 | 02 / 1 / 0 | 36 | impossible |

Thus **if four of its cross prisms are good, three of them share a single face** (layout 15); in particular a good 2×2 rectangle in this six-fiber core is impossible. No realization of 15 or of a full graph is implied. The rectangle assertion alone does not apply to arbitrary good rectangles without the extra two fibers in this theorem.

**Finite verification.** Add the four third lines of the nominated grids to the eighteen sites to obtain a 30-site core W. Triangle-mark inner products determine every non-incidence and every required matching as in the five-good note. For 85 the three disjointly indexed mixed fibers themselves form a literal additional grid: their three matchings must close to triangles. Equivalently their 9-site matrix V satisfies V²+V=2J+2I. Every outsider also hits this grid once. Gauge the first row and first column of the original S3 table to identities. Enumerate all four free matchings; retain nonnegative core common-neighbor quotas, then identify only reorderings preserving the nominated cells and simultaneous relabeling. Enumerate all S3 choices for the remaining mixed-fiber matchings. This is a marked-core labeling quotient, not a symmetry restriction on a 99-vertex extension.

For each internal orientation reserve the same necessary contact word constraints as in the five-good proof. Every remaining point has exactly two initial 18-set contacts; it has precisely one contact in every actual grid. The matrix C of 69 outside words must satisfy CᵗC=12I+2J−W−W², each word is integral zero-one, (W+I)c≤2·1 and no two selected outside rows share ≥3 entries. Enumerate the integer marginal solutions by exhaustive branch-and-propagate, including identical length-two words when their pair capacity permits. 'Passed contacts' below counts a chart once when at least one such table is found, not the total number of tables.

We then test existence of a **single symmetric zero-one exterior neighbor matrix** F (zero diagonal). With rows c_x, every actual graph must satisfy
    FC = 2J − C(I+W),     F·1 = 14·1 − C·1.
If c_x·c_y≥2 then F_xy=0; also if a zero coordinate in the first target for x would be exceeded by c_y, neither direction can use xy. The verifier first checks whether each selected vertex x could choose its own neighbors satisfying its integer row sums; then one binary variable per unordered surviving pair simultaneously contributes to the requirements at both endpoints. These exact multicover searches (including all tables until one passes, none does on these masks) use no tolerance or node/time cutoff. The equations between two exterior sites were **not** assumed fully solved: failure of this necessary relaxation suffices.

| mask | original orientation representatives | orientations after core tests | passed contacts | admitted symmetric exterior rows |
|---:|---:|---:|---:|---:|
| 27 | 20 | 720 | 29 | 0 |
| 29 | 44 | 4,904 | 16 | 0 |
| 85 | 53 | 5,912 | 227 | 0 |

For 85, 22 orientations admit some table in which every vertex can choose its neighbors independently; the zero in the last column uses genuine reciprocity. Within these three rows the internal orientations count marked charts, not all graph isomorphism types. Script `k33-four-good.py` uses Python ≥3.10, NumPy and integer arithmetic. Run `OPENBLAS_NUM_THREADS=1 python3 k33-four-good.py 27` and likewise 29,85. Optional START STOP partitions base representatives in half-open intervals. For 29 the ranges [0,8) and [8,44) gave [864,0,0] and [4040,16,0] respectively; masks 27 and 85 were replayed whole.

**Counting corollary independent of the new layout exclusions.** Let X count such K3,3 cores by the two sets of three triangular fibers, without orientation. Two antiparallel same-shore triangles have at most three common prism mates by the [general common-mates theorem](https://github.com/mxym/math/commit/2a08319db2dcec719fabbe537e27e539e27a71f9). Thus a specified same-shore pair belongs to at most one such fiber configuration: its three opposite triangles are determined; two of these determine the original shore. A bad prism AB consequently belongs to at most floor((min(t_A,t_B)−1)/2) such configurations, since each one uses an otherwise-unrepeated pair of the other mates of A, and likewise of B. By the earlier at-least-five-bad theorem,
    5X ≤ ∑_{AB bad} floor((min(t_A,t_B)−1)/2) ≤ 5B,
where t_L≤12 is the number of prism mates of L and B is the number of bad prisms. There is no claimed positive lower bound on X.
