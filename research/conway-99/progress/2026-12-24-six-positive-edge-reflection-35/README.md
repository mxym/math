# Any six-positive unit charge-one field: the edge reflection and 35 impossible physical diagrams
Zhang, Yongxian

This result uses only the Conway parameters (99,14,1,2) and the existence of a unit field s with six +1 sites I and seventeen −1 sites O satisfying As=−4s−2. It does **not** require an assumption on how many of the 48 native Hoffman sets have high flags. In the M48/Y4 six-I application this field is supplied by the four true 444s. The [23-station classification](https://github.com/mxym/math/commit/89f6a960ff706a3e07bed42121f748fb4b659303) proved e(I)≤1 and identified 184 possible I/O diagrams with one edge, before the whole external vertex requirements. We exclude **35 of the 184** for every inventory. No complete one-edge exclusion is asserted.

## Reflection at the sole positive edge

Let uv be the edge. For any vertex u put f_u=(3Id−A)e_u, which satisfies Af_u=−4f_u−2. Its square is 23, and s·f_u=3s(u)−(As)(u)=9 at each positive u. From (3Id−A)²=7(3Id−A)+2J we have f_u·f_v=−5 on an edge. Thus s'=f_u+f_v−s still has charge one and square 23. It has +1 at u,v and elsewhere is −s(x)−|N(x)∩{u,v}|. Each endpoint has seven O neighbors. Its unique common neighbor t cannot be in I (there is no second I edge). If t were in X, these two O neighborhoods would be disjoint, leaving only three O sites unseen by u,v. Thus s' would have precisely five positive sites, all +1 (u,v and the three unseen O), but s'(t)=−2 forces (As')(t)=6, impossible. Therefore t is in O.

Exactly four O vertices see neither u nor v. Together with u,v they form the new six positive sites I' of s', while its seventeen negatives are t, the original other four positives, and the twelve X-neighbors of u or v. In particular the four unseen O vertices must be independent: I' already has its sole possible edge. This transformation is an involution with fixed uv,t and two distinct genuine six-point fields. The two 23-station supports overlap in eleven physical sites (u,v,t, four old-exclusive and four new-exclusive positives). The other two sides have twelve stations each, six neighboring u and six neighboring v. A vertex on one side has at most one neighbor in each six-bin on the opposite side: its adjacency or nonadjacency to the corresponding endpoint fixes its common-neighbor budget; in the nonadjacent case it already shares the other endpoint. Together this gives four partial matching blocks with prescribed row/column degrees. These structural consequences do not by themselves exclude all 149 residual diagrams.

## Exact external-column tests

For an I/O diagram, let S=I∪O and A_S its actual 23×23 adjacency. For distinct i,j∈S the required number of *outside* common neighbors is
`q_ij=2−(A_S)_ij−(A_S²)_ij.`
If this is negative, the diagram is already impossible. For each actual outside vertex x, its column b_x⊂S obeys |b∩O|=|b∩I|+2. A pair i,j in b must have q_ij>0. Also for every y∈S we have |N_S(y)∩b|≤2−1[y∈b], by counting common neighbors of x,y. The program enumerates every column satisfying these conditions with distinct labeled I/O sites. At extension by j it checks that nobody receives three fixed common neighbors and that an already incident station cannot receive a second one. This is necessary for a genuine column and does not use an optimizer to decide infeasibility.

With each b associate the 277-dimensional nonnegative incidence column c(b)=(1;b_i;b_ib_j for i<j). In a real graph the 76 physical columns sum to the *specified integer* target t=(76;14−d_S(i);q_ij). Twelve of the one-edge diagrams have a negative fixed pair quota. Eighteen further diagrams have a strictly positive pair quota but no allowed column to supply it. In five further diagrams the companion lists sparse integer price vectors y. It verifies independently on every allowed column that y·c(b)≥0, but y·t<0. With the naming order of the prior 23-station classification:

| Diagram | Allowed columns | Nonzero prices | Minimum column price | Target price |
|---:|---:|---:|---:|---:|
| 12 | 1,730 | 61 | 0 | −12 |
| 14 | 1,900 | 56 | 0 | −2 |
| 61 | 1,700 | 59 | 0 | −12 |
| 63 | 1,865 | 54 | 0 | −2 |
| 157 | 1,746 | 13 | 0 | −2 |

All numbers are exact. These three disjoint tests give 12+18+5=35 exclusions. The remaining **149** one-edge diagrams are not excluded by this certificate. The 62 edgeless diagrams are separate. In particular no numerical linear-program feasibility is used as evidence that one of these patterns extends to 99 vertices. Reproduce with the standalone Python companion; the five prices are stored literally, and it has no solver or external dependencies.

Independent cold replay `python -I verify.py` reproduced all five exact column/price counts and the complete 12 + 18 + 5 = 35 partition; exit 0.
