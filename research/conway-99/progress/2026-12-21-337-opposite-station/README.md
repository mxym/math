# The opposite ordinary station excludes both residual ten-field Grams

Zhang, Yongxian

Extend the rank-free projector criterion and the concrete ten-field signed pair/four-zero wing profiles in the [one-wing note](../2026-12-21-337-one-wing-star-projection/README.md). The two distance assignments left by the two separate one-wing tests are both impossible. Consequently **at least two distinct genuine neutral norm-22 difference lines** are forced by these prescribed profiles. This is neither a full ten-field theorem for arbitrary profiles nor a graph nonexistence conclusion.

Let T comprise p, the two common neighbors c,d, and the twelve private neighbors of q as in the one-wing note. In the real −4 space take the fifteen vectors Πe_t for t in T, followed by the ten centered fields u_i. Their block Gram is G=[K,B;B^t,H]. Check positive definiteness exactly on each of the two residuals. For any other station x, the 25 prescribed inner products g of Πe_x against this frame must satisfy gᵀG^{-1}g≤Π_xx=4/9.

Choose x=ordinary site 3 of the opposite (p-private) wing. Its T adjacencies consist of p, neither c nor d (only the two opposite-wing satellites are adjacent to them), and two distinct q-private sites y,z. Indeed q,x are nonadjacent and have two common neighbors; neither p nor c,d can be one of these, and every remaining neighbor of q is q-private. The test includes **all 66 unordered pairs**, even the five internal mate pairs a physical x cannot see (they already have q as a cap). This is independent of the alignment of satellites between wings, the remaining wing adjacency choices, and all far sites. Put g_t=(1−9[x~t])/63 and g_i=(1−3[x negative in b_i])/3. In the convention of the one-wing checker, the first base-wing U and opposite site 3 on V use mask 959; reverse base-wing V and site 3 on U use mask 321. Exact minima among all 66 pairs are:

* distance 11 at (2,8), distance 25 at (0,2), frame U, mask 959: 366016585342/527612860467 > 4/9;
* distance 11 at (3,4), distance 25 at (0,2), frame V, mask 321: 1288944637543/1188223648380 > 4/9.

All other minus/plus distances are 20/18, as in the preceding 61-case sieve. This excludes both residuals and so rules out zero or one distance-11 exchanges, up to relabeling orbit of the profiles. General reusable criterion: for *any* chosen one-wing frame and Gram, its opposite ordinary sites must have sign masks passing this finite 66-pair minimum. Only a single such mask, not its mates, is required to exclude a fixed Gram. Run `python3 verify.py` (standard library); this also replays all preceding one-wing cases.

