# An unmarked twelve-point set determines every opposite-double neutral 030

Zhang, Yongxian

Let V be an oriented integral neutral −4 eigenfield of squared norm 30 on a possible SRG(99,14,1,2), with exactly one +2 at p, one −2 at q, and otherwise entries in {0,1,−1}. Its positive and negative supports S,N each have twelve points (one double and eleven singles). **The positive support S alone determines the entire oriented field**, including p and q, at any rank and for any palette. No order on S, marked root, distinguished edge, or sign choice within it is supplied.

Consequently the exact image of this field family in the twelve-point subsets has size
```
           64D + 2E,
```
where D counts physical unoriented genuine 016 axes and E is the total number of positive edges in genuine positive-charge 125 fields. The two terms are disjoint even as *unmarked positive sets*. This complements the [thirteen-point positive support theorem](https://github.com/mxym/math/commit/e79e2730035f4f1a813c212ff84a02ea85f22469) for the one-positive-double case. For example, if A counts genuine 125s, their seven positive sites yield 7A distinct supporting sets (2E twelve-sets and 7A−2E thirteen-sets) in this combined indexing. The additional 64D twelve-sets do not belong to that 125-origin list. This gives an injection and an exact image count, not a small enough capacity upper bound or nonexistence proof.

### Identify both kinds of fields

Put d_i=(3I−A_graph)e_i. Its squared norm is 23, and d_p·V=7V(p)=14. Hence Y=d_p−V is a charge-one norm-25 field, with Y(p)=1. We use the [rank-free raw-125 classification](https://github.com/mxym/math/commit/5776ab696ed958620e134879661f6183705f09d6): no such field has a negative double, and its only nongenuine possibility is d_z+f with a unique positive double at z and an oriented genuine 016 f negative at z.

If p~q then Y(q)=1 and there is no positive double anywhere, so Y is genuine and p,q are its positive matching edge. Conversely any choice of one endpoint p of any genuine 125 positive edge pq gives precisely such V. The matching property makes p isolated inside S: the eleven other elements of S are exactly its negative sites missing p. There are seven negative neighbors of q in Y, exactly one also adjacent to p (the negative triangle cap); hence q sees p and six others in S. From the eigenfield relation below q has no neighbors inside N. There are exactly 2E such oriented fields, since the +2 and input Y are recovered from V.

If p is not adjacent to q, then Y(q)=2, so Y=d_q+f with f(p)=1 and f(q)=−1. Conversely any such nonneighbor opposite pair of a genuine 016 gives V=d_p−d_q−f. Its squared norm is 42+16−28=30. The two 016 shores are independent and their crossing graph is 4-regular ([physical deck](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701)); hence no unwanted double occurs outside p,q. Also p has no neighbor in S: at a neighbor exclusive to p the value of V is −1−f≤0, and at a common neighbor a positive value would require f negative at a neighbor of the negative point q. The sign-reversed reasoning isolates q inside N. Conversely p,q,V recover f uniquely. For each physical unoriented axis there are two orientations, eight positive endpoints and four nonneighbor negative choices, giving 64.

### Actual twelve-set budgets

Let epsilon=[p~q] and t(x)=|N_graph(x)∩S|. Since V=1_S+e_p−1_N−e_q, the number of neighbors of x in N is
```
 t(x)+[x~p]−[x~q]+4V(x).
```
In both cases p is isolated inside S and q inside N, so t(q)=8−epsilon. (For the adjacent case the directly counted value seven in the preceding paragraph gives the claimed isolation through this same identity.) Write j for the internal edges of S and w=sum_{x∈S} binom(t(x),2). For an ordinary negative site t≥3; equality forces x~p and x not adjacent to q.

The following is an integer identity, with the negative double *removed* and binom(r,2)=r(r−1)/2 also for negative r:
```
 sum_{x∈N minus {q}} binom(t(x)−4,2) +
 sum_{x outside S union N} binom(t(x)−1,2) = 21−5j−w = R.
```
Indeed sum t=168, sum binom(t,2)=2 binom(12,2)−j=132−j, and the N-neighbor formula summed on S gives sum_N t=44+epsilon+2j. The unmarked complement has size 75. Subtract the known q-term binom(4−epsilon,2)=6−3epsilon. Every remaining summand is nonnegative, so 0≤R≤21 and j≤4.

### Compare two fields on exactly the same S

Use primes on the second field, k=|N minus N'|=|N' minus N|, dp=[p≠p'], dq=[q≠q']. Two different vertices both seeing at least seven members of S have at least two mutual neighbors inside S. If either sees eight, there would be at least three. Thus different q,q' necessarily both see exactly seven, are nonadjacent, and come from the adjacent-pole case.

We first show q always lies in N' and q' in N. For distinct q,q', suppose e.g. q' is unmarked in V. Its seven non-S neighbors would all lie in N, by the displayed N-neighbor formula and q not adjacent to q'. They all miss N' since q' is isolated in N'. Hence k≥7. Let delta be the number of negative doubles absent from the other negative support (one or two under this supposition). In the other field each double costs 15 if unmarked and 3 if an ordinary negative. The 2k−delta remaining support switches are ordinary negative versus unmarked. Each has t≥3 and combined cost at least two. Thus the two budgets give 2R≥6+12delta+2(2k−delta)≥44, impossible. This proves the assertion, including the symmetric case.

It follows that H=V−V' is a **signed-unit** neutral field. If it is nonzero it has u=k+dp+dq points per shore. Exactly 2dp lie on S, the exchanged positive doubles; they have t=0. Outside S there are 2k ordinary switching sites and, when dq=1, also q,q' with t=7. Let x count among the ordinary switches those with t=3. Such a switch costs at least two across the two variances and every other switch costs at least three. Hence
```
 6k−x+6dq ≤ 2R,        sum_{v in supp(H)} t(v) ≥ 8k−x+14dq.
```
In particular 4k+6dq≤42, k≤10 and u≤11.

To control the opposite direction, the two H shores have equal numbers e of internal edges. A shore point of internal degree d has 4+d neighbors on the opposite shore. Each exterior point has equal height m (number of neighbors in each shore), with exact budget
```
 sum_outside binom(m,2)=u(u−7)−9e−sum_{v in supp(H)} binom(d(v),2).
```
Count common-neighbor pairs from one shore: there are 2 binom(u,2)−e overall; the same shore uses sum binom(d,2) and the other sum binom(4+d,2). Thus u≥7. The identity makes no assumption about H's norm shell or its realizability.

Here are the complete finite inequalities used by the small integer checker. Write F(s,J) for the maximum of sum m_i over s nonnegative integers with sum binom(m_i,2)≤J; compute by the elementary finite recurrence removing one site. If dp=1 take a,b to be the same-shore H-degrees of p,p', bounded by e, and J=u(u−7)−9e−binom(a,2)−binom(b,2). The t=3 switches of a given sign are on opposite H-neighbors of the corresponding p or p'; when dq=1 its own q already takes one such neighbor. Double-count incidences of S against supp(H):
```
 x ≤ 8+a+b−2dq,    sum_H t ≤ 8+2a+2b+2F(10,J).
```
If dp=0, the common p is an exterior H-site of height m, so
```
 x ≤ 2m−2dq,       sum_H t ≤ 2m+2F(11,u(u−7)−9e−binom(m,2)).
```
Also 0≤x≤2k. Dropping w only weakens the budget.

For j=1,2,3,4 these integer inequalities already have no solution. For j=0 their only solution has u=9, dp=1, dq=0, k=8, e=a=b=0, x=8 and total contact exactly 56. This arithmetic does not assume an absent 018: one must still exclude the actual equality geometry. In it S is independent, and the ten S-sites outside H have total height 24 and need at least 18 units of binom(m,2) (the balanced split is six 2s and four 3s). This exhausts the entire H-exterior budget u(u−7)=18. Thus every H-exterior point of height ≥2 is inside S. But p lies on an independent H-shore and has no neighbors in S. Each of the eight other sites on its H-shore must have two common neighbors with p, none exterior to H (an exterior witness would be a height-two-or-higher neighbor of p). Its four opposite-shore neighbors inside H can supply only 4(4−1)=12 such incidences, strictly fewer than 16. The last case is impossible. Therefore H=0, as required.

Run `python3 -IB verify.py` (standard library only) for the exact terminal enumeration, budget constants and equality arithmetic.