# All-rank two-double 026 axes: at most 35 true 018 splits, or 21 without red

Zhang, Yongxian

This is a necessary bound in any SRG(99,14,1,2). An unoriented neutral cost-26 axis with **two** coordinates of magnitude two has at most **35** unordered genuine 018 splittings, versus the preceding 51. Any red-free subfamily has at most **21**. Together with the published [single-double cap 19](https://github.com/mxym/math/commit/9c2ecb6be3b1ae4610030aaa426182bb212071fc), all nonunit splits satisfy E5_non ≤ (3·19+35)g = **92g** at every rank. At rank 38 one can include genuine axes with the existing 48T capacity. In the face with genuine 016, 026, and 337 absent the red-free estimate becomes E5≤54g, g≥1536 and there must be at least **75 physically doubled 121 edges**; this is not a proof the face is empty.

## The complete 33-site diagram

Use the [physical 121 inversion and diagram](../2026-12-24-nonunit026-splits/README.md). If q=x+y is chosen in a fixed orientation, let w=x−y (one arbitrary sign per unordered splitting). Then w is a neutral −4 eigenvector with ||w||²=46, w·q=0. It vanishes on both adjacent doubles p,q0, their triangle cap c, and the two inactive six-sets U,V in their exclusive wings. On all 18 single coordinates its value is ±1. There are twelve near singles, six M (negative at p), six P (positive at q0); three negative far singles O and three positive far singles A. Both single shores are independent. The four cross cells consist of a M–P matching; two M neighbors per A (each M names one A); two P neighbors per O (each P names one O); and a K3,3 minus a matching between O and A. These claims and the inactive sites' incidences follow from the cited physical diagram, not a free graph template.

For completeness, U and V are matched to one another. Each U has p as a neighbor, one M mate, one O neighbor; each V has q0 as a neighbor, one P mate, one A neighbor. Each O sees two U and each A two V. There are no other edges among the listed groups beyond these, the previous four cells, and p,q0,c and their prescribed wing adjacencies. The checker uses order p,q0,c; O,A (three each); M,P (six each); U,V (six each). Index U and V by their mutual matching; index M by its U mate and P by its V mate. The O partition on the six indices is normalized to 001122. The A partition is an ordered multiset 001122 in some order: 90 possibilities. Permuting/flipping the O pairs and renaming A reduces these to exactly three orbits (two perfect matchings on six points have intersection shape 3,1,0). The code independently computes all 90 orbits. This only relabels the data; no automorphism is assumed. Within a representative the four free cells are all 720 permutations, 90 and 90 assignments with two incidences per group, and the 6 missing-dark permutations. Any two cells together with the known incidences must obey the SRG upper codegree 2−adjacency. Discard only violations of this necessary condition; other extensions may still be nonphysical.

## Fixed-zero projection and the four prices

P=(27I−9A_graph+J)/63 is the genuine rank-44 negative eigenspace projector. Project away from the known q (norm 26) to obtain Q. Project away from the 15 vectors Qe_z on the zero set Z={p,q0,c}∪U∪V. Their Gram is invertible: the pure rational verifier computes its inverse and checks all 15 pivot positions. The remaining orthogonal projector R has rank 44−1−15=28, and Rw=w for every splitting. On the singles, the Schur formula for R gives
`R_ss'=(L_ss'−16 A_ss')/112`.
Here L is an *integer* 18-by-18 matrix reconstructed from Q_ZZ, Q_SZ and the known incidences; it does not depend on the four unknown cells. See verify.py for the exact matrix reconstruction, not just a precomputed price table.

For n chosen splittings put X=Σ wwᵀ. Take fixed rational weights t_N=524/100, t_F=763/100 and c0=53/100, and take the trace-space test matrix Y=c0 R + Σ t_s (Re_s)(Re_s)ᵀ (near or far weight). Since w_s²=1 at each single, tr(XY)/n=46c0+12t_N+6t_F. Positivity of ||X/n−Y||² gives
`tr(X²)/n² ≥ 2(46c0+12t_N+6t_F)−28c0²−2c0 Σ t_s R_ss−Σ t_s t_t R_st².`
The only unknown term is the last sum. To its zero-edge baseline each undirected physical edge st adds 2t_s t_t(256−32L_st)/112². The little C++ program maximizes the sum of these four cell prices as one integer, subject to all six pairwise codegree tests; 64-bit suffices (there are only 24 edges, weights at most 763, L magnitude at most 112 for an entry of this computation). The three exact trace lower bounds are 52181853/392000, 104662927/784000, 1045383567/7840000. Their minimum θ=52181853/392000 >133.116 is valid for every actual 33-site board, without rank or genuine-marker absences. Numbers of assignments surviving the pairwise relaxations were 4,170,211, 2,285,340 and 1,773,264: these are not graphs.

## Integer endpoint including red

Two different split differences have product ±2, ±6 or ±14; call the last case red. As in the [original inversion](../2026-12-24-nonunit026-splits/README.md), each red pair induces a matching between the two endpoint pairs of 018 fields using angle-ten edges. The physical angle-ten graph has no four-cycle. Fix one endpoint above the first split vertex. Each common red neighbor of two distinct split vertices determines an endpoint adjacent both to that fixed endpoint and to an endpoint above the second vertex. Distinct intermediary splits give different endpoints and for each of the two final endpoints there is at most one intermediary. Hence any pair of red-graph vertices has at most two common neighbors, also after restricting to a subfamily.

On n=36 vertices this gives Σ binom(d_i,2) ≤2 binom(36,2). An integer total degree of at least 320 would need ≥32 binom(9,2)+4 binom(8,2)=1264>1260 by balancing the degrees. Total degree is even; there are at most 159 red edges. The diagonal of the field Gram is 46 and non-red products have absolute value ≤6. Thus
`tr(X²) ≤ 2080 n +36 n² +320 (# red edges).`
At n=36 even the 159-edge value is strictly below θ·36². A larger family would contain such a subfamily. For a red-free family, n=22 already gives a strict contradiction. Both comparisons are checked as fractions.

## Consequence for the remaining rank-38 face

In the three genuine absences, red is unavailable, there are 3g single-double axes with at most eleven splits apiece and g two-double axes with at most 21. Hence E5≤54g. In the first unrestricted-on-J [all-221 certificate](https://github.com/mxym/math/commit/0c2ec607f4f6f3519e4903d1b20c4302469b2228), its old E5≤55g row had multiplier w0=34510381566328628603492266770524035643519/4571700532123711510272034666806849286094665. Leave all other rows unchanged and substitute the stronger row: the same dual combination is now (1−w0)g−v≥0, where v is its published exact rational objective. Thus g≥5289785817315049058667496517096870324406537899180/3445995919348332298627257952827589027717645387 >1535. It is even, so g≥1536. The unique remaining J=0 subface therefore needs at least g/2−693≥75 doubled edges: each edge has at most two reflection lines and the total number of lines is g/2. Nothing here excludes all 75 or rules out the whole subface.

Build and run with a C++20 compiler and standard Python 3:
```
c++ -O3 -std=c++20 boards.cpp -o boards
python3 -I verify.py
```
