# All exterior 024 products are even; at most 22 lines outside one actual 444

Zhang, Yongxian

For any genuine 444 in any putative SRG(99,14,1,2), every pair of distinct 024 lines in its 55-site complement B has absolute product in **{0,2,4,6,8}**. There are at most **22** such lines in total, or at most **16** when their real span has dimension at most seven. No rank or missing-marker assumption is made.

We prove the new exclusions of products 1,3,5. The exclusions of the higher products follow from the [no-ten theorem](../2026-12-31-444-exterior-no-ten/README.md), [no-nine theorem](../2026-12-31-444-exterior-no-nine/README.md), and [nonunit minimum 38 and no seven](../2026-12-31-444-exterior-unit36/README.md).

**Intersections.** Choose the signs with j=f·g≥0. Both fields are signed-unit, with two independent shores of twelve each. On W the fields agree, on X they are opposite; U and V support only f and only g. Write X_s for the f-sign s part of X. The doubles of h=f−g occur exactly on X. If h is signed-unit then j=|W|, and for j≤9 this is even by the no-nine paper's blind-core sign balance. Otherwise, for t=|X|, we have |W|=j+t, |U|=|V|=24−j−2t, h²=48−2j. Put p=|X_+|, n=|X_-|, so t=p+n, and let m be each signed mass of h. The [weighted pair bound](../2026-12-31-444-exterior-unit36/README.md) gives
~~~
  m=24−j−p−n≥12,     p,n≥2,
  (m−11)(m−12) ≥ max(16p−12n,16n−12p).
~~~
Each double is adjacent to at least two opposite doubles, since it needs eight units from six B neighbors. If the smaller double shore has just two, every opposite double is a common neighbor of that pair and there are at most two of them. This deletes all unequal shapes with min(p,n)=2. Up to sign, the remaining shapes at j=1,3 are exactly (2,2),(3,3); at j=5 only (2,2) remains.

**Odd products with opposed sites.** For these shapes write p=n=k=2 or 3. Let E_X count edges within X. For k=2 the induced graph is K₂,₂, so E_X=4. For k=3 each side has three vertices of degrees at least two, at most one of degree three (two degree-three vertices would share three neighbors). Thus E_X≤7. Every x∈X_s must have four f-opposite neighbors. None belongs to W: a W-vertex would have the same sign as x in f or in g, both impossible. Each site in U_{−s} has at most one X_s neighbor: they all have the same g-sign and the U-site's g-height is at most one. Thus each U shore has at least t₀=4k−E_X distinct height-one stations: t₀≥4 for k=2, t₀≥5 for k=3.

Write u_s=|U_s| and a_s for the corresponding number with g-height one. If z_s counts U_s-to-W edges and e_s the edges from U_s to V_{−s}, then a_s=z_s+e_s by counting g-neighbors of sign −s (no U_s site can see X_s). The only edges within a single h-sign are precisely those counted by e_s: an h-double has no h-same-sign neighbor since it would agree with that neighbor in f or in g. All endpoints of those edges have unit weight. The two h-shores have equal squared mass because they have equal total mass and p=n. The two equations from Ah=−4h, weighted by h⁺ and h⁻, respectively show e_+=e_−: the weighted cross-edge sum minus 2e_s equals four times that shore's squared mass. Counting internal U edges from either side now gives
~~~
   4u_+−z_+−(4k−E_X) = 4u_−−z_−−(4k−E_X),     a_−−a_+=4(u_−−u_+).
~~~
The larger U shore therefore needs at least t₀+4d height-one sites, where d is the difference in shore sizes. For completeness the same seven-blind-site budget as in the no-nine theorem also holds here: if u is the smaller U-shore size and L the number of larger-shore U stations blind to g, then the smaller shore has L+3d blind stations, and u≤4L+(7−2L−3d). The other blind sites miss the whole f support, because K_g misses W and X; each sees at most one smaller-shore site. Every U site needs a blind neighbor by the 127 equation or by nonisolation, exactly as before. If 2L+3d=7 then all of K_g is inside U; the two blind-shore sizes have to be 3 and 4 since K_g induces P₄+P₃.

For k=2 the private sizes at j=5,3,1 are 11,13,15. If their odd size is 11 or 13, even the closest split 5:6 or 6:7 cannot furnish at least four height-one sites on the smaller side and four more on the larger; a greater imbalance only worsens the deficit. At size 15 the blind budget prohibits an odd split with both sides at least four: d≥2 would imply u≤1, whereas d=1 allows u≤6 (L=2 would split K_g as 5:2). For k=3 the sizes at j=3,1 are 9 and 11. The former cannot hold two five-site quotas; the latter's 5:6 split cannot fit four additional height-one stations on the larger side. This exhausts all odd cases.

**Joint physical and real frame count.** For j=0,2,4,6,8, enumeration of the same weighted pair bound gives respectively p+n≤8,6,4,0,0 (the signed-unit case always has p=n=0). Hence the physical intersection s of the two 24-site supports satisfies
~~~
 j         0   2   4   6   8
 s ≤      16  14  12   6   8
~~~
In particular 8s+j²≤128. Its slack is either zero, requiring (j,s)=(0,16) or (8,8), or at least twelve: s=j+2(p+n) and each row has the indicated integer upper bound.

For N lines, sum the ordered intersection counts (including each diagonal with s=24). Cauchy over all 55 coordinates gives at least 576N²/55. The ordered sum of squared Gram entries is at least 576N²/D, where D is any upper bound on the real span dimension. Adding the two estimates with the weights above gives
~~~
     N ≤ 80 / (576/55+72/D−16).
~~~
This gives at most 23 for D=8 and at most 16 for D=7. If N=23, the integer occupancies across the 55 sites sum to 552; balancing them gives at least 53·binom(10,2)+2·binom(11,2)=2495 unordered inter-line intersections. The unordered sum of squared products is at least 576(23²/8−23)/2=12420. Thus the total slack in 8s+j²≤128 over the 253 pairs is at most four. All pairs must have zero slack, so the sum of squared products is a multiple of 64 strictly between 12419 and 12425. No such multiple exists. This proves the bound 22. It counts complete lines for the fixed real 444, not roots with their signs or disjoint subfamilies.

Run `python3 -IB verify.py` for the weighted double tables, odd private shore budgets, physical pair tariffs and final integer rounding.

