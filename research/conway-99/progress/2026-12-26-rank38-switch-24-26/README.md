# No twelve switches in fourteen groups; the nine-in-fifteen alternative pays actual 024, 020 and 042

Zhang, Yongxian

Use genuine 337 fields with the same physical pair of positive sites P at rank 38. Two fields are short when their exchanged negative-set radius is ≤18 and long otherwise. There is **no** induced subfamily of 26 sources consisting of twelve short pairs and two singletons, with all cross-pair distances long. In fact, in fourteen nonempty mutually cross-long groups at most eleven groups can contain two or more sources. There is no missing-color or clean-hat hypothesis. This excludes 26/12, **not every way to have 26 sources at the same P**.

Nine short pairs and six singletons among 24 sources, the extremal fifteen-group matching, are not excluded without more information. They are all good, use exactly one true radius-12 exchange and at least two true radius-10 exchanges, and use **twenty distinct original-native signed-unit 042 lines**. Therefore the entire 24/9 matching disappears in any absence of genuine 024. The finite possibilities actually split as follows:

|r8|r10|r12|genuine native r21 pairs|finite representatives|
|--:|--:|--:|--:|--:|
|6|2|1|20|4|
|0|8|1|20|1|

In the first row the six realized oriented 016 difference fields have *one and the same directed native residue* and ordinary pair product +2 for every one of their fifteen pairs. They therefore have fifteen distinct original-native norm-28 difference lines by the all-rank [016 Sidon theorem](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-24-all-016-sidon). These 028s are not all presumed signed-unit. The five finite representatives are necessary, not constructed graphs.

## Complete domains and physical bills

For t groups with k doubled and others single, V is four times the mean of the excess sums of all corners, plus the k internal radii; L is the physical sum of (r−19) over *all* t+k vertices' pairs. We use the unrestricted [physical-sum verifier and station-shift caps](https://github.com/mxym/math/commit/53126edc656ea0b1e871390e23c10d8d6c923ea0). For fourteen groups k=12, all switches must be short: splitting a long switch would leave fifteen groups with eleven doubles, impossible by the same predecessor. The V cap is 225; every corner has excess between its minimum w and 50. For fifteen groups k=9 a long switch would instead leave sixteen groups with eight doubles, impossible; the caps are V≤221 and corner excess ≤51. The true all-family cap on L is respectively −11 (at 26) and +1 (at 24); at 24, a single bad lowers it to at most −5.

If a switches are Fano (radius seven), their pairwise ordinary products have absolute value ≥1. Matching floor(a/2) disjoint switch pairs and choosing their correlated signs gives the predecessor bound V≥4w+8k−a+floor(a/2). Thus w≤33 at 14/12 and w≤38 at 15/9. The [native threshold theorem](https://github.com/mxym/math/commit/f7d4570b6bfe4e4740463823e979314219c200b6) shows the minimum corners contain four orthogonal directions (respective no-four floors 39 and 46).

We cover the maximum-frame cases independently. Below five orthogonal vectors use the complete weighted Gram generator from the threshold theorem, with no zero 5-clique: exactly 148 finite Gram types at fourteen, and 127 at fifteen. For each type rebuild actual vectors explicitly. Passing from an actual family to this particular embedding loses no alternative-slot possibilities. The four orthogonal labels span a nondegenerate four-space of square discriminant. Its two-dimensional orthogonal complement has square discriminant too, hence is anisotropic over F7 since −1 is nonsquare. Every subspace of that complement is nondegenerate. The full span of the actual labels thus has dimension equal to the rank of its Gram. Two embeddings give an isometry of labelled spans and this extends to their six-spaces: the complements have the same dimension and discriminant, by diagonalization (two nonsquares can be replaced by two squares as in the threshold verifier). Tests on alternate labels depend only on the Gram, equality of vectors, and their physical internal radii.

If five but not six orthogonal labels occur, take a normalized five-frame; for six take a full normalized frame. The [original five/six-frame generators](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) supply 1120/742 and 1220/982 charts respectively at our thresholds. Possible overlap of these relaxations is harmless. The optional five arguments below allow comparison of the checked-in five/six inputs against those generators. No exhaustiveness of an initial list of example graphs is assumed.

For every mother enumerate all k moving slots, lifts r∈[7,18], and all native norm-four alternate vectors. Enforce true V,L simultaneously with the full corner interval and the actual 014/016 angle restrictions, as in the cited six-switch checker. In the complete 14/12 domain no choices survive; in 15/9 only (V,L)=(220,1) survives. Since L≤−5 whenever any source is bad, all 24 must be good. Computing each actual edge in the five remaining records gives the table. On radius eight the signed finite difference is x_i−u_i, and the ordinary product of two such moves is minus the corner's mixed second difference; both signs and the common directed bin are checked. Each of the 20 equal-residue cross pairs is long with r=21, hence its actual difference is a genuine native, signed-unit norm-42 field. No two pairs at P use the same line: they would form an inscribed rectangle with one side square 42 and the other at least 14, giving a diagonal of square ≥56, but all same-P source differences have square ≤50. This proof does not assume the 24-set actually exists.

## Whole-graph transfer

Let B be the number of real 337 fields, N the number of short co-positive source pairs, H26 the number of real bad sources, E12 the count of true short source pairs with r=12, and X the union of r=10, r=12, and original-native r=14 pairs. On the whole rank, simultaneously,
~~~
        N ≥ 2B−162162,           3N ≥ 5B−386694,
        4N+E12 ≥ 7B−544698,      3N+X ≥ 5B−382536,
        24N ≥ 40B+H26−3093552.
~~~
More precisely the third row tariff may replace E12 by K24, the number of whole roots with the exact 24/9 matching: the peeling of any vertex of short degree ≥2 gains at least one on 4N−7m. A K24 root spends its own r12, and at least two r10 across P. In the entire no018/no026 entry the [true native 042 all-root reuse cap](https://github.com/mxym/math/commit/ffa471f71a9d8a07c3c74b156ec698b245697ecb) also gives 20K24≤57U42, where U42 counts actual unoriented native signed-unit 042s. The latter cap is not used outside its original entry.

For detail, strip vertices of degree ≥2 until a matching remains. With t components, k edges, m=t+k, the caps for t=14..18 are 11,9,6,4,1. Thus 2m−k≤39 and 5m−3k≤93, the latter with equality only at 24/9 and 21/4. Both matching types pay one X and consist entirely of good sources by this paper and the [21-source inverse](https://github.com/mxym/math/commit/29274c9c38eabdeca7979d5e07ef344a40f0873c). Only the 24/9 matching exceeds 7m−4k=131. For the H26 row use the earlier exact cap z on bad groups, giving at most z+min(z,k) bad sources; the verifier checks that this is ≤8(3k−5m+93) away from the two all-good equality types. Each reinserted vertex adds at least two real short edges, so the costs are preserved even when restoring a bad vertex. Sum over all 4158 possible positive root pairs. These inequalities and required physical receipts do not themselves close a whole branch.

Replay: `python3 -I -B verify.py NATIVE_GRAM_FLOOR` where the argument is the committed f7d4570b directory. To reproduce the five/six inputs, append the same four source dependencies SHORT_CIRCLE/verify.py FULL_FIBER/verify.py BROAD_COMPONENT_DIR EIGHT_FOR_ELEVEN/anchors.py of the previous verifier. C++17 and standard Python; no solver.
