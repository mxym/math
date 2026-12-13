# At 64 grids every triangle line occurs in a grid

**Author:** Zhang, Yongxian

**Theorem.** If an SRG$(99,14,1,2)$ has exactly 64 induced $3\times3$ rook grids, each of the 231 triangle lines occurs in at least one grid. Exactly 128 or 129 lines occur in just one grid. More precisely:

| Private lines | Exact-B points $b$ | Degree-four lines $n_4$ |
|---|---:|---:|
| 128 | $9\le b\le22$ | $11\le n_4\le15$ |
| 129 | $12\le b\le23$ | $13\le n_4\le14$ |

In particular $9\le b\le23$ and $11\le n_4\le15$. When there are 129 private lines, exactly one grid has three private lines; every other grid has one in each direction. This does not exclude 64 grids or determine whether the graph exists.

## 1. Independent cases and inputs

A physical line is a triangle. Its degree is its number of grids; let $n_d$ count degree-$d$ lines and put
$$
            Z=n_0,\qquad e=n_1-128.
$$
Call a degree-one line private, a line of degree at least two shared, and one of degree at least three high. The clean graph at a point $x$ joins two of the seven incident lines if they lie in a common grid. They determine that grid uniquely. Its edge count $g_x$ counts grids on $x$; its degrees are the physical line degrees. At an exact-B point the clean edge set is precisely $02,03,04,12,13,14,05,56$ up to relabelling, not just a prescribed degree sequence.

We use these earlier inputs:

* The [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8): every grid contains at least two private lines, and if one direction has no private line, the other has three. No clean graph contains T, even as a subgraph: two adjacent centres with two further leaves apiece, one leaf extended by one edge.
* The [unmarked endpoint and reverse count](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db): clean graphs are triangle-free; use the per-high-line budget with no repeated-charge allowance.
* The [six-case window](https://github.com/mxym/math/commit/3eb39e296f616d6fe2c11be6a5f46567c56e3248): all line degrees are at most four, degree-four lines are disjoint, $Z,e\ge0$ and $Z+e\le2$.
* The [one-unused-line exclusion](https://github.com/mxym/math/commit/c55393427d622dc533407ed5151cc61652e664d1) eliminates $(1,0)$. The [seven-type window](https://github.com/mxym/math/commit/fd9e17d7e5c09fb826129af55ebefabc6bc65ecc) gives the table row for $(0,0)$.

We test $(1,1),(0,2),(2,0),(0,1)$ **independently**, not by imposing the $(1,0)$ or $(0,0)$ models on them. In particular there is no hypothesis that every grid has exactly two private lines when $e>0$.

## 2. Geometric restrictions

### Point and grid tests

A clean edge of degrees $3,3$ has four distinct other neighbours by triangle-freeness. If the seventh axis were nonisolated, it would meet one of those four, completing T. Thus every such corner lies on a degree-zero line. No grid contains two points of the same degree-zero line, as its two adjacent points would force that whole triangle in the grid. In particular every grid has at most $Z$ corners of degrees $3,3$, even when two zero lines meet.

A clean edge of degrees $4,3$ has five distinct other neighbours. Any extra edge would join one of the three leaves on the first side to one of the two on the second. Take the other two leaves on the first side and both on the second, extending one of the latter to the omitted leaf: this is T. So the clean graph is exactly the six-edge double star.

Write $q(P)$ for the number of private lines of a grid $P$. We have $\sum_P(q(P)-2)=e$. Call $P$ exceptional when $q(P)>2$. An ordinary grid has one private line in each direction. When $e\le1$, a single grid cannot have two corners of degrees $4,3$ (in either order). Indeed a grid with such corners has high lines in both directions. By the four-line restriction it has at most two shared lines per direction. Since there are no intersecting fours, at least two such corners would share one high line $K$: all the fours must be in the same direction, and the corners in question are the complete set of crossings between those fours and the threes in the other direction. If there are at least two crossings, choose two sharing a four or two sharing a three. At each of the two points, every other grid on $K$ has a private perpendicular by the double star. There are at least two other grids, at least one ordinary, which cannot have two private perpendiculars. **No such test is made for $e=2$.**

### Two unused lines: at most nine double-corner grids

For $(Z,e)=(2,0)$ write $D$ for the number of grids with exactly two $3,3$ corners. These grids are precisely the ones with triples $(123,133)$, where a string denotes the three degrees in a direction. Indeed one direction has one three and the other two; the partner of the lone three cannot be a four by the preceding paragraph. The two corners lie on the same actual degree-three line $K$ in this grid.

Each lies on one of the two zero lines, and not the same zero line. Neither can be their common point, since then the grid would contain two points of some zero line. If the zero lines intersect, a cross edge between their non-common points gives an additional triangle on an edge to their common point, violating $\lambda=1$. If disjoint, such cross edges form a matching of size at most three: an outside point cannot see two points of a triangle. Each cross edge determines its unique triangle, here the line $K$, which occurs in just three grids. Thus
$$
                            D\le3\cdot3=9.                     \tag{1}
$$
No disjointness of the grids is presumed. The integer test below forces $D\ge11$ in this same case.

### One extra private line: a necessary split

For $(0,1)$ there is just one exceptional grid, with exactly three private lines. Let $p$ be the larger of its two private counts. We test $p=2$ and $p=3$ separately. The exceptional grid can have either $(2,1)$ or $(3,0)$ private counts up to swapping directions. It cannot be a fractional combination of the two. For $(1,1)$ the calculation allows both types in one system, which suffices for an exclusion.

## 3. Grouping all actual incidences on each shared line

The standard-library verifier builds a new system of nonnegative counts for each test. Counts of like records are aggregated. We require only that a graph would give such counts, not that any formal solution can be glued into a graph.

**Points.** Take 99 point records in total with $3Z$ zero-axis occurrences. Try every sorted list of seven degrees in $\{0,1,2,3,4\}$ with even sum, at most $Z$ zeroes and at most one four. The forward recursion chooses all subsets of available later vertices of the required remaining size, so up to relabelling all possible graphs are represented. Reject clean triangles, a $3,3$ edge without a zero, and a $4,3$ edge with edge count different from six. No converse to the T prohibition is required. Keep the zero count, $g_x$, the exact B bit tested by all relabellings, and the multiset of $(d,Q)$ over shared axes, with $Q$ the sorted degrees of all clean neighbours of that axis. Equal records may be merged.

**Grids.** Take 64 grid records in total, with $\sum_P(q(P)-2)=e$. Try every unordered pair of sorted triples of positive degrees at most four and require $2\le q\le2+e$, the four-line restriction, no $4,4$ crossing, at most $Z$ crossings of degrees $3,3$, and when $e\le1$ at most one of degrees $4,3$. Impose $p$ on the three-private grid only in the two separate $(0,1)$ tests. In lexicographic order the first of the sorted triples has at least as many ones as the second.

For each shared line $j$ of degree $d$ in $P$ supply one row
$$
         (d,S_P,X_P),\qquad
         r_P=\sum_{h\in S_P}(h-1),\qquad t_P=\sum X_P-3,
$$
where $S_P$ is the sorted list of degrees of **all other shared lines parallel to** $j$ in $P$ and $X_P$ is the full perpendicular triple. Thus $r_P$ is the parallel excess, $t_P$ the perpendicular excess. With two private lines parallel to $j$ the list $S_P$ is empty and $r_P=0$. With no private line in its direction there are two entries, even when their degrees agree. In the latter case $X_P=111$.

**Physical shared lines.** For a line $j$ of degree $d$ take its $d$ actual grids by its three actual points; each entry is the degree of the perpendicular there. Its $d$ row records must match the supplied grid rows, and the three sorted columns $(d,Q)$ must match the point occurrences. These are equalities with multiplicity. The checker tries all multisets of $d$ permitted triples $X$, fixes the first row in sorted order by permuting points, and tries all relative permutations of the other rows. Keep each resulting multiset of three sorted column lists allowed by the point records. For the same rows try every permitted list $S_P$ by row, sorting these lists among equal triples only. This loses no case because permuting equal-triple rows does not change the sorted column lists. A row with more than one private perpendicular is exceptional; more generally it is exceptional precisely when $|S_P|\ne1$ or $X_P$ does not contain exactly one private line. There are at most $e$ exceptional rows on a fixed line since these are distinct grids.

There are $99\cdot7/3=231$ physical lines in all. The shared lines number $103-Z-e$ and their degree sum is $64\cdot6-128-e=256-e$. Use the equality
$$
             n_2-n_4=3(103-Z-e)-(256-e)=53-3Z-2e.
$$

**Reverse loads.** At each high $K$ the earlier reverse count, with no marks, reads
$$
 \sum_{x\in K}g_x-2d_K+
 \sum_{P\supset K}\left[r(P,K)+
 \sum_{\substack{j\in P,\ j\ne K\\d_j\ge2}}\sum_{E\supset j,\ E\ne P}
 (r(E,j)+[j\parallel K]t(E,j))\right]\le64,                    \tag{2}
$$
where membership of a line in a grid means containment. For $H=3,4$, load$H$ is three times the sum of the left side minus 64 over the physical lines of degree $H$. It has upper bound zero. Construct it as follows:

1. At a point add $3g_x-2H-64$ per incident axis of degree $H$, distributing the constant over the three points.
2. On a line $j$ of degree $H$ add $3r_P$ per row.
3. On **every** shared $j$ use every ordered pair of distinct rows $E,P$, including both orders of equal data. Add $3r_E$ for each $H$ in $X_P$, and $3(r_E+t_E)$ for each $H$ in $S_P$.

The triple $X_P$ always starts with a one, by the four-line restriction applied to the direction of a shared $j$. Thus the code's loop over its last two entries loses no shared line. Step 3 uses $r_E=0$ exactly where relevant; it does **not** assume that each transverse continuation pays at least one. Two parallel partners are counted twice by their two actual occurrences. No extra path family, inferred price cap or per-line discount is used. The analogous degree-two statistic is stored but not imposed.

## 4. Eleven independent integer checks

The systems have these sizes. The last three column counts classify the shared-line records by degree. The notation $p=0$ means no additional split.

| $(Z,e;p)$ | Coordinates | Columns | Point | Grid | Two | Three | Four |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(1,1;0)$ | 111 | 2999 | 54 | 31 | 798 | 1510 | 606 |
| $(0,2;0)$ | 120 | 7290 | 32 | 42 | 1296 | 1781 | 4139 |
| $(2,0;0)$ | 65 | 1102 | 61 | 10 | 294 | 657 | 80 |
| $(0,1;2)$ | 74 | 1001 | 32 | 17 | 516 | 144 | 292 |
| $(0,1;3)$ | 67 | 695 | 32 | 17 | 228 | 132 | 286 |

For each row below use the stated model with the indicated counter-hypothesis alone. The signed coefficient of a counter-hypothesis is positive on an upper bound and negative on a lower bound. The multipliers on load3 and load4 are nonnegative; all untested statistics (including $D$ when unused) have zero multiplier. On matching and count equalities there is no sign requirement. The checker uses only integer arithmetic to obtain the minimum column sum and total right side.

| $(Z,e;p)$ | Extra test | Signed coefficient | load3 | load4 | Minimum | Right side |
|---|---|---:|---:|---:|---:|---:|
| $(1,1;0)$ | none | — | 524 | 8458 | 0 | −736860 |
| $(0,2;0)$ | none | — | 0 | 1120 | 0 | −36960 |
| $(2,0;0)$ | $D\le10$ | 222060 | 878 | 18500 | 0 | −126744 |
| $(0,1;2)$ | $b\le11$ | 90 | 0 | 6 | 0 | −84 |
| $(0,1;2)$ | $b\ge24$ | −204 | 0 | 68 | 0 | −66 |
| $(0,1;2)$ | $n_4\le12$ | 326 | 0 | 10 | 0 | −184 |
| $(0,1;2)$ | $n_4\ge15$ | −22 | 0 | 2 | 0 | −10 |
| $(0,1;3)$ | $b\le11$ | 72 | 0 | 8 | 0 | −36 |
| $(0,1;3)$ | $b\ge24$ | −96 | 0 | 32 | 0 | −36 |
| $(0,1;3)$ | $n_4\le12$ | 42 | 0 | 2 | 0 | −18 |
| $(0,1;3)$ | $n_4\ge15$ | −306 | 2 | 12 | 0 | −216 |

All give $0\le y^\top Ax\le y^\top t<0$ for nonnegative variables $x$ and right side $t$. In the first two checks the printed leading multiplier simply repeats the coefficient of load4. The third forces $D\ge11$ by integrality, contradicting (1). The last eight give the second row of the theorem for both exceptional-grid distributions. With the two cited earlier cases this completes the proof.

## 5. Exact controls and reproduction

The controls are solutions of necessary equations only, not graphs. Except in the last row the exceptional-grid split is respected wherever required. Each numerical entry following the support size is a **numerator** over the displayed denominator. Every fixed equality is checked, as are both load residuals and $D\le9$ where applicable.

| $(Z,e;p)$ | Denominator | Support | $b$ | $n_4$ | load3 | load4 | $D$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(0,1;2)$ | 1 | 31 | 22 | 13 | −159 | 0 | — |
| $(0,1;3)$ | 1 | 24 | 23 | 13 | −84 | 0 | — |
| $(2,0;0)$ | 1 | 42 | 11 | 11 | 0 | 21 | 9 |
| $(1,1;0)$ | 25374 | 43 | 320694 | 320694 | 0 | 2210580 | — |
| $(0,2;0)$ | 2 | 19 | 26 | 26 | 0 | 66 | — |
| $(0,1;0)$ | 116 | 37 | 2856 | 1512 | −11808 | 0 | — |

The first two controls satisfy the respective systems without counter-hypotheses. The next three violate **only** load4. The last control satisfies both loads but permits a fractional mixture of the two exceptional-grid types, allowing $b=2856/116>24$. This is why the split in §2 matters.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S verify.py > audit.out
cmp run.out audit.out
python3 -B -S control.py > audit-control.out
cmp control.out audit-control.out
~~~

The original `conway99-all-lines-v1.tar.gz` has SHA-256 `e6145fced4b8f3757385f0b2d6822cdd959ef3648bda24a15c2093062ea89402`. Both scripts independently reran and matched the original outputs byte for byte. See `independent-replay.log`.

The optional discover.py and fractional.py use NumPy and SciPy for discovery and can overwrite the vectors. Use them only in a scratch copy. No optimization software or numerical tolerance is part of either verifier.

