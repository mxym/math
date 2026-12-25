# The five-bad twelve cannot switch a bad source; actual 020/024 receipts at both high-bad endpoints

Zhang, Yongxian

Throughout binary rank 38, let (t,z) denote a family of t distinct pairwise-long genuine 337s on the same physical positive nonedge P, exactly z with a zero common neighbor of P. In a (12,5) family one cannot replace a bad source by any different bad while keeping all eleven others fixed and the family long. This disallows both same- and opposite-missing-hat swaps, not arbitrary good-source swaps. Also **both (12,5) and (8,6) require genuine 024**. In particular without 024 one has t+4z≤31 in all four rank-38 marker entries (and of course no bads at all when no marked 026 exists).

## Two physical neutral differences

From the [real weighted-frame result](https://github.com/mxym/math/commit/c43dcdfddf0d7ea991f9714b3a390c99e7506e9f), label the common neighbors h (missed by three bads) and j (missed by two). With S the whole sum and T the five-bad sum, Z=S+T−8D_P−3D_h−2D_j+3·1 is a genuine non-native 339. It is +1 on both P, −1 on h, zero on j and has just one positive v outside the square. Its scalar product with either bad b_i missing j is 26, or 28 if b_i was doubled on the unique size-two line in the formal 17-frame. At most one of those two bads is on that line. Thus

    F_i=Z−b_i,       F_i²=24 or 20,    Z·F_i=13 or 11.

Both F_i are nonzero integral neutral and **signed-unit** (at a double, shifting a station would give charge ±1 of squared norm at most 24+23−28<21). They are zero on the whole square. At v both are +1: no bad can be negative there as that would give +2 in F_i. At an exterior site Z-negative each F_i is zero or negative, while at a Z-zero site it is zero or positive. Hence their supports have no opposite-sign overlap. Their difference is b_2−b_1 of square 38 (the five bads are all on distinct axes), so their product is 5 for two 024s or 3 for a 020 and a 024. Their genuine unoriented lines are distinct in both cases.

If K12 counts distinct physical roots carrying a (12,5), let J13 count actual compatible ordered (oriented 339, oriented genuine 024) pairs at product 13 and J11 analogous (339,020) at 11. Then K12≤J13 and 2K12≤J13+J11: each compatible pair gives b=Z−F and thus P, with no cross-root reuse. If 020 is absent each chosen family pays two 024 pairs at 13. The previous 026 angle ledger applies simultaneously but cannot be added as an independent short-pair demand.

There is direct original 026 payment even without charging the 339s. Write G_k=b_k−D_P−D_(missing hat) for the actual marked negative-P3 026 of each bad. For F_i of square 24, its product with its own G_i is −11, with the other j-bad's G it is 8 or 10, and with each of the three h-bad G it is 1 or 3. Indeed F_i vanishes throughout the square, and the five bads are mutually of scalar product 18. In particular K12 is at most the total of compatible directed genuine (024,marked 026) pairs at −11; a marked 026 fixes P. In the (8,6) family the two true 024s of the [six-bad extension theorem](https://github.com/mxym/math/commit/8c26005efcce9df6ed6a2c1a782ce67d86c9e8f1) instead each have product 3 with its matched bad's actual 026 and 5 with each of the five others. To see this, F_g=X+g−D_P−D_H, with X·b=11, D_(P+H)·b=31, g·b=16 or 18, and F_g negative at both H, zero on P. Thus 2K86≤J3 and 10K86≤J5 for those actual (024,026) angular stocks, again choosing only one family per root.

## Why there is no bad–bad switch

Suppose two (12,5) families share eleven sources and exchange b for b'. Put δ=b'−b. All exterior δ entries are 0 or ±1; there are exactly r positive δ entries, where r is the actual exchange radius, at least seven since a nonzero integral neutral field has square at least fourteen. P contributes none. If the missing hat does not change then Z'−Z=2δ. Each positive δ entry would require Z'=+1, Z=−1, but at most one exterior Z'-positive and no changed square sites exist.

Otherwise the hats have to exchange their majority/minority roles: changing a minority-hat bad to the majority hat would leave four mutually long bads missing the same hat. Take b missing h, b' missing j; h initially has three misses. Then exactly

    Z'−Z = 2δ + D_h−D_j.

Away from the square, the last term is −1 on neighbors of h, +1 on neighbors of j and zero elsewhere; these neighbor sets there are disjoint. Hence there is no negative δ on the exterior neighbors of h (that would give −3 between two signed units) and no positive δ on the exterior neighbors of j. On the former set b is negative eight times and b' four times, by the 337 row at h and its two positive roots. There are exactly four positive δ there. On the latter there are none; on the square only j is positive in δ. On all other sites a positive δ requires the unique exterior positive in Z'. Hence r≤4+1+1=6, impossible. In a collection of twelve mutually cross-long singleton/pair groups attaining z=5 by selecting a bad wherever possible, **no** group can have two bad endpoints.

## Extra physical cost at the eight-source endpoint

In the [eight-source inverse](https://github.com/mxym/math/commit/b87a726a3fc8aec53b5f62eb712495c8f3557849), consider a genuine oriented cost-50 charge-four field with exactly two negative doubles on H, one positive s and single negatives elsewhere. (The three-double/no-positive alternative is separate.) Its field equation is AZ=−4Z−8·1. The positive s cannot neighbor both H: their only two common neighbors are the Z-zero roots P. Nor can it miss both. In that case each double has neighbor sum zero, so **all** its neighbors are zeros. The positive has neighbor sum −12, so it has exactly two zero neighbors. Its two common neighbors with each of the nonadjacent doubles must therefore be these same two zeros, both in P. This would make s a common neighbor of P, although only H are common. Consequently s sees exactly one double; that double sees s and one single negative, and the other double sees only zeros.

From the [rank-38 chart](https://github.com/mxym/math/commit/9b4ca104df1882930b1df362ccd0730d7e6147c3), without true 024 both (8,6) and (12,5) are impossible. Thus t+4z≤31, rather than 32. In whole-graph notation this is N+4Nbb≥B+4H26−128898 without true 024. Neither the unrestricted (8,6) nor (12,5) family is ruled out by this note.

Run `python3 -I -B verify.py` for the two-neutral-field Gram, both marked contact sets, both hat switches and the root population cap.
