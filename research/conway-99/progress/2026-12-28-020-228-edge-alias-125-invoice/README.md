# Edged 020s are exactly the edged positive 228s; actual distance-34 double-key invoice on the original rank-38 coordinates

Zhang, Yongxian

Let G be the number of positive-charge genuine 228 fields, H the number of them with independent positive shore, and E the number of *oriented* genuine neutral 020 fields having an edge on the positive shore. Then, in any SRG(99,14,1,2),

    H=G−E,                     L020_ind=(N020−E)/2,

where N020 counts oriented fields. This is an equality of actual fields, not a relaxation or an identity between an unoriented and an oriented count. One immediate consequence is that if there is no 228, there can be no edge-bearing 020. In that case two-keyed 125 pairs have squared distance at most 32.

### Actual forward and reverse maps

For d_x=(3I−A)e_x one has d_x²=23 and d_x·F=7F(x)+2q when F has charge q. All charge-2, cost-28 integral fields W are signed-unit: a positive coordinate ≥2 permits subtracting d_x (charge one, norm at most 15<21); a negative coordinate ≤−2 permits adding d_x (charge three, norm at most 31<33). Hence W has three positives and 25 negatives from its charge sum −22. If its three positives form a set X with e graph edges, D_X−W has charge one and norm

    69+2(6−7e)+28−2·33 = 43−14e.

The charge-one floor 21 therefore gives e≤1. All neutral cost-20 fields are unit as well (a double would give absolute charge one, cost at most 15). Every 020 has equal edge count on its two ten-site shores and at most one edge each; equivalently the standard neutral-height moment gives 0≤9−5e−the internal wedges. See the [all-rank height calculation](../2026-12-24-one-edge020-eight-site-readback-and-fixed-corrections.md).

If W has a positive edge xy, it is unique. D=d_x+d_y has norm 36 and has value 2 at both ends. Then g=D−W has charge zero, norm 36+28−2·22=20 and is +1 at x,y. Conversely, for the unique positive edge xy of an *oriented* edged 020 g, D−g has charge two, norm 36+20−2·14=28 and is +1 on this same edge. The maps are literal inverses and **every** orientation of a physical edged line is used. This proves the identities.

### Rank-38 actual pair prices

Set M=min(36,24+floor(L020_ind/6)). In the [actual-center fiber theorem](https://github.com/mxym/math/commit/f250b6178e5c6ddc7233886f34ccc042e7a857e5), let C be the number of actual unordered 125 pairs at squared distance 34 sharing two literal good keys. Then

    C ≤ M(55 E/2 + 117 H) = M(117G−179E/2).

In particular C ≤ 4212G−3222E. This bounds *only* the second key at squared distance 34, not all 125 pairs at that distance. It gives the valid replacement in the global key inequality

    P(40)+P(32)+Q + 4212G−3222E ≥ 7 A125−2E125−J125−88704.

P,Q,A125,E125,J125 are as in the [two-key theorem](https://github.com/mxym/math/commit/a574b808f90ccac4157c49f6fbde5ec5cb2ae986); P,Q remain actual-pair stocks, not replaced by unrelated degree-two coefficients. On an integer layer of L020_ind the factor 36 can be replaced by M.

In the original 221-coordinate rank-38 chart let v_j use zero-based numbering. We use the original unrestricted normalization, **not** a no-230/no-018 subcase. The positive-charge total G=344 U228 and N020=G020 are read directly from the source. E=693·344·atom468: the [edge atlas](../2026-12-24-unrestricted-020-022-edge-row-all-atlas-control/) canonicalizes the 020 and 228 edge (++ ) to the same ordinary key [−7,83,2,2], with no exceptional correction. No triangle or rooted representation factor is implicit. The three base quantities are G=344v127, E=−119196v118+8600v134, N020=344v134. Thus the independent stocks and the linear 34 invoice are

    H = 119196v118 + 344v127 − 8600v134 >=0,
    L020_ind = 59598v118 − 4128v134 >=0,
    C <= M(10668042v118 + 40248v127 − 769700v134)
      <= 384049512v118 + 1448928v127 − 27709200v134.

For no 228, G=0 and positivity forces E=0 and C=0. This argument is conditional on the support and does not eliminate all remaining rank-38 branches. The checker cold-reconstructs the two signed edge keys, the ordinary atom number, the lack of an exceptional-sector term, and all 221 coefficients of both inventory rows and the upper bill using the pinned original data. Run python3 -IB verify.py, or pass the path to research/conway-99/progress as its sole argument.

Independent maintainer-side full original-data replay exited 0 and recovered the same three nonzero coefficients of the paid-34 upper vector.
