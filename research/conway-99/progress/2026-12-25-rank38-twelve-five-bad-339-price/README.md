# Twelve long with five bads: a doubled-label 17-frame and genuine 339/026 tariff

Zhang, Yongxian

In every rank-38 entry, take twelve mutually long genuine 337 sources at one positive root pair P, exactly five bads, three missing the common neighbor h and two missing j. A four-at-one-hat assignment is impossible by the [private 026 intersections](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f). This still-open equality case of the [mixed-price theorem](https://github.com/mxym/math/commit/9b4ca104df1882930b1df362ccd0730d7e6147c3) has only two physical line multiplicity shapes, and must pay a genuine non-native 339 at actual angles to five marked 026s. We do not claim the physical root positions exist.

## Formal repeated labels versus true repeated sources

Write S for the twelve-source sum, T for the five-bad sum. List the twelve finite orthogonal-space labels together with the five bad labels again. Write W for the sum of their least native pair weights (0..6). In the physical weighted sum M=S+T the extra five pairs of identical physical sources each have scalar product 37, **not** the same-oriented distinct-source value 16. Set W' to the native total corrected upwards by any full multiples of seven needed for genuinely different long sources; repeated copies of one physical source retain the formal native weight 2. Then W'≥W with difference a nonnegative multiple of seven and

    M² = 18·17²+19·17−2W'+2·21·5.

The root station products of M are 442 with D_P, 25 with D_h (six missing labels counted with multiplicity), 11 with D_j (four missing), and −561 with 1. The integral field

    U=M−9D_P−3D_h−2D_j+3·1

has charge one, square 101−2W', and on (p0,p1,h,j) equals (−2,−2,1,2). Hence Z=U+D_P has charge three, square U²+2, and values (1,1,−1,0) on those four sites. Its two positive roots require norm at least 37, by summing x(x+1)/2 over all coordinates. Thus W≤W'≤33.

The [pure seventeen-label native chart at weight ≤33](https://github.com/mxym/math/commit/3c153be6f6eb2e99a09d80f9858573bb4c4a633c) applies to multisets of **labels**, not to a supposed physical seventeen-family. It leaves six wholly oriented orthogonal lines of sizes 2,3,3,3,3,3, W=32. This same label-only use was separately checked in the [full-rank physical partner proof](https://github.com/mxym/math/commit/d845e985a457be92befd426165933189fe999fa9). Since W'−W is a multiple of seven, W'=32 exactly. In the weighted frame the five bads occupy five **different** lines: each has two copies and four entries would exceed every line size. On removing one copy of each bad, the original twelve line sizes are either six twos (if the size-two weighted line has no bad) or 1,2,2,2,2,3. Their physical totals Σ(r−19) are respectively 12 and 14. Every pair on a line has radius 21; different lines give 19. The distinct five bads therefore have all ten radii exactly 19.

## Real-field completion and physical inverse

Now U²=37 and Z²=39. Its triangular excess is (39−33)/2=3; two units are used at P. If there were a negative double s, Z+D_s would have charge four and square 46. Its triangular excess is one, spent at s itself which becomes +1. Thus **both** positive roots in P must be adjacent to s, so it is h or j. Their actual values −1 and zero rule this out. No positive double fits the excess, and Z is a genuine 339 with exactly three positives. It is non-native since its weighted-frame coordinates 2,3,3,3,3,3 are nonzero in the six-space. The pair P must be among these three positives: any eligible Z is used at no more than three root positions.

For a line of weighted size n, the weighted M·b is 348−2n on a bad b, since it was counted twice (37 per identical copy); for a good g it is 327−2n. Expanding Z gives Z·b=25−2n for a bad missing h, 32−2n for one missing j, and Z·g=25−2n for a good. Each bad b gives the [actual signed-unit negative-P3 field](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) G=b−D_P−D_k at its missing hat k. Here Z·D_P=26, Z·D_h=−1, Z·D_j=6, so in either case **Z·G=−2n**. At most one of the five bad lines has n=2; at least four actual 026 receipts are at −6. Also Z−D_P−D_j is an integral non-native neutral field of square 28 with negative P3(j center) and value +1 on h; it is not asserted signed-unit. Indeed (D_P+D_j)²=53 and Z·(D_P+D_j)=32.

Let K12 count distinct root pairs carrying this (12,5) family; fix one witness family and its Z per counted root. Let J6,J4 count actual compatible ordered (oriented non-native genuine 339, true marked negative-P3 026) field pairs at products −6,−4 respectively, and U339 the genuine eligible oriented population. Then

    K12 ≤ 3 U339,       4 K12 ≤ J6,       5 K12 ≤ J6+J4.

A marked 026 fixes its root P via its unique negative path, so payments at different roots do not overlap. These caps may replace K12 in the previous bound N+3Nbb ≥ B+3H26−108108−K12. No small global upper bound on U339 or J6 is presumed.

Run `python3 -I -B verify.py` to reconstruct the duplicate-source/label correction, every incidence pattern, the unit-field obstruction and the five actual charges; the finite seventeen-label theorem is a published input.
