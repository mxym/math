# Positive-root triple slots of a genuine native 123

Zhang, Yongxian

In the rank-38 fourth entry with no genuine 125 (both supports), let Y be a genuine signed-unit native charge-one field of cost 23. It has 6 positive and 17 negative points. Let m=0 or 1 be its positive-edge count. A slot here is a positive point p together with an unordered *independent* triple of negative neighbors, not a source or an unrooted triple. A 016 covers this slot if its sign may be chosen with the same signs at these four sites. At least 100+8m slots of Y are not covered by any 016. Moreover, two native Y,Y' with product -5 have no common such slot. These are counts per Y, not disjoint across all Y.

## Counting the slots of Y

Both shores of an actual 123 are matchings, of sizes m and 1+m; for the negative matching see the all-rank no-negative-P3 argument (otherwise its center has four positive neighbors, each leaf three; two common positive neighbors of both leaves and the center violate the nonedge common-neighbor bound). Each positive vertex p has 6+deg_+(p) negative neighbors, and each negative vertex x has 2+deg_-(x) positive neighbors by AY=−2·1−4Y. Thus before independence there are 120+30m triples. An internal negative edge has at most one common cap and can invalidate at most five triples if m=1 or four if m=0; for the latter every positive has six negative neighbors. There are at least 116 or 140 independent slots, respectively.

## Common slots with 016

Orient the 016 as f so the root p is positive for both. Write a,b,c,d for the sizes of f+∩Y+, f−∩Y−, f+∩Y− and f−∩Y+, respectively. The product is a+b−c−d. By the original native class it is divisible by 7. Absolute 14 or more is impossible: Y minus the acute sign of f is a charge-one field of cost ≤11, below 21. If Y·f=7, then Y−f has cost 25. A negative double at x gives the charge-two field Y−f+d_x of cost 24, impossible. With no positive double either, Y−f would be a signed-unit 125, excluded here. Thus c=0 and d≥1. Reverse f for product -7.

The attached exact finite check uses the complete physical 016 core, two independent shores of size eight and four-regular row masks 53,77,83,106,154,166,169,212. See the [all-rank 016 core](https://github.com/mxym/math/commit/197d818f48a82b4d749909a2237edc2aa3b86b77) for the finite core and exterior census. Any pair of same-shore sites has one or two internal common neighbors; an exterior point sees at most two sites of that shore, and when it sees two, their internal common-neighbor count is exactly one. Distinct exterior witnesses of this type cannot use the same deficit pair.

For each of 16 roots and each omission among its four neighbors, color the 16 sites by a disjoint positive set P and negative set M for Y (unselected means zero). The root must be positive and the other three neighbors negative. Enforce the above matching bounds. For each of the four sign cells X let U be the number of opposite-Y sites remaining off this core. The demand on those sites is at least b|X| plus total observed same-Y degree minus total observed opposite-Y degree, b=6 or 2 according as X is Y-positive or negative. Every available exterior site pays ≤1 except that a distinct pair of X with one internal common neighbor may pay for a second neighbor. Thus demand ≤U+min(U,number of such pairs in X) is necessary. Only a bound on the true demand is used, so no physical realizations can be lost.

All 64 rooted triples give only (a,b,c,d)=(2,6,0,1),(3,5,0,1),(4,4,0,1). In particular t=+7, and the count of all common root triples of this Y and this f is at most eight: the checker sums binomial(deg_M(x),3) over all x in P∩f+. Reversing f cannot add slots for the same Y since it changes +7 into −7. The 36,256 passing restrictions counted with root/omission are only necessary patterns.

At its one positive double s, Y−f−d_s is a 016: its cost drops from 25 to 16, charge becomes zero, and a neutral field of cost 16 is signed unit. Thus Y−d_s is the signed sum of two actual 016. Its two summands are unique up to exchange by the [016 Sidon and native contrast inversion](../2026-12-26-native-016-contrast). In particular each charged site accounts for at most two oriented 016 partners. As proved there, among sites s of one Y at most one can be paid if m=0, and at most two if m=1. Indeed the axes d_s−Y,d_r−Y have product 7−7A_sr, but distinct 016 contrasts have only 0 or ±14 without genuine 026. Subtraction gives the claimed 116−16=100 or 140−32=108 unused slots.

## A zero-overlap edge in the Gram ledger

If Y,Y' share p and three negative neighbors, K=Y+Y'−d_p has charge one and cost 33+2Y·Y'. At the root and three neighbors K=-1. At product −5 it would be a native cost-23 field. Such native fields are either genuine 123 or literal stations d_x. The negative shore in either case is a matching (for a station it is its neighborhood), whereas the specified root has three negative neighbors. Contradiction. This conclusion does not depend on what 016s are present.

To reproduce, run `python3 -IB verify.py`. No third-party dependencies; no optimizer. This is not an exclusion of all N=9 or of the whole fourth entry.
Independent cold replay PASS: all 64 rooted triples, 36,256 passing necessary color restrictions, maximum eight shared slots; ordinary zero angle never survives. Exit status 0.
