# A disjoint pair of edges and distinct low labels at residual norm 18

Use the notation of the [rank-free residual norm-18 theorem](../progress/2026-12-20-fano-residual-norm18.md) and the [chart calculation](README.md).

**Conditional theorem.** Suppose $e=2$. Then the two edges between $P_2$ and $N_2$ are disjoint. The two members $u,v$ of $B$ have distinct labels on each signed shore. All four labels are low. The numbers of low contacts in their $Z$ triples, in either order, are $(1,2)$ or $(2,2)$.

Consequently we may take $P_2=N_2=\{1,2\}$. On each shore the unique signed site with $k_i=0$ has label 4 and must occur exactly once among the two exceptional sites. In these coordinates either the label pairs are $(4,4),(p,n)$, or they are $(4,n),(p,4)$, with $p,n\in\{3,5,6,7\}$.

This restriction uses no modular rank or graph symmetry. It is conditional on a norm-14 Fano field and a norm-18 field supported entirely on its set $Y$.

## Partition

The [generator](signatures.py) gives 368 signatures for $e=2$. They include both orbits of the distinguished edges. The following earlier calculations account for 219 distinct signatures.

* The [common-endpoint case with total low count three](README.md) accounts for 42.
* With total low count five there are [37 disjoint-edge](matching-five.md) and [78 common-endpoint](star-five.md) signatures.
* The [high-label exclusion](high-labels.md) accounts for 29 more.
* The [mixed common contacts](shared-mixed.md) account for 33 more. Signatures 46 and 197 in that calculation were also checked in the previous one.

Among the remaining signatures, use the following three tests in order. Take the first applicable line, so the parts are disjoint.

1. A member of $B$ has all three of its $Z$ contacts in $Z_1$.
2. The two members of $B$ share a signed label on either shore.
3. The two distinguished edges have a common endpoint.

Use the same [projected covers, assignment of the low labels and final local tests](matching-five.md). In each case all three low contacts must be covered by the two triples. At most one low site is shared. If present it receives one $W$ contact. No other low site receives one.

| First applicable line | Signatures | Charts | Projected covers | Pass Hall tests | Reach label search | Full labelings | Survivors |
|---|---:|---:|---:|---:|---:|---:|---:|
| A triple in $Z_1$ | 62 | 2,092,547 | 32,792,550 | 30,345,282 | 17,238,198 | 0 | 0 |
| Same signed label | 20 | 237,019 | 118,279,645 | 103,163,327 | 78,362,123 | 58 | 0 |
| Common endpoint | 21 | 636,813 | 578,994,558 | 421,128,195 | 348,580,784 | 39 | 0 |
| Total | 103 | 2,966,379 | 730,066,753 | 554,636,804 | 444,181,105 | 97 | 0 |

The 97 complete labelings all fail the mixed block equation locally. The calculation counts search branches, allowing repeated isomorphism types. A [row-count check](negative-chart.md) in the replay detects a possible negative demand on an extra chart admitted by the preliminary tests. The necessary conditions on a genuine chart are unchanged.

This proves all three restrictions. In particular the low counts sum to at least three and each is at most two. The unique label 4 on each shore misses both opposite high labels, so $w_i=k_i-1+|N(i)\cap B|\ge0$ forces it to occur. The exclusion of shared labels then gives the asserted normal forms.

This calculation leaves 46 disjoint-edge signatures for further analysis. It does not use the [independent exclusion of adjacent exceptional sites](../progress/2026-12-20-fano-residual-norm18-unique-profile.md).

## Replay

Use Python 3.10 or later and a C++17 compiler with 128-bit integer support. Run in this directory.

~~~sh
python3 signatures.py
python3 two_edge.py
c++ -std=c++17 -O3 extension.cpp -o extension
python3 two_edge.py --replay
~~~

Without a replay flag, [the partition check](two_edge.py) validates the recorded signature coverage and totals. With the flag it runs the [checker](extension.cpp) for each of the 103 new signatures and compares all eight columns against the [forward counts](two-edge-reduction.txt). Use the optional pair of inclusive signature numbers after `--range` to replay a smaller part. These [reverse checks](two-edge-reduction-check.txt) sample one signature per line of the table, including a signature with four complete labelings.

~~~sh
./extension --range 6 6 --reverse
./extension --range 101 101 --reverse
./extension --range 230 230 --reverse
~~~

Some runs used [a cache patch](cache.patch). It changes how the same tests are evaluated. Label masks and the Hall subsets are fixed within a chart. The patch stores them once. Intersections use bit sets of rows through each site to detect first, second and third hits. A row of size at least three cannot repeat. All copies of a singleton or a residual pair are appended consecutively, so the previous copy, when present, is immediately before the current one. The patch keeps the same pivots, domain order, counts and mathematical tests. The standard commands above suffice to replay the calculation without caching. To use the patch, in a temporary copy of this directory run `patch -p1 <cache.patch` before compilation.
