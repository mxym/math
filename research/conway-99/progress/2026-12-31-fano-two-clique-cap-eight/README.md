# At most eight Fano axes of mutual absolute product two

Zhang, Yongxian

At station rank 38, any subfamily of real unoriented Fano axes having pairwise absolute product two contains at most eight axes. There are just two switching/permutation types at eight in the necessary finite space; neither is asserted to be realizable. Consequently, **throughout the first entrance (no genuine 026), there are at most eight Fano axes**, without assuming that ordinary 016 or any of 020, 024, 121, 226, 228, 230 vanish. The same cap holds for any family of mutual absolute product one, by rescaling in the finite calculation.

## The finite necessary space

We use the six-dimensional nondegenerate square-determinant residual quadratic space over F7 from the [rank-38 Fano notes](../2026-12-20-rank38-337-seven-common-pair.md) and [finite Fano atlas](../2026-12-31-fano-monochromatic-four-cap-six/). The residual pairing reduces the actual integral pairing modulo seven. A Fano root has squared length 14; its residual vector is isotropic. In a family of at least two, the nonzero pairings exclude the zero vector, and no two are on the same projective ray (isotropy). In the case of absolute product one, multiplying every residual vector by 3 changes the possible pairings from ±1 to ±2. The switching statistics below for product two refer to the signs of the real products.

Orient two roots f,g with f·g=2. Their plane is nondegenerate of determinant −4, a nonsquare in F7. Its four-dimensional orthogonal complement therefore has nonsquare determinant and is isometric to diag(1,1,1,3). Every further root has a unique sign giving f·h=2 and a unique expression h=s f+g+w, where s is +1 or −1, w is in the complement, and w²=−4s. There are 350 vectors for each s. Two of these may coexist only if 2(s+t)+w·v=±2. For a fixed s all w of this specified nonzero norm are isometric by Witt extension on their nondegenerate lines. We can thus fix the third root to one representative in each sign chamber, keeping f and g pointwise fixed. The program extends the two anchors by all cliques in their compatible-neighbor sets. It tries vertices in increasing order, intersects with neighborhoods, and uses no heuristic deletion or timeout. The counts in either chamber, by total size 3 through 9, are 1, 210, 6,552, 36,344, 35,868, 7,056, 0.

## Physical data forced at equality

To determine the signed type of each eight, orient its first row positively and encode the remaining 21 signs. For each new representative enumerate all 8! reorderings, each time reorienting to restore the positive first row; this exhausts signing and permutation equivalence. There are two types. Their counts (in the union of the two anchored searches) and switching-invariant statistics are:

| eight type | number | negative triangles | all-negative-switchable four-sets | all-positive-switchable four-sets |
|--|--:|--:|--:|--:|
| I | 7,056 | 24 | 2 | 12 |
| II | 7,056 | 32 | 12 | 2 |

Neither sign type has a five-set switchable to constant sign. In particular at most four of the eight supports pass through any one physical point: by the [Fano intersection table](../2026-12-28-rank38-fano55-and-no018-337/), supports of an absolute-two pair meet in two places, and each sign product there has the sign of the total pairing. Orienting every axis through the point positively would switch all incident pairings to +2.

Each negative triangle has a signing with every pairing −2. No three of its signed fields can be nonzero at one station (three pairwise opposite signs are impossible); at any two-way overlap the entries cancel. Their sum is therefore a genuine unit neutral field of squared length 3·14−6·2=30. Exactly the same reasoning gives a genuine field of squared length 4·14−12·2=32 for every four-set switchable all negative. Each unsigned triple or quartet yields an unoriented field. The eight real fields themselves are linearly independent: their Gram quadratic form is the sum over the 28 pairs of 2(x_i+σ_ij x_j)² with σ_ij the sign of the product. Its kernel would require a switching making every edge negative, whereas both types contain positive triangles. Thus different coefficient supports cannot give the same field up to sign. The two rows force, respectively, at least 24 distinct genuine 030 and 2 genuine 032 axes, or 32 genuine 030 and 12 genuine 032 axes, already from this single family. Also its 28 pair differences/sums of squared length 24 are similarly genuine and mutually distinct. No counts from different eight-families are added.

Finally, two distinct Fano lines cannot be orthogonal, and their only possible absolute products are 1,2,4. An absolute-one pair supplies a genuine 026; a four-contact pair must be heavy by the [no-cheap theorem](../2026-12-31-fano-four-no-cheap-edge/), in which case it supplies genuine 026 axes by the [mixed-owner bank](../2026-12-31-fano-016-026-bank/). Hence absence of genuine 026 forces all pairs to have absolute product two. No native 026 hypothesis is substituted.

Run `python3 -IB verify.py` (Python standard library, g++/libstdc++ with C++17 support).
