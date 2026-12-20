# At most three norm-14 lines contain a fixed square

Zhang, Yongxian · 2026-12-20

Let G be a hypothetical SRG(99,14,1,2). Write L for the integral −4 eigenspace. Claim: any induced four-cycle C is contained in the supports of at most three norm-14 lines. Consequently there are at most 297 norm-14 lines (594 vectors); no rank restriction, symmetry, or computation is involved.

Use the known norm-14 Fano model and the [four-per-square/reciprocal-extra lemma](./2026-12-20-norm14-no-five-per-square.md). If there are four distinct lines through C, orient their sign alternately on C in the same way. For root i its other vertices are four positive single-C-neighbor sites X_i (two per negative cycle vertex), four negative such sites Y_i (two per positive cycle vertex), and extra positive p_i and negative n_i with no cycle neighbor. Its own extras p_i,n_i are nonadjacent. Every X_i vertex is adjacent to n_i; every Y_i vertex to p_i. The sets X_i and likewise the Y_i are disjoint across i. Each C vertex had ten single-C-neighbor sites, leaving two unused in each packet; write X₀,Y₀ for the corresponding four unused sites of each sign. An outside vertex for a norm-14 root meets at most one positive and at most one negative, and the two counts agree.

For c the signed cycle indicator, the residual h=(3I−A)c−Σ f_i lies in the −4 eigenspace (A²=12I−A+2J, and c has zero sum). Its two shores always start with C of the appropriate parity and X₀ or Y₀, and the extras contribute +n_i and −p_i: more explicitly the positive shore is C₊, X₀, and the uncancelled n_i; the negative is C₋, Y₀, and the uncancelled p_i. The published reciprocal-extra lemma forces any extra coincidence to be a reciprocal interchange p_i=n_j and n_i=p_j. Four coincident extras would give nonzero norm 12, impossible since every nonzero −4 eigenvector with coordinates 0,±1 has support at least 14 (same-shore pair capacity and minimum four opposite neighbors). The only possibilities have exactly two or zero cancelled extra sites.

**Exactly two sites cancelled.** Let 3,4 be the two roots not interchanged. Both residual shores have eight vertices, and each is independent. Indeed two adjacent same-shore vertices would each need at least five neighbors in the opposite shore; their intersection there is at least two, contrary to λ=1. Thus each residual vertex has four opposite neighbors. The negative vertices p₃,p₄ do not touch C or their own n_i, and must each see at least three of the four points X₀. If either saw all four they would have at least three common neighbors, contradicting μ=2. Thus they each see three, and p₃∼n₄ and p₄∼n₃. The first edge is impossible: p₃, outside root 4 and adjacent to n₄, must see a positive vertex of that root. It does not touch C or p₄ (a same residual shore), so it sees a point of X₄, also adjacent to n₄. In the opposite direction n₄, outside root 3, must see a negative vertex there. It does not touch C or n₃ and hence sees a point of Y₃, also adjacent to p₃. The two witnesses are distinct, contradicting λ=1 for p₃∼n₄.

**Zero cancelled sites.** All eight extra vertices are distinct. Each residual shore has size ten. If the same-shore degrees on one shore are a_v, the opposite degrees there are 4+a_v. Consequently the number of opposite same-shore pairs counted through that shore is

    Σ_v binom(4+a_v,2) ≥ 60+4Σ_v a_v = 60+8e,

where e is the number of edges inside the shore. The opposite ten vertices have only 2·binom(10,2)=90 pair slots. Thus each shore has at most three internal edges. Put s=# edges among the p_i, t=# among the n_i, w=# between p_i and n_j. Then m=max(s,t)≤3. An edge p_i n_j requires p_i∼p_j or n_i∼n_j: otherwise, as in the preceding two-witness argument, it has one common neighbor in X_j and one in Y_i. There are at most two cross edges per unordered index pair, so w≤2(s+t)≤4m.

Exchange signs if necessary so that s=m. Every vertex of Y₀ already sees a positive cycle vertex for each original root, and hence cannot see any p_i; similarly X₀ sees no n_i. Thus in the residual the same-sign neighbors of p_i can only be other p_j, and opposite-sign ones lie only in X₀ or among the n_j. Its required number of X₀ neighbors is therefore

    b_i = 4 + deg_P(p_i) − deg_N(p_i).

For p_i,p_j there are at least b_i+b_j−4 common X₀ neighbors, as well as their common n-neighbors. Their total common-neighbor allowance is 2−[p_i∼p_j]. Sum over the six pairs. Since Σ b_i=16+2m−w, the inequality becomes

    3w ≥ 12+7m + Σ_j binom(deg_P(n_j),2).

For m≤2 this conflicts with 3w≤12m. For m=3 it gives w≥11. The four degrees deg_P(n_j) are at most three (no p_j n_j edge), with sum ≥11, so their binomial sum is at least ten. The inequality now says 3w≥43, although w≤12. This excludes the unpaired case as well.

Finally G has 2,079 four-cycles: each of the 99·84/2 nonedges is a diagonal of a unique one, and each square has two diagonals. Each norm-14 Fano support has 21 squares, one for each pair of its seven positive vertices. Counting incidences gives ≤3·2,079/21=297 lines. This is a necessary condition only, not the existence or nonexistence of any rank-40 graph, any norm-14 vector, or any 99-graph.
