# Charging four-contacts inside seven Fano axes: 373 without 018

Zhang, Yongxian

Let F,N,T count genuine unoriented Fano, 018 and 026 axes in a hypothetical SRG(99,14,1,2) of station rank 38. Let a,b,h be the unordered Fano pair counts by absolute product 1,2,4. We prove
~~~
13a + 22h ≥ 7F(F−31),             13T ≥ 7F(F−31) + 4h.
~~~
The first inequality also holds within any selected Fano family, replacing all counts there by the selected counts. The following whole-graph consequences allow every palette:
~~~
T + 13N ≥ 373,   T + 12N ≥ 372,   T + 11N ≥ 363,
T + 10N ≥ 341,   T + 9N ≥ 313,   T + 8N ≥ 285,   T + 7N ≥ 256.
~~~
In particular the no-018 entrance requires **at least 373 genuine 026 axes**. At T=373 there, F=45 is necessary. Conversely the no-026 entrance requires **at least 44 genuine 018 axes**. This is not a realization statement or a branch exclusion.

## The weighted local obstruction

At a physical vertex x let k be the number of selected Fano supports there, and b_x,h_x their product-two and product-four pair counts. By the [seven-site cap](../2026-12-31-fano-station-seven-cap/) and the [product-two checker](../2026-12-31-fano-seven-light-sixteen/), k≤7, and b_x≤13,16 at k=6,7 respectively. We claim
~~~
2 b_x ≤ 4k + h_x + [k=6].
~~~
Below six use the binomial bound. At six the only issue is b_x=13 and h_x=0. In the absence of four-contacts no tip at x can carry three of the labels by the [common-edge theorem](../2026-12-24-fano-edge-triangle-excluded/). Each label uses four tips. Thus with six labels at most twelve tips can be double, and each product-two pair requires one of them.

At seven only b_x=15 with h_x≤1 or b_x=16 with h_x≤3 needs to be excluded. Use exactly the seven-label physical search from the product-two checker, with these new thresholds. Orient every label positively at x. On seven labels generate the graphs of non-two pairs with at most six edges, color those edges 1 or 4 and apply the six-dimensional square-discriminant Gram test modulo seven. Keep only the specified (b_x,h_x) range and reject [triangles of four-contacts](../2026-12-31-fano-four-contact-triangle-free/). The 165 remaining Gram inputs produce 157 distinct multisets of fourteen tip columns: a label has four tips, a product 1,2,4 pair shares 0,1,2 tips respectively. The column tests include the prohibition of three pairwise two-contact labels on a single tip and the prohibition of three labels using the same pair of tips.

Match the columns as the physical mate pairs, trying all matchings of disjoint incidences and requiring a crossing of the two exclusive triples of a one-tip intersection. There are 18,999 different retained paired lists, then 1,433 keys after relabeling. Place each label's six prescribed remote positives and enumerate its private negative matching on the six untouched terminals, imposing disjointness as in the linked checker. There are 3,023 signed charts. The successive blind-set, template and joint checks retain 229, 226 and **zero**. The last stage is applied to all 226 charts directly. Incomplete internal tests always allow the chart or search node to continue; a resource cutoff is not an exclusion. This local part does not require the new restriction on blind intersections below.

## Sum over the actual stations

Put p=binom(F,2). Let S=Σ k(7−k). Each Fano has fourteen support points and each pair has exactly 1,2,4 shared support points in the three cases. Thus
~~~
S = 2(a−F(F−43)−2h),
4b = Σ 2b_x ≤ 56F + 4h + S/6,
~~~
since each station with k=6 contributes six to S. Substitute b=p−a−h and simplify to get 13a+22h≥7F(F−31). By the [no-cheap-pair theorem](../2026-12-31-fano-four-no-cheap-edge/) every four-contact is heavy. The [disjoint inventory of genuine 026 axes](../2026-12-31-fano-016-026-bank/) now gives a+2h≤T. In particular
~~~
13T ≥ 7F(F−31)+4h,       T ≥ F(F−43)+4h.
~~~
The second inequality uses S≥0.

For a short check of the endpoint combine these two with the [ordinary-star price](../2026-12-31-rank38-ordinary-full-graph-364/)
~~~
2399T + 18600F + 30223N ≥ 1460913 + 292(p−h).
~~~
At N=0,T=372 the last display imposes h≥71 at F=45, but the second bound gives h≤70. For F≤44 the shortfall only increases: decrementing F from f to f−1 increases the unrounded lower bound by 18600/292−(f−1), more than the change (2f−44)/4 of the second upper bound. At F=46 it requires h≥52 while the first upper bound gives h≤1. Larger F are already impossible by the first bound. This contradiction also applies to smaller T.

## Full frontier check

Reuse the [station-saturation tests](../2026-12-31-rank38-station-saturation-360/) without reducing the old cap F≤47. Now set d=h throughout. Also the [absolute-two clique cap](../2026-12-31-fano-two-clique-cap-eight/) gives a+h≥Σ_{i=0}^{F−1} floor(i/8) by Turán applied to the graph of product-two pairs. Adding h bounds the resulting price by T. Use nonnegative integers a,b,h summing to p, b≤16F, a+2h≤T, h+Σ_{i=0}^{F−1} floor(i/8)≤T, and
~~~
40302h ≤ 65745T − 12296F² + 352251F,
S=0 or S≥12,     R=2F(36−F)+18a+36h≥0,    49 divides R if S=0.
~~~
Keep the ordinary-star price and 24(b−14F−h)≤S from this note. For N=0,…,44 the first T in this relaxation is
~~~
373 360 349 337 326 314 302 291 278 268
255 244 233 221 210 198 188 176 165 155
143 134 123 112 103  92  81  72  61  53
 48  42  36  32  27  22  19  16  12   9
  7   5   3   2   0
~~~
Every retained tuple stays feasible as T increases. The checker tests the entries and their nonnegative predecessors, as well as all possible F at N=0,T=373. Larger N need only T≥0 for the stated linear inequalities.

Run `python3 -IBu verify.py` beside the linked sibling directory `2026-12-31-fano-seven-light-sixteen` or supply that directory as an argument. The eight pinned source files are used without alteration. The replay requires only standard-library Python and a GNU C++17 toolchain with unsigned 128-bit integers.
