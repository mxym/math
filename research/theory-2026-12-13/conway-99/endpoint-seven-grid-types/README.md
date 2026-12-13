# Seven grid types and a tighter window when all 231 lines occur

**Author:** Zhang, Yongxian

Assume a $(99,14,1,2)$ strongly regular graph has exactly 64 induced $3\times3$ rook grids. The degree $d$ of a physical triangle line is the number of grids containing it. Put $Z=n_0$ and $e=n_1-128$, where $n_d$ counts lines of degree $d$.

**Theorem.** In the case $Z=e=0$,
$$
                         9\le b\le22,\qquad 11\le n_4\le15 .
$$
Here $b$ is the number of exact-B points. None of the three new inequalities is conditional on either of the other two. This is **one** of the six cases in the [previous window](https://github.com/mxym/math/commit/3eb39e296f616d6fe2c11be6a5f46567c56e3248). In that table all five other cases already have $9\le b\le25$, but one still permits $n_4=16$. Thus without the case assumption the combined bounds at 64 grids are $9\le b\le25$ and $11\le n_4\le16$. This is not an exclusion of 64 grids.

## 1. Physical lines and mixed grids

Use the following established facts:

* [Two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8): at each point $x$, the clean graph on its seven incident lines (axes) joins two when they occur together in a grid. Such a grid is unique. Degrees are the actual line degrees, and the edge count $g_x$ is the number of grids on $x$. The tree T consisting of two adjacent centres, two further leaves at each centre and one leaf extended by one edge is forbidden even as a non-induced subgraph. Every grid has at least two private (degree-one) lines. If one direction has none, the other has three.
* [Unmarked endpoint and reverse count](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db): no clean graph contains a triangle. We use the reverse count (1) without any repeated-charge allowance, as there are no marks.
* [Previous window](https://github.com/mxym/math/commit/3eb39e296f616d6fe2c11be6a5f46567c56e3248): the degrees are at most four, no two degree-four lines meet, and $n_4\ge11$. The clean edge set at an exact-B point is, up to relabelling, precisely $02,03,04,12,13,14,05,56$.

From now on impose $Z=e=0$. All axes are nonisolated. The $99\cdot7/3=231$ lines have total degree $64\cdot6=384$. Thus $n_2+n_3+n_4=103$ and $2n_2+3n_3+4n_4=256$, giving
$$
                         n_2-n_4=53 .
$$
There are exactly 128 private lines, each counted once, so every grid has exactly two, one per direction. Call degrees at least two shared and degrees at least three high.

An edge of degrees $3,3$ in a clean graph would have four distinct other neighbours by triangle-freeness. The seventh vertex cannot meet a saturated centre and is not isolated; an edge to one of those four neighbours yields T. An edge of degrees $4,3$ has two centres and five distinct other neighbours, three $a,b',c$ at the first centre and two $d',e'$ at the second. The only possible further edges go between these two sets. Any one, say $a\,d'$, supplies T by using $b',c$ and $d',e'$ as leaves and extending $d'$ to $a$. So this is precisely the six-edge double star; it is not B. A $4,4$ edge is already forbidden.

A grid with high lines in both directions therefore has a $4,3$ crossing. For a high line $K$ of degree $d$, a crossing of this kind forces all its other $d-1$ perpendiculars at that same point to be private. These consume $d-1$ distinct occurrences indexed by a grid on $K$ and a point of $K$. There are just $d$ private occurrences, since each grid on $K$ gives exactly one. A second crossing at the same point is impossible by the double star, and a second point would require $2(d-1)>d$ occurrences. Hence any high line has at most one such crossing over **all** its grids. In a mixed grid each direction can consequently have only one high line.

Writing each grid by its two sorted triples of parallel degrees, we have just
$$
 ((1,2,2),(1,a,c))\quad (2\le a\le c\le4),
 \qquad ((1,2,3),(1,2,4)).
$$
The seventh type must be included: we have not assumed that a degree-four line contains two B points, or even one.

## 2. What a degree-four line can receive

In each grid $P$ on a shared line $j$, there is a unique other shared line parallel to it, called its partner. The row for $(P,j)$ records $d=d_j$, partner degree $h_P$, and perpendicular triple $X_P=(1,a_P,c_P)$. Define
$$
                 r_P=h_P-1,\qquad t_P=\sum X_P-3.
$$
These are the parallel and perpendicular excesses at $(P,j)$. The reverse count at a physical high line $K$ is
$$
 \sum_{x\in K}g_x-2d_K+
 \sum_{P\supset K}\left[r(P,K)+
 \sum_{\substack{j\in P,\ j\ne K\\d_j\ge2}}
 \sum_{\substack{E\supset j\\E\ne P}}(r(E,j)+[j\parallel K]t(E,j))\right]\le64. \tag{1}
$$
Throughout, membership of a line in a grid means containment.

Generalizing the [partner count](https://github.com/mxym/math/commit/4c934bb6aad493c9e7ac9bae8765476b7b74ff13), send from $j$ to each degree-four partner through their grid $P$ the pair
$$
              (d,u),\qquad
              u=d+1+\sum_{E\supset j,\ E\ne P}(r(E,j)+t(E,j)).
$$
All rows of that same $j$ are used. A degree-four line $K$ receives four such pairs. Let $m$ count its mixed grids. At each $x\in K$ let $Q_x$ list, in increasing order, the four degrees of its clean neighbours at $x$ (the perpendicular lines there). Write $\delta$ for the number of $x$ whose $Q_x$ is $1111$ or $1112$.

**Claim.** The four received numbers $u$ sum to at most
$$
                              52-2m-\delta .                  \tag{2}
$$

Indeed, $g_x\ge4+\sum_{v\in Q_x}(v-1)$ since no two clean neighbours of $K$ are joined, so their further edges are distinct. For $1111$ or $1112$ the remaining two axes must be nonisolated. At most one of them has been reached by these further edges, so there is at least one additional edge. Summed over the three points, the excesses $\sum_{v\in Q_x}(v-1)$ total $8+m$: there are four perpendicular triples, each $122$ except for $m$ triples $123$. Thus the first term of (1) is at least $12+m+\delta$.

In the bracket of (1), if the partner of $K$ is the degree-$d$ line $j$, then the first step contributes $d-1$ and the parallel transfer through $j$ contributes exactly the displayed sum defining $u$. Each shared perpendicular of degree $v$ supplies at least $v-1$, because every other incident grid has parallel excess at least one. This adds at least two per bracket, already included in $d+1$, and one more on a mixed grid. Thus (1) charges at least $12+m+\delta+\sum u+m$. This proves (2).

## 3. Building necessary counts

The standard-library verifier creates nonnegative variables for the following four groups. They are counts, not assertions that any proposed gluing exists.

1. **Points.** Count 99 in total. Generate all simple graphs on seven axes of positive degrees at most four, with at most one four, no triangle, no $3,3$ edge and exactly six edges whenever a $3,4$ edge occurs. Sorted degrees suffice by relabelling; the recursion assigns the required remaining forward edges at each successive vertex by all subsets of available later vertices. Record $g_x$, the exact B indicator by the full edge set, and the multiset of pairs $(d,Q)$ for shared axes, where $Q$ lists the degrees of its clean neighbours. Merge equal records.
2. **Grids.** Count 64 in total. Each of the seven types supplies the four shared rows $(d,h,X)$ with multiplicity.
3. **Physical shared lines.** At a line of degree $d$ take its actual $d$ grids by its three actual points. Each entry is the perpendicular degree there. Its sorted row triples $X$ and column lists $Q$ must respectively match the grid rows and point pairs above, with the same $d$. The checker tries all multisets of $d$ triples, fixes the first in sorted order by permuting the points, and tries every relative permutation of the others. It retains every attainable multiset of three column lists allowed by the point records. For the same rows try every allowed partner degree $h$ at each row, sorting these within equal triples only. This loses no possibility: reordering equal-triple rows does not affect the three sorted column lists. Count these lines for the equality $n_2-n_4=53$. Supply their sent pairs, and for each degree-four line specify its sorted four partner degrees and limit (2).
4. **Receipts.** For each specified four partner degrees and limit, try all sequences of four received numbers with those sender degrees, drawn from the available sent values, with sum at most the limit. Only within equal degrees may the values be sorted. Match the specification counts to the degree-four lines in group 3, and balance received and sent totals separately for each pair $(d,u)$. This preserves every actual assignment even if the equations also allow other pairings.

All matches mean equality. Additionally for $H=3,4$ take three times the sum of (1) minus 64 over all lines $K$ of degree $H$, with upper bound zero ('load3' and 'load4'). Each point supplies $3g_x-2H-64$ per incident axis of degree $H$. At each grouped line $j$ of degree $H$ add $3r(P,j)$ for each row $P$. Finally for every ordered pair of different rows $E,P$ on the same grouped line $j$ add $3r(E,j)$ per perpendicular of degree $H$ in $P$ and $3(r(E,j)+t(E,j))$ if the partner in $P$ has degree $H$. This is exactly the remainder of (1); it uses both orientations, even for rows of the same type. An analogous degree-two statistic is **not** used as a constraint. The load3 multiplier happens to be zero in all three certificates.

## 4. Integer verification

The construction gives 32 point records, 7 grids, $168+36+70$ shared line records and 7,169 receipt records. Of 105 stored coordinates, 98 are fixed equalities, two are the upper bounds above, and the other five are statistics ($b,n_2,n_3,n_4$ and the unused degree-two statistic).

For each counter-hypothesis use only the indicated statistic and the original equalities and upper bounds. In dual.json the signed coefficient on the statistic is positive for a tested upper bound and negative for a tested lower bound. The multipliers on both load rows are nonnegative. All other statistics have zero multiplier. Direct integer multiplication gives the following column minima and total right sides:

| Case | Counter-hypothesis | Statistic coefficient | load3 | load4 | Minimum | Right side |
|---|---|---:|---:|---:|---:|---:|
| 1 | $b\le8$ | 74 | 0 | 2 | 0 | −12 |
| 2 | $b\ge23$ | −84 | 0 | 7 | 0 | −12 |
| 3 | $n_4\ge16$ | −252 | 0 | 8 | 0 | −48 |

Nonnegative variables cannot have a nonnegative weighted left side bounded by a negative right side. The three contradictions and integrality prove the stated window.

As a control, a 17-column integer vector satisfies all the underlying equalities and both load bounds with $(b,n_2,n_3,n_4)=(22,64,28,11)$ and load residuals $(-378,-3)$. This is only a feasible point of the necessary count system, not a graph.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S verify.py > audit.out
cmp run.out audit.out
~~~

The original `conway99-mixed-v1.tar.gz` has SHA-256 `3bb31fddd895dad44ec6f3c59907add0c7fe62b6ef1e0c4c8cdb2903d4fde1d4`. The geometry and three integer contradictions were independently checked; the full replay matched the stored output byte for byte. See `independent-replay.log`.

The optional discover.py uses NumPy and SciPy and may overwrite dual.json. Run it only in a disposable copy. No floating-point calculation or solver output is trusted by the verifier.

