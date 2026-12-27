# A two-source test at a common 127 hole edge

**Author: Zhang, Yongxian.** Scope: the two rank-38 fourth-branch supports with true 125 and without true 230 (in particular no true 018,026). This is not a proof that the graph or either support is impossible.

**Theorem (opposite orientations).** Consider the exceptional true 125 sources of the cited 23-board family with three actual outside triple-positive centres and their distinguished positive hub p. The associated positive hole edge H in the link of p carries a 127 V and its reflection V'=D_H−V. The two orientations cannot both receive a source. This is stronger than bounding the inverse multiplicity of a *single* oriented receiver, but it does not eliminate two sources at that one receiver. A separate cross-dormant test is included in the software.

### Sources and complete first diagram list

The six possible rooted templates and the maps used here are those of [all nonhubs excluded](https://github.com/mxym/math/commit/b0662402d5a49548c1a240011be03342e5f09a62), [the oriented inverse bound](https://github.com/mxym/math/commit/73a1c74d4889bc83d2439f8a8bfddd39971fad79), and [one ray per specified dormant triple](https://github.com/mxym/math/commit/473be7a086dc5f1247c9d890a877c96f8aad2946). The current checker embeds the six supported templates, not an unsupported list extracted from samples. The positive shore P has seven points, the negative shore N eighteen and Y=1_P−1_N. The three centres form X, U=P∪X, and p belongs to P. The 14 neighbours of p are seven physical edges. The other 84 sites are specifically named by their unordered nonmate pair of incident tips. The 33-vertex core comprises p, all tips, and the other 18 vertices of the 25-site support. Its edge and nonedge table is complete. The 26+18+18+68+40+64 rooted poses admit three hole words each: 702 diagrams. After the first diagram is fixed, we must retain every actual identification of a possible second diagram. The 576 relative tip labelings (3! active pair permutations, 3! dormant pair permutations, 2³ active flips and two hole interchanges) give 404,352 second poses before the prescribed orientation and word filters.

For the adjacency matrix A, A²=12I−A+2J. Write d_i=3e_i−Ae_i and D_T=Σ_{i∈T}d_i. Then
Z=2Y−D_U−1, V=Y+Z−d_p, V'=D_H−V, W=2V−D_H.
Z is the true 131, W is a neutral −4 eigenvector of square norm 72, and reflection negates W. The exact positive-neighbour vector r=A1_P=V+3·1_N+3·1_X−A1_X+d_p+1 is determined at **all 99 sites**. We use Ar=12·1_P−r+14·1. The colour identities are not assumptions about a random completion.

### First-source and extra-ray filters

The domain of each exterior site e is its list of possible neighbourhoods in the 33-core. The two tip neighbours of e are fixed; it must see r(e) positives and r(e)+2 negatives. Already saturated common-neighbour pairs may not be used again, and all residual λ=1, μ=2 budgets must be nonnegative. We retain the previously proved 131 matching/independent-part restrictions of the six templates (in particular a new positive cannot see two old positives, and a new negative in its nine-set cannot see the opposite twelve-set). For 155 initial diagrams a sparse integer row price proves impossibility: form the outstanding individual degrees, pair common-neighbour counts and the two core field totals AZ=−4Z−2 and Ar=12·1_P−r+14. The required value of a stored integer combination of these rows strictly exceeds the sum, over individual named sites, of the highest matching-mask price. The program recomputes the differences rather than trusting a solver status.

For changed sets of dormant edges there are 1,600 possible *unoriented* 127 rays (20 dormant triples, four dormant-sign patterns modulo reflection, twenty balanced hole words). Necessary conditions on an additional W₂ include (r+4·1_P)·W₂=0 and, for different dormant triples, the neutral differences (W±W₂)/2 cannot have square below 14 or be genuine unit 018/026. The own ray is treated separately.

For the additional-ray filter take Q=27I−9A+J=63E_{−4}, a positive semidefinite Gram matrix. On a core C put L=1024 and choose the integer matrix R by rounding 16L(16Q_C+I)⁻¹ componentwise with exact arithmetic; the argument would hold for any integral R. Put M=L(R+Rᵀ)−RᵀQ_CR. For a candidate exterior neighbourhood let q_i=1−9[e∼i], s=W₂|_C, and form
B=72L²−63sᵀMs, F=28L²−qᵀMq, G=L²W₂(e)−sᵀMq.
Necessarily B,F≥0 and BF≥63G². Indeed take site types u_i=Qe_i/√63 and vector t=W₂/√63, and apply Cauchy to Lt−u_CRs and Lu_e−u_CRq. Each e must admit at least one passing mask. The stored candidate list is separately reconstructed with integer products and overflow checks. There are 24,725 additional (first diagram, different dormant ray) candidates across the 702. This filter never eliminates the second source merely because its orientation is opposite.

### Mutual tests and exact graph search

In each orientation impose, in both directions,
3Y_i·Y_j=Y_i·V_j+7Y_i(U_j)+18 and
3W_i·Y_j=W_i·V_j+7W_i(U_j).
These follow from 3Y_j=V_j+D_{U_j}+d_p+1, using |U_j|=10, Y_i(p)=1, ΣY_i=−11 and W_i(p)=0. Also 1_{P_i}·r_j=1_{P_j}·r_i and r_i·r_j=12|P_i∩P_j|−1_{P_i}·r_j+98. Enforce exact induced agreement on the common sites, including *nonedges*. Every site of either diagram has a prescribed count of positive neighbours in either source; the visible lower bound and the number of possible unseen positives must straddle it.

On the two cores' union the only undecided incidences lie between their two disjoint fringe sets. A fringe site's possible incidences with the other core are its previously enumerated masks, restricted to agree with the shared sites. Forced edges are propagated in both directions. Any mask creating excess common neighbours, or exceeding an already saturated λ/μ pair, is removed. When needed the smallest finite remaining domain is split exhaustively. For every *fully specified* principal submatrix, rank over F₇ of 3I−A+4J is at most 38. An incomplete union is not tested as if its unspecified entries were zero. No time limit or node cutoff is used by the certifying command. A surviving induced graph would be reported as unresolved, not identified as a Conway graph.

### Reproduction

Python 3.10+ and NumPy 2 (for bitwise_count); no optimizer or floating-point solver. From this directory set OPENBLAS_NUM_THREADS=1 and run:

    python root_prices.py
    python rays.py
    python join.py 0 702 --mode opposite

The last two commands accept disjoint start/end intervals. For the opposite orientation the 547 nonexcluded first diagrams yield stage vector

    421568 319550 319550 155074 32472 7521 22334 2617 0 0 2617

The entries are mutual-pair candidates; mutually valid source charts; exact r covariance; induced agreement; positive-neighbour bounds; union immediately exceeds a λ/μ budget; empty initial domain; exhaustive fringe refusal; surviving unions; unresolved/timeouts; DFS nodes. In particular 7,521+22,334+2,617=32,472.
