# A fourth true 016 parent of a physical 032 is impossible at every rank

Zhang, Yongxian

No rank, palette or native-shell assumption: **a fixed physical true 032 has at most three generating 016 parents**. The [four-parent theorem](https://github.com/mxym/math/commit/524ff9eb401d09047d6a16c640b4b41c0a1e8749) supplied the disjoint outer cores and exact root intersections needed here. The result is about a single actual 032; no rank or entire marker combination is excluded.

Assume there are four parents i=1,…,4. Orient the common image g and all parents as in that theorem. Write C_i,B_i for the four selected positive and four selected negative roots of parent i on the 32-point support G of g, and x_i=1_(C_i)−1_(B_i). The eight unselected sites Q_i (four of each sign) lie off G and are pairwise disjoint over i. The remaining Z has 99−32−4·8=35 sites. Each C_i∩C_j is a single site p_ij, and each B_i∩B_j a single site n_ij. The selected sets agree in sign with g. For positive and negative roots alike, let h(s) be the number of parents selecting s.

At a selected site s the [root neighborhood ledger](https://github.com/mxym/math/commit/524ff9eb401d09047d6a16c640b4b41c0a1e8749) gives four G neighbors, precisely 4+2h(s) neighbors in the disjoint Q_i, and therefore

    d_Z(s)=6−2h(s).

In particular h≤3. On each sign shore at most one triple root is possible: two three-subsets of four parents share at least two parent indices, contradicting the one-point intersection for that pair. At a zero site z in Z the two selected counts into C_i and B_i are equal, since (3I−A)x_i=g+3f_i. Each is 0 or 1: any pair in C_i already has its two common neighbors in the unselected negative core of that same parent; likewise for B_i. Define D_i to be the actual dark sites z with both counts one. Since Σ_{s∈C_i}h(s)=4+3=7, we get

    |D_i|=Σ_(s∈C_i) (6−2h(s))=10.

**Pair identity.** Let τ^+_ij, τ^-_ij indicate whether the positive or negative root shared by i,j is a triple. Then

    |D_i∩D_j|=2−τ^+_ij−τ^-_ij.

Indeed (A1_Ci)·(A1_Cj)=12+2·4²=44 by A²=12I−A+2J: the Ci,Cj intersection is one and there are no edges between any two selected positive G sites. The 16 negative g sites each see precisely one C_i and one C_j; no positive g site sees a C_i. On Q_i only unselected negative sites contribute: they each see three of the four selected positives C_i, omitting a different one. Three of them see p_ij, and all their positive G neighbors are members of C_i. The total is nine. Q_j likewise contributes nine.

For k distinct from i,j the four unselected negative sites of Q_k contribute 2+δ^+_ijk, where δ^+ is one iff all three share the same selected positive. Indeed their positive G neighbors are the three-of-four subsets of C_k, and the neighbors must contain both p_ik,p_jk (one point when equal). The four unselected positives of Q_k similarly contribute 2+δ^-_ijk: their three negative G neighbors omit one root of B_k, while (3I−A)x_i=g+3f_i, and the j counterpart, equate positive and negative selected-neighbor counts there. Summing the two remaining k gives 8+τ^+_ij+τ^-_ij. Subtracting these real station contributions from 44 leaves the displayed identity on Z.

If p_ij or n_ij is only double, its two dark neighbors belong to D_i∩D_j. Thus the identity forbids exactly one sign shore being triple at that pair. Consequently either both shores have no triple or both have a triple on precisely the same three parent indices. Choose a parent i in no such triple. Its four positive roots are the three *different* pair roots p_ij for j≠i and one positive singleton. The same is true on the negative shore. All three intersections D_i∩D_j have size two, leaving at least 10−3·2=4 dark sites belonging to D_i and to no other D_j. Each of these must neighbor i's unique positive singleton and its unique negative singleton: seeing a shared selected root would put it into the other parent's D_j. These two distinct physical vertices would have at least four common neighbors, contrary to the graph parameters. This rules out every four-parent configuration.

Run `python3 -B verify.py` for the local multiplicities, pair prices and all matching/nonmatching triple types; the short incidence proof above requires no numerical oracle.
