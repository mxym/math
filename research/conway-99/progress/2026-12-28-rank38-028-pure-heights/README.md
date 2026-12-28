# Pure-red 028 differences: numerical height shells and the extreme four-edge shape

Zhang, Yongxian

Let two ordinary 016s f,g have just the two common positives p,q and no other overlaps. Their difference is a true unit neutral 028; e denotes its number of edges on one shore (the same on both). The conclusions below are physical: no rank or absence of 230 is imposed. Write Fp,Gp for the six unshared positive sites of each parent and Fm,Gm for their eight negatives.

**1. Joint height identity.** For every site x set h_f(x)=|N(x)∩f^+|, and likewise h_g. On f^+,f^- these are respectively 0,4. On the 83 other sites h_f is also the negative height. It is 0,1 or 2 by the deficient C8 deck: a high site must use a deficient pair in each shore; three simultaneous positive neighbors would require three pairwise deficient positions, but those pairs form an 8-cycle. Of the 28 positive pairs eight are deficient, each having a unique extra common neighbor outside the core, distinct because height is at most two. Thus eight H sites have height 2. Since the outside receives 8(14−4)=80 positive incidences in total, it contains 64 sites of height 1 and 11 of height 0 (Z). Each fixed core positive sees exactly two of these H sites because it belongs to two deficient pairs.

There are 30 sites in the two cores together and 69 outside. On g^-, the sum of f-positive heights is 8+e: the incidences from p,q account for eight and the private-positive to negative cross edges number e. On g's private positives the corresponding sum is e. Hence on the 69 sites, Σh_f=72−2e, and the same for g. Also
```
Σ_all h_f h_g = (1_f+)^T A² 1_g+ = 12·2−e+2·8²=152−e.
```
Here A²=12I−A+2J, and only Fp×Gp edges enter the mixed term. On each negative core one factor is 4 and the other sums to 8+e, while the positive cores make zero contribution. Thus Σ_out h_f h_g=88−9e. Calling the outside 0,2 heights Z,H gives
```
ZZ+HH−ZH−HZ = Σ_out(h_f−1)(h_g−1) = 13−5e.
```
For e=0, the other core already uses seven Z sites (its six private positives and the unique negative blind to p,q) and one H (the unique negative seeing both p,q). Outside there remain only four Z and seven H for each source. Thus 13<=ZZ+HH<=4+7, impossible.

**2. Why e<=4.** Write P,N for the two 14-shores of W=f−g. For a support site d denotes its same-shore degree; it has 4+d neighbors on the opposite shore by the −4 equation. Counting P×N edges gives e(P)=e(N)=e. At a site outside W the two heights agree; call the common height h. There are 71 such sites, including p,q. Double count edges and pairs to get
```
Σ_out h = 14²−2e−(56+2e)=140−4e,
Σ_out binom(h,2) = 2 binom(14,2)−e−Σ_P binom(d,2)−Σ_N binom(4+d,2)
                 = 98−9e−Σ_{P∪N} binom(d,2).
```
Consequently Σ_out (h−1)(h−2)/2=29−5e−Σ_support binom(d,2). The summands are nonnegative even for h=0. The two roots both have h=4, costing 3 apiece. Therefore 29−5e>=6 and e<=4. Together with [the exact one-edge exclusion](../2026-12-28-rank38-028-pure1/), this leaves e=2,3,4.

**3. An extra restriction at e=4.** Each core's negative shore has one common p,q cap, six singly adjacent negatives, and one blind negative. Write m_g for the number of edges from Fp to this g-blind. The cap can take no extra contact (it already has f-height two); each singly adjacent negative takes at most one extra. Exactly e−m_g of those six therefore become high for f. They consume e−m_g high slots on the single-root parts of N(p),N(q), while the other core's common cap consumes a slot at BOTH p,q. Since f gives p,q two high neighbors each, this forces e−m_g<=2. Similarly e−m_f<=2. Each m is at most 2. In particular e=4 forces m_f=m_g=2, hence the two blind negatives each have same-shore degree two in W. No f- or g-high site among the outer 69 can neighbor either root.

Let a,b be the numbers of Fp and Gp vertices of private-positive cross degree two. These are also their same-shore degrees in W by balance. No other negative in W can have same-shore degree two except the two blind negatives, since all other negatives are already incident to a positive root. Hence the binomial same-shore cost from section 2 is 2+a+b. After the two roots the remaining height budget is `1−a−b`, so a+b<=1. For an outer vertex let u record whether it sees a root (never both); its W-height equals h_f+h_g−u. At a simultaneous H,H site u is zero by the root-high saturation just proved, so h=4 and the cost 3 is too large. Thus HH=0. The exact remaining budget reads
```
ZZ + HL + LH = 1−a−b
```
on those 69 sites, because an H cannot see p or q, and LL sites with u=0 or 1 have cost zero. All fields are counted once per actual station; this is a restriction on the e=4 shape, not an exclusion.

Reproduce: `python3 -IB heights.py`. The replay checks both incidence orientations of the ordinary 016 and the all-e integer balances and extremal corner formulas. It does not assume any realization.

