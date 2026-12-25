# Uniform polar star capacities for actual 018 splittings at ranks 38 and 40

Zhang, Yongxian

No assumptions on the actual support palette unless explicitly indicated. At a fixed oriented short axis q of squared norm 20,22,24 write the true unordered 018 splitting q/2±t. Use centers z=t,2t,t respectively, with real squared norms 13,50,12. See [the full angle table](https://github.com/mxym/math/commit/5514aa6f9b185959e190334e439f02cab490720f). In the prospective graph every center lies in the neutral −4 space. The two signs are equivalent only for the splitting, and physical repetitions over a finite direction must not be collapsed.

**The counting object.** In the original quadratic residue space V (six-dimensional square determinant at rank 38, per the [rank-38 determinant application](https://github.com/mxym/math/commit/5065c5800267bbfb8f4c91047ba75bc6056f60ea) and the rank-38 support literature; nonsplit four-dimensional at rank 40), form the homogeneous quadratic space
     
    (q-perp ⊕ F7, (v,h) ↦ v²−z² h²).

Its dimension is dim V, its determinant is −(z²/q²)det V. The ratio is a nonzero square in all three cases, so this even-dimensional homogeneous space is **split at both ranks**. An actual splitting gives the two distinct projective points [±z:1]; they are not perpendicular to one another. On any totally singular projective flat, orient every participant by the unique one of its two lifts lying on that flat. Then distinct participants have mutual residue z². Including all same-residue repetitions, the real lifts are uniquely −1,−6,−2 respectively: the allowed real products including signs are 0,1,2,3,5 at 020, 2,6,10,18 at doubled 022, and 0,1,2,4 at 024. These lists are rank-free from the endpoint angle limits; the choice of original space only affects the geometry. Equal-splitting diagonals use the actual norm, not the off-diagonal lift.

**Cap per flat.** The bounds on the size of a coherently signed family are C=14,8,5 respectively. At 020, 15 centers have negative squared sum. At 022 nine doubled centers have sum w with squared norm 9(50−8·6)=18; w≡q modulo 2, since every doubled center is ±(2x−q). Hence (q+w)/2 is integral, neutral, nonzero and of squared norm 10. At 024 six centers sum to an integral neutral vector of squared norm 6(12−5·2)=12. Both small norms are impossible: for any nonzero neutral integral −4 vector with norm≤12, each shore's total mass is at most 6; every entry has magnitude at most one since a magnitude two would need at least eight on the opposite shore in its neighborhood. If there are p≤6 positive and p negative vertices, every negative has at least four positive neighbors, while every two positives have at most two common neighbors. Thus 6p≤2 binom(p,2), impossible. When raw 016 is absent, even eight doubled centers at 022 would give a half-sum with norm 16, so C≤7. Without raw 026 even five centers at 024 are impossible, by the ticket below.

**Rank 38.** Q⁺(5,7) is the Klein quadric: in the exterior-square model the decomposable two-vectors represent lines of PG(3,7), perpendicularity means the represented lines intersect, and one ruling of maximal planes consists of all lines through one projective point. There are (7⁴−1)/6=400 planes in this ruling. A quadric point is on exactly eight (the points on its represented line); two different perpendicular points are on just one common plane in this ruling. These statements follow directly from the two-vector wedge and incidence of lines in projective three-space; they apply after an isometry to our split homogeneous space. The two opposite lifts of a split lie on disjoint sets of planes. Consequently 16n≤400C at a physical q with n splits.

Within a fixed finite ray let m be its physical multiplicity. Fix one of its normalized lifts. For each split on another ray of absolute small angle (=1,6,2 respectively), exactly one sign gives the required finite product z², since z²≠0. The selected lift and this other lift then lie in exactly one of the eight planes of the fixed family. Every such plane already contains the m actual occurrences from the fixed ray. The small-angle degree at a given physical occurrence is at most m−1+8(C−m); there is no multiplicity assumption. If b denotes the total small pairs on this q and b0 those on the same ray, summing over the actual occurrences gives b+7b0 ≤4(C−1)n. The same-ray part is precisely when the complementary 028 is native: normalize the common lifts and subtract them (divide by two for doubled centers); the norm becomes 28 and conversely zero residue forces equal finite lifts.

Thus, writing Ls for physical unoriented axes and using the usual actual box counts T for (020,024,028) and U for (022,022,028) (subscript 0 means native 028), we obtain globally, in order of axis 020/022/024:

    E8≤350 L020,   E7≤200 L022,   E6≤125 L024;
    T+7T0≤52 E8,  U+7U0≤14 E7,   T+7T0≤16 E6.

The middle formula has an extra factor two because every U is counted on two 022s; T is counted once on each of its 020 and 024. These bounds can be intersected, not added as separate supplies.

**Rank 40.** Q⁺(3,7) may be realized as rank-one 2×2 matrices up to scalar, parametrized by P¹×P¹. Fix the lines of the first ruling: there are eight, and each normalized lift lies on one. Through a fixed lifted point the *two* lines of opposite rulings together contain all its perpendicular points. Thus 2n≤8C, and the degree bound is m−1+2(C−m), giving b+b0≤(C−1)n. In particular

    E8≤56 L020,   E7≤32 L022,   E6≤20 L024;
    T+T0≤13 E8,   2(U+U0)≤7 E7,  T+T0≤4 E6.

In the rank-one grid the involution [z:h]↦[−z:h] fixes pointwise the nonsingular conic at infinity, a transversal of both rulings. It swaps the two rulings: otherwise it fixes each of their lines and is the identity, which it is not. Relabel to make this involution exchange the two coordinates. The 28 original rays are then the unordered pairs of eight labels, adjacent for the small-angle relation precisely when they share a label. The capacity applies to the actual multiplicities on their common star.

**Endpoint transfers valid with neither shell presumed absent.** At a saturated five on 024, let W=sum of the coherently oriented centers, W²=20. The integral neutral fields q/2±W have norm 26. Orient q, and this 026 pair determines ±W. Working in affine coordinates h=1, a totally singular flat with the five oriented lifts contains their *mean* W/5 (5 is invertible in F7); reversing all signs gives −W/5. These are distinct nonsingular-norm affine lifts. Thus for fixed q and ticket at most 16 planes of the chosen rank-38 family can be charged, or two at rank 40. Analogously eight on 022 give S=sum(w_i)/2 integral, norm16, perpendicular to q. The affine mean of the eight doubled centers is S/4. For the fixed pair of unoriented q and S the identical 16/2 bound applies. Each heavy flat is charged once. Let P count actual unordered raw 026 pairs yielding a short 024 and let J count actual perpendicular unoriented 022/016 pairs. P≤binom(L026,2); distinct 026 lines cannot have two different norm-24 sums up to sign. Therefore:

    rank38: E6≤100 L024+P,   E7≤175 L022+J;
    rank40: E6≤16 L024+P,    E7≤28 L022+J.

These transfer prices and the native box inequalities describe full-rank necessary inventory, not a nonexistence proof.

Replay: `python3 -I stars.py`. The elementary finite incidence checker lists the 400 PG3 points, all 2850 lines (2450 nonisotropic for a fixed symplectic form), and local parameters; the proof above does not require assuming any graph lifts those points.
