# Whole-graph physical reuse of a fixed *unit* neutral 056 direction

Zhang, Yongxian

This is rank-free and does not assume shell absence. Fix the orientation h=X−Y of a genuine signed-unit neutral eigenvector of norm 56 (|X|=|Y|=28, zero set Z of size 43). Each realization means an actual pair of true positive-charge 337s b,c with h=b−c; the orientation fixes the assignment, so one cap also counts unordered pairs per line. The result is at most **1,580** such realizations anywhere on the graph, without specifying either positive pair; in particular, at most 1,537 have disjoint positive pairs. It is not a claim that every native unit 056 direction is realized or that the full shell is this small.

**Shared roots.** For two receipts of the same h which have a shared positive root p of both fields, the all-rank same-axis/root overlap lemma gives 28+t≤32, where t=||b−b′||²/2. Since nonzero t≥7 there is at most one receipt per p; p must be in Z. This gives at most 43. Reference: `2026-12-24-unrestricted-root-axis-sum-bound` or the root-axis r+t≤32 hand proof at commit dafd2260142293752bcbf7fc7092c416d04ae471. Alternatively this special case follows directly: with k common positive roots, k≥1, A the 4−2k singleton exceptions and W the 9−k common negative sites, write (b+c)/2=−1_(X∪Y)/2+1_A+1_Pcommon−1_W. In two receipts sharing p the two W sets have at least six common sites in N(p): each chooses 10−j of the same 14−2j zero neighbors, since p sees j of each sign and a singleton exception adjacent to p as a positive in either field is impossible. Including common p, the norm formula for Y=1_A+1_Pcommon−1_W, ||Y||²=13−2k, and at most (k−1)+(k′−1) opposite hits, gives t≤13−7−2=4.

**Disjoint roots.** In the remaining case P⊂X and Q⊂Y are the respective two-element positive pairs. They are nonedges by the general 026/337 transport theorem. There is a common negative set W⊂Z of size 9 and
[
 b=1_P+1_Q−1_Y−1_W,qquad c=1_P+1_Q−1_X−1_W .
]
For a root x let a_x be its own h-shore degree and e_x the number of its neighbors in the other root pair. Its number of opposite-shore neighbors is 4+a_x. Of the ten negative neighbors required by its own 337, exactly 4+a_x−e_x are on that opposite shore. Therefore |W∩N(x)|=6−a_x+e_x, from the fixed zero pool |Z∩N(x)|=10−2a_x. This forces a_x≤4−e_x. Since W has 9 points and the six pairs among four roots have at most 12 common neighbors counted with multiplicity, the total number L of root-to-W edges is at most 19: L≥20 would force at least 13 incidences of pairs by convexity. In particular Σ a_x≥5+2 e(P,Q).

If P,Q are both specified, two receipts leave only W variable. Each of the four roots would see at least 2+2e_x points in W∩W′. Since nonzero t=9−|W∩W′|≥7, both shared negative points would see all four roots, impossible. This proves uniqueness per (h,P,Q).

**One positive pair only.** Fix P={p,q}⊂X, allowing *all* possible Q. For differing receipts
[
 t=11−|Q∩Q′|−|W∩W′|le 9.
]
Indeed one root p already requires at least two common W points, even when e_p changes. Hence their true differences have costs 14,16,18. Distance-7 pairs form a matching in this family: two edges from one endpoint would give distinct Fano directions; distinct unoriented lines have absolute product ≤4, so the two other endpoints would have t≥10. Opposite orientations of one Fano line give still larger t. See the all-rank angle restriction in `unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md`. For m receipts this gives Σ t≥8 binom(m,2)−floor(m/2).

Set a=a_p,b=a_q and k=|N(p)∩N(q)∩Z|≤2. The two Z-pools have sizes 10−2a,10−2b, and every W takes at least 6−a and 6−b from the respective pools. In the four regions of Z let n_j be the sizes and u_j the total occupancies across the m receipts. Then Σu_j=9m, 0≤u_j≤m n_j, and the two pool sums are at least m(6−a), m(6−b). Define J(l,n)=n·binom(floor(l/n),2)+(l mod n)floor(l/n), with only l=0 allowed if n=0. The intersection contribution over W sets is at least min Σ_j J(u_j,n_j) over these integral choices. The corresponding Q intersections contribute at least J(2m,28). Subtracting these two quantities from 11 binom(m,2) gives an upper bound for Σ t. The script compares it with the preceding matching lower bound at one excluded m for each (a,b,k), proving a cap c(a,b,k)=m−1 by subset inheritance. The largest is 25 for (4,4,2); for (4,4,0),(4,4,1) the caps are 2,7. For degrees ≤2 the largest cap is four. All 45 entries are stated and independently checked by enumerating all integer four-region totals.

**Sum over actual P on one shore; no specified root.** Let e be the common internal edge count of X,Y; W_X,W_Y their internal unordered length-two paths, that is, sums of binomial(degree,2). For z∈Z let j_z count neighbors of each sign (equal). Counting X-neighbors, then common neighbors of pairs in X, gives
[
 Σ_Z j_z=280−4e,quad
 K:=Σ_Z\binom{j_z}2=588−9e−W_X−W_Y.
]
For example, internal pairs among X have 756−e common-neighbor incidences; Y contributes Σ_y binom(4+a_y,2)=168+8e+W_Y and X contributes W_X. Applying J to the second equation using the first and W_X,W_Y≥J(2e,28) gives the exact necessary interval 16≤e≤34. Also each j_z≤7. The number K is exactly the sum, over *all* pairs {p,q}⊂X, of their zero-pool intersection k. For a fixed p of degree a, with s=10−2a, at most 6s other p′ have k≥1, since a shared zero has at most 6 other X-neighbors. At most binom(s,2) have k=2: two chosen zeros of N(p) can share at most one further X-neighbor.

Here are full details of the finite upper estimate. Map any ineligible X vertex of degree ≥5 to a fictitious degree zero and let n_a count the resulting degrees 0..4. This only enlarges the candidate sets and weakens the following cost bound (it does not assert any fictitious pair exists). For each of the 27,129 histograms with sum 28 and degree sum D≤68, use
[
 e_0=max(16,ceil(D/2)),qquad K_0=588−9e_0−Σn_a\binom a2−J(2e_0,28)≥K.
]
For a nonnegative integer multiplier λ, apply λk to each counted pair, with total charge at most λK_0. On a pair of degree types a,b let c_i=c(a,b,i), i=0,1,2. Its remaining price is bounded by c_0, plus l_1=max(0,c_1−c_0−λ) if k≥1 and additionally l_2=max(0,c_2−c_0−2λ−l_1) if k=2. For each p, sum all c_0 over possible partners; add just the largest 6s prices l_1 and the largest binom(s,2) prices l_2. Fictitious extra base charges and terms are nonnegative, hence harmless; only the constraints on actual eligible p are needed. Sum over p, divide by two, then add λK_0. The verifier takes the smallest valid estimate for λ=0..11 for each histogram. The greatest doubled upper estimate is 3074, at histogram (9,0,0,12,7), giving 1537. No LP, floating point, or existence assumption about the optimizing histogram is involved.

For comparison, a genuinely one-double fixed h and specified disjoint P,Q can have at most two receipts, a different statement from the unit bound. It has three singleton roots and |W|=10. At each singleton root x the b- and c-negative neighbor requirements total at least 16, while all fixed negative sites off Z belong to only one field; in two receipts this implies |N(x)∩W∩W′|≥2 by inclusion-exclusion in N(x)∩Z. If |W∩W′|≤2, both shared sites see all three singleton roots, impossible. Thus t=10−|W∩W′|≤7, forcing a Fano for each nonidentical pair; three pairwise distance-seven fields are impossible by the same Fano-angle argument. This paragraph does not give a 1,580 cap for nonunit 056 shells.

The uniform estimate sharply improves the per-direction 16,856-bin bound but cannot on its own bridge the orders of magnitude between an entire native shell and actual realizable 337 directions.

A fresh independent V8 run reproduced all 45 tariffs, the edge interval, all 27,129 histograms, and maximum 3,074 doubled disjoint-root price.

