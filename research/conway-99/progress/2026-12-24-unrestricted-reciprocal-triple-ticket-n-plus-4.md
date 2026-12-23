# Reciprocal triple slots: at most one cross-duplicate per paired field

Zhang, Yongxian

Use the rank-independent reciprocal pure-62 structure of 1dc6b5c8, the orthogonal axes of 783e6d7f, and the four charge-two rooted receipts of 49f09a31. Both opposite slots s=(p,Q), t=(p,M) have a chosen true neutral anchor, called U and V, respectively. Both have exactly three short-19 components and all cross triples on each side have distance sum 62. Put S_s=D_Q+2d_p and S_t=D_M+2d_p. There are n≥1 fields in one component A on the s side and n in B=A+H on the t side; the other components are singletons {y},{z} and {u},{v}, respectively. If n=1 choose the paired components supplied by the reciprocal construction (in fact any reciprocal pair works). The return of (a,y,z) is w=a+H, and that of (w,u,v) is a. In particular

    H=y+z−S_s,     −H=u+v−S_t,     y+z+u+v=S_s+S_t.

Every two distinct fields at either slot have distance r≤23: take a third field in a component distinct from both theirs, so the two distances to that field are each ≥20, while all three sum to at most 63.

For b at s define K_s(b)=U−b+d_p+D_Q. For returns w at t let G_s(w)=U+w−d_p. Define K_t,G_t with V,M in place of U,Q. Across all n reciprocal selections, each side has 2n+2 distinct rooted receipts: one K per field and one G per return. A cross-duplicate can only identify G_t(a) with K_s(x), or G_s(w) with K_t(x′), each at most once for that a. Put δ=V−U. The two collisions together would imply

    a+x=S_s−δ,      w+x′=S_t+δ,
    x−(x′−H)=S_s−S_t−2δ+2H=Δ.

On the 48 far sites whose two p-near parents are one in Q or M and one in T, D_Q−D_M has odd coordinate (−1 or +1). There are 4×6+4×6 such sites, as each admissible nonmate pair labels a distinct far vertex. Consequently ||Δ||²≥48. If x∈A then x+H,x′ are both at t and have norm-square difference at most 46; if x′∈B then x,x′−H are both at s with the same upper bound. Equality to the same field would give square 0. Thus both collisions require singleton inputs; rename them x=y, x′=u.

Adding the two collision equations gives a+w=z+v. Hence H_z=w−z=v−a=V_v. Introduce also H_y=w−y and V_u=u−a. Their sum is

    H_y+H_z+V_u+V_v = 2H−y−z+u+v = S_t−S_s = 4g,
    g=(D_M−D_Q)/4.

By the reciprocal triple-axis theorem, after subtracting the common projection g one has (H_y−g)⊥(H_z−g) and (V_u−g)⊥(V_v−g). For the latter pair this uses the sign-reversed mate axes. The common residual z′=H_z−g=V_v−g is nonzero: ||H_z||²=76−2r(a,y)≥30 while ||g||²=14 and g is its projection. Dotting the zero sum of the four residuals with z′ gives 2||z′||²=0, a contradiction.

There is thus at most ONE cross-duplicate for each index a, including all four singleton K possibilities and self-pairings; an unordered matching edge may correspond to two duplicates, but these are charged to its two distinct indices. The two reciprocal packets supply at least **3n+4 distinct real (F,p)** charge-two receipts, including at least seven when n=1. Rooted receipts from other unordered mate pairs never coincide. This is a joint inventory row for actual reciprocal neutral-anchored pure triples; do not stack the same tickets again under the one-source four-ticket price. No full graph or full rank is excluded by this observation alone.