# A single edge between the distinguished signed pairs at residual norm 18

**Theorem.** Suppose a hypothetical SRG$(99,14,1,2)$ admits a norm-14 integral $(-4)$-eigenfield and a norm-18 integral $(-4)$-eigenfield in its [16-dimensional residual lattice](../progress/2026-12-20-fano-rank16-residual-lattice.md). Each Fano shore has two distinguished sites seeing two positives of the second field. **Exactly one edge** joins the two distinguished pairs.

The two fields are assumed to have the indicated support relation. The conclusion holds without a modular rank restriction and without graph symmetry. The one-edge case remains a necessary configuration, and the argument does not assert its existence.

## Reduction to the last signatures

The [rank-free two-edge bound](../progress/2026-12-20-fano-residual-norm18.md) proves $1\le e\le2$. Suppose $e=2$. The [previous reduction](two-edge-reduction.md) leaves 46 of the 368 signatures. In all of them the distinguished edges are disjoint. The exceptional sites have distinct low labels on both signed shores. Their low contact counts are either 1 and 2, or 2 and 2.

Apply the same [chart enumeration and pair covers](README.md) and [completion of the low labels](matching-five.md). The extra nonnegative weight below was used for the five signatures 55, 61, 68, 90 and 102. The other 41 signatures used the previous tests unchanged, including the [row-count check](negative-chart.md). These runs include both possibilities for adjacency of the exceptional sites. No separate exclusion of an adjacent pair is needed.

## A nonnegative row weight

Some of the final searches use an additional test. It works in either orbit and for either value of $e$. Write $U$ for the 71 vertices outside $K$, $X=A[K]$ and $m_y$ for the column of contacts of $y\in U$ with $K$. For these vertices put

$$\rho_y=|N(y)\cap C|-1_T(y).$$

This is nonnegative, since every $T$ row with $k$ contacts in $C$ has $k-1$ contacts in $D$. Include the diagonal $Q_{ii}=14-\deg_K(i)$ in $Q$. For each old vertex $i\in K$ the number

$$\tau_i=\sum_{c\in C}Q_{ic}-2h_i=\sum_{u\in U\cap N(i)}\rho_u$$

is known. The equality counts the two-step paths through $U$ to $C$, then subtracts the number of $T$ neighbors of $i$. In particular an old contact $i$ of a new vertex $y$ must have $\tau_i\ge\rho_y$.

There is a second bound in the opposite direction. Put $s_i=|(\{i\}\cup N_K(i))\cap C|$ and let $n_T(y)$ equal 4 on $T$ and $Z_2$, and 2 on $O$. The mixed common-neighbor equation gives

$$
0\le\sum_{u\in U\cap N(y)}\rho_u
=12-n_T(y)-\sum_{i\in N_K(y)}s_i.
$$

Indeed the number of paths from $y$ via $U$ to an old $c$ is $2-((I+X)m_y)_c$. Sum over the six choices of $c$.

The [additional test](weights.patch) applies these inequalities as rows are proposed. For a signed row the two labels are included exactly once. The program first subtracts the $s_i$ of its contacts in $B\cup D$. It then looks up pairs of signed labels $p,n$ with both $\tau$ values at least the row weight and $s_p+s_n$ at most the remaining bound. High labels already specified in the projection must agree with that pair. The type $T$ is recognized by having fewer $D$ than $C$ contacts. For an unsigned row through $C$, all old contacts are already specified. It is safe to omit the extra checks on unsigned rows with no $C$ contact.

For example, on a chart with $\tau_i=0$, a $T$ neighbor of $i$ can use only a singleton in $C$, and every neighbor of $i$ in $U\setminus T$ must avoid $C$. The test does not require a choice of neighbors within $U$.

## Exhaustion

| Search | Signatures | Charts | Projected covers | Passing Hall | Reaching labels | Complete assignments | Survivors |
|---|---:|---:|---:|---:|---:|---:|---:|
| Previous tests | 41 | 3,904,542 | 386,052,061 | 297,032,581 | 169,136,367 | 12 | 0 |
| With weights | 5 | 230,745 | 188,201,685 | 43,889,623 | 37,085,527 | 10 | 0 |
| Total | 46 | 4,135,287 | 574,253,746 | 340,922,204 | 206,221,894 | 22 | 0 |

Of these signatures, 30 have low counts 1 and 2. They yield 1,373,504 charts and 98,050,942 projected covers. Exactly eight complete assignments occur in that group, all at signature 26. The remaining 16 signatures have two low contacts at each exceptional point.

Every one of the 22 complete assignments in the table fails the local mixed block equation at some vertex outside the chart. Across the entire two-edge calculation the 368 signature numbers are covered once after removing the two documented overlaps between earlier groups. The total is 12,431,195 charts and 128 complete assignments, with no survivors. These are search counts and may include isomorphic cases.

The last 46 signatures account for the complement of the [earlier 322](two-edge-reduction.md). Therefore $e=2$ is impossible. The original lower bound forces $e=1$.

## Replay

Use Python 3.10 or later, the patch utility, and GCC or Clang with 128-bit integers. Run from this directory.

~~~sh
python3 signatures.py
python3 two_edge.py
python3 -B finish_two.py
python3 -B finish_two.py --replay
python3 -B finish_two.py --replay --reverse
~~~

The first three commands check the generated list, the earlier partition and the recorded totals. The [final driver](finish_two.py) builds the checkers in temporary directories when replay is requested. It compares every output column with the [forward record](two-edge-final.txt) or the [reversed spot checks](two-edge-final-check.txt). The optional flag `--range` followed by two inclusive bounds selects a subset of the signature numbers. The spot checks use one signature with eight complete assignments and one with the weight test. Some original runs used the same [caching optimization](cache.patch) as the previous reduction. The replay commands do not require this optimization.
