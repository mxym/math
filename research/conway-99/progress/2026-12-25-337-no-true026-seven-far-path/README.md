# No true 337 with both negative hats and no positive zero-zero triangle can have a seven-site far-negative path

Zhang, Yongxian

**Theorem (all ranks).** In the absence of genuine unit 026, the seventeen negatives far from the two positive roots of **every** actual 337 induce a forest of paths of at most **six** sites. Neither genuine 121 nor genuine 228 needs to be absent. It is enough that the particular 337 have two negative common hats and no positive–zero–zero triangle; these local conditions follow from the [actual 026 transfer](../2026-12-20-unit-26-37-transport.md). It does not follow that no 337 exists. The [previous far-path argument](../unpublished-neighbor-sieve/shared-norm-18/g337-far-paths.md) eliminated a seven-path by assuming that its 228 image was absent; below we instead use the image's actual local degree equations.

For a stand-alone proof, write P={p,q}, H=N(p)∩N(q), and let Z_p,Z_q be the four private zero neighbors of each root. The roots are nonadjacent; each sees ten negatives, including both hats. Each root's neighborhood is seven disjoint pairs. By the local assumption each pair contains a negative. Write F for the seventeen far negatives; one of its points has only two negative neighbors in the whole graph, by Ab=−4b−6·1. In particular its F-degree is at most two.

**Near/far edge identity.** If c is the number of private zeros which are triangle mates of a root–hat edge (there are just four such mates), then

    e(F)=1+c+e(Z_p,Z_q).

Indeed the eighteen near negatives have total negative degree 56 (two hats of degree four, sixteen others of degree three), versus 34 at F. Thus the near negatives induce 11+e(F) edges. At each root three of its seven pairs are fully negative, accounting for six edges altogether. The other near-negative edges are private cross edges. There are 22 edges between all twelve private neighbors on each side: each has two neighbors on the other root's neighborhood, one being a hat if and only if it is a square-edge mate. Removing both zero tetrads leaves 22−16+c+e(Z_p,Z_q) cross edges. This proves the identity.

**Seven-path transform and saturation.** For any r-point subset Y of F the field 2b+D1_Y−D1_P+1, D=3I−A, has charge r−5 and squared norm 105−13r+2r²−14e(Y). This follows from D²=21I−7A+2J and the −4 field equation. A cycle on 4 or 5 points has its remaining 17−r far negatives of unchanged value −1, since each cycle vertex has used up its two negative neighbors. At r=4 the transform has charge −1/norm 29, but the required absolute coordinate sum is at least 37. At r=5 it has charge zero/norm 20, but needs absolute sum at least 24. A cycle on 6 or 7 sites gives charge one/norm 15, or charge two/norm 14, both impossible. A negative far triangle T is also impossible: −b−D1_T−1 is a charge-three norm-37 field with value −2 at both positive roots, whereas this shell is signed unit. These short-shell facts are recalled in the 026 transfer above.

An induced path X of seven sites (six edges) gives

    w=2b+D1_X−D1_P+1,      charge 2,   squared norm 28.

This 228 is signed unit: subtracting a station field at a positive double would have charge one and cost at most 15, and adding at a negative double would have charge three and cost at most 31. It has exactly three positives: both path endpoints (the five internal sites have w-value zero), and one other site. Any other far negative adjacent to X would give value −1−deg_X≤−2, which excludes longer paths and cycles of length at least eight.

Every internal site of X sees two different private zeros of each root: it already has both its negative neighbors inside X, so both common neighbors with either positive must be zero. The five induced pairs on either tetrad are distinct, as each pair already shares the positive root and can have only one other common neighbor. Each path endpoint has one negative neighbor on X and hence can use at most one near negative. Its two common neighbors with each root therefore include at least one private zero. Each zero tetrad receives at least 5·2+2=12 path incidences. At a private zero z, w_z=2−deg_X(z), whose absolute value is at most one, so it sends at most three of these incidences. Equality follows: all eight private zeros see exactly three sites in X and are w-negative. Moreover the five distinct internal pairs are exactly the edges of K4 less one pair. The two endpoints of the path must hit the two different members of the missing pair to fill degree three on the tetrad. Thus **no private zero touches both path ends**, and any private zero sees at most two of the three w-positives.

Fix a private zero z on the p side. Write c_z=1 if it is the triangle mate of a root–hat edge, otherwise 0, and k=|N(z)∩Z_q|. It sees one positive of b and therefore seven negatives of b. Its neighbor within N(p) is its unique matching mate, negative, and it has 2−c_z−k further private negative neighbors on the q side. Thus z sees exactly 4+c_z+k negatives in F. Exactly three of these lie on X. The remaining 1+c_z+k are w-negative: every F site outside X has w-value −1, since no such site sees X. Another k w-negative neighbors belong to Z_q, disjoint from F. On a negative site of a 228 the negative and positive neighbor counts are equal. Hence

    1+c_z+2k ≤ number of w-negative neighbors of z
              = number of w-positive neighbors of z ≤ 2.

It follows that every k is zero. Thus e(Z_p,Z_q)=0 and e(F)=1+c≤5. The seven-path already supplies six edges. This contradiction excludes the last possible seven-site component and proves the theorem.

Run python3 -B verify.py to replay the finite tetrad and degree arithmetic, without any graph construction or external solver.
