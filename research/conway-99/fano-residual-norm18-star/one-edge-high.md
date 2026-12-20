# At most one exceptional contact with the distinguished signed sites

**Theorem.** In the [rank-free residual norm-18 setting](../progress/2026-12-20-fano-residual-norm18.md), at most one edge joins the two exceptional sites $B$ to the four distinguished signed sites $H$.

The [two-edge calculation](high-labels.md) rules out every such edge when $e=2$. The cited rank-free theorem gives $e\in\{1,2\}$, so it remains to prove the bound when $e=1$. This argument does not assume anything about the adjacency of the exceptional sites.

## Adjustments for one edge

Keep the [chart notation](README.md). The representative here is $P_2=\{1,2\}$, $N_2=\{1,4\}$. The same [dual binary action and interchange of shores](signatures.py) give a single orbit for $e=1$. The representative has exactly one edge, between the two sites with label 1.

The exterior counts are independent of $e$. In particular, for $B=\{u,v\}$ put $\alpha=a_u+a_v$ and $\epsilon=[u\sim v]$. Then
$$w_u+w_v=10-\ell_u-\ell_v+\alpha+2\epsilon.$$
The low contacts cover all three sites of $Z_1$. A shared low site has one contact in $W$, and each unshared site has none. On assigning a $W$ neighbor to a shared low site the checker tests that the two endpoints still have positive common-neighbor capacity before inserting the edge. This condition follows from $X_{ij}+(X^2)_{ij}\le2$ for distinct sites of the partial chart.

Here the integer budget is
$$\sum_{y\in Y}\binom{d_y}2=13-5e=8.$$
A set of $m$ unassigned integer values with remaining budget $E$ has sum in $[-E,m+E]$, since $-\binom{j}2\le j\le1+\binom{j}2$ for every integer $j$. This is the bound used for the neighbor and signed-fiber tests. Each $T$ contact with a member of $B$ has $d\ge1$. For a member of $W$, the cost at $\ell=0$ is a lower bound since $d=2-a+\ell\ge0$. These tests do not require the two-edge limit of three nonbinary entries.

The [residual projector](../progress/2026-12-20-fano-rank16-residual-lattice.md) gives the same
$$\omega_y=6+14d_y-4a_y-6k_y+7b_y.$$
In summing over $T$ one uses $\sum_T d=8$, $\sum_T a=16$ and $\sum_T k=32+4e$. Thus $1_T^\top L1_T=90-24e=66$. The signature generator uses the principal block of $66L-\omega\omega^\top$ on $B$. The chart search checks its diagonal on $W$ after assigning the low contacts. The early diagonal test in the two-edge search is disabled for $e=1$.

The sizes of $K,C,D$ are still $28,6,12$. The projected rows of the 71 remaining sites still have one fewer $D$ contact than $C$ contacts on $T$, and two more otherwise. The [exact label and local tests](matching-five.md) apply without further change. In particular the cost charged to each residual pair wholly in $Z_1$ is one. Such a row must be in $O$, with $\ell=2$ and $a=0$.

## Counts and replay

The [one-edge driver](one_edge.py) uses the existing generator with parameter 1. Of its 1,051 signatures, 607 have $\alpha=0$, 381 have $\alpha=1$, and 63 have $\alpha=2$. None have larger $\alpha$. Testing the 63 signatures with $\alpha\ge2$ gives the following counts.

| Stage | Count |
|---|---:|
| Charts | 62,559 |
| Projected covers | 1,028 |
| Passing the Hall tests | 810 |
| Reaching the label search | 319 |
| Complete assignments | 0 |

The [forward](one-edge-high.txt) and [reverse](one-edge-high-reverse.txt) runs agree through the survivor column at each signature. Their first-stage pair searches visit 732,825 and 715,726 nodes respectively. This proves the bound on $\alpha$.

Run the following commands from this directory with Python 3.10 or later, the standard patch utility, and a C++17 compiler with 128-bit integer support.

~~~sh
python3 -B one_edge.py
python3 -B one_edge.py --replay
~~~

The first invocation checks the generated list, recorded coverage and totals. The second builds the checker in a temporary directory and reruns both orders. The [one-edge patch](one-edge.patch) changes the signature range and adds the endpoint test for each new low contact. All signature numbers in this calculation belong to the one-edge list. The two-edge files are left unchanged.
