# Simultaneous true 026/337 path and triangle marks in the original rank-38 coordinates

Zhang, Yongxian

No marker family is assumed absent. Write B for the true 337 population and T for the number of **unoriented signed-unit** 026 lines. Define two different graph counts:

* H is the number of actual 337 fields with one zero common neighbor of their two positive sites. The common zero, if present, is unique, so H also counts marked zero hats.
* C is the total number of actual 337 occurrences of a triangle of values (1,0,0). A field can contribute more than one triangle. The dirty-field count is not C.

The rank-free [two marked bijections](../2026-12-20-unit-26-37-transport.md) identify H with occurrences of a negative induced three-vertex path in an oriented unit 026 and C with negative edges having a zero triangle cap in an oriented unit 026. At rank 38 the **exact physical counts** in the original unscaled 221-coordinate chart are

    H = 2,860,704 atom2813,     C = 238,392 atom3703.

In particular neither is an ambient 026-shell coefficient or T. For the two-edge path with its center at position 1 the canonical W orbits of (3,37;1,0,1) and (0,26;−1,−1,−1) coincide at 2813. There are 99(91−7)=8316 unordered induced paths, because the fourteen neighbors of each center induce a matching of size seven. For a triangle the orbits of (3,37;1,0,0) and (0,26;0,−1,−1) coincide at 3703. The triangle's exceptional site can occupy any one of three positions, giving 231×3=693 stations. The ordinary W graph-count scale here is 344 in both cases. No factor two for the sign or for exchanging the equal sites is needed. Raw neutral nonunits cannot contribute at either marked station: adding the three-site D translate gives a genuine charge-three norm-37 field, and the known **inverse** from such a marked genuine field is always signed-unit. The sign convention is the negative 026 edge/path, not both signs on each occurrence.

Let E be the same-shore negative-edge incidences over the oriented genuine 026 population, so E=2 times the sum of the common per-shore edge number over unoriented T. The rank-38 [physical edge correction](../2026-12-24-unrestricted-slot-exact-edge-ledger/README.md) gives E=238392 atom478−12G121. Absent the correction the raw edge atom can count nonunit fields. The following graph restrictions themselves hold at every rank:

    H ≤ B,     H ≤ 2T,     C+2H ≤ E ≤ 8T,
    E+2H ≤ 10T,      C+4H ≤ 10T,      C+2H ≤ 4B.

For one unoriented axis write s for the total number of monochrome three-vertex path components on its two shores, e for their common edge number, and c for the total number of same-shore edges capped at zero. Each shore has at most one path; e≤4 and the two shores cannot both have paths at e=4. Each of the two edges of a path must be capped in the opposite shore by the marked bijection. Thus c+2s≤2e, 2e+2s≤10. Sum over actual axes; these flags have their true multiplicities.

At either positive site p of a 337 exactly four neighbors are zero: the two positives are nonadjacent, and the signed adjacency equation requires ten negative neighbors. The triangles through p correspond to a matching on the fourteen neighbors, so at most two zero-zero pairs are possible there. If a common zero h is present it cannot belong to any such pair at either positive site: a positive-zero-zero triangle cannot contain a neighbor of the *other* positive site. This eliminates h on both sides, leaving at most one zero-zero pair per root. Summing the resulting four-or-two bound gives the last inequality. In particular the number of fields satisfying **both** of the clean-root properties is at least max(0,B−H−C); no additivity of the two failure sets is assumed. For a root-dependent theorem, cleanliness must still be checked on its specific sources and not promoted to a global absence. No entry is excluded by these identities.

Run python -I verify.py with the public [unchanged rank-38 scalar replay archive](../2026-12-21-rank38-six-type-convex/replay.tar.gz) as its only argument. Python standard library only; the canonical station translations, automorphisms and counts are recomputed using exact fractions.
