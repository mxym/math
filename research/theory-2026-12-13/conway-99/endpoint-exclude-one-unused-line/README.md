# One unused line and exactly two private lines per grid are incompatible

**Author:** Zhang, Yongxian

**Theorem.** In an SRG$(99,14,1,2)$ with 64 induced $3\times3$ rook grids it is impossible to have exactly one triangle line in no grid and exactly 128 triangle lines in one grid each. In the [six-case notation](https://github.com/mxym/math/commit/3eb39e296f616d6fe2c11be6a5f46567c56e3248) this excludes the whole case $(Z,e)=(1,0)$, irrespective of the number of B points or degree-four lines. It does not exclude 64 grids.

Together with the [seven-type window](https://github.com/mxym/math/tree/fd9e17d7e5c09fb826129af55ebefabc6bc65ecc/research/theory-2026-12-13/conway-99/endpoint-seven-grid-types), this gives at most 15 degree-four lines whenever there are exactly 64 grids. The previously allowed value 16 was restricted to the case excluded here.

## 1. One unused line

A physical line is a triangle; its degree counts the grids containing it. Degrees one, at least two and at least three are called private, shared and high, respectively. At a point $x$ the clean graph on its seven lines joins two lines when they occur together in a grid. They determine that grid uniquely. Thus its degrees are the actual line degrees, and its edge count $g_x$ counts grids on $x$.

We use the [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), the [unmarked endpoint and reverse count](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db) and the [six-case window](https://github.com/mxym/math/commit/3eb39e296f616d6fe2c11be6a5f46567c56e3248). In particular the clean graphs are triangle-free and do not contain T (two adjacent centres, two additional leaves at each, one leaf extended by one edge) even as a subgraph. Degrees are at most four; no two degree-four lines meet. Each grid has at least two private lines, and if a direction has none the other has three.

Let $O$ be the unique line of degree zero. Assuming 128 private lines, each grid has exactly two, one in each direction. Of the $99\cdot7/3=231$ lines, 102 are shared. Their total degree is $64\cdot6-128=256$. Hence $n_2-n_4=3\cdot102-256=50$, where $n_i$ denotes the number of lines of degree $i$. There are exactly **three** point incidences of a zero line.

A clean edge of degrees $3,3$ has four distinct other neighbours, since there are no clean triangles. The seventh axis cannot meet either saturated centre; if it met any of the four neighbours it would complete T. Thus it is isolated: the point lies on $O$. A grid has at most one point of $O$, since any two would be adjacent and their unique triangle would be a line of the grid. So a grid has **at most one** $3,3$ crossing. We do not forbid all such crossings.

A clean edge of degrees $4,3$ has five distinct other neighbours. Any further edge must join one of the three leaves on one side to one of the two on the other side. This supplies T by taking the other two leaves on the first side and both on the second, extending one to the omitted leaf. Thus the graph is precisely the six-edge double star. In a grid one high line $K$ cannot have two $4,3$ crossings: any other grid on $K$ would have its perpendiculars at both points private by the double star, whereas it has only one private perpendicular. This applies whichever of 4 and 3 is the degree of $K$.

Consequently the possible unordered pairs of parallel degree triples are
$$
 (122,1ac)\ (2\le a\le c\le4),\quad
 (123,124),\quad(123,123),\quad(123,134).
$$
Here a string denotes a triple. Indeed if both directions have high lines and there is no four, the product of the two counts of threes is at most one. Otherwise fours occur only in one direction, and there can be only one four and one opposite three because of the double-star argument. On the side of that four the remaining shared line can be a two or a three.

## 2. Physical counts

The [seven-type calculation](https://github.com/mxym/math/commit/fd9e17d7e5c09fb826129af55ebefabc6bc65ecc) illustrates the line matrices. Here we generate a new system with the two extra grid types, **without** any price constraints, without a bound on B points, and without assuming all axes are nonisolated.

* Count 99 points and 64 grids. Generate every clean graph satisfying the point tests of §1: a sorted degree tuple from 0 through 4, at most one zero and one four, no triangle, a $3,3$ edge allowed only with an isolated axis, a $4,3$ edge only with six total edges. It suffices to generate the forward neighbours of axis $i$ by all subsets of its remaining degree among later axes still needing edges. Relabelling permits sorted degrees. No other T test is needed. Keep the zero count and $g_x$, and for every shared axis its degree $d$ and the sorted list $Q$ of its neighbours' degrees. Merge identical records (the exact B indicator may also be retained but is not constrained).
* A row at a shared line $j$ in a grid $P$ records $(d,h,X)$: $d=d_j$, $h$ the degree of the other shared parallel line, $X$ the triple of perpendicular degrees. Each grid supplies its four rows. In the code the partner list is the singleton $(h)$.
* For a physical shared line $j$ take its actual $d$ grids by its three points, each entry the degree of the corresponding perpendicular. The $d$ rows match the grid data including partner degrees. The three columns match the point data $(d,Q)$. These are equalities with multiplicity. The checker takes every multiset of $d$ allowed perpendicular triples, sorts the first by permuting the three points, then tries all relative permutations of the remaining rows. It records the sorted multiset of the three sorted columns. Partner assignments are exhaustive, sorted only among equal triples, because permuting equal-triple rows leaves the column records unchanged. The physical line counts also give $n_2-n_4=50$.

At a shared $j$ write $r(P,j)=h-1$ and $t(P,j)=\sum X-3$. From (1) and the overlap proof in §2 of the unmarked endpoint reference, with no marks and hence no repetition allowance, every degree-four $K$ satisfies
$$
 \sum_{x\in K}g_x-8+
 \sum_{P\supset K}\left[r(P,K)+
 \sum_{\substack{j\in P,\ j\ne K\\d_j\ge2}}\sum_{E\supset j,\ E\ne P}
 (r(E,j)+[j\parallel K]t(E,j))\right]\le64.
$$
Membership of a line in a grid means containment. Sum minus 64 over $K$ and multiply by three to obtain load4, bounded above by zero. Each point supplies $3g_x-8-64$ per incident four; this distributes the line constant over its three points. Each row on a four adds $3r(P,K)$. For every ordered pair of distinct rows $E,P$ on the same shared $j$ add $3r(E,j)$ per perpendicular four in $P$ and $3(r(E,j)+t(E,j))$ if the partner in $P$ has degree four. This retains both orders even when the rows have identical data. The analogous load3 is also valid (replace 8 by 6 and four by three), but its multiplier is zero. No degree-two budget is used.

## 3. Exact contradiction and control

There are 54 point records, 9 grid types and $261+265+80$ physical line records. Of 61 stored coordinates, 54 are equalities, two are load3 and load4, and five are unused statistics. The integer vector in dual.json has multiplier 126 on load4 and zero on load3 and all unused statistics. Direct multiplication gives
$$
          \min_j(y^\top A)_j=0,\qquad y^\top b=-4644,
$$
impossible for nonnegative counts with $0\le y^\top Ax\le y^\top b$.

As a control, removing **only** load4 leaves an integral solution on 35 nonzero columns with load3 $=-69$, load4 $=51$. This is a control for the equations, not a graph.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S verify.py > audit.out
cmp run.out audit.out
python3 -B -S control.py > audit-control.out
cmp control.out audit-control.out
~~~

The original `conway99-onezero-v1.tar.gz` has SHA-256 `81a154f2e202862f54eea6915f3bb2697feda91eb2d94027e8a4cee6168a52ce`. The geometry and integer proof were independently reviewed. Both scripts reran with outputs identical to the stored receipts; see `independent-replay.log`.

The optional discover.py uses NumPy and SciPy for discovery and can overwrite dual.json; it is not used in verification. Only the fixed case in verify.py is part of this claim.

