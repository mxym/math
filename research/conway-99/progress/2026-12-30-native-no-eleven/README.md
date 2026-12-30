# No binary word of weight eleven among original-native Hoffman sets

Zhang, Yongxian

In any hypothetical Conway graph of seven-rank 38, regardless of the genuine marker palette, the binary incidence vectors of eleven distinct original-native Hoffman 22-cocliques cannot sum to zero. The final nine-cycle shape is excluded by comparing **27 with 18**. This is a theorem about actual binary dependencies, not just a statement about the rank of the centered real Gram matrix. It does not by itself exclude rank 38.

The [eleven-word census and first exception removal](https://github.com/mxym/math/commit/5b0e283d7cba2fceec4ed55f12e765f3d4cb5c32) leave a five-cycle or a nine-cycle in the graph of singleton intersections; all other pairs intersect in eight. The [native 123 star bound](https://github.com/mxym/math/commit/f7d7b9914a0afc2791bf848474fbae6134f4d275) already excludes the five-cycle. Suppose there is a nine-cycle, with cocliques D_0,…,D_8 in cyclic order and two isolates C,C′. Indices below are modulo 9; indicators and cocliques use the same names.

**Signed fields determined by the word.** Let M be the 11×11 intersection matrix (diagonal 22, cycle edge 1, everything else 8). Choose a sign vector s with six plus signs and five minus signs. If sᵀMs=92, the field Y_s=Σs_jχ_j/2 is integral (the binary word), original-native (2 is invertible modulo 7), of mass +11 and squared norm 23. As proved in the [eleven-word invoice](https://github.com/mxym/math/commit/b3f12cbbef828016f427183b64106e1ed312d95f), all 36 such signs have an entry 11 in Ms/2. Thus none can be a literal minus-station, and all are genuine signed-unit native 123 fields. No atom-count upper bound and no absence of another marker family are used. Write Y_i for the field with pluses on the six consecutive cycle labels from D_i through D_{i+5}. The two endpoint labels are actual neighbor sums: D_i−Y_i and D_{i+5}−Y_i are also among these 36 fields, and each has dot product −12 with Y_i. The checker verifies these identities as additions of sign vectors (not just matching norms).

**Two incidence totals.** For each physical station x let k_x=0 unless x∈C∩C′, in which case it is the number of the nine D_i containing x. Let h_x count the arcs i for which x∈D_i∩D_{i+5} and Y_i(x)=0. Then
~~~
Σ_x k_x = Σ_i |C∩C′∩D_i| ≥ 27,
Σ_x h_x = Σ_i |D_i∩D_{i+5}∩{Y_i=0}| ≤ 9.
~~~
For the first inequality each triple meets pairwise in eight; the [rank-free three-coclique theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md) gives intersection 3 or 4. For the second, the two distinct negative-12 partners at center Y_i have these two cocliques as their edge labels. Their zero-layer pieces U_j meet in at most one by the pointwise two-leaf argument of the star bound. In brief, let B be the seventeen positive sites of Y_i and A_j the six sites of B missed by each label. If m=|A_1∩A_2|, their positive portions overlap in 5+m sites; thus their zero portions overlap in 3−m. Each site in the latter intersection needs at least two neighbors in B, both of which must lie in A_1∩A_2 by independence of the labels. This proves the required bound without using the five-leaf contradiction.

**A finite pointwise identity.** At a point with binary mark b, its membership mask in the eleven sets, b has even weight. For any plus-mask s above, Y_s(b)=|s∩b|−|b|/2. Enumerate every one of the 1,024 even masks and retain precisely those for which all 36 values lie in {−1,0,1}; this relaxes other conditions an actual station must satisfy. The surviving masks give the following exhaustive table:
~~~
(k_x,h_x)      (0,0)  (2,1)  (4,2)  (6,3)  (8,4)
number of masks  229      9     27     30      9
~~~
In particular k_x=2h_x on each individual station of any realization. No orbit multiplicity, prescribed global mask count, or graph automorphism is assumed. Addition over the 99 stations gives 27≤Σk_x=2Σh_x≤18, impossible.

**Reproduction:** `python3 -IB verify.py` checks all 462 signings, the two children on each of the nine arcs, and all pointwise mask evaluations in the table. It uses only the Python standard library.
