# At least nine all-large outsiders, and thirteen if the complementary doubles have no edges

Zhang, Yongxian

**Scope.** Fix the four-high old K4 in the selected rank-42 no-Fano M48/Y4 face. Among the 44 outside real native 22-point Hoffman sets let n_l count those meeting exactly l of the four old sets in one point (all the other old contacts have size eight). We prove n_3≤4, and n_3=0 when none of the three complementary pairs of named double sites is an edge. It follows that at least 9 (respectively 13) actual all-large outsiders must coexist. This is not an exclusion of the K4 face.

**Signed integer square test for one actual host.** Use the 25 physical bins of the [bin/station theorem](2026-12-24-M48-Y4-K4-bin-station-cap.md): 19 separate named sites (p, twelve S sites, six doubles), four singleton pools of nine, the 20 old-empty sites, and the 24 exterior sites. Here and below X_j denotes the nine-point pool carrying just the old label j. The nineteen stations d_x=(3Id−A)e_x have Gram G and bin sums K_xB, both given by the physical edge mask. For an actual positive indicator H, AH=4(1−H), so H·d_x=7H(x)−4. Take any integer k and any integral weights w_x. The integer field F=kH−Σw_x d_x has exact squared norm

    22k² − 2k Σ_x w_x(7H(x)−4) + wᵀG w.

In a bin B of size b its sum is t=k|H∩B|−Σ_x w_x K_xB. Write t=bq+r with 0≤r<b (also for t<0). Its contribution to the squared norm is at least bq²+(2q+1)r since all its entries are integers. The certificate uses only a strict violation of this bound for 31 individual footprints; it checks the displayed witnesses by integer arithmetic, not a search outcome.

**Coverage for a three-small host.** Start with the named necessary profiles from the [four-host analysis](2026-12-24-M48-Y4-four-host-contacts.md), taking exactly one large old label. Permute the four old labels keeping the three complementary-double edge bits fixed, represented by e=0,1,3,7 according to how many of those edges exist. The two physical moment tests below are the same justified 80-site and 99-site tests as in [fifth-host footprints](2026-12-24-M48-Y4-K4-fifth-host-footprints.md). They use only the specified host's bin counts, no hypothesis that it is all-large: the eighty-site test prices the actual neighbor counts to the 19 named sites, the one-host memberships and their first/second moments. The 99-site refinement splits the given host in each of the six outside bins and prices the true first/second neighbor moments of these six independent parts, including edge reciprocity; see the cited construction. The standalone [integer checker](2026-12-24-M48-Y4-K4-three-small-four.py) constructs these columns anew and checks all strict prices.

| Complementary edge mask | Footprint orbits | Single integer square | First physical test | Refined physical test | Not excluded |
|---:|---:|---:|---:|---:|---:|
| 0 | 9 | 7 | 1 | 1 | 0 |
| 1 | 15 | 10 | 0 | 2 | 3 |
| 3 | 15 | 9 | 1 | 2 | 3 |
| 7 | 9 | 5 | 0 | 2 | 2 |

The eight retained orbits all have the following two physical forms. Label i is the unique large contact, and j≠i is some other old label. Both forms contain one site of S_j, no other I site, and five O sites.
* A takes seven X_i, one X_j, zero doubles and eight old-empty sites.
* B takes six X_i, just the named double ij, no other singleton pool and nine old-empty sites.

No realizability is implied. In particular zero complementary edges already precludes *every* three-small host.

**Two such hosts with the same i are impossible, without a pair search.** Suppose H is the positive sum of two of the retained 22-point indicators with the same unique large label i. Each uses ≥6 of the nine X_i, so the intersection contains ≥3 points and consequently equals eight. Thus ||H||²=60. Let Z be the actual seven-point set consisting of p, all three S_i, and the three doubles whose labels both differ from i. Z is independent: p and the S_i lie in the independent I, there are no I-to-double edges, and any two of the three chosen doubles share an old label. Also H vanishes on Z, by the two footprints. Writing z=1_Z, the strongly regular identity A²=12Id−A+2J gives ||Az||²=12·7+2·7²=182. Since AH=8−4H, H·Az=56. In particular the nonnegative integer vector F=H+Az has **exact squared norm 354**.

Write b∈{0,1,2} for the number of type B hosts, and r∈{0,1,2,3} for the total number of edges among the complementary pairs (not their bit mask). Each double outside label i sees 4−ε sites in each of its two allowed singleton pools, 4+ε old-empty sites and two O sites, where ε is its complementary-edge indicator. For the three doubles in Z the ε sum is exactly r. Each site in S_i sees four X_i, four old-empty and six O, while p sees eight old-empty and six O. Therefore the following are true masses and lower bounds, grouping some of the 25 bins for convenience:

| Region | Sum of F | Lower bound for squared mass |
|---|---:|---:|
| 19 named sites | 2+b+r | 2+b+r |
| X_i (9 sites) | 38−b−r | 7(38−b−r)−108 |
| Other three singleton pools | 14−b−r | 14−b−r |
| Old-empty (20 sites) | 48+b+r | 5(48+b+r)−120 |
| Exterior O (24 sites) | 40 | 3·40−48 |

For example, the three S_i contribute 12 edges to X_i, and the three Z doubles contribute 12−r; the two hosts supply 14−b. Other singleton pools see 12−r edges from the three Z doubles and 2−b host memberships. On the named sites the two S memberships and b double memberships contribute 2+b, and the three Z doubles contribute r edges to their complements. No collision needs to be presumed. The bounds are just u²≥u and u²≥(2q+1)u−q(q+1) for integers u and q=3,2,1, applied pointwise. Adding gives **||F||² ≥366−2b−2r ≥356**, contradicting 354. Thus each of the four choices of i supports at most one three-small host.

Finally the [one-small bound](2026-12-24-M48-Y4-K4-single-small-cap.md) gives n_1≤12, the [two-small bound](2026-12-24-M48-Y4-K4-bin-station-cap.md) gives n_2≤18, and the [one-extreme result](2026-12-24-M48-Y4-K4-one-total-exception.md) gives n_4≤1. Subtracting from 44 now gives n_0≥9, or n_0≥13 when r=0. Combining this with the published fifth-host footprints consequently imposes the simultaneous singleton/triple/double/empty occupancy constraints on at least this many actual hosts.
