# Shared-second-positive long pairs: two low one-charge inverses

Zhang, Yongxian

No rank or missing-shell assumptions. Let b,b′ be two different true 337 occupants in the same slot (p,Q) in different distance-≤19 components. In this statement their other positive vertex q is the **same**. Write r=||b−b′||²/2. This is exactly the triple-negative outer-coordinate case of the ticket F=d_p−1−b−b′, not the general case of distinct second positive sites.

By the slot outer-contact theorem a202bf37, q meets no vertex of Q. Its two common neighbors with p are therefore negative in both fields. As a quick independent proof: X=D_Q+2d_p−b−b′ is neutral, X²=76−2r, X(q)=−2−|Q∩N(q)|. Any hit would give (X+d_q)²≤17 at charge one. Write M for Q's four mates and T for the other six vertices of N(p).

The four zero sets in N(q) for b and b′ avoid the two common hats. Write δ for their intersection size (two sets of four). The numbers of common negatives in N(p) and in N(q) outside N(p) are 10 and 4+δ. Globally there are 35−r shared negatives, so at distance ≥20 the only possibilities are r=21,δ=0 and r=20,δ=0,1. No marked pair occurs at both common positive roots at either of these distances, since their zero sets at q differ.

Consider the two integral fields
```
  J=b+b′−d_p−d_q            (charge 4, cost 94−2r),
  f=d_p+D_Q−J=X+d_q         (charge 1, cost 71−2r).
```
We have J(p)=J(q)=−1. At p, its four positive neighbors are Q; the two common hats are zero and the other eight neighbors are −1. In N(q) outside N(p) it is +1 on the δ common zeros, −1 on the 4+δ common negatives, zero otherwise. Outside both closed stars J is the sum of two nonpositive units and has exactly 21−r−δ negative doubles, the remaining sites zero or −1. In particular at distance 21 its only positive sites are Q and there is no double. At distance 20 there is either one extra positive and no double (δ=1), or one negative double and no extra positive (δ=0).

At p the field f is zero; its four positive neighbors are precisely Q. With Q and p fixed, the local values of X (positive Q, negative M, other zero) are fixed. N(p) has exactly two sites where f is one less than X, namely the two parents of q. The other common neighbor of those sites, excluding p, uniquely recovers q. Now X and F are recovered, which fixes the selected component pair, in fact the physical pair at these distances by the rectangle inverse. Thus a fixed physical (f,p) pays at most once, including across different slots. At every site y outside N[p],
```
 f(y)=−|N(y)∩Q|−J(y).
```

**An integral height cost.** If β is the number of the two common hats in M, their decrements give total negative mass 6 in N(p) with precisely β doubles. For m=total positive mass of f, (A²f_+)(p)=2m−4. A near negative site of mass j contributes at least 4j−2, so m≥8+β. Counting the excess absolute squared mass at those negative doubles gives 71−2r≥27+4β. Thus β=0 at r=21 and β≤1 at r=20.

**Distance 21.** Since all far J sites are nonpositive units there is no positive double in f. A negative double can only be at a far two-Q-parent site y, and then J(y)=0. No triple is possible. At cost 29, m≥8 leaves at most one such double. If there is one, g=f+d_y is a genuine 228 (charge 2, cost 28). The unit claim follows directly: at a positive double subtract its station to get charge-one cost at most 15; at a negative double adding its station yields charge-three cost at most 31. All three positives of g are y and the other two Q points not adjacent to y. They are independent. For a fixed g choose y (≤3) and choose p among the common neighbors of the remaining two (≤2). This reconstructs f,p and the source. Otherwise f is a genuine 129 with a height-four zero p.

**Distance 20.** A positive double of f can only be the far double y of J, with y meeting no Q, so is unique. Then k=f−d_y is a true 022: at any neutral double a suitable station shift would have charge of magnitude one and norm at most 17. Its root p is still zero and sees at least the four positive Q. Any zero of a neutral unit field with m positives and local height h has 2m−h two-walks into the positives; its h near negatives consume at least 4h, so h≤4 for m=11. The height-four zero in a genuine 022 is unique by the all-rank four-opposite-star theorem (2026-12-24-unrestricted-slot-low-complement-transfer.md, final section, which does not assume a mate pattern). The pivot y is one of the seven negatives outside the unique root's closed star, so there are at most seven tickets per directed 022. This charge can take priority if both signs of doubles occur.

If a negative double y occurs instead, g=f+d_y is true 230 (charge 2, cost 30); a positive double would subtract to a charge-one cost at most 17, and a negative double would add to cost at most 33 and have a positive value at the pivot in that charge-three floor. Larger heights likewise fail. The same argument excludes any negative triple in f (its station shift would have charge-two cost at most 16), so this covers all remaining nonunits. Now y is a positive of g. Regardless of whether y is near or far, p still sees at least two of the other three positives: at worst a far y consumes its two Q parents; a near y is a member of M and consumes only its mate. Given g and y, sum the common-neighbor counts of pairs from the other three positives. This pays every possible p and is ≤6 minus the edge count among those three. With g,p,y, the inverse is again fixed. Summing over the four choices of y gives at most 24−2e(P_g) physical marks per true 230. If necessary select one negative double per input to obtain this upper bound. With no double, f is true 131 and p is a height-four zero.

**Unit height-four budget and result.** For a true charge-one field with m positives and m+11 negatives, e_N=e_P+2m−11. The total zero-site positive-pair common-neighbor count is m(m−1)−e_P−(m+11)−4e_N−L, where L is the sum, over both signed shores, of binom(own-shore degree,2). Indeed negative vertices have d_P(x)=2+d_N(x) and positive vertices have their own internal degree into P. Hence the number of height-four zeros is ≤floor((24−5e_P−L)/6) at m=9 and ≤floor((33−5e_P−L)/6) at m=10. In particular the full shared-second-positive case obeys
```
  r=21:  at most 4 U129 + 6 U228[independent positive shore],
  r=20:  at most 5 U131 + 7 N022 + Σ_(true 230)(24−2e_P).
```
Here U denotes directed genuine fields, and N022 includes both signs; replace 4 and 5 by the displayed physical sums when available. These estimates concern distinct true long pairs at actual slots. They do not apply to the separate case of a zero-touch but nonshared second root, and are not themselves rank-38 exclusions.