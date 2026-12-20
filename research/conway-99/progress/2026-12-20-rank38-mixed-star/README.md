# At least five fields with the same four negative neighbors on one rank-38 support

Zhang, Yongxian.

Assume the native **selected unit support** of a hypothetical F7 Seidel-rank-38 SRG(99,14,1,2) is contained in {018,024,121}. This does not require exactly these three nonzero populations, or the presence of a Fano field. Let N18 and N24 count signed neutral integer −4 fields of squared norm 18 and 24. Let a seed be a vertex v and four neighbors chosen from four distinct edges in its seven matched pairs of neighbors. A field marks this seed when v is positive and isolated on its positive shore, and its four negative neighbors are exactly those four actual vertices.

**Conclusion.** N24 ≥ 267288/5, thus at least 53,458 signed fields. There is one seed marked by at least five different fields of norms 18 or 24; at least three at that seed have norm 24. This is an existence-by-counting condition on any such graph, not an explicit common seed, a construction of five fields, or a contradiction.

## Physical incidence count

The standard short-field translation by the marked vertex d_i=(3I−A)e_i has squared norm 23 and f·d_i=7f_i for neutral f. If a cost-24 field has any coordinate of absolute value ≥2, shifting with the cancelling sign produces a charge ±1 field of squared norm at most 19, below the native minimum 21; the same applies at cost 18. Thus both fields are unit. At cost 24 write P,N for the two 12-point shores, e for the number of edges in P (equal to that in N by Af=−4f), and d_i for same-shore degrees only in the next formula. At the 75 neutral sites write t_i for the common number of positive and negative neighbors. Opposite-shore degree at a signed point is 4+d_i. Summing common-neighbor counts over pairs in P gives 2 binom(12,2)−e. Summing their positive-neighbor incidences over all neutral points gives 120−4e. Subtract these in the two sign orders, or expand the first directly using equality of shore edge counts, to obtain

    5e + Σ_{i in P∪N} binom(d_i,2) + Σ_{i outside}(t_i−1)(t_i−2)/2 = 15.

All terms are nonnegative, including at t=0, so e≤3. At least 12−2e positive vertices are isolated on their shore. One such vertex fails to mark a transverse seed only if two of its negative neighbors form an edge. Each negative edge has exactly one common neighbor, so at most e positive vertices can be lost this way. Each field therefore marks at least 12−3e distinct seeds. At equality e=3 each shore's three edges are disjoint and all neutral t_i are 1 or 2.

For cost 18 the same expansion on two 9-point shores gives 5e plus the analogous nonnegative sums equal to 9, so e≤1. If e=1, let p,q be the unique positive edge. They each see five negative sites among nine, so their unique common neighbor is negative. No other positive sees p or q. The charged field d_p+d_q−f is therefore unit: at p,q it is 1; at the cap it is −1; at the exclusive wings it is −1 or 0; away from these sites it equals −f. It has charge 2 and norm 36+18−28=26. This is the excluded selected unit type 226. Thus both shores are independent on this face. Each 18-field marks all nine of its positive-root seeds. We invoke the established [norm-18 seed theorem](https://github.com/mxym/math/commit/4f1696302844ef244914bd0cd91e85664616346c) under N16=N20=0: a fixed seed has at most two 18-fields. These vanish on this selected support since the unit 016/020 types are absent and a nonunit field at either cost would shift to a charge-1 field below 21. The upper bound applies only to the cost-18 contribution.

## Population certificate

Use the [rank-38 two-site native chart](https://github.com/mxym/math/tree/main/research/conway-99/progress), with its rank-38 C014=0 but **not** N014=0, and the ordinary unit pair-incidence refinements. The full numerical values below are true signed counts, not extension means. In the reduced table, G024=344 U024=N24, G018=344 U018=N18 and 344 xlo024=Σ_f e(f), where f ranges over cost 24. Indeed the only type at this cost is the unit stratum, with unordered positive-shore edge range 0 to 3, so that xlo024 is its folded variable for the edge total (see unitchart.py).

The two supplied nonnegative rational identities have respectively 16 and 17 nonzero terms and give

    N24 ≥ 267288/5,
    9 N18 + Σ_f (12−3 e(f)) ≥ 249228.

The mixed total is at most the number of actual marked incidences, and there are only 99·C(7,4)·16=55,440 seeds. Since 249,228 > 4·55,440 the conclusion follows. The LP used to discover the coefficients is not needed to verify either identity.

Extract the [standard-library replay](rank38-mixed-star-replay.tar.gz) (SHA-256 `9df5c4c1e84a4a208dac054cf5192279c98d6edffc5985c302f39c1be3dfd49d`) into a fresh directory and run `python3 verify.py` for the literal row equalities. To regenerate the table from the earlier two-site package, generate its `pair-01-harm.json.gz`, add the included `unitchart.py`, run `python unitchart.py pair-01-harm.json.gz` and `python elim.py unit-pair-01-harm.json.gz`, then run the verifier. The rank hypothesis applies to the population bound, not the elementary degree counts.

**Update:** The [extended-seed result](../2026-12-20-rank38-mixed-center/README.md) fixes a second positive neighbor and forces at least three fields at a possibly different seed. It also sharpens N24 to at least 53,872.
