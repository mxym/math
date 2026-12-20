# At least 1,608 two-crossing pairs in a Conway 99 graph

Zhang, Yongxian · 20 December 2026

**Theorem.** Suppose a strongly regular graph with parameters $(99,14,1,2)$ exists. Let $n$ count unordered pairs of disjoint triangles joined by exactly two edges. Then

$$
n\ge 1608,\qquad P\le850
$$

where $P$ counts triangular prisms. The induced hexagon count is at least **210,894** by the formula $209286+n$ in [Buchanan, note 7, §7.3](https://github.com/andrew-buchanan/Conway99/blob/abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6/notes/crossings1602.html). No rank or automorphism hypothesis is used. The existence problem remains open.

The main step is a joint inequality for every such graph. The bound improves the [previous 1,605](../../../conway-99-involution/uncovered-squares/three-grid-shell/Theorem.md). It uses two particular positive terms from Andrew Buchanan's 17 December note and the older local results below. The proof also gives a short route around the large shell computations at 1,602.

## Counting squares and covered roots

Every edge has a unique triangle, whose third point we call its cap. Every nonedge is a diagonal of a unique induced square by the common-neighbour conditions. There are 2,079 squares. A square has two directions, each specified by an opposite edge pair. Their triangles are disjoint and are joined by the other two edges of the square. If their caps are adjacent we have a prism in this direction. Otherwise we have a pair counted by $n$. Conversely such a pair gives one square with a specified direction and a prism gives three. Hence

$$n+3P=4158.$$

Let $g$ count induced $3\times3$ rook grids, $U$ squares having no prism direction and $V$ squares having two but lying in no grid. Each grid contributes nine twice-covered squares. Two grids cannot share a square, since two axes (triangles) at one corner force the other four grid sites by taking second common neighbours. Counting directions gives

$$\delta=U-V=n+9g-2079.$$

For completeness, at a root $x$ the neighbours form seven matched pairs, the axes with $x$ removed. Two axes determine four sites, one for each choice of a signed neighbour on each axis, by taking their common neighbour other than $x$. These sites correspond to the four squares on this axis pair through $x$. Join sites differing in one sign when they are adjacent in the graph. The resulting degree of a site counts its square's prism directions, by the cap description. Four such edges give a grid. Three are impossible by the [one-edge gap](../../../conway-99-involution/grid-density-gap/README.md), also proved in §3 of Buchanan's note. Thus each nongrid cell with $f$ such edges contributes $4-2f$ to $u_x-v_x$, the difference of the local $U,V$ counts. In particular $u_x-v_x$ is even and nonnegative.

Call $x$ covered if $u_x=0$. Each other root has $v_x\ge1$ or $u_x-v_x\ge2$. Summing over all vertices yields $\delta\ge0$ and at least $99-4V-2\delta$ covered roots.

## Every covered root is a centre

Write $H$ for the number of induced nine-sets consisting of three independent centres and six independent sites, two private common neighbours for each centre pair, with no further edges. Let $h(x)$ count occurrences centred at $x$. Thus $\sum_x h(x)=3H$.

**Claim.** Every covered $x$ has $h(x)\ge1$.

Indeed a covered root with $h(x)=0$ is a nice point in the [five-diagram reduction](../../../conway-99-involution/uncovered-squares/nice-triangle/Theorem.md#exactly-five-remaining-orientation-containers-not-five-graphs). Only its local part is needed. The [covered-root inequality](../../../conway-99-involution/uncovered-squares/covered-root/Theorem.md) gives at most fourteen dirty pairs there, and the [defect lemma](../../../conway-99-involution/partner-regular-kg/GridDefectVectors.md) gives at least six. The five-diagram enumeration in this interval uses only the local equations, independent of the endpoint in the title. In all five diagrams there are at least four axes with no incoming dirty arcs. In the eight-, ten-, eleven-, twelve- and fourteen-arc descriptions one can take respectively four, five, four, four and four source axes. In particular **every pair among four of them is clean**, since any dirty pair would have a head. This contradicts the [clean four-clique exclusion, §§1–5](https://github.com/mxym/math/blob/f3c75aaec08c6c1f43c3d064af69a3bad85809c6/research/conway-99/unpublished-neighbor-sieve/grid-bound-12.md). The two local results use the same clean pair, namely the presence of a grid on the two axes at the root. This proves the claim. Hence

$$3H\ \ge\ 99-4V-2\delta. \tag{1}$$

## Two terms of the crossing identity

Let $D$ count all diagonal edges in the four-site cells, summed over roots and axis pairs. Use [Buchanan, note 7, §6 and appendix](https://github.com/andrew-buchanan/Conway99/blob/abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6/notes/crossings1602.html) with unlabelled counts $F_i$. Its identity, after removing the impossible induced eight-leaf star, is

$$6720(5544-6P-8g-D)=\sum_{i=1}^9 w_i F_i.$$

The first term has $F_1=H,\ w_1=2240$. For the last, $F_9=2V,\ w_9=4480$. To see the multiplicity, append the three caps of a prism's matching edges. Each sees just its own two ends in the prism. Two edges among the caps violate the one-edge gap, and three give a grid. Exactly one gives the last template, with the caps identifiable as the three sites of degree below four. That edge picks out the unique twice-covered square of this prism. Conversely each square counted by $V$ gives two such prisms, one per direction. This is also the [bad-prism correspondence](../../unpublished-neighbor-sieve/nongrid-squares-fano-unconditional.md). All other weights are positive. Consequently

$$6P+8g+D+H/3+4V/3\ \le\ 5544. \tag{2}$$

Substitute (1) in (2) and use the formulas for $P$ and $\delta$. We obtain

$$\boxed{20n\ \ge\ 29205+54g+8V+9D.} \tag{3}$$

This does not require combining two allocations of the same flag.

## Endpoints

Since $9g\ge2079-n$, (3) implies $26n\ge41679$. Also $3\mid n$. Therefore $n\ge1605$. At $n=1605$ the two inequalities force $g=53$, $V\le4$, $U=V+3$. This contradicts the [exceptional-square switching bound](../2026-12-20-exceptional-squares-endpoint.md). Only its small cases are needed.

* If $V=0$, three uncovered squares have pointwise even union. Their three pairwise intersections must each have two points and be disjoint from one another. Each intersection is an edge since a nonedge determines its square. The three edges are pairwise joined by perfect matchings, giving a prism or $K_{3,3}$. The former covers the squares, the latter violates the common-neighbour bound.
* For $V=1$, its four distinct switches exhaust the four uncovered squares. Their symmetric difference with the original square consists of the four distinct external common neighbours of the tip pairs, contradicting parity.
* For $V=2,3,4$, each double square switches to four uncovered squares. By the cited switching lemma each pair of doubles shares at most one switch, except for a matching of pairs that can share two. Counting pairs of doubles at each uncovered square gives at most $\binom V2+\lfloor V/2\rfloor$, respectively $2,4,8$. Balancing the $4V$ incidences among $V+3$ squares gives lower bounds $3,6,11$, respectively.

The [separate exclusion of the full 1,605 / 53 branch](../2026-12-20-endpoint-g53/README.md) would also suffice. Thus $n\ge1608$. At $n=1608$ the remaining necessary conditions from (3) are

| $g$ | $U-V$ | upper bound on $8V+9D$ |
|---:|---:|---:|
| 53 | 6 | 93 |
| 54 | 15 | 39 |

## Exact check and scope

Run `python3 check.py` from this directory with Python 3.10 or newer. The [checker](check.py) rederives the crossing identity from the appendix rows via the repository's [injective count recurrence](../../../conway-99-involution/order-nine-flags/check.py). It verifies the four graph identifications, computes the automorphism orders, divides labelled counts by those orders, and reduces all twelve terms over the rationals. The sole surviving coefficient is $37,255,680$ on the empty map. No star term is needed in this independent elimination. It then checks the integer endpoint inequalities. The local diagram, clean four-clique and switching results are mathematical inputs with their own proofs linked above. The checker does not rerun those searches.
