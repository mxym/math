# One invoice per actual blind line/root at radii at least 23, and a sign-free radius-22 budget

Zhang, Yongxian

This is a graph-wide restriction on individual actual common-slot 337 comparisons. **No hypothesis about a second endpoint or about equality of its reflected field W is used.** Thus it applies equally to comparison edges producing entirely different W's, including when each W has just one edge. Fix the original cross-root basis whenever counting selected receipts, with one true baseline per designated unanchored slot, and with all surplus (central) fields disjoint from all those baselines. Use the signed-unit 337 notation, the 14-point matching N(q), and the distance r from the [cross-root work](2026-12-24-unanchored-r7-and-two-ends.md).

## Rooted-line rigidity even before choosing a basis

Fix a nonzero neutral **unoriented** line {g,−g} of norm 2s, and q blind to it on the closed star. Every actual pair u,v with u+g=v after choosing the one orientation, q positive in both, and identical actual four zero neighbors at q is one realization. If two different such pairs have lower ends x_j,x_k and upper ends y_j=x_j+g,y_k=x_k+g, let d=r(y_j,y_k)=r(x_j,x_k)≥7. The equal endpoint norms give g·(x_j−x_k)=0. The q-slots S_j,S_k of these two pairs need not coincide. With h=4−|S_j∩S_k|, their two different common-q fields y_j,x_k have ten minus h common negative neighbors, one common positive q, and at most two negative scalar-product contributions (only the other two positive sites can contribute one each). Therefore
```
s+d = r(y_j,x_k) ≤28+h.
```
Here d is computed between the two upper ends: at q their integer difference vanishes and its neighbor signature has h single entries of each sign; this holds whether the secondary positive sites coincide, move or occur at a double elsewhere. At d=7 the difference is a genuine Fano 014, whose exterior height is at most one. At d=8 it is genuine 016 with exterior height at most two. These are the standard [short-line height theorems](2026-12-20-conway-337-common-pair-midpoint/README.md). At d=9 the difference is signed-unit 018: a neutral field with a double, shifted by its signed station, would have absolute charge one and cost at most 18+23−28=13, below the short-shell floor 21. At an exterior site of any signed-unit line with d sites on each shore, 5h≤2d: the sum of positive-shore neighbor counts over the site's neighbors is 2d−h by A²=12I−A+2J, and its h negative-shore neighbors each see at least four positives. In particular h≤3 at d=9. For d≥10 just use h≤4. These give s≤22 in ALL cases of distinct realizations. Thus for s≥23 each actual (unoriented switch line, blind positive root q) supports **at most one unordered common-slot 337 pair in the whole graph**, without assuming a basis, common other root, unitness of g, or a missing shell.

At s=22 two realizations must have d=7,8,9 or 10, and h=d−6. In particular S_j,S_k are different and k=|S_j∩S_k|=10−d ranges from three to zero. At d=10 the short difference is also signed unit (a double would leave charge one, cost ≤15<21). For comparison, the same line argument at any smaller s bounds d≤32−s, even if the true second endpoint reflected fields differ.

## Paying a selected repeated radius-22 line without doubling directions

For each (g,q) group of distinct selected/routed comparison pairs, reserve one group invoice, costing at most one per blind root and unoriented line. Choose the orientation of g only for notation and color each selected comparison by whether its central b equals a+g or a−g, with a its assigned baseline. In each nonempty color class connect its members by an arbitrary tree; if both colors occur add exactly one bridge between them. This chooses precisely group-size minus one extra payments, even when one of the two classes is empty. The following estimates actually bound ALL the corresponding within-class or crossing pairs, not just the chosen trees. Different selected members necessarily have different q-slots: a common slot would fix one baseline a and leave at most one of a+g,a−g on the same sphere as a. No sign-doubling of the reserved group invoice is incurred.

### Equal sign

Denote two such members by (a_j,b_j),(a_k,b_k). The field
```
V=−1−b_j−a_k+d_q=−1−b_k−a_j+d_q
```
is well defined for either common sign. It has charge four, value 0 at q and cost 108−2(22+d)=44+2k. Indeed −1−b_j−a_k has charge three, value −3 at q and cost 115−2r(b_j,a_k), and adding d_q changes the cost by −7. On N(q), V=−1_(S_j)−1_(S_k). Its k entries −2 on Z=S_j∩S_k spend all its surplus (||V||²+sum V)/2=k. Therefore every other entry is −1 or zero and Z is precisely its −2 set. Equivalently −1−V is an actual unit charge-five field with exactly k positive sites Z and cost 55+2k. For k=0 use V=−1_H for a true charge-four norm-44 field with |H|=44.

From V,q and an unordered partition of its 8−2k single negatives on N(q) into two (4−k)-sets, obtain the two physical slots by adding Z to both. They determine both global baselines. Subtract each baseline from d_q−1−V to recover the opposite central; the q-assignments of these two centers recover g up to sign. Thus no unordered equal-sign receipt is reused anywhere, including across different original reflected W, switches or sign classes. For k=3 only two possible common neighbors of any two of the three nonadjacent positive sites can be q and the remaining 1+1 partition is unique. At k=2 the two positive sites likewise have at most two common neighbors, and the 2+2 partition has at most three choices. At k=1 at most 14 neighbors of the positive site can be q, with ten 3+3 partitions. At k=0 there are 55 exterior q of H, and its eight neighbors in H must split into independent fours; they contain at least one full matching edge of N(q), hence at most 20 unordered partitions. Thus the combined whole-graph bound on equal-sign extra receipts is
```
P_same = 2U561 + 6U559 + 140U557 + 1100U444.
```
U means true positive-charge physical fields of the stated type, once each; at k=2,3 the five-charge fields are unit with precisely the stated positive points. This is not a count of unqualified folded cosets. The native U444 may be denoted G444 under the positive-charge convention. Actual per-field root/partition counts are an alternative tighter price. These receipts are also distinct rooted actual C-C pairs: the two central fields with q recover the two assigned baselines. An unrooted C-C pair could be used at both different common roots, so do not assume it is unrootedly unique here. Use alternative prices by taking a minimum, not summing the same source pairs twice.

### Opposite sign

Orient so b_j=a_j+g and b_k=a_k−g. Now the *other* diagonal
```
f=b_j−a_k=a_j−b_k
```
is an actual signed-unit neutral field of radius d=7,8,9,10. It is zero at q and has h=d−6 positive and negative neighbors there. On N(q), its positive set is S_j∖S_k and its negative set S_k∖S_j. Given the unoriented f, q and Z, these two signatures yield the actual two slots and hence a_j,a_k. Orient f so that its local positives are attached to the first slot; then b_j=a_k+f and b_k=a_j−f. Reversing the choice only swaps the resulting members. Thus (actual short line, q, Z) identifies the original unordered pair and large unoriented g globally. The crossed true C-B pair is not an originally charged comparison: the crossed baseline was assigned only to its own q-slot, which differs from that of the crossed center. The same-sign low-field inverse must not be used on this branch, because here its two baselines instead have fixed sum.

For a given f,q the unknown common Z has 4−h sites. Each must be chosen from an untouched matching edge of N(q) (neither endpoint may belong to either of the two signed signature sets), with at most one chosen from each such edge. At d=7, the 70 exterior height-one sites fall into 28 for which their sole positive and negative neighbors are mates and 42 for which they are not. Indeed there are 28 adjacent cross pairs of Fano shores (one common neighbor each), and 21 nonadjacent cross pairs (two each), all exterior because the shores are independent and the support bipartite. In the two cases the untouched edges number 6 or 5 and each gives two choices: at most binom(6,3)2³=160 or binom(5,3)2³=80 signatures. Hence at most 7,840 per unoriented Fano. At d=8 only the eight exterior height-two sites of the 016 line work, and at most five untouched edges remain (four signed neighbors occupy at least two), giving binom(5,2)4=40 choices each. At d=9,10 the number of exterior sites with the requisite h is at most 6 and 5 respectively. In detail, for any unit neutral line with d positives and e internal positive edges, the total number of (vertex,unordered pair of positive neighbors) is d(d−1)−e. The negative shore alone contributes at least 6d+8e since its half degrees are 4+internal degree and the two shore edge counts coincide. Hence the exterior sum of binom(h,2) is ≤d(d−7)−9e. For h=3,d=9 this gives six; for h=4,d=10 it gives five. In the first case at most four untouched matching edges offer eight choices for one common site, and in the second Z is empty. In oriented true-shell notation the single combined price is therefore
```
P_opp = 3920N014 + 160N016 + 24N018 + 5N020/2.
```
One may retain the actual per-axis, per-root compatible common-Z counts instead. These alternatives are not independent stocks. The two displayed prices concern disjoint sets of sign cases.

## Explicit main-ledger interface

Let D_s be the sum over actual **unoriented** neutral difference lines of norm 2s (at most two absolute doubles, no larger entries are needed) of the number of their blind roots; one may restrict to genuinely attainable roots. Then in the single basis E_s≤D_s for s=23..28 and E_22≤D_22+P_same+P_opp. Each E_s counts actual selected unordered 337 comparisons, not occurrences in a second basis. Whenever an established complement H bound is smaller than the direct-line budget, use it instead on the same radius, with its already-shared reservations correctly pooled. At all s=22..28 the earlier individual n0 table applies to undecorated D_s per field; for example the all-double caps in radius order are 8,8,7,7,6,6,5. One can substitute such scalars times actual eligible line counts to obtain a coarse linear inequality as well.

In the [untrimmed full-ledger physical slope](2026-12-24-rank38-mixed-neutral-slope-and-47606.md) let M be actual mixed receipts, A the physical 337 bad-slot triangles, and E_[8,21] the selected shorter unanchored comparisons. Unanchored radius seven is already absent. Put
```
V = M + E_[8,21] + sum_(s=22..27) D_s + P_same + P_opp .
```
Thus E_≤27+M≤V, and the existing necessary condition now gives without any palette assumption
```
877270 V + 23492223 N018 + 1398176 N026 + 1754540 A ≥ 41761714828.
```
On the no018/no026 face one has V≥47,606. This explicitly prices medium/long individual-line repeats even when the separate W graphs are single edges. It does **not** yet close rank 38: direct blind-line stocks above norm 42 and the distribution of shorter switches remain numerical gaps.
