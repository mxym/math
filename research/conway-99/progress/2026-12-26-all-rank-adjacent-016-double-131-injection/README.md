# Two different true 131s per clean adjacent 016 pair, with a global inverse of one

Zhang, Yongxian

At every modular rank and in every palette let K be the number of unordered pairs of genuine 016 lines whose supports intersect in exactly two adjacent sites. Then

    2K ≤ the number of genuine signed-unit 131 fields.

Here a 131 is oriented to have ordinary coordinate sum +11 (10 negative and 21 positive vertices); changing the charge convention merely negates all these fields. It is the *same* K as in the [independent reflected-036 supply](https://github.com/mxym/math/commit/5d267318a51c4f5829c4bee05b1b30e889d976a5), not a second collection of 016 pairs.

Orient the sources f,h to be +1 at p and −1 at n, the two common adjacent roots, and put S=f+h, d_p=(3I−A)e_p. S has square 36, with exactly the indicated two doubles. The fields c=S−d_p and c′=−S−d_n have ordinary sum +11 and square 36+23−28=31. They are signed-unit: the positive double at the translated root becomes −1 and the other double becomes −1 because the roots are adjacent; at any other neighbor of the translated positive root neither of its two parent fields can be positive. Other sites are already signed-unit. The two fields are different: 2S=d_p−d_n would have an odd entry at a private neighbor of p.

In **both** negative ten-vertex shores the two roots form an *isolated edge*. In c, every other neighbor of p has S=0 or −1 and is increased by one. Every other neighbor of n has S≥0; it is unchanged or increased by one. The proof for c′ uses the other root and the negated sources.

Fix a real output c. A marked negative isolated edge {p,n} offers at most one actual source pair: the two possible sums are c+d_p and c+d_n, exactly the line and its station reflection which [cannot both have actual 016 parents](https://github.com/mxym/math/commit/5d267318a51c4f5829c4bee05b1b30e889d976a5). At a fixed endpoint the ordinary sum has a unique pair by the same theorem's Sidon argument.

In fact two different negative isolated edges cannot both be used at c. Let p,u be the translated endpoints of the two prospective receipts, and S=c+d_p=f+h, T=c+d_u=k+l their actual signed sums. The two negative edges are isolated, so p,u are nonadjacent. Thus (S−T)²=42, S·T=(36+36−42)/2=15. But at p the two first sources are +1, and T(p)=−1, so just one of k,l is −1 there. At u the second two are both +1 and exactly one first source is −1. These are an entire row and column of opposite coincidences in the 2-by-2 cross-source product table: at least three different pairs.

An opposite coincidence bounds each of these three *signed* products by two. Indeed ordinary product three has a signed-unit difference by the [angle-three theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-22-angle-three-theorem-121-targets-and-orbit42.md), impossible at an opposite coincidence. At product four or more, the difference of distinct sources would have neutral square at most 24; an entry of magnitude two then gives a station translation of charge one and square at most 19, below the charge-one minimum 21. Opposite copies of the same line already have negative product. None of the four cross pairs can be the same signed field: first sources are +1 at p while second ones are either 0 or −1. The remaining product is at most eight by the [all-rank ordinary ceiling](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-all-016-sidon/README.md). Consequently S·T≤3·2+8=14, a contradiction. In particular no assumption excluding angle six is being made. The 131 receipts from all K are globally distinct, giving the stated estimate.

Run `python3 -B verify.py` for the physical scalar and signed table checks. This bounds actual incidence, not a proof excluding an entire rank branch.
