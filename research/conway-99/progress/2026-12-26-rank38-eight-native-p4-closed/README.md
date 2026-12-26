# Exclusion of the four complementary 123 pairs in the rank-38 N=8 layer

Zhang, Yongxian

Work on the two fourth-entry supports with no true 018, 026 or 125, in the N=8 layer. Let D be the number of ordinary unoriented 016s. The [physical station and original-coordinate bound](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) gives D≥412, all eight genuine native 123 fields perpendicular to every 016, and all eight positive shores independent. The graph of product 9 between different 123s **cannot be the complete four-partite graph with parts of size two and all four absent edges representing product −5.** This rules out this full native Gram type, not the entire N=8 layer.

## The exact 42 initial station types and their 40 directed edge orbits

Label the pairs (Y0,Y1),…,(Y6,Y7). Distinct-pair products are 9, each within-pair product is −5, and each own squared norm is 23. All four sums Y0+Y1=Y2+Y3=Y4+Y5=Y6+Y7 are literally equal: the sums have square 36, and the dot of any two is 4×9=36. At a graph site the common pair sum is an integer in [−2,2].

No two different pairs can show opposite signs across those fields at a site: for product 9 the actual native difference has norm 28. A nonunit native norm-28 field would be ±(d_s−Y_i) by [actual nonunit inversion](../2026-12-26-native-016-contrast/README.md), contrary to every Y being perpendicular to every 016 and every station indicated here being supported by some 016 ([D_v≥24 suffices](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058)). Thus the difference has no double entry. Likewise two fields of product −5 cannot both be positive at p: as in the [nine-field proof](https://github.com/mxym/math/commit/454843083188b11a232c0e59932cd4719c8413d7), Y+Y′−d_p is native of cost 23, either a genuine 123 implying d_p is perpendicular to every 016, or a station d_q requiring p∼q and all sources through p to contain q (at most 20). Both are impossible here.

Consequently the only necessary signed site words are: all minus; one minus and one zero in each pair; one split plus/minus pair with the other six sites zero; all zero; or one plus and one zero in each pair. There are exactly 1+16+8+1+16=42 such labelled words. Two adjacent sites cannot both be plus for the same Y (independent positive shore). Use this sole edge compatibility; no spectral/floating-point filtering in the verifier. Average over the 384 relabelings permuting pairs and independently swapping the two entries in each. They group the sites into five classes and the allowed ordered pairs of words into 40 directed edge classes. Averaging an actual instance over these labelings is valid for a necessary inequality without any hypothesis that the graph itself has automorphisms.

## Local physical prices

Write R_uv for the number of 016s through an actual edge, ε_uv=20−R_uv, and s_p=70−D_p for the single-site deficit. They are nonnegative integers and satisfy Σ_{v~p} ε_pv=4s_p and Σ s_p=6930−16D. At any positive point p of one Y let S be its six negative neighbors. For an 016 through p, the number k of its four tips in S is at most two. Whenever k=2, the source separates p and another positive site of Y by the [two-tip core theorem](https://github.com/mxym/math/commit/454843083188b11a232c0e59932cd4719c8413d7). The five other positive points of Y are nonadjacent to p and each can be separated from p by at most five sources ([nonedge cap](https://github.com/mxym/math/commit/6eae8ef6a2685b4352da16569fb1f211ff651fcb)). Thus Σ_{q∈S} R_pq ≤ D_p+25, or Σ_{q∈S} ε_pq ≥25+s_p. Nonnegativity and Σ_{v~p} ε_pv=4s_p give **s_p≥9**.

There are 60 independent transversal neighbor triples at p containing a fixed tip q and exactly 3R_pq occupied by 016. For q∈S all transversal triples inside S are missing (k≤2). If S is independent, the ten such triples through q force ε_pq≥4. If S includes an adjacent pair, that pair is Y's unique negative edge and has at most one positive cap p in the entire graph. At that root the two ends lose their mutual mate and each still has six necessary missing triples, so each ε≥2. Each of the remaining four tips has nine necessary missing triples, hence ε≥3. Therefore the sum of max(4−ε_pq,0) across all directed positive-to-negative edges and all eight Ys is ≤8×8=64. All these prices concern actual rooted incidences, not independent choices of estimated maxima.

## Exact replay

Use nonnegative variables for site counts and sums of s (five each); and ordered-edge counts, sums of ε, and sums of max(4−ε,0) (40 each). At each root class the verifier averages over its stabilizer: 14 neighbors, summed deficit 4s, A Y=−2·1−4Y, the local negative match degree at most one, and the positive deficit inequalities above. Edge reversal preserves each of the three quantities. For each source the site totals are six positive and seventeen negative, and each pair's signed dot is prescribed. Across all eight there are precisely sixteen ordered within-negative matching edges, counting source multiplicity. These are elementary necessary constraints on every physical realization.

Run `python3 -IB verify.py`. The independent standard-library verifier reconstructs all rows from the five signed classes and exact rational orbit averages. Built-in rational multipliers give an entrywise valid lower price for the sum of the five site deficits on all 130 nonnegative variables:
`
Σ_v s_v ≥ 5374/15 > 338 ≥ 6930−16D = Σ_v s_v.
`
No optimizer, input archive, iteration cutoff or assignment of unsupported graph labels is used. Unused zero rows in the verifier merely retain stable certificate numbering.
Independent cold replay PASS: five site classes, forty directed edge orbits, 130 variables and exact lower deficit 5374/15>338. Exit status 0.
