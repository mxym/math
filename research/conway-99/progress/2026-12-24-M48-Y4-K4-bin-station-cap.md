# At most eight three-small and eighteen two-small hosts

Zhang, Yongxian

**Scope and simultaneous result.** The four-high K4 subcase of the selected no-Fano M48/Y4 face, rank 42. Among 44 outside native Hoffman hosts, write n_l for the number meeting precisely l old hosts in one point. The final uniform bounds (see the integer proof below) are n_3≤8 and n_2≤18. A preliminary projection gives n_2≤20. In fact n_2≤18 unless exactly one complementary pair of actual double seats is adjacent. Together with [n_1≤12](2026-12-24-M48-Y4-K4-single-small-cap.md) and [n_4≤1](2026-12-24-M48-Y4-K4-one-total-exception.md), the final uniform result forces **at least five all-large hosts**. These bounds do not exclude K4.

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

## Uniform integer proof removing the one-edge exception

In fact **n_2≤18 in every edge mask**, and hence n_0≥5 unconditionally. This uses one integer function, with no profile or adjacency-mask enumeration. Fix the two large old names 0,1 and suppose four such hosts exist. Let H be the sum of their **positive** indicator functions. Write U={p}∪S_2∪S_3, z=X_23, q=X_01, e=[q adjacent to z]. Define integer vectors

    a = 1_U − e_z,    b = 3 (1_{X_0}+1_{X_1}) − 1_{X_2} − 1_{X_3},    F = A a − H + b,

where X_j denotes the nine singletons of old name j. Every two of these four hosts intersect in eight, hence ∑H=88 and ||H||²=184. Each contains q, one point of each of S_2,S_3, none of the other named seats, and five singleton points in each of X_0,X_1. Consequently a·H=8 and b·H=120.

The inputs are ∑a=6, ||a||²=8, a·Aa=0, ∑b=36 and ||b||²=180. By A²=12 Id−A+2J, ||Aa||²=168; regularity of each Hoffman set gives A H=16·1−4H, hence (Aa)·H=64. Each of the six S points of U has four singleton neighbors of its own name, weighted −1, and p has no singleton neighbors. The subtracted z sees 4−e singleton neighbors in each of X_0 and X_1, weighted +3. Thus (Aa)·b=−24−6(4−e)=−48+6e. It follows that

    Σ F = 32,       ||F||² = 68+12e,        Σ F(F−1) = 36+12e.

On the nineteen named seats, b vanishes. All thirteen I seats have no neighbor in I or at z, and among the six doubles only q can neighbor z. Thus F(q)=−4−e; on the six points of S_2,S_3 it equals minus their host occupancy, and it is zero at every other named seat. Each triple has four incidences, so its three counts k contribute at least 6+2+2=10 to Σ k(k+1), attained by (2,1,1). Already on these nineteen sites,

    Σ F(F−1) ≥ (4+e)(5+e) + 20 = 40+10e.

On the remaining eighty sites the sum is therefore at most −4+2e<0, impossible because every integer t satisfies t(t−1)≥0. Each of the six large-label pairs supports at most three such hosts, proving the uniform bound. This proof does not require the four sets to have distinct named profiles or pretend any of the inferred incidence patterns exist.