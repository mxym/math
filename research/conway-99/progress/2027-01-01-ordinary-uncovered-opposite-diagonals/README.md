# The uncovered nonedge graph and its opposite diagonals

Zhang, Yongxian

At station rank 38, without any palette hypothesis, form a simple graph Γ on the 99 physical vertices: an edge is a nonadjacent pair in the original graph that is **not** on one shore of any ordinary 016 line. Let U_x=84−s_x−2m_x be its degree, where m_x counts through ordinary lines and s_x distinct full tip-pair labels. Write z_x for the number of ordinary lines external of height two at x and N(x) for the physical 14-neighborhood. Then the nonnegative slack in the [height transport bound](../2027-01-01-ordinary-height-flow/README.md) is exactly

    e(Γ[N(x)]) = 84−s_x−m_x−2z_x = U_x+m_x−2z_x.             (1)

The degrees and the induced counts refer to the *same* graph Γ. Its 4158 possible nonedges in the physical graph have an explicit involution: exchange the diagonals of the unique induced square. The opposite-diagonal graph Γ^op therefore has degree U_x+m_x−2z_x at x. In particular the actual degree sequence U and the transported one cannot be chosen independently.

**Proof.** The seven mate pairs among the 14 physical neighbors are physical edges. For any of the remaining 84 pairs, if an ordinary line contains both on the same shore, it is either a through line at x, or external there. Through lines occupy exactly s_x+m_x distinct pairs: the full labels plus distinct private pairs. External lines occupy exactly 2z_x different pairs, one per shore on each height-two line; these sets are disjoint by the ordinary same-shore theorem. Conversely a same-shore pair seen from x must be one of those cases, since the height is at most two. The remaining nonmate pairs are exactly the edges in Γ[N(x)]. For each such pair its two common neighbors, one of them x, are distinct and nonadjacent (an adjacent pair cannot have two common neighbors). This proves also the opposite-diagonal description. Under the involution a square supporting exactly one half has exactly one missing diagonal, and a square supporting doubled halves or a full line has none; a square with neither has both. See the [half-square classification](../2027-01-01-ordinary-half-square-transfer/README.md).

## Removing empty stations exactly

Suppose the actual graph has n empty stations E, meaning on no ordinary line. At x let b_x=|N(x)∩E|, and let t_x be the number of complete mate pairs among those b_x tips. Set U'_y=0 if y belongs to E, and U'_y=U_y−n+b_y otherwise. These are exactly the degrees after erasing the edges of Γ incident to E. The remaining local count W_x is

    W_x = U_x+m_x−2z_x−12b_x+binom(b_x,2)−t_x
        = e(Γ[N(x) minus E]) ≥ 0,
    2W_x ≤ Σ_{y in N(x)} U'_y,                  Σ_x W_x=Σ_y U'_y.     (2)

Indeed each empty tip is joined by Γ to its twelve nonmate neighbors in N(x), and exactly binom(b_x,2)−t_x of these pairs are counted twice. The nonempty y has n−b_y remote empty neighbors in Γ. The first upper bound in (2) is the degree-sum bound for an induced graph; the summed identity counts each remaining missing nonedge at exactly two common centers. It applies also at empty x. A pointwise refinement of the upper bound, when the actual mate positions are retained, is

    2W_x ≤ Σ_{y in N(x) minus E} min(U'_y, 12−b_x + [mate_x(y) in E]).

This is just the capacity of the nonmate, nonempty tips other than y. In particular for every set L of physical stations, 2Σ_{x in L}W_x ≤ Σ_y |N(y)∩L| U'_y. One optional numerical test not needing the identities of all edges uses μ=(ΣU')/99:

    Σ_x max(0,2W_x−14μ)^2 ≤ 16 Σ_y (U'_y−μ)^2.

For the last inequality the adjacency operator on the constant-orthogonal subspace has eigenvalues 3 and −4, by A²=12I−A+2J. Thus A(U'−μ1) has squared norm at most 16 times that of U'−μ1. At a positive left summand the corresponding coordinate of that vector is at least 2W_x−14μ by (2). This inequality is a necessary test, not a new lower bound on an entrance.

## A saturated pair in Γ

Call x saturated when k_x=12, m_x≥21 and U_x=1. Its two unused physical edges are nonmate and together identify its unique missing remote label. If xy is an edge in Γ with both endpoints saturated, it is a whole K2 component of Γ. At each of the **two** common neighbors i of x and y, the two unused edges bring eleven external ordinary sources apiece. A source common to the incoming sets cannot put x,y on the same shore since xy is missing. For opposite shores the maximum is three globally, or two with no genuine 018, by the [opposite nonedge theorem](../2027-01-01-ordinary-opposite-triples-all-palettes/README.md). Thus z_i≥19, or ≥20 if there is no 018; then s_i+m_i≤46 or ≤44, respectively, by (1). For several such K2 components selecting the same i, their endpoint pairs are disjoint, nonempty and unused neighbors of i: at most floor(d_i/2), where d_i is the number of nonempty unused neighbors of i. No disjointness of all the source sets for different K2s is asserted.

Run `python3 -IB verify.py` to verify the 14-tip census for every choice of the empty-neighbor set, the 4-corner opposite-diagonal counts and the spectral and K2 arithmetic. The essential incidence equalities are proved above.
