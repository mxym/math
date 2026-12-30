# Sparse 339 receipts versus the singleton graph spectrum: no J=28 on kw

Zhang, Yongxian

At original 7-rank 38, on the support with exactly genuine 018, 024, 026 and 230, the number J of original-native Hoffman 22-sets satisfies **18≤J≤27**. We exclude J=28. Neither this support nor the full mixed 018/026 entrance is excluded. The new geometric step bounds all concurrent singleton triangles by the stock of nonconcurrent ones; the original-coordinate upper bounds and the selected-label spectral lower bounds then contradict one another.

## Charging all singleton triangles

Let A be the graph on the J actual native 22-sets with adjacency when two intersect in exactly one station, the only other intersection being eight. Let X be the number of triangles whose three singleton intersection sites are distinct. If two of the three sites coincide then all coincide; call such a triangle concurrent. As in the [independent-shore 339 source](https://github.com/mxym/math/commit/bbc6dccd94b6ede0a42d50cfa99b6581fe3a0d31), a nonconcurrent triple C,D,G gives the actual native field 1−χ_C−χ_D−χ_G of sum 33, norm squared 39, with exactly three independent negative sites. It is disjoint from the 231 station-triangle fields, the 22J nonunit one-label/station fields and the S+E genuine receipts with a negative edge. Here S is genuine native 123 population and E the subpopulation whose six-site shore contains an edge. Write L=C339−231−22J−S−E, in the original oriented charge convention.

The three-label sum need not be globally unique. But if two distinct triples have equal sum, they are disjoint by the [absence of relations on four or fewer labels](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6). Their union is a binary six-word; different such words have [disjoint supports](https://github.com/mxym/math/commit/9eab715164f7baff1a729f716df867e69bc89f77). No value can have three decompositions, since comparing the first with the other two would yield distinct six-words sharing the first triple. A fixed six-word has at most one unordered equal-sum partition: subtract two different signed three-versus-three relations and divide by two, yielding a nonzero dependence on a proper subset (reverse a sign globally if needed). Thus across the entire family, **X≤L+floor(J/6)**.

By [singleton pencil completion](https://github.com/mxym/math/commit/551ef67e7389c6925b2d56c8d8113cb043fa5db3), any concurrent triangle at x completes to four actual native cocliques containing x. Removing x gives four disjoint 21-sets partitioning the 84 nonneighbors of x. Call that four-set family a pencil. A singleton pair belongs to at most one pencil: two fixed 21-parts leave 42 sites, and a different 21-part could meet each of the remaining two in at most seven, too few to cover it. Thus each concurrent triangle has one completion and each pencil contributes four such triangles.

If r counts the pencils, then **(J−20)r ≤ 3X**. Indeed a native set through x other than the four pencil sets meets their four 21-parts in sizes zero or seven, and exactly one part in zero. Each pencil member has at most seven singleton neighbors *through x*, by the fixed-pin theorem above; three are already used by the other members. Thus at most 4+4·4=20 labels in total contain x. Each label G missing x contains four graph neighbors of x, hence contains 18 sites in the four 21-parts combined. Its four intersections have sizes one or eight, so exactly two are singletons. These two pencil sets together with G give a nonconcurrent triangle: their two sites with G are distinct and neither is x. For each pencil the outside label is recovered from the triangle, and a given nonconcurrent triangle can be charged by at most three pencils (one per edge by the singleton-pair uniqueness). This is a bound on actual pencils and actual triples, not a matrix-only identity. The total triangle count τ is X+4r.

## The original-coordinate cuts

Now specialize to J=28 on kw. Its native span D≥16 by the hereditary 24-set theorem, hence the 018 real span is at most 28 since 226 is absent; D≤17 by the [kw span lower bound](../2026-12-30-kw-018-span-lower/README.md). The [Fano-one tariff](https://github.com/mxym/math/commit/ff19f490b46a93b4332bb7d81100c4ed5638e5e9) applies. Write q for the number of pairs of the 28 labels meeting in eight, so A has p=378−q edges. The station incidence sum gives q≥177. Each such pair consumes a **different genuine native 028** which cannot be an 018 split: its difference lies in the native span, orthogonal to all 018s. We use the [reserved-axis proof](https://github.com/mxym/math/commit/f5c532be9bad439dd7e56dcc34e1a5273f01c1fc) and the following original-coordinate identities for lower assumptions b on q:

| assumption | original-coordinate price after integer rounding | terms |
|---|---:|---:|
| q≥177 | C339≤895 | 148 |
| q≥195 | L≤17 | 161 |
| q≥205 | L≤4 | 146 |
| q≥210 | J≤27 | 162 |

In the first three prices J=28 is an explicit equality. In the last, 28 labels justify reservation of the b axes in the relevant case, but the J=28 equality is *not* a price row. To spell out all reserved rows actually used: H=C028/2 is the raw unordered stock, B=6S−E the nonunit stock, t the number of 018 splits of an axis, V=Σt, M=Σbinom(t,2). The rows are 2(H−B−b)≥0, and the old cspu, cbl5, kw6n, kw6b after removing respectively 6b,30b,3b,3b from their right inventories. Their per-axis forms are 6−t, (t−5)(t−6), cap−t, and binom(cap,2)−binom(t,2), where cap=3 for genuine,6 for nonunit in the last two. Each reserved axis is genuine and has t=0. Our raw names kw6n and kw6b include the previous nonunit majorant exactly. No unproved identification of an arbitrary raw axis with a real pair is used.

## The opposite spectral bound

The scaled centered Gram of the 28 labels is 18I+4·11ᵀ−9A and has rank ≤17. Consequently A has eigenvalue two with multiplicity at least 28−18=10. Its largest eigenvalue ρ≥p/14 by the all-ones Rayleigh quotient, and is larger than two here. After removing ρ and ten copies of two, the 17 remaining eigenvalues have sum s₁=−ρ−20 and squared sum s₂=2p−ρ²−40. We also have ρ≤2+4·28/9 from the positive semidefinite label Gram. If a residual eigenvalue x is at most −12, Cauchy on the other sixteen gives 16s₂≥16x²+(s₁−x)²≥16·144+(ρ+8)². For the last comparison, the minimum of that quadratic is at s₁/17>−12. In fact at v=p/14 one already has 16(2p−v²−40)<16·144+(v+8)² for every integer p=169..201; replacing v by ρ only strengthens it. Thus every residual eigenvalue satisfies (x+3/2)²(x+12)≥0. Expanding and substituting the two moments gives

    6τ ≥ ρ³+80−15(2p−ρ²−40)+(153/4)(ρ+20)−27·17.

The right side increases in ρ>0, so evaluate it at p/14. In the three rows q=177..194, 195..204, 205..209 this gives respectively **τ≥139,80,54**. But X≤L+4 and 8r≤3X give **τ≤128,49,20**, using L≤48,17,4 (the first drops the nonnegative S+E). This covers all possible q and excludes J=28, including either D=16 or 17. The actual graph A need not be regular.

Run `python3 -IBu verify.py` in the published tree; a relocated copy accepts the same source arguments as the reserved-axis verifier. Every one of the 617 rational terms and all 33 integer cases is checked with the Python standard library.
