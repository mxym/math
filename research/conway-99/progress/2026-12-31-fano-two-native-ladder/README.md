# Native Hoffman labels versus a family of mutually two-contact Fanos

Zhang, Yongxian

At station rank 38, let k be the size of any family of Fano axes with pairwise absolute product two, and J the total number of original-native Hoffman 22-sets. On every palette:

| J at least | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|
| k at most | 6 | 4 | 3 | 2 |

Thus at J≥10 the absolute-two graph on *all* true Fano axes is triangle-free, and its number of edges is at most floor(F²/4). The four-clique and larger exclusions in the other columns are hereditary in the same way. In the absence of genuine 026, every Fano pair is of type two by the [no-cheap](../2026-12-31-fano-four-no-cheap-edge/) and [026-owner](../2026-12-31-fano-016-026-bank/) theorems, so throughout that entrance the table bounds F itself. At arbitrary J the [finite two-clique cap](../2026-12-31-fano-two-clique-cap-eight/) is eight. The present four exclusions do not require its finite enumeration.

## Joint incidence rows

We specialize the [physical native Venn/neighbor-star price](https://github.com/mxym/math/commit/01a2b2bb9b2e47b809b6614f5eaf9683940ce3c6) to a *single family* of two-contact axes, replacing the free pair inventory with the exact real counts. Choose j native labels and f mutually two-contact axes, for the forbidden (j,f)=(2,7),(3,5),(5,4),(10,3). On each of the 99 stations m counts the chosen native labels, t the chosen Fano supports and w their blind sets. If m>0 then w=0; always t+w≤f. Every native label contains one positive and one negative from each chosen axis. For each pair of axes, its two supports, each support against the other blind set, and its two blind sets have intersection sizes 2,2,2. Writing P=binom(f,2), the four resulting sums are
~~~
Σ mt=2fj,  Σ t²=14f+4P,  Σ tw=4P,  Σ w²=15f+4P.
~~~
The support and blind first moments are 14f,15f. For example the blind union alone has size at least 15f−2P and disjoint native union; this weaker estimate does not yield the full table.

Because f≥3 the chosen native singleton-intersection graph is a forest. If e of its pairs are singleton intersections, all others intersect in eight, and Σ binom(m,2)=8 binom(j,2)−7e. The number of label triples with no singleton-intersection edge is binom(j,3)−(j−2)e plus the number of length-two paths. For 2e=jd+r the latter is at least j binom(d,2)+rd. Such triples of labels meet in at least three stations, giving the lower cubic row. Also, for s=j/2+e the endpoint price from the [native–Fano projection](https://github.com/mxym/math/commit/62953293a50c39fffe846791ce505d2693982dbe) gives
~~~
2P ≤ 3f + 2(4−s) f²/(9+4s).
~~~
Indeed the left endpoint mass of a two-pair is two; the true forest mass is at least s and the right side decreases with it. The checker tests every e=0,…,j−1. For (2,7),(3,5),(5,4) the e still possible before the station test are respectively {0},{0},{0,1}; for (10,3) none of the ten e-values are discarded in advance.

The 14 neighbors of a station of multiplicity m have multiplicities i≤j−m with total 4(j−m). The two actual field identities are A t=2f+2t−2w and A w=3(f−t−w). Price their sums separately on each m-class by counting neighbors at the other endpoint, and balance directed edges between each pair of such classes by reversal. Therefore all these additional rows have zero right side; the checker uses both field rows and every allowed ordered class difference. To verify nonnegativity on all true stars it is sufficient to check the relaxed neighbor-multiplicity distributions, supported at a single value or two values straddling 4(j−m)/14. The checker clears their positive denominators. No fractional distribution is claimed to be a true star.

The four exact integer prices have strictly negative total right side but nonnegative value on each station star and the extra cubic slack. They cover 20 possible forest edge counts in all, six by the endpoint inequality and the other fourteen by explicit prices. No integer search, optimizer or floating arithmetic is needed in reproduction. Run `python3 -IB verify.py`.
