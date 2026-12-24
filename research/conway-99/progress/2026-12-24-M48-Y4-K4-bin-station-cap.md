# Forty-four physical projections: at most eight three-small and twenty two-small hosts

Zhang, Yongxian

**Scope and simultaneous result.** The four-high K4 subcase of the selected no-Fano M48/Y4 face, rank 42. Among 44 outside native Hoffman hosts, write n_l for the number meeting precisely l old hosts in one point. Then n_3≤8 and n_2≤20. In fact n_2≤18 unless exactly one complementary pair of actual double seats is adjacent. Together with [n_1≤12](2026-12-24-M48-Y4-K4-single-small-cap.md) and [n_4≤1](2026-12-24-M48-Y4-K4-one-total-exception.md), this forces **at least three all-large hosts**, or at least five off that one-edge case. These bounds do not exclude K4.

**The 44 physical columns.** In the [four-old-host geometry](2026-12-24-M48-Y4-four-high-hosts.md) use the 25 disjoint bin indicators: one point p, each of the twelve named S seats separately, each of the six actual doubles separately, the four nine-point singleton pools, the 20 empty seats, and the 24 exterior O seats. Append the nineteen actual stations d_x=(3 Id−A)e_x with x among the first nineteen physical points. Their off-diagonal products are 2−7A_xy, diagonal 23. All named seats share an independent old host except possibly the three complementary pairs of doubles; there are eight edge masks e. The 25×25 bin block is diagonal with bin sizes. The d-vs-bin block is three on a station's own isolated seat and minus its number of neighbors in the bin (in particular a possible −1 on its complementary double). These are exact, not independent neighborhood guesses:

* At p there are eight empty and six O neighbors. Each S_j has four X_j singleton, four empty, six O neighbors.
* At X_ab with complementary-edge bit t, both allowed singleton pools X_j (j outside ab) have 4−t neighbors, the empty pool 4+t, and O two. No I seat is adjacent there. These counts follow from the four-neighbor equation for outsider vs old coclique and the field f=1_I−1_O. See also the [physical neighbor table](2026-12-24-M48-Y4-K4-native-fan-centers.md).

The [exact companion](2026-12-24-M48-Y4-K4-bin-station-cap.py) constructs every one of the eight 44×44 Gram matrices and uses exact Gaussian elimination with strictly positive diagonal pivots throughout; no approximate rank or pseudoinverse is used. For V a sum of n negative host indicators, its products with the 25 bins are their negative occupancy masses; products with d_x equal 4n−7 times the occupancy count at x (that is, 4n−7b_x). For a triple S_j containing total mass s, start with s/3 at each seat. Balancing to real integral loads costs ≥14/9 when 3 does not divide s. To see the exact coefficient, first project the three raw seat indicators, paying Σ(b−s/3)^2 on their difference plane. After orthogonal projection off the bin span, the three station differences have Gram (21−9)Id there and the remaining incident dot coefficients vary by −(7−3)(b−s/3); this adds (16/12)Σ(b−s/3)^2. Differences are orthogonal to other axes because each S_j seat has the same outside contacts. The full increment is (7/3)Σ(b−s/3)^2.

**Three-small.** Fix its unique large old label j. Among the 21 named profiles each uses ≥5 of the nine singleton-j seats. The only one using five contains the three doubles through j. Thus two actual hosts with that same large label always meet at least twice (also checked pair by pair), hence exactly eight. If three existed, their negative sum would have squared norm 114. The checker enumerates all 1,771 three-profile multisets with repetition and projects their sum to all 44 columns, including the integral rounding above. The maximum residual (114 minus the projection lower bound) is strictly negative for every physical mask, with results below. At most two occur per old name, hence eight in total.

**Two-small.** Fix its pair of large old labels, normalized to {0,1}. There is exactly one named profile: one I point in each of S_2,S_3, the double X_01, five in each of X_0,X_1, three empty, six O. Two such hosts share X_01 and at least one singleton in each large bin, so they meet in eight. The same test on four copies uses norm 184; five copies use 270. Bits 0,1,2 of e refer to the possible edges from X_01,X_02,X_03 to their complements. The upper residuals are:

| e | Three three-small | Four two-small | Five two-small |
|---:|---:|---:|---:|
| 0 | −28/3 | 0 | −63/4 |
| 1 | −728/99 | 280/99 | −4487/396 |
| 2 | −728/99 | −700/99 | −2653/99 |
| 3 | −679/90 | −182/45 | −1589/72 |
| 4 | −728/99 | −700/99 | −2653/99 |
| 5 | −679/90 | −182/45 | −1589/72 |
| 6 | −679/90 | −140/9 | −721/18 |
| 7 | −70/9 | −112/9 | −1267/36 |

At e=0 the apparent zero requires the balanced (2,1,1) loads on each small-label triple and exact equality with its 44-column orthogonal projection at every actual site. Permute the seats within the two triples to fix the 2 in the first position. On a singleton x∈X_0, the only station neighbors can be its own three S_0 and the three doubles whose labels do not include 0, with at most two S_0 among them. Substituting every such six-bit choice in the exact projection, the only possible integral multiplicity m=0,...,4 at x is **three**. This would give 27 group incidences in that nine-point pool, not 4·5=20. Therefore four cannot occur at e=0 either. For every pair of large names its capacity is three, except that it may be four when its own double and the complement constitute the only double edge. If exactly one edge exists, only two unordered pairs of labels can receive that exception, giving 4+4+4·3=20. Otherwise all six capacities are ≤3.

The certificate derives profiles from the established [named occupancy conditions](2026-12-24-M48-Y4-four-host-contacts.md) and the single-extreme condition; it does not assume that any profile is realizable. Python 3 standard library only.