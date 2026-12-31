# Fano populations from the global four-contact obstruction and native Hoffman stars

Zhang, Yongxian

Assume station rank 38 over F7 in a hypothetical SRG(99,14,1,2). Let J count the original-native Hoffman 22-sets, F all unoriented Fano axes, and N,T the genuine unoriented 018,026 axes respectively. For each row assume **at least** the displayed J. The F upper bound is unconditional on the palette. The last two columns impose the indicated extra condition only.

| J at least | F at most | if N=0, T at least | if T=0, N at least |
|---:|---:|---:|---:|
| 1 | 44 | 1,233 | 105 |
| 2 | 35 | 3,415 | 267 |
| 3 | 20 | 5,624 | 428 |
| 4 | 13 | 7,796 | 588 |
| 5 | 12 | 9,941 | 749 |
| 6 | 10 | 12,091 | 910 |
| 7 | 9 | 14,236 | 1,070 |
| 8 | 8 | 16,381 | 1,231 |
| 9 | 7 | 18,525 | 1,392 |
| 12 | 6 | 24,951 | 1,874 |

For instance, at four native labels the [earlier neighborhood bound](../2026-12-31-fano-venn-cubic-native/) of 29 axes drops to **13**. In the absence of 018 the entire region T≤1,232 requires J=0, and in the absence of 026 so does N≤104. In particular the no-026 endpoint N=44 requires **F=8 and J=0**. These are necessary conditions, not assertions that a boundary is attained. No main branch is excluded.

## A constraint satisfied by every selected family

Select j native sets and f distinct Fano axes. For the contradiction take f one larger than the corresponding F cap; always f≥3. In the four-contact graph on just these axes let h be the edge count. Use [degree at most eight](../2026-12-31-fano-heavy-neighbor-eight/), [triangle-freeness](../2026-12-31-fano-four-contact-triangle-free/), and [no global K₂,₄](../2026-12-31-fano-global-no-k24/). Counting length-two paths by their ends gives
~~~
h ≤ min(4f, floor(f²/4)),
f binom(q,2) + rq ≤ Σ binom(deg,2) ≤ 3(binom(f,2)−h),    2h=qf+r, 0≤r<f.
~~~
The lower bound is convexity. Write H(f) for the greatest h allowed by these two tests. This does not assume regularity. The global, not just the one-site, common-neighbor bound is needed.

## Physical columns and totals

We use the [native Venn and star identities](../2026-12-31-fano-venn-cubic-native/), replacing the old four-contact types by the single surviving [five-common-blind type](../2026-12-31-fano-four-no-cheap-edge/). At each vertex let m,t,w count selected native labels, selected Fano supports, and selected blind sets there. Then 0≤m≤j, 0≤t≤min(7,f), 0≤w≤f−t; m>0 implies w=0. Indeed every selected label meets each Fano on one root of each sign and misses its blind set, and the support multiplicity uses the [seven-site bound](../2026-12-31-fano-station-seven-cap/).

Two labels meet in one or eight vertices. The singleton pairs form a forest since f≥3. For e edges, with 2e=jd+r and 0≤r<j, put
~~~
L = max(0, binom(j,3)−(j−2)e+j binom(d,2)+rd).
~~~
This bounds below the number of independent triples of labels: add back the two-edge paths by convexity of the degree count, with no triangle. Such triples meet in at least three sites by the [Hoffman triple-eight lemma](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md).

Here are the first twelve rows of the integer certificate. A station contributes
~~~
1, m, binom(m,2), −binom(m,3), t, w, mt, t², tw, w², 0, 0.
~~~
Add one column for every pair of distinct selected axes. Its first seven coordinates vanish and its last five coordinates, in order of absolute product one, two and four, are
~~~
(−2,−6, −6,1,0),   (−4,−4,−4,1,0),   (−8,−4,−10,1,1).
~~~
They subtract the cross terms of the three second moments, using the [physical pair table](../2026-12-28-rank38-fano55-and-no018-337/). For instance a heavy pair shares four support points and five blind points, and each support meets the opposite blind set twice. The respective totals after addition are
~~~
99, 22j, 8 binom(j,2)−7e, ≤−3L, 14f, 15f, 2fj, 14f, 0, 15f, binom(f,2), ≤H(f).
~~~
Only the fourth and twelfth entries are upper bounds. Their multipliers must be nonnegative.

## Integer star verification

To these twelve prices append two arrays α,β indexed by 0,…,j and then one γ for each i<l, i+l≤j in lexicographic order. Extend γ by antisymmetry with zero diagonal. A station with neighbors of native multiplicities i₁,…,i₁₄ contributes the extra value
~~~
Σ_a (t α[i_a] + w β[i_a] + γ[m,i_a])
 −(2f+2t−2w)α[m] −3(f−t−w)β[m].
~~~
This sums to zero: reverse each directed edge and use At=2f·1+2t−2w and Aw=3(f·1−t−w), where A is graph adjacency. The two equations follow from the Fano support and blind degrees. An independent label containing the station cannot also use a neighbor, and each label not containing it uses exactly four neighbors. Thus 0≤i_a≤j−m and Σ i_a=4(j−m).

For each (m,t,w) the checker minimizes the extra value over all ordered lists of fourteen such integers by a dynamic program on the prefix length and sum. It tests a superset of physical neighborhoods. Every stationary column including this adjustment has nonnegative price, as do all three pair columns. Yet for **each** e from 0 through j−1 the upper bound on the total price is strictly negative. This contradiction covers larger populations as well by choosing the indicated subsets. The ten prices in `prices.json` are rows [j,f,coefficients]; there are 1,648 center states and 57 forest edge-count cases. Only integer operations are needed for the proof.

## Native costs at the two entrances

Use the [original-221 all-palette tradeoff](../2026-12-31-whole-native-026-tradeoffs/) with its notation D for the ordinary 016 population, I for the active-edge deficit, U for the number of Hoffman sets outside the Fano endpoints, and V for the genuine nonnative 123 count:
~~~
6508T + 86754N + 6954955 ≥ 13864256J + 12906I + 29806(54−F)
                          + 76022(141−D) + 65323U + 18600V.
~~~
Here U≥J, V≥0 and D≤141. Apply the [joint active-star bound](../2026-12-31-second-active-star-tariff/) 13620(141−D)+3275I≥189950. Since 76022·3275>12906·13620 and 189950=58·3275, the two terms involving D and I together cost at least 58·12906. Consequently on every palette
~~~
6508T + 86754N ≥ 13929579J − 6954955 + 748548 + 29806(54−F).
~~~
At N=0 insert the F caps just proved. At T=0 use instead the [absolute-two clique cap](../2026-12-31-fano-two-clique-cap-eight/) and [native ladder](../2026-12-31-fano-two-native-ladder/): all pairs are absolute-two, so F≤8,6,4,3,2 at J≥0,2,3,5,10 respectively. In particular J≥10 gives N≥1,552 when T=0. At N=44,T=0 the [ordinary-star price](../2026-12-31-rank38-ordinary-full-graph-364/) also gives 30223·44≥1460913+292 binom(F,2)−18600F, possible in 0,…,8 only at 8.

Run `python3 -IB verify.py` with Python 3.10 or later. It verifies the prices, both tables and the endpoint calculation. Earlier linked theorems are used as inputs.
