# Restoring the nonunit 026 second moment with actual mixed-box charges

Zhang, Yongxian

In any hypothetical strongly regular (99,14,1,2) graph, let X count the actual boxes (20,26,26) whose two cost-26 axes are one signed-unit U and one nonunit axis Q with exactly two double entries. These are unoriented physical boxes, not choices of a centered ray. Let E_u count all actual unordered signed-unit 018 decompositions on fixed orientations of true unit-026 axes, and R_u count the red pairs of different decompositions at those axes (full difference scalar product of absolute value 14). We prove, without any color or rank restriction,
   
    X ≤ 5 E_u,        2 X ≤ 5 E_u + 10 R_u.

In particular 2X≤5E_u when 016 is absent. These are not assertions that X or E_u vanishes. On the full original rank-38 ledger they restore necessary population and second-moment rows, below. No whole major branch is excluded by this note.

## Two-way ownership, including the other two kinds of box

Write a pair of decompositions on Q as Q=a+b=c+d, w=a-b, v=c-d. Then w,v have squared norm 46. The two other axes are (w±v)/2; with Q they are mutually orthogonal and their three costs sum 72. Swapping the splits or either split's two summands only reverses or interchanges these two axes. The four endpoint lines are recovered from the three axes, so a position of cost 26 in a box is **exactly one** unordered pair of splits at that axis. See the [published two-way box moment and physical cap ten](https://github.com/mxym/math/commit/8ef9ea4456ec64ec85026cc6dc58307775ab4a85). A mixed box has exactly one U and one two-double Q, without a factor of two.

At an oriented two-double Q a red pair (absolute product 14) pays the unique (16,26,30) box. At a nonred pair orient so k=w·v is +2 or +6. The doubles of Q have w=v=0, and its 18 single sites have two sign words of product σ. Off these sites let I and O count common equal-sign and opposite-sign positions of magnitude two. Then k=σ+4I-4O. The two cross-fields (w-v)/2 and (w+v)/2 have costs (46-k)/2 and (46+k)/2 and respectively O and I double entries. Neutral cost≤24 implies signed unit (subtract the matching signed station to get forbidden charge-one cost≤19). Thus at k=2, O=I=0, σ=2; at k=6, O=0. The actual nonunit cost-26 classification gives I=1 or 2 if (w+v)/2 is nonunit, so σ is +2 or -2. For I=0, σ=6 and (w+v)/2 is a true unit 026. It follows that the only pairs failing the conditions for the cap-ten physical mother are red or counted by X. This reasoning never suppresses a nonunit 026 when a true unit is absent. The independent-set version of the cap-ten proof applies verbatim: its complete 33-point mother only uses balanced words, projective distinctness and the stated pairwise conditions. A good pair cannot repeat a word because its old inner product has absolute value two.

## Exact exterior edge count on the unit side

For U fixed oriented, U has 26 single sites, 13 of each sign. Write a decomposition as (U±w)/2. On the support of U the field w equals a sign, and it has exactly five exterior sites of magnitude two, since w²=46. Call their induced graph F(w). It is bipartite by these signs: two adjacent exterior sites of the same sign would both lie in the same signed shore of one true 018, which is independent. A split 0+5, 1+4 or 2+3 gives at most 5 edges, since a K2,3 is impossible in the ambient graph (at most two common neighbors of any distinct vertices). Reversing the split does not change F. For an exterior vertex p set t_p=|N(p)∩supp(U^+)|=|N(p)∩supp(U^-)| by AU=-4U. All 2t_p old neighbors of p have the opposite w-sign, by independence in the two actual 018s. Evaluating Aw=-4w gives t_p=4-deg_F(p).

At U, a nonred pair of splits with both exterior ends p,q of a common actual edge has a unique relative orientation w_p=v_p=2, w_q=v_q=-2. Its inner product is necessarily +6: the other possibilities ±2 or -6 would force (w+v)/2 with its two doubles to have cost≤24. The cost-26 axis (w+v)/2 has precisely these opposite, adjacent doubles and no other double by the cost-26 classification, while cost-20 (w-v)/2 has none. Conversely any mixed box in X has on U exactly two equal-sign overlaps, the opposite, adjacent doubles of Q. Thus X is the sum, over U and graph edges pq, of the number of nonred pairs in their common exterior-edge group. Every X box enters exactly once. Each red pair belongs to one definite U, forms a unique (16,26,30) box, and occurs on at most five common exterior edges; distinct unit axes cannot share the same red box.

**No nonred triangle on the common edge.** The full pair product of a nonred pair is 6. Its two equal-sign exterior overlaps contribute 8, so its 26-sign words have dot product -2 with the orientation just fixed. Three pairwise nonred splits would have summed signature of squared norm 3·26−12=66. Only (66−26)/8=5 of its 26 coordinates can be unanimous. Yet the old neighbors of p and q lie in disjoint sets (otherwise a fixed sign must be both plus and minus), and all their signs are fixed. There are 2(t_p+t_q)≥6 such sites: p,q are on opposite sides of F and deg_F(p)+deg_F(q)≤5. This is a contradiction. If the common-edge group has n splits, h nonred pairs and r red pairs, triangle-freeness gives 2h≤n+2r: this is Mantel's bound h≤n²/4, using r=binom(n,2)-h. Summing n over all the groups counts each split at most five times, and summing r counts each actual R_u pair at most five times. This proves 2X≤5E_u+10R_u.

**Unconditional bound even with red.** Work in the real -4 eigenspace with orthogonal projector P=(27I−9A+11ᵀ)/63. On the common edge p,q set c=P(e_p−e_q), so c²=8/7 and w·c=4. Projection onto c has squared norm 14 in every split. Let S_p and S_q be the old neighbors on supp(U), of sizes u=2t_p, v=2t_q. They are disjoint, 0≤u,v≤6 and u+v≥6. For z=1_(S_p)−1_(S_q), a=u+v, w·z=−a. Any cross-edges between S_p and S_q form a matching: an S_p vertex is nonadjacent to q and already shares p with q; symmetrically for S_q. Therefore
     
    (Pz)² ≤ [27a+18 min(u,v)+(u-v)²]/63,     c·Pz=−a/7.
     
After c is removed the remaining fixed evaluation is -a/2, and the squared norm of the remaining test vector is at most the preceding bound minus a²/56. The projection of the mean of any such splits has squared norm at least 14+b, where
     
    b = a²/[4((27a+18 min(u,v)+(u-v)²)/63−a²/56)] ≥ 1134/323 > 7/2.
     
The six possible unordered (u,v) give the exact minimum; verify.py checks them. For a pair oriented at p as above a red product must be +14, not -14, since their sum has doubles. Hence the summed full Gram gives 16 h≤32 n−b n². For n≤3 use h≤binom(n,2)≤n; for n=4 integrality and b>7/2 give h<4.5, hence h≤4; for n≥5 the same inequality gives h<n. Thus h≤n in every group and X≤5E_u.

## Joint, disjoint census rows (rank 38)

Let E and K be the first and ordered second moments of *all* cost-26 splits in the [original 221-coordinate ledger](https://github.com/mxym/math/commit/8ef9ea4456ec64ec85026cc6dc58307775ab4a85); let R and V be its physical box numbers (16,26,30) and (20,26,26), respectively (one per box, not two positions). Let g=G121, T the number of true unit axes. For each kind i in {s,d,u} (one double, two doubles, true unit) let H_i(n) be the number of axes with n splits, including n=0. Then ΣH_i=3g,g,T respectively, E=ΣnH_i, K=Σn(n−1)H_i, and E_u,K_u are the terms from i=u only. The published absolute caps are [4](https://github.com/mxym/math/commit/35d13c7a04dd8b1e93595b0f43db6acc70a7af12), [35](https://github.com/mxym/math/commit/93da27eb047d7fe8a52867957f924e9060f14dac), [48](../2026-12-25-rank38-026-axis-capacity), respectively. Their red-free independent caps are 3,21,22, and cap 10 holds on the two-double axes after deleting red and X-pairs.

For alpha=m put b_m(n)=m binom(q,2)+r q, n=mq+r, 0≤r<m. A graph on n vertices with independence number ≤m has at least b_m(n) edges, by Turán's theorem on the complement. Let C_m(i)=Σ H_i(n)b_m(n), and let R_s,R_d,R_u be the disjoint red-pair counts. The following rows hold simultaneously:
     
    R_s+R_d+R_u=R,  X≤V,  X+R_u≤K_u/2,
    R_s≥C_3(s),     R_d≥C_21(d),    R_u≥C_22(u),    R_d+X≥C_10(d),
    2X≤5E_u+10R_u,   X≤5E_u.
     
These rows use the same true mixed and red boxes throughout; they do not sum bills from different relaxations. The first K_u inequality holds since mixed pairs and red pairs are disjoint actual unordered pairs on unit axes. For example on the entire T=0 domain, X=0 independently of 016 or 337, and the immediate original-column rows are E≤19g+R, K≤9E+20R, K≤2E+70g+34R. Direct verification uses n(n−m)≤2m b_m(n) in the small and large boxes. For the last row on a double with n>10 note (n−10)(n+7)≤34 b_10(n) since n≥10. No conclusion is claimed from numerical feasibility.

Replay the small integer calculations: python3 -I verify.py. The graph arguments do not depend on a floating-point PSD test.
