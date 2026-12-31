# Unmarked 125 and 127 uniquely recover their Fano pair

Zhang, Yongxian

The following bounds apply to any SRG(99,14,1,2), without a rank restriction. Write m_j for the number of unordered pairs of distinct unoriented Fano axes of absolute product j. Write U125_iso for the number of genuine 125 labels with at least one isolated vertex in their seven positive sites, U127_edge for the number of genuine 127 labels with an isolated edge in their eight positive sites, and N18 for the number of genuine neutral 018 vectors **counting both orientations**. Then
~~~
m1 ≤ U125_iso,                 2m2 ≤ U127_edge + 9N18.
~~~
In particular, m1=0 whenever genuine 125 is absent, even if 121 is present. Without 018, each absolute-two pair pays two different genuine 127 labels. The earlier [marked charge-one transports](../../unpublished-neighbor-sieve/shared-norm-18/rank36-four-fano-palette-cut.md) gave bounds with multiplicities 7 and 8 (and 45N18 for the nonunit alternative). Here the translated label recovers the single-site mark as well as its parents. These are physical counts, not mean extension counts.

**Sign facts.** Two distinct Fano lines have nonzero absolute product in {1,2,4}; see [orthogonal exclusion](../2026-12-24-no-orthogonal-fano/README.md). At absolute product one, the two supports meet at exactly one site, by the [rank-free angle-one theorem](../2026-12-21-fano-angle-one-026-price/README.md). At absolute product two or four a positively aligned difference of norm 24 or 20 is unit (translation at a double would give charge-one cost at most 19). Thus a pair sharing one opposite-sign site has product at most −1; if it shares two such sites, the product is at most −2. These upper bounds include oppositely oriented copies of the same Fano line.

**The maps.** At absolute product one orient for positive product and choose the unique common site q negative. Write s=f+g and Y=s+d_q with d_q=3e_q−Ae_q. Then s²=30 and Y²=30+23−28=25. The site q becomes positive; the other six positives are the three positive roots in each arm not adjacent to q. No other site can be positive. The label is unit: there are no other doubles in s, and every negative site of either arm is nonadjacent to q by that same arm's shore independence. The six remaining positives avoid q, which is isolated in the positive shore.

At absolute product two there is exactly one common positive p and one common negative q, no sign conflicts. Both simultaneous sign choices are taken. For s=f+g, Y=s+d_q, the same calculation gives Y²=32+23−28=27 and Y(q)=1. If p~q, then Y is unit; p and q are the endpoints of an isolated positive edge: any other positive is a positive root of at least one original arm, so avoids p by shore independence, and must avoid q to remain positive. If p is not adjacent to q, the sole double is +2 at p. Here H=Y−d_p is a true 018 vector: its norm is 27+23−2·(7·2+2)=18, and a double is impossible by the charge-one minimum. Also H(p)=−1, so there are at most nine choices of p for each oriented H, each determining Y=H+d_p. These maps use no absence of 121, 226, or any other type.

**A single inverse for both angles.** Fix Y of the indicated cost. Suppose it was obtained from two different marked positives q,r (ordinary +1 sites of Y) and let s=Y−d_q, t=Y−d_r. Put j=1 or 2 according to cost. On charge one d_i·Y=7Y_i+2; also d_q·d_r=2−7[q~r]. Consequently
~~~
s·t = Y²−16−7[q~r]:
       9 or 2  for cost 25,       11 or 4  for cost 27.
~~~
In particular s·t is positive and at most 11. If the parent pairs share both Fano lines then t=±s, since the two alignments of a pair with positive product differ by simultaneous sign reversal; this has absolute product 28+2j. If just one line is shared write s=f+g, t=εf+h, with f·g=(εf)·h=j. Then s·t=ε(14+2j)+g·h and |s·t|≥14+2j−4≥12. The four parent lines must therefore be distinct.

Both parents of s are negative at q and both parents of t are negative at r. If q~r then s(r)=t(q)=2. Every cross pair of parents disagrees at both q and r, so s·t≤−8. If q and r are nonadjacent then s(r)=t(q)=1. One parent of s is positive at r and one parent of t is positive at q. Their mutual product is at most −2; both cross products that use just one of these selected parents are at most −1, and the remaining product is at most four. Their sum is at most zero. Both alternatives contradict the positive computed product, so the mark is unique.

Once q is known, the two parents of s are recovered as the only Fano lines of absolute product 14+j with s: any other line has absolute product at most eight. Their sign choices are recovered by positive inner product. Thus the maps are injective on their specified alignments, for unit targets and the nonunit 127 targets alike. At angle two the two choices from one unoriented pair have different marked sites and therefore different targets, proving the stated factor two.

**Replay:** `python3 -IBu verify.py` audits the ordinary-root occupancies, arithmetic of the translations, all shared-line products, and the two cross-product maxima. It uses no optimizer.
