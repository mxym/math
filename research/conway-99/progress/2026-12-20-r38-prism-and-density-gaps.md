# Rank 38 forbids one-cross prism pairs and a whole sequence of induced edge counts

Zhang, Yongxian · 2026-12-20. These necessary conditions apply to every hypothetical SRG(99,14,1,2) with rank of I+2A−J equal to 38 over F7, regardless of whether it has any norm-14 field. The [original-class exclusion](2026-12-20-rank38-original-fano/README.md) is used as an input, not rerun.

Put M=3I−A+J/9, with M²=7M and M1=0. For an integral vector a with coordinate sum divisible by nine, Ma is integral, centered, a −4 eigenfield, and pairs with every integral −4 eigenfield f as (Ma)·f=7(a·f). The number aᵗMa is even: if Σa=9j then the norm and constant terms have parities j and j², while aᵗAa is even. Consequently at rank 38 it is either zero or at least four: the value two would make Ma an original norm-14 field.

For S of size 9j, let e count its induced edges. Then
    ||M1_S||²=14(9j(j+3)/2−e).
Thus e≤9j(j+3)/2 and the value exactly one below this threshold is impossible: e.g. 17 on 9 sites, 44 on 18, 80 on 27, 125 on 36. Equality is equivalent to every inside point seeing j+3 points of S, and every outside point seeing j. The [known 9-point/17-edge gap](../../conway-99-involution/grid-density-gap/README.md) in fact holds without this rank assumption.

Let disjoint U,V each have m sites and equally many internal edges e0, and suppose they have c cross edges. Then
    ||M(1_U−1_V)||²=14(3m−2e0+c).
So c=2e0−3m+1 is impossible, and c≥2e0−3m. This includes c=1 for any two disjoint triangular prisms (m=6,e0=9), c=12 for two eleven-site, 22-edge cores and c=13 for two twelve-site, 24-edge cores. At equality the two sets have exactly the same projected mark. No existence of either configuration is inferred.

In the [double rectangle contact ledger](2026-12-20-double-rectangle-contact-ledger.md) this excludes both s=1 (one-cross disjoint peripheral prisms) and s=5 (whole 18-site core has 44 edges). The remaining residual matching sizes are 0,2,3,4,6. This is not a requirement that the whole graph contain a double rectangle, and other orientations from the conditional crossing bound must not be discarded.
