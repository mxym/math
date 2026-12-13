# Three unused lines force a transversal in the absence of B

Let $\Gamma$ be the number of induced $3\times3$ rook grids in an SRG$(99,14,1,2)$. A line is a triangle; $n_d$ counts lines contained in $d$ grids. Call the lines of degrees zero, one, at least three **unused**, **private**, **high**, respectively. Write $Z=n_0$ and $e=n_1-126$.

At a point, join its incident lines (the seven axes) if they lie together in a grid. This is the clean graph. Each edge specifies a unique grid, and the degree of an axis in this graph equals the degree of its line. The word of an axis is the sorted list of clean-neighbour degrees at the point.

Use the following point types, defined by the **whole** clean graph on $0,\dots,6$, up to permutation. Use the same letters for their counts:

* $B$: edges $02,03,04,12,13,14,05,56$;
* $F$: $K_{3,3}$ with one edge removed, and an isolated axis;
* $H$: edges $02,03,04,12,13,14,25$.

Call a physical line $K$ of degree three a **T line** if its word is $133$ at each of its three points. Let $T$ count these lines.

**Theorem.** Suppose $\Gamma=63$, $Z=3$ and $B=0$. Then $1\le T\le2$. Each T line meets all three unused lines in distinct points of type H. More precisely:

* If $F=1$, then $n_4=8,\ H=8,\ T=2$.
* If $F=2$ and $n_4=7$, then $H=7,\ T=2$.

In either special case the three unused lines are pairwise disjoint and their nine points are precisely the H and F points. Two T lines, whenever present, form a matched triangular prism not contained in a grid. The 30 grids meeting at least one of those two lines consist of two disjoint **lists** of 15, not necessarily pairwise vertex-disjoint grids. No contradiction with this configuration is asserted. We do not rule out $B=0$, $Z=3$ or $\Gamma=63$, or decide graph existence.

## 1. Physical points and incidence budget

Use the [B/F theorem and model](https://github.com/mxym/math/commit/ef653ff754d80a2a97b1b7649f5e6b9ae64f77bf). Under these hypotheses $e=0$, $1\le F\le5$, $7\le n_4\le9$, all grids have exactly one private line per direction, and no grid has more than three high lines. The clean graphs are triangle-free.

In H, exactly axis 2 has word $133$. Its two high neighbours 0 and 1 have precisely 2,3,4 as common clean neighbours. Conversely the check in prism.py compares the exact relabelled H edge sets (1,260 distinct sets from all $7!$ permutations) with every one of the predecessor's 1,517 unmarked local records, before merging. In three records there is exactly one $133$ axis, and these are precisely the H records. It also checks the common-neighbour count and unique isolated axis. Thus the point summary can count H by the presence of $(3,133)$. In the line record take degree three and the three endpoint words $133,133,133$ to count T, **once per line**, independently of any ordering of points or grids.

Every H point has only one possible incident T line. Therefore different T lines are vertex-disjoint and occupy exactly $3T$ distinct H points, not just $3T$ possibly repeated word entries. Each H and each F point has one isolated axis, hence is a point of exactly one unused line. H and F are disjoint point types. Therefore
$$
                        3T+F\ \le\ H+F\ \le\ 3Z=9.
$$
Indeed the $H+F$ distinct points inject into the nine point-line incidences on unused lines. No disjointness of unused lines was assumed: an intersection of two would have at least two isolated axes and could not be an H or F point. In particular equality $H+F=9$ forces three disjoint unused lines, each of whose points is H or F. The inequality and $F\ge1$ give $T\le2$. The three points of one T line meet different unused lines because two points determine their unique line by $\lambda=1$.

## 2. Exact integer certificates

The predecessor's profile2.py, its eight imported model sources and cost1.json are unchanged. Use its tests0(0) with the B summary deleted, retaining 2,529 columns. Only the two above linear statistics are new. In tests 1–6 add the stated equalities, all on integer counts. Test 0 does not condition on $n_4$ or $F$.

|Test|Further equalities|Objective $f$|Min. coefficient slack|Exact right side $y^\top b$|Implication|
|---:|---|---|---:|---:|---|
|0|none|$-T$|941|−107353557|$T\ge1$|
|1|$F=1$|$-T$|923|−1068172347|$T\ge2$|
|2|$n_4=7$|$-F$|990|−1998724277|$F\ge2$|
|3|$n_4=9$|$-F$|972|−1207044333|$F\ge2$|
|4|$n_4=8,F=1$|$-H$|918|−7998727175|$H\ge8$|
|5|$n_4=7,F=2$|$-H$|990|−6998724250|$H\ge7$|
|6|$n_4=7,F=2$|$-T$|994|−1314514013|$T\ge2$|

For nonnegative column counts $x$, the rows $A,b$ impose equalities and upper bounds. In prices.json the integral multipliers $y$ are signed on equalities and nonnegative on upper bounds. With $s=10^9$, check.py verifies all entries of $A^\top y-sf$ are nonnegative and computes $sf^\top x\le y^\top Ax\le y^\top b$. Round only after this comparison. For $F=1$, tests 2 and 3 leave only $n_4=8$; then use tests 1 and 4 and the incidence budget. For $n_4=7,F=2$ use tests 5 and 6 and the same budget.

The 200 nonzero entries of control.json are a nonnegative **integer** point of the base relaxation, with $e=0,\ 3Z=9,\ B=0,\ F=1,\ H=8,\ T=2,\ n_4=8$ and 24 red lines in the predecessor's terminology. The checker verifies every base equality and upper bound, not only a reduced search model. This integer control is not a graph.

## 3. What the three pages determine

For a T line $K$, call its three grids pages. The perpendiculars of these pages through a point of $K$ are exactly the three clean neighbours of the axis $K$, one private and two of degree three. Each page has just one private perpendicular and every perpendicular crosses $K$. Thus labelling each page by the point of that private perpendicular is a bijection between pages and points. Each page has degree triples $(1,3,3)$ perpendicular to $K$ and $(1,2,3)$ parallel to it: besides $K$ and the private parallel the third parallel cannot be high, as that would give four high lines.

For two pages, compare their perpendiculars at each point of $K$ by counting their common clean neighbours there, including $K$. At the point labelling neither page, the perpendiculars are the two high neighbours of axis 2 in H, with count three. At each of the other points one perpendicular is private and the count is one. The three different page pairs therefore have their count-three entries at **different** points.

At a given point the two remaining common clean neighbours (axes 3 and 4) have degree two. Each joins both high perpendiculars, giving four additional grids through that point, all distinct from the three pages. This exhausts the seven clean edges at that point. Additional grids from two different points cannot coincide, as a grid containing two points of $K$ contains their unique triangle $K$. Thus exactly $3+3\cdot4=15$ grids meet $K$.

If $K,K'$ are two T lines, the unused lines match their points bijectively. There are no other cross edges: a point off a line cannot see two of its vertices by $\lambda=1$. No grid contains a matched pair since the grid would contain its unused line. Unmatched cross pairs are nonadjacent and already have two common neighbours in the prism. A grid containing such a pair contains both common neighbours by $\mu=2$ and the rook geometry, hence a matched pair. Therefore no grid meets both lines, proving the count 30.

In fact every page on $K$ is vertex-disjoint from every page on $K'$. A point outside any grid has exactly one neighbour in it: two are impossible by the internal common-neighbour counts, and the $9\cdot10=90$ edges out of the grid cover all 90 outside points. A common page vertex would be off both lines and adjacent to some point of $K'$. This latter point is outside the $K$ page and already sees its matched point there, a contradiction.

## Replay

Use Python 3.10+ with assertions enabled; no external packages are required.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

The optional discover.py and control_search.py use NumPy and SciPy and may overwrite the certificates or control. Their searches and any reductions used in finding the control are not premises of the proof.


## Archived verifier

```
printf '%s  %s\n' 4e8d948fc3500048fa29667f94ca3d4f901ab93b78bbc5b7014ef75bccb0ca08 conway99-three-transversal-v1.tar.gz | sha256sum -c
tar -xzf conway99-three-transversal-v1.tar.gz
cd conway99-three-transversal
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
```
