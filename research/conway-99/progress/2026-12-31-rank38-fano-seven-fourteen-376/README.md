# Fourteen two-contacts among seven Fano axes at a site

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2) at station rank 38, **among seven Fano axes through one physical vertex at most fourteen of the 21 pairs have absolute inner product two**. This improves the earlier sixteen and gives, without any assumption on the palette,
~~~
T + 12N ≥ 376,       T + 11N ≥ 367,
~~~
where N,T count genuine unoriented 018,026 axes. In particular without 018 there must be at least 376 genuine 026 axes. None of these necessary bounds establishes the existence or nonexistence of the graph.

## Local verification

For a chosen seven through a common vertex x, orient them positively there and denote the numbers of absolute-two and absolute-four pairs by b_x and h_x. The [weighted seven-site result](../2026-12-31-rank38-fano-weighted-seven-373/) gives b_x≤16 and 2b_x≤28+h_x. Thus it remains to treat b_x=16 with h_x≥4 and b_x=15 with h_x≥2.

Use the [published seven-label physical checker](../2026-12-31-fano-seven-light-sixteen/) with its pinned sources. Generate all non-two graphs with at most six edges on seven labels and color their edges one or four. Test the six-dimensional square-discriminant Gram condition over F7 and keep the ranges just given. Reject a triangle of four-contacts or a pair having three common four-neighbors, by [triangle-freeness](../2026-12-31-fano-four-contact-triangle-free/) and the [rooted common-neighbor theorem](../2026-12-31-fano-rooted-no-k23/). All seven axes are through the specified x, as required for the latter test. These steps give 363 inputs.

The column enumeration uses the fourteen neighbors of x. A label uses four tips and shares zero, one or two tips with a given other label for products one, two or four. The 1,978 resulting column multisets must be arranged into seven mate pairs. The small C++ program here implements the earlier matching procedure directly: take the first unused column and try all remaining disjoint partners, ignoring repeated copies of an identical partner. For each one-tip label pair require an actual mate crossing the exclusive triples. In a pair of disjoint masks the symmetric difference is the union, so XOR with one end recovers the other end. Deduplicate only equal sorted lists of paired masks. This gives 185,143 lists, reduced to 29,390 keys by the published label-permutation checker. Enumerating the private negative matching for each label leaves 93,041 signed charts.

**Change to the physical passes.** Every pair sharing two tips has a four-contact square. It must now have five common blind sites, not zero, by the [no-cheap-pair theorem](../2026-12-31-fano-four-no-cheap-edge/). In the common pair-type loop of each of the three physical filters, when the shared-tip count equals two, use only index one (one private blind root on each shore, five common blind sites). All other loops and tests are unchanged. In particular the weaker filters need not recognize every violation of the new rule. A timeout in a subtest may only retain a chart or leave a domain unrestricted.

The physical passes on all charts, without any further permutation filtering, give:
~~~
b_x    signed    after templates   after blind sets   after joint test
 16     9,330           2,489             293                 0
 15    83,711          21,871             444                 0
~~~
The last pass uses respectively 28 and 152 branches and has no cutoff at its outer level. This proves the local bound.

## Double counting

Use any selected F Fano axes. Denote by a,b,h their absolute-one, two, four pair counts and write p=binom(F,2)=a+b+h. Let k count the selected supports at a vertex, so k≤7. For k≤5 the binomial bound gives b_x≤2k. For k=6 use b_x≤13, and for k=7 use the result here. Then
~~~
S = Σ k(7−k) = 2(a−F(F−43)−2h),
2b = Σ b_x ≤ 28F + S/6.
~~~
Indeed Σk=14F, support overlaps have sizes one, two, four respectively, and each k=6 term costs six in S. Substituting b=p−a−h yields
~~~
7a + 4h ≥ 4F²−130F.
~~~
Now use the whole Fano population. All four-pairs are heavy, so the [026 bank](../2026-12-31-fano-016-026-bank/) gives T≥a+2h. Combining with S≥0, the weighted seven-site result and the [ordinary-star inequality](../2026-12-31-rank38-ordinary-full-graph-364/) gives
~~~
 T ≥ 2h,       T ≥ F(F−43)+4h,
7T ≥ 4F²−130F+10h,       13T ≥ 7F(F−31)+4h,
2399T ≥ 1460913 + 292(p−h) − 18600F − 30223N.
~~~
Minimize the maximum of the five rounded lower bounds and zero, adding 11N or 12N. Use N=0,…,34 (larger N suffice alone), [F=0,…,46](../2026-12-31-rank38-fano-deficits-46/) and 0≤h≤min(4F,floor(F²/4)) by the [eight-neighbor cap](../2026-12-31-fano-heavy-neighbor-eight/) and triangle-freeness. The minima are 367 and 376. The minimizing tuples are for this relaxation only.

Run `python3 -IBu verify.py` with the seven-light-sixteen sibling directory in place, or pass its path as an argument. The program uses Python's standard library, GNU C++17 and 128-bit unsigned integers. Run `python3 -IB frontier.py` separately for the final integer minimization.
