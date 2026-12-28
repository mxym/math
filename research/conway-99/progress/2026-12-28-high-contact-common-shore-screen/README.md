# High-contact receipt pairs have a dense physical crossing on their common sites

Zhang, Yongxian

This is an additional necessary condition on the actual partner pairs in the [double-center tariff](https://github.com/mxym/math/commit/65519bb93cde18a62120be17e147db15e19b06b7), not a lower bound on their number or a proof of overall nonexistence.

**General identity, no rank condition.** Let Y,Z be neutral signed-unit real −4 fields with no opposite common sites and with independent shores on the signed-unit difference L=Y−Z. Let C+ and C− denote their common positive and negative sites, E the number of actual graph edges between C+ and C−, and eY,eZ their respective edge counts on one shore (the two shore counts agree by the field equation). For x in C+ or C− put h(x)=|N(x)∩L+|=|N(x)∩L−|. Then
```
 E=eY+eZ+sum over C+ of (4−h)=eY+eZ+sum over C− of (4−h).
```
Indeed split the positive Y and Z shores into their common part and their two exclusive parts. For x in C+ write a,b for its neighbor counts in C+,C− and u,v for its two counts in the exclusive positive Y,Z parts. The negative exclusive Z-part contributes 4+a+v−b neighbors by the −4 equation for Z. This part and the exclusive positive Y-part form L+, so h=u+4+a+v−b. The two positive exclusive parts are each independent as subsets of the opposite independent shores of L. Thus the sum of a+u+v over C+ is exactly eY+eZ (each edge internal to C+ belongs to both positive shores). Summing the expression for b gives the identity. Reverse signs for C−.

**Physical consequences.** For an actual paid pair in the cited tariff, F of cost 26 and H of cost s=28,26,24,22 are simultaneous transfers of one ordinary 016 through a physical edge pq. Use their common orientation F(p)=H(p)=+, F(q)=H(q)=−. Their difference L is the independent unit 024 of their two actual oriented orthogonal centers, and T=|C+|+|C−|=(s+2)/2. The common sites are all L-zero. Write t for the number of common sites among the 24 wing tips and g for the number outside the 39 named center sites. Then T=2+t+g and g≤8: the cap is adjacent to both roots, so cannot belong to the ordinary through source since both its shores are independent; the twelve distinct dark points have L=±1; outside all 39 named sites both transfers equal minus the ordinary field. Its root edge accounts for two support points, and each root has three other ordinary neighbors; those six exclusive tips are distinct. At most eight ordinary points remain outside.

The [double-center construction](https://github.com/mxym/math/commit/f9c2ad505a1a55f4bc6f0c219b24c0a3f1339ddf) gives three of each ordered centered sign pair in each wing. Consequently h(p)=h(q)=3. The cap sees neither wings nor darks so h(cap)=0. The twelve L-zero tips have h=1: each has one neighbor dark of each center, of opposite L-signs; its wing mate and cross-wing mate reverse both center signs and remain L-zero. Roots and every other possible neighbor of such a tip have L=0.

There are 75 L-zero points. If n_i counts those with h=i, then i≤4: for the size-12 L+ shore, apply (A²+A)1_{L+}=12·1_{L+}+24 at a zero point; its h neighbors in L− each see four L+, and its own A-term is h, whence 5h≤24. The 75 points give sum h=120 and sum binom(h,2)=60: sum all degrees into L+ and subtract 12·4; then count common neighbors of the 66 independent pairs in L+, subtracting 12·binom(4,2). Hence n0+n3+3n4=15; roots and cap force n4≤4. Adding the identity for the two common shores therefore gives
```
  2 (E−eF−eH) ≥ 2+3t+max(0,g−4),     T=2+t+g,   g≤8.
```
For a fixed T the right side is minimized by g=8, and it is 3T−24 there. In particular E is at least eF+eH plus **11, 9, 8, 6** respectively at s=28,26,24,22. Thus all four supply tallies in the earlier tariff may impose these real cross-edge lower bounds in addition to the earlier eligibility tests. At s=26 the pair remains unordered. Use the strong exact common-shore identity when the actual difference line and h-values are available. The final numeric screen applies only to these paid, physical companion pairs. It does not assert that all high-inner-product pairs have the same centered provenance.

Independent arithmetic replay passed the four lower screens [11,9,8,6] and the exact 024 endpoint zero-height bound, exit 0.
