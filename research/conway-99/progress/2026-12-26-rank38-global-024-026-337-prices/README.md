# Three unconditional prices for the genuine 024/026/337 cover of rank 38

Zhang, Yongxian

Let L denote the number of actual unoriented 024 axes, T the number of actual **signed-unit** unoriented 026 axes, and B the physical positive-charge 337 count. The quantities are integer stocks of the entire graph; 121 and nonunit 026 may be present. With no family, symmetry, original-Hoffman or 123 restrictions,
```
B +    T + 200 L >= 594,
B + 25 T + 350 L >= 967,
B + 30 T + 100 L >= 621.
```
For example: if L=0, B+T>=594, with B>=967 when T=0. If L=1, B+T>=394. If B=T=0, **L>=7** (at least 14 oriented genuine 024 fields) even if the full raw 026 stock is nonempty. No whole existence branch is closed by these quantitative restrictions.

**Actual independent rows restored before optimizing.** Let g=G121. Every 121 reflection line supplies two positive-charge fields. Each edge has at most two lines; a double edge gives two different independent-shore 024 companions, and no actual unoriented 024 companion can be charged to two different double edges. Hence g<=1386+L in the whole domain. This uses the [all-rank two-direction cap](../2026-12-21-all-rank-two-direction-cap/README.md) and the [physical coedge inverse](../2026-12-21-orth121-independent024-price-one/README.md). The unrestricted native-box row T0<=2E6 is established in the [accompanying five-split theorem](../2026-12-26-024-coherent-splits-unit026/README.md). The sum g and the full raw 026 stock are not confused: T=L26−4g, with L26=G026/2.

On the true 026 axes make the graph of absolute ordinary inner product 16. This graph is K6-free at rank 38. Within a clique orient the axes positively toward the first; if any remaining pair had negative product, its sum would have square 20 but product 32 with the first, violating 32²<=26·20. Hence six clique vertices would have ordinary Gram 10I+16J, of determinant 10^5·106 congruent to 5 modulo seven. The [rank-38 physical residue space](../2026-12-24-rank38-projective26-pool.md) has dimension six, square determinant, and carries the reduced neutral products. A nonsingular matrix of nonsquare determinant cannot be the Gram of a basis there. Turán's theorem gives A16<=2T²/5 for the unordered pairs, also at T=0. The [signed-unit eta theorem](../2026-12-24-eta-true026/README.md) yields eta<=min(2D,3A16), where D is the unoriented 016 count. The [global D<=1732 bound](../2026-12-20-no-four-matched-cubes/README.md#6-counting-consequences) is used only here: 16N016+4D2<=55440, with N016=2D even, gives N016<=3464. For T<=53, 6T²/5<=(318/5)T; for T>=54, 2D<=3464<=(1732/27)T. Thus eta<=(1732/27)T globally. This is an upper bound on the **same** repeated incidences, not an additional supply.

Write n_q<=19 for the full number of 018 splits on each 016 axis, E10=sum n_q, eta=sum(n_q−17)_+. The unconditional relaxed inequalities are 17D+(1732/27)T−E10>=0 and 16E10+19(1732/27)T−2 sum mult16 W>=0; for the second retain sum n_q(17−n_q) and restore the negative excess at cost at most 19 each. No restriction is imposed on the 016 or 018 inventory.

The other non-base rows actually used are the true T nonnegativity, the [native 339 remainder](../2026-12-26-rank38-spread-price-11683/README.md) delta=C339−231−22J−S−E>=0, and the [physical unique-042 stock](../2026-12-25-rank38-unique-042-stock/README.md) A>=5107+560S−187E+1155J+110U+binom(J,2)+29m8. Here J=C222, S=C123−99, E the number of native 123s with a positive edge, U=C028/2−6S+E, A=C042/2, m8 the eight-intersection pairs of original blocks. For their original incidence degrees d_i, 99 sum d_i² >=(22J)² and sum d_i²=J²+21J+14m8, giving m8>=5J²/18−3J/2. Replace J² by the integer lower tangent (2k+1)J−k(k+1) at k=8 or 16 as in the verifier. These are whole-rank rows, not conditional on the existence of a four-spread or the absence of 024.

All remaining rows come from the unrestricted [221-coordinate atlas](../2026-12-24-rank38-global-small-shelf-prices/README.md). Both FZ and BZ are false; no omitted-shell equalities or absent-box coefficients are allowed in the receipts. The 134, 134, and 125 nonzero rational multipliers give strict rational lower bounds 593.3469..., 966.1010..., and 620.5318... before integer rounding. The verification audits all 221 original coordinates and the sign of every multiplier, with neither numerical optimization nor third-party libraries. Use the same pinned source.zip and original-221-verify.py as the [three-absence exclusion](../2026-12-26-rank38-true-024-026-337-cover/README.md):
```
python -I verify.py source.zip original-221-verify.py certificates.json
```


Independent cold replay: all three complete 221-coordinate certificates PASS.
