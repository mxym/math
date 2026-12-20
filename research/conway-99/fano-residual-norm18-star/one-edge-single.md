# Neither exceptional site meets a distinguished signed site

**Theorem.** Suppose a hypothetical Conway graph admits a norm-14 Fano field and an integral $(-4)$-field of squared norm 18 supported entirely on the 70 sites $Y$ of its [residual lattice](../progress/2026-12-20-fano-rank16-residual-lattice.md). Use $H=P_2\cup N_2$ for the four signed sites of height two and $B$ for the two height-two sites of $Y$ outside the second support. There are **no edges from $B$ to $H$**. No graph symmetry or modular rank is assumed.

The [two-edge exclusion](two-edge-final.md) leaves exactly one edge in $H$. The [previous high-contact bound](one-edge-high.md) shows that at most one edge joins $B$ to $H$. The statement here excludes that last possibility.

## Proof and counts

Write $\alpha$ for the number of edges from $B$ to $H$, and $L$ for the total number of contacts from $B$ to the three sites of $Z_1$. Suppose $\alpha=1$. The [one-edge generator](one_edge.py) gives 381 signatures with this property. The [fiber inequality](one-edge-fibers.md) gives $d_b=\ell_b-a_b-2\ge-1$ on both sites of $B$, excluding 13 of them. In particular the site with a high label has at least two low contacts, and the other has at least one.

Use the same [chart enumeration](README.md), [label completion](matching-five.md) and [one-edge adjustments](one-edge-high.md). The searches for $L=4,5$ include the [nonnegative row weights](two-edge-final.md#a-nonnegative-row-weight). The searches for $L=3$ omit that additional pruning. No assumption about the edge between the two exceptional sites is needed in this calculation.

| $L$ | Signatures | Charts | Projected covers | Passing Hall | Reaching labels | Complete assignments | Survivors |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3 | 26 | 196,770 | 1,160,664 | 1,088,464 | 1,039,222 | 638 | 0 |
| 4 | 167 | 2,588,078 | 23,202,159 | 9,511,039 | 8,151,350 | 135 | 0 |
| 5 | 175 | 3,185,900 | 56,854,794 | 24,682,152 | 15,055,422 | 6 | 0 |
| Total | 368 | 5,970,748 | 81,217,617 | 35,281,655 | 24,245,994 | 779 | 0 |

All 779 full assignments fail the local mixed block equation. These are counts of search branches and can include isomorphic cases. This proves $\alpha=0$.

## Consequences

The full height-two set is $J=H\cup B\cup Z_2$. The two sites of $B$ are [nonadjacent](../progress/2026-12-20-fano-residual-norm18-unique-profile.md). It follows that the graph on $J$ consists of the single edge on $H$, the $6-L$ edges from $B$ to $Z_2$, and isolated vertices. In particular its maximum degree is two.

The nine zero-stars $W$ have exactly $7-L$ internal edges, hence two, three or four. Indeed a site $w\in W$ has $4+\deg_W(w)$ neighbors in $J$ by the height sum 18. Each $j\in J$ has $2+\deg_J(j)$ neighbors in $W$ by the height sum eight on its ten exterior neighbors. Counting the edges between the two sets gives $36+2e(W)=36+2e(J)$.

Of the 1,051 one-edge signatures the earlier upper bound on $\alpha$ removes 63. The fiber inequality removes a further 13 with $\alpha=1$ and 12 with $\alpha=0$. The 368 signatures in the table therefore leave 595 with $\alpha=0$, before testing adjacency of the exceptional sites. Neither the existence of such a residual field nor its impossibility follows yet.

## Verification

Use Python 3.10 or later, the patch utility and a C++17 compiler supporting 128-bit integers. Run from this directory.

~~~sh
python3 -B single.py
python3 -B single.py --replay
python3 -B single.py --replay --reverse
~~~

The [driver](single.py) checks the partition and totals against the [forward record](one-edge-single.txt) and the [reversed samples](one-edge-single-check.txt). The replay options build the checkers in temporary directories and compare all eight columns. Each reversed sample has at least one full assignment. The samples include each value of $L$. Use `--range LO HI` to choose an inclusive subrange of one-edge signature numbers. The [cache](cache.patch) used for the original forward runs is optional and has no effect on the recorded counts.
