# A simultaneous four-ticket price at a neutral-anchored triple slot

Zhang, Yongxian

Scope: hypothetical SRG(99,14,1,2); no missing shell or rank assumption. Use the two-polarity slot and short-distance-19 graph in public commits 1dc6b5c8 and 36d2017e. Field products and costs are ordinary integral dot products and squared norms. On N(p), the slot picks four independent endpoints Q on different mate edges; write M for the four opposite endpoints and T for the remaining six. Let s*=(p,M). Use D_Q=Σ_{x∈Q} d_x, S=D_Q+2d_p. The signed true neutral anchor u (016,018,026) has cost 2m, root +1 and exactly the four negative neighbors Q. Fix one such u at each populated slot for this argument.

At a slot with three short components choose actual 337 fields b_1,b_2,b_3, one from each. Their near coordinates are +1 at p, 0 at Q, and −1 at M and T. The actual field W=Σb_i−S has charge three, p=+1, near signs 0 on M and −1 on Q,T. Write τ=||W||²∈{35,37,39,41}. Even if W at 41 is nonunit the following identities and tickets hold. Set D_i=m−1+u·b_i from 36d2017e. Define actual charge-two fields

    K_i = u − b_i + d_p + D_Q,       G = u + W − d_p.

All four have p=−1, apart from which they have exactly four positive singles and four negative singles among p's fourteen neighbors, opposite partners on four mate edges, and six zeros. For K the positive quartet is Q; for G it is M. The K are pairwise distinct because the b_i are distinct; the opposite near polarity distinguishes G. Thus (F,p) for any one ticket recovers the unordered mate pair {s,s*}. One selected source per unordered mate pair makes all such receipts globally distinct, without assuming any bound on reuse at different p for a fixed F.

The pairings u·d_p=7, u·D_Q=−28 give u·S=−14. Direct expansion (||d_p||²=23, ||D_Q||²=116, d_p·D_Q=−20, b_i·d_p=13, b_i·D_Q=24) gives

    ||K_i||² = 4m+18−2D_i,
    ||G||²   = 2m+τ−17+2u·W,
    Σ D_i    = 3m−17+u·W.
    Σ ||K_i||² + ||G||² = 71+τ+8m.

(In the three terms above, b_i·D_Q is 4×6; W·d_p=13.) For τ=37, W is true337 at s*. Its dot with u comes from 5 on N[p], then (m−1) far positives and (m−4) far negatives of u against the one far positive and the far negatives of W. Hence 5−m≤u·W≤m+2 and 2m−12≤ΣD_i≤4m−15. In particular m=13 forces ΣD_i≥14. Independently, D_i+D_j≥6 for every pair across distinct components when m=13, so all D≤2 incidences live in only one component (36d2017e).

The four receipts themselves satisfy the vector identity

    Σ K_i + G = 4u+2D_Q.

For the opposite selected source, choose one cross triple there as well and form its own four tickets. Its three K have reversed polarity; the only possible equalities between the two sets are G_s=K_{s*,j} for at most one j and G_{s*}=K_{s,i} for at most one i. Thus at least six distinct real rooted tickets if both mates are used. More precisely a cross equality is equivalent to W_s+b_{s*,j}−S_{s*}=u_{s*}−u_s (or its reversed version), an actual two-input 337 complement when W_s is a true337. Distinct unordered mate pairs still have disjoint receipts. None of these results may be added as an independent set of tickets to a previous charge on the same fields or to a separate charge of A.

Global integer constraint. Let j_T count actual rooted (F,p) of charge two and cost T with the displayed opposite quartet star, with both polarities admitted; T≥30 even (positive mass 4 and net sum −22). Let x_{m,τ} count chosen neutral-anchored triples, at most one source per unordered mate pair. For any even L,

    Σ_{m,τ} x_{m,τ} max(0, 4L−71−τ−8m) ≤ Σ_{T<L}(L−T) j_T.

Indeed each rooted quartet contributes Σ(L−cost)_+, with the total-cost identity giving the displayed lower bound. Equivalently use a nonnegative integer multiplicity vector for each allowable 4-tuple of costs and pack the rooted tickets into their actual inventory. In a pure m=8 packet (cost total 172), at least two tickets have cost ≤46, and at least one has cost ≤42. In a pure m=9 packet (180), at least one has cost ≤44. For m=13 (212) at least one has cost ≤52. This is an alternative charge of actual mixed 3-component slots, not a proof that such slots are absent or of the desired global net-deficit bound.