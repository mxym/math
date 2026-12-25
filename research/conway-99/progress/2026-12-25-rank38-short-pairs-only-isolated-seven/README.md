# Physical short 337 pairs: only isolated radius-seven pairs can incur a surcharge

Zhang, Yongxian

Assume binary rank 38 and no genuine 026. Fix a nonadjacent positive pair and any family of m distinct genuine 337 markers with that positive pair. Join two sources when their exchange radius is at most 18. Write N for the number of edges in this short graph, and I7 for the number of its **isolated two-vertex components** whose single edge has radius exactly seven. Then

**3N + I7 ≥ 4m − 73.**

In particular the clean price 3N ≥ 4m − 73 allows arbitrary radii eight, nine and twelve whenever radius seven does not occur. N counts unordered actual source pairs, not directions or weighted deficit units.

## The missing fifteen-group cube

Use the [broad component prices and their physical four-block bounds](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775). A group has one or two possible genuine sources, and all pairs between different groups are long (radius ≥19). For fifteen groups, if 14 selected groups have switches of radii r_i, take uniform independent choices of the two endpoints, and keep the representative of the fifteenth group fixed. If W is the total native weight of the resulting long transversal, its four-block span and the native-chart bound give

    4 E(W) + sum r_i ≤ 226,    W ≥ 24.

We claim that whenever two chosen switches both have radius eight, the four W-values in every face varying just those two switches sum to at least 114. It suffices to examine a face minimum of W≤28. The published native-chart lower bounds for three/four/five orthogonal axes exclude all such configurations except the six-axis chart with at most one additional off-axis digit. The verifier enumerates the axis multiplicities, both signs on each axis and every possible norm-four off-axis six-digit vector. The digit convention is that the pair weight is the least residue of four times the scalar product modulo seven. It enumerates two replacement digits having weight three with the entries to be replaced, as required at radius eight. Replacements of two physical entries with the same old digit are included if its multiplicity is at least two. If w is the minimum and d_i,d_j its respective one-switch increments, the fourth corner is

    w + d_i + d_j + weight(new_i,new_j) − weight(new_i,old_j)
                    − weight(old_i,new_j) + weight(old_i,old_j).

All four corners are at least w and at most the physical four-block upper L(15). Ignoring some feasibility conditions only enlarges the search. No four-corner sum ≤113 exists.

Suppose all 14 radii are ≥8. If two are eight, their face bound implies 4 E(W)≥114, while the span is at least 112. Equality forces all fourteen radii to be eight and the mean of W on every two-coordinate face to be 114/4. This is impossible: W, a sum over pairs of groups, has Walsh degree at most two on the choice cube. Every nonconstant Walsh character of degree one or two omits some pair of the fourteen variables; averaging over that omitted pair retains its coefficient, whereas each such average is the constant 114/4. Thus W would be constantly 28.5 although it is integral.

If instead at most one switch has radius eight and at least one has radius nine, pair transversals along that nine-switch. Both cannot have W≤27: the exhaustive small-weight charts below 28 are pure six-axis charts; removing the switched entry preserves at least five orthogonal lines, determining the sixth. In a shared chart every pair of entries has weight 0, 2 or 5, not the 4 required by radius nine. The two W-values therefore sum to at least 24+28. Thus 4 E(W)≥104 and the span is ≥8+13·9, already too high. In the remaining case at most one radius is eight and none is nine, the span is ≥8+13·10>130. This proves there are at most thirteen switches in fifteen groups when radius seven is absent.

## From the cube to arbitrary short graphs

First suppose there are no radius-seven pairs. Delete any vertex of degree d≥2. Restoring it adds d edges for just one source, and 3d≥4, so it is enough by induction to prove the affine price when the remaining short graph is a matching and isolated vertices. If s edges remain, take t=m−s groups corresponding to the connected components. Each transversal is all-long, and nineteen all-long sources are impossible. The desired condition is s≤73−4t. For t≤14 this follows from s≤t. For t=15,16,17,18 the bounds are respectively 13,9,5,1: the first is new above, the latter three follow from the linked broad component certificate and the published twenty-source theorem.

In general, in each original component with n≥3 containing a radius-seven edge retain only a maximum independent set of size u, deleting the other n−u vertices together with its e edges. One has 3e≥4(n−u): for a tree u≥ceil(n/2), and otherwise e≥n and random vertex ordering gives u≥sum_v 1/(deg(v)+1)≥n²/(2e+n). In each original component counted by I7, delete just one endpoint. No other components require change. The reduced family contains no radius-seven pair. Restoring an affected larger component pays for all its vertices, while each of the I7 components restored costs a deficit of just one. This proves the stated price with exactly the original isolated-component convention.

## Actual global consequences

There are 4,158 nonedge positive pairs. In the fourth entry (neither genuine 018 nor genuine 026), if genuine 121 is absent, each same-positive radius-seven exchange is impossible by the [physical midpoint theorem](../2026-12-20-conway-337-common-pair-midpoint/). The [whole-subbranch price](https://github.com/mxym/math/commit/65a7e60992e8da1d7d4c689b0b386575aa04c637) gives B≥89,493 actual 337. Hence **N ≥ (4·89,493 − 73·4,158)/3 = 18,146 actual short pairs**, with genuine 230 and 024 allowed. The same hard count previously required an extra absence of 230. With 121 present use the actual I7 surcharge, summed fiber by fiber. These are necessary inventories, not an exclusion of the full fourth branch.

Cold replay, Python 3 standard library, assertions enabled (both dependencies are content-pinned):

    python -I verify.py /path/to/fourth-short-circle/verify.py /path/to/full-fiber-price/verify.py
