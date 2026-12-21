# Rank 38: eleven 337 fields now forced on one positive pair

Zhang, Yongxian

**Primary result.** If a rank-38 candidate has neither unit 018 nor unit 026, it has at least **42,280** different 337 fields, breaking the ten-per-nonedge threshold 41,580. Consequently eleven share a positive pair. Moreover there are at least **700** unordered, same-positive-pair 337 pairs jointly eligible in some maximal extension. Their extensions can differ; this does not give eleven fields in one extension. This is a conditional global consequence, not a nonexistence proof.

The rank-38 unrestricted sum N018+N026+N337 is at least **3,825**. If 018 and 337 are absent, N026 is at least **91,352**. With 018,026,016 absent N337≥65,021 (16 on some positive pair). If 018,026 and 020 are absent, N337≥52,696; with 018,026 and 121 absent, N337≥58,795. Without 026 and 337, N018+N020≥4,476; without 020 and 127, N018+N026≥4,996. These are actual graph-wide oriented fields, normalized as in the rank-38 138-coordinate chart (factor 344). For type 337 the two positives pick an unordered nonedge; neutral units count both signs. The chart's exact primary lower bound is 12683929/300.

## Joint physical inequality

At a physical positive root edge e let m be the number of reflection directions, paired positive-charge 121 fields, and let theta count its common wing mate edges, equivalently the prisms for which e is a rung. Write a,b for the two six-bit parity class sizes and gamma=C(a,2)+C(b,2). Use the earlier unconditional disjointness and angle theorems, the rank-38 eight-direction cap, the four-tied-axis bound, and the rank-free signed-four plus opposite-two obstruction from the 8,060 proof. A common choice of coordinate signs may be used to arrange the alternating matching components as tied bits on their sets of axes, up to a common antipodal orientation. A simultaneous bit flip on any coordinate preserves the parity partition up to exchange, distance three, and signed zero-sum relations among the wing sign vectors. The possible component sizes form an integer partition of six; the number of singletons is theta. Distinct projective words differ by distance 2,3,4; opposite parities have distance exactly 3.

**Seven or eight directions cost much more.** If seven have at least two of each parity, their split is 4+3 or 5+2. Flip one coordinate if needed so the larger class is even. Exact enumeration of the 16 projective even words shows every four-set admitting at least three opposite distance-three partners has a signed four-term zero sum; and every five-set admitting at least two contains such a signed four. This is forbidden in the presence of the two opposite directions: their anticomplete cycles and the root triangle saturate the 15 zero sites of the resulting neutral norm-24 field, contradicting crossings between the opposite cycles (published signed-four obstruction). Eight with two or more on each shore contains such a seven. Hence gamma≥15 at seven, ≥21 at eight.

The short exact file `word_hull.py` enumerates component partitions and distinct projective word subsets, discards the above splits, and checks three inequalities state by state:
```
gamma + 2 theta + 6   >= 3m
gamma + 2 theta + 18  >= 6m
2 gamma + 5 theta + 48 >= 15m.
```
It uses m≤4 for theta≤3, m≤6 for theta=4, m≤8 for theta=6; theta=5 is impossible. No assertion is made that the retained states are realizable.

For the sharp price used in this paper, **one unit-020 line is charged by at most ten physical root edges**. Recall the established independent-shore and isolated-root theorem: a same-parity pair yields a neutral norm-20 difference on independent signs, and for a fixed difference line the usable physical root edges are disjoint. At any fixed root/difference there is at most one realizing pair of directions, as the inner product with an endpoint separates it from disjoint pairs and shared endpoints. Each realizing edge has two distinct switched wing-mate edges at each endpoint, four distinct signed support edges whose caps are the corresponding root endpoints. The support has ten positive and ten negative sites, each with four opposite signed neighbors, thus 40 support edges. Different realizing roots have disjoint endpoints, and each support edge has just one triangle cap (lambda=1), so four edges per root gives at most ten roots. Thus 2 sum gamma≤10N020, the factor two accounting for the two orientations of each line. This does not require a proposed smaller finite cap.

Sum the three inequalities using N121=2 sum m and sum theta=3P≤3·839 over 693 edges. In uniform notation, for (A,B,C)=(3,2,6),(6,2,18),(15/2,5/2,24),
```
A N121 <= 10 N020 + 6 B·839 + 1386 C .
```
The older one-dimensional inequalities jN121≤10N020+1386j(j+1) and N121≤8900 also remain valid. All these rows are *graph-wide*. The no026-only raw234−22U121−2U337≥0 row is used only with the corresponding absence and remains a separate unit-transition theorem. The exact-dual checker re-sums all positive terms and validates every new normalization. The independent rank-38 finite-space theorem bounds a pairwise non-coeligible family by ten. In any positive-pair fiber with n fields and e jointly eligible unordered pairs, removing at most one vertex per edge leaves an independent set, so n≤10+e. Summing over 4158 nonadjacent positive pairs gives total e≥42280−41580=700.

Extract `replay.tar.gz`, then run `python3 word_hull.py && python3 verify.py` with the included `exact.json.gz`. Both checkers use only the standard library and exact arithmetic. The finite ten-line compatibility bound and the preceding physical theorems are mathematical prerequisites; they are not silently re-proved by the chart replay.


Replay SHA-256: `7a6fb4158f8a4f702f051df69273918527610150fa8a4b0e0ca23295bc081224`.

Prerequisites: [rank-38 baseline chart](../2026-12-21-rank38-chart-8900/README.md), [zero-sum obstruction](../2026-12-21-cost21-rank42-8060.md), [four crossings](../2026-12-21-dark-four-crossings/README.md), [price ten](../2026-12-21-norm20-twelve-roots.md), and [ten-line compatibility bound](../2026-12-21-rank38-ten-noncoeligible-337.md).
