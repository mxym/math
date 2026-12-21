# Exact physical variance and high-exchange same-line transfers

Zhang, Yongxian

Assume no unit026, so each genuine 337 on a fixed positive pair p,q has both common neighbors negative, eight negatives on each twelve-site private deck, and seventeen far negatives. Fix several actual distinct fields whose rank-38 native line is the same. Their corrected native norm is five; after choosing an orientation of the line, mark each actual native vector by its sign. Write r_ij for the negative exchange. Same-sign pairs have r in {7,14,21}; opposite pairs have r in {10,17,24}. These follow from 26−r modulo seven and 7≤r≤25. The distance-seven graph of the entire physical fiber is [a matching unconditionally](2026-12-21-337-global-extreme-cocliques.md), and no121 removes all its edges. No020 removes exchange ten.

## A balanced-integer variance constraint

For m fields with sign counts a,b (a+b=m), write
```
L = Σ_ij (rmax_ij−r_ij)/7,
rmax_ij = 21 on equal signs, 24 on opposite signs.
```
This is a nonnegative integer and is zero exactly when every exchange attains its maximum allowed by its sign class. As the real dot product of two genuine 337s on p,q is 37−r,
```
||Σ_i b_i||² = 16m²+21m−6ab+14L.
```
For n slots of integer coordinate values and fixed sum s, put q_n(s)=nq²+t(2q+1) where s=nq+t, 0≤t<n. This is the exact minimum squared norm, by replacing any pair of values differing by at least two by a closer pair with the same sum. The p,q and both common negatives contribute 4m². The two twelve-deck and seventy-one far membership vectors have respective sums 8m,8m,17m. Consequently
```
16m²+21m−6ab+14L ≥ 4m²+2q_12(8m)+q_71(17m).
```
This works for every subfamily on the line. In particular:
* At m=5, the right-hand side is 485. If both signs occur, ab≥4 and the left-hand side at L=0 is at most 481. Thus no mixed-sign five-set with all exchanges maximal exists.
* At m=7, the right-hand side is 939. With one sign and L=0 the left-hand side is 931. Thus no same-sign seven-set with all exchanges 21 exists.
* Under no121 and no020, L counts exactly the pairs at exchange 14 or 17 rather than the maximum of their respective sign class. Without no121, the extra units of penalty from r7 are supported on a matching. This bounds the density of lower exchanges, not the cardinality of an arbitrary same-line family.

## The top mixed triple

For three fields on p,q let X=d_p+d_q, where d_x=(3I−A)e_x, and w=X−1−Σ b_i. It has charge two and squared norm 172−2Σr_ij. Assume the exchanges are (21,24,24). Then w has norm 34. With k the number of old negative selections at a site, w is −1 at p,q, zero at the two common negatives, k−2 on the private decks, and k−1 far away. Thus its only possible doubles are −2 on a private site missed by all, or +2 on a common far negative of all three. Each r24 pair has total near misses plus far overlaps [exactly one](2026-12-21-high-exchange-midpoint-union.md). There is therefore at most one exceptional double, of either sign.

A private double x is impossible: adding d_x produces charge three norm37 and leaves a negative double at the positive-pair endpoint adjacent to x (there w was −1). A charge-three norm37 field with such a −2 at p is impossible: adding d_p would have charge four norm 44 and value +1 at p, whereas norm44 with total sum −44 is entirely negative units and zeros.

A far double z gives a charge-one norm21 field w−d_z. It is genuinely unit: the standard station flip subtracting d_y at any +2 would give neutral norm 12, and adding it at any −2 would give charge-two norm20 (larger entries only weaken those lower bounds). Thus it is a true 121. In particular under no121 the top triple consists of a clean unit234 output w, with original p,q negative. No private site is missed by all three and no far site is negative in all three. This excludes the top mixed triple if there is also no unit234, not in general.

## Four maximal fields on one line

For four fields on a line with two of each sign, suppose all six exchanges are maximal in their sign classes (within signs 21; across signs 24). Under no121 all four triples are the clean mixed triples above. Hence each private site belongs to at least two old negative shores (otherwise some triple would miss it), and each far site to at most two (otherwise some triple would contain it). The field
```
u = 2X−1−Σ_{i=1}^4 b_i
```
has charge one and norm 23 from Σr_ij=138. Its coordinates are +1 at p,q, −1 at the common negatives, k−3 on the private decks and k−1 far away. It is therefore a genuine unit123. Its native residue is zero, since the four residuals sum to zero and the site and constant translates contribute no native residue. In any unit123 the positive graph has at most one edge: its 17 negatives account for 21+4e+Σ_N binom(d_N,2) positive-pair witnesses against an ambient 30−e, where e is the positive edge count. Consequently at most one private site is common negative to all four original marks (precisely such sites are positive U contacts of p or q).

Continue to assume no unit 121. For four maximal fields with sign multiplicities 1+3, the same fold has charge one and norm 29 (Σr_ij=135). A private −2 is possible only on a site selected by the unique-sign field and no other; a far +2 is possible only on a site selected by all three majority-sign fields and not the other. Larger entries are excluded by the clean mixed triples. The former double gives a genuine unit228 by adding its station vector (charge two, norm28); the latter gives a genuine unit020 by subtracting its station vector (neutral, norm20). These two short output shells are signed-unit by the standard station lower-bound test. If no020 and no228, this 1+3 fold is a real unit129, without an asserted exclusion of that field type.
