# No Fano transverse axis for a reciprocal-isolated one-cap pair

Zhang, Yongxian

In an actual SRG(99,14,1,2), two genuine 226s in the [reciprocal-bad bank](https://github.com/mxym/math/commit/6ee3c673d32806768deaeb8af6a636066824087b) cannot have half-distance 14. This is a graph-theoretic exclusion at **all ranks and palettes**. In particular the one missing shell in the [one-sided original-221 invoice](https://github.com/mxym/math/commit/aefc93088a629583df1c17bab0af6e0f1ce1a596) contributes exactly zero by geometry, not because that atlas row was absent. It does not eliminate the other costs.

Let b,c have common positive p, common zero cap z and remaining positives q,t, each an isolated negative of the other mother. Write d for the mate of p in the seven-edge link of z (the partner in the actual triangle zp), and d_v=(3I−Adj)e_v for the station vector. The three other vertices p,q,t belong to distinct near mate cells and so are pairwise nonadjacent. The microscopic unit transfer
~~~
U=b−c−d_q+d_t
~~~
has squared norm 2s−14. Suppose s=14. Then U is a signed Fano with seven positive sites A and seven negative sites B. On the two roots q,t it is respectively −1,+1. The Fano shores are independent and 4-regular towards one another, with every pair on the same shore having both graph common neighbors in the other shore. An exterior site either sees one in each shore (bright, O) or sees neither (blind, D); the blind set is independent. For the latter fact without any lattice assumption: for each blind site d the A-shore uses exactly 2·7 length-two paths from d; all 14 first neighbors of d are exterior, each sees at most one A, so every neighbor of d is bright.

**What b sees on the two shores.** The four neighbors of q in A are not neighbors of t (same shore as t) and are all zero in b: on the exclusive q neighborhood, c=0 by the isolation of q, and U=b+1. The positive-shore vertex t is b-negative. The remaining two A vertices are outside both neighborhoods, not either root, and U=+1 there forces b=0,c=−1 since neither is p (at p, U=0). Thus the sum of b on A is −1. On B, q is b-positive. The four B-neighbors of t are zero in b because t is isolated negative in b. The remaining two B vertices are outside both neighborhoods and b=−1,c=0. Hence the sum of b on B is also −1.

Adding (Adj+4I)b=−4·1 over A gives
~~~
4 sum_B b + sum_O b = −28−4 sum_A b = −24.
~~~
Consequently sum_O b=−20. The entire sum of b is −22, so sum_D b=0.

**Why the signed sum is nevertheless negative.** In the actual 39-site triangle frame for z,p,d, N(d) consists of z,p and the twelve C_i with near parents (d,A_i). Only C_q is negative there in b and only C_t in c (here subscripts name their near sites); all other C tips are zero. C_q is adjacent to q and not t and C_t conversely; their two nonzero differences cancel exactly on subtracting d_q and adding d_t. At z the two station terms cancel and both mothers vanish; at p the two original positives cancel and neither q nor t is adjacent. Thus U vanishes on all N(d) and at d itself; in particular d is blind. But d is a common negative of the two original mothers. Its neighbor p is not blind by blind independence; q∈B is not blind either. As p,q are b's only positive sites we get sum_D b≤−1, a contradiction.

The same calculation gives a necessary signed moment identity for other short **independent-shore** U without assuming they are Fano. Write k=s−7 for its shore size, i(v) for the common number of neighbors on each shore of an exterior vertex, and h=i(p). Independence forces four opposite-shore neighbors at each support site. The above proof gives sum_A b=−1, sum_B b=6−k, and the signed external height moment sum_ext i(v)b(v)=−20. Let R be the 20−k common negatives and w the other common neighbor of q,t besides z. All R lie outside the support of U: none is a neighbor of q or t since the opposed root is isolated there. The other eight exterior b-negatives are precisely its negatives in N(q). The ten exterior neighbors of q have total height 14+2(k−1)−4·4=2k−4, by summing graph squared adjacency from q to its own shore and removing the paths through its four opposite-shore neighbors. Of them z,w are zero in b (they also see t, its isolated negative); the other eight are b-negative. Hence
~~~
sum_{v in R} i(v) = 24−2k+h+i(z)+i(w).
~~~
This formula is conditional on the unit transfer having independent shores; it does not assert a universal height cutoff outside the Fano case. In the Fano case d is the common negative of height zero whereas the external signed conservation above is impossible.

Run `python3 -IB verify.py` to check the shore totals, Fano blind-neighbor and normalization counts, the complete vertex sources of the transferred signs including the d wing, and the independent-shore height moment. No finite-candidate exhaustion or floating infeasibility is needed.
