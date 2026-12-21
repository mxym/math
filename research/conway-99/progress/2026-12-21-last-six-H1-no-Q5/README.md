# One native Hoffman coclique rules out five negative-double native 339s on the terminal six-type face

Zhang, Yongxian

Assume rank 38 and the terminal six marking types {016,020,125,127,226,337}, with exactly one native Hoffman 22-coclique K. Let Q count the actual native charge-three, cost-39 fields with one negative double. Then Q≤4. No assumption about any negative triangles is made; H=1 remains open. This is not an upper bound on all 339 fields, nor a graph nonexistence theorem.

## Reason for the contradiction

The [scalar certificate](../2026-12-21-last-six-H1-Qsplit/README.md) gives Q≤5, and if Q=5 then T=0 under H=1. Here T=C123−99 is the population of nonliteral, genuine native 123 fields. Therefore E=0. Also J1=0: a genuine 339 with an edge among its single positives gives a genuine native 123 by the positive-edge reflection (equivalently the previously proved J1≤T+E). F and M are nonnegative physical flags with F+2M≤9T−5E, so F=M=0. These consequences are the only new equalities added to the existing marked-coclique chart. There is no lower or upper 337 population bound from the Q=5 census in this certificate.

Fix the actual K. Its fixed-axis degree δ, the number of other native Hoffman cocliques meeting it once, equals zero because H=1. Use the stable 143-coordinate marked resource chart and the 158 angular coordinates from the fixed-K audit (736eab6, 7a4ca8bc). Each fixed-axis row is generated from its original 179-column recurrence or orbit count, not chosen by an optimizer. The extra 137 inequalities used here are precisely the general all-Q, all-θ rows of 7a4ca8bc: the three `newrareQ` rows use true236 isolate lower bounds and the savings for one-isolate sources; `C137edgesGG` is the earlier positive-single edge budget. No paired-Q saving, new directional 236 estimate, or specific geometry of the five Q fields is assumption or input.

The enclosed 44 positive weights and 100 signed homogeneous equalities give the constant −1 on all 301 original coordinates. Since the common physical count coordinate is 1, this contradicts their simultaneous realization. The root graph parameters and the extent of the terminal face do not otherwise change.

## Replay

Run `python3 verify.py rank38-135040-transfer-reduced.json.gz station-atlas.tar.gz unrestricted.tar.gz convex.tar.gz stock.tar.gz joint.tar.gz`, using the public hash-matched inputs of e7f4e73 / 736eab6. The last four arguments may equally be their previously published extracted arrays. The sole additional assumption, T=0 when H=1,Q=5, was verified separately in the [Q=5 T=0 proof](../2026-12-21-last-six-H1-Qsplit/Q5-Tzero.md). Python standard library; no LP solver or search result is trusted. No private ceiling certificates are included or read.
