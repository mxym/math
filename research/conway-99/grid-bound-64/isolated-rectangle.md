# Every parallel-block rectangle is an isolated component

In a hypothetical SRG$(99,14,1,2)$ a line is a triangle. The two directions of each induced three-by-three rook grid give two **blocks**, each consisting of the three parallel lines in that direction. A line $L$ has degree $d_L$ equal to the number of grids through it. A rectangle is a Berge 4-cycle: four distinct lines, with four distinct blocks joining consecutive lines cyclically.

**Theorem.** If a rectangle occurs, its four original lines have degree exactly two and its four block-completing lines have degree exactly one. Thus its four blocks form an entire connected component of the line-block incidence graph. The conclusion concerns parallel blocks, not all grid intersections. In particular, we do not exclude a rectangle itself or decide existence of the graph.

## 1. The induced chart

Use the [rectangle prism facts](../rook-array-exclusion/bad-prisms.md#rectangles-of-good-prism-mates) fixed at repository revision `f3c75aaec08c6c1f43c3d064af69a3bad85809c6`. Write the four blocks as
$$
   (A,B,U),\quad (C,D,V),\quad (A,C,W),\quad (B,D,X).
$$
The original lines go around the cycle $A,B,D,C$. All eight lines are disjoint. In the 24-site chart their only between-line edges are the grid matchings and two further perfect matchings $UV,WX$. These last two prisms are bad (not in grids) and have the same mark. In particular the caps (third vertices of the triangles on the matching edges) are the **same set of three** for both matchings. The caps are outside the chart; each meets exactly the matched endpoints of one rung of each prism and no other chart site. Indeed the four grids have the unique-projection property: every outside site sees just one vertex of a grid, since all its pairs have their common-neighbour quotas saturated internally and there are $9(14-4)=90$ outgoing edges. The contacts of each cap already supply its projection to each grid.

The [generator](rect8gen.py) uses ternary coordinates on each line. Identify coordinates along $AB,AC,BD$; label the lines $U,V,W,X$ by their projections to $A,C,A,B$ respectively. The matching $C\to D$ can be any permutation $p$, also used for $V\to D$. Independently take permutations $f:U\to V$, $g:W\to X$ and $h$ mapping each $U$ rung index to the $W$ rung index at the same cap. We may keep only lexicographically least simultaneous conjugates of these four permutations, by renaming the three coordinate labels; this is not a graph symmetry assumption.

## 2. The 75 traces on the chart

A trace is the set of neighbours on the chart of an outside vertex. Apart from the three caps just described the possible traces, given by their lines, are
$$
         AD,\quad BC,\quad AVX,\quad BVW,\quad CUX,\quad DUW.
$$
Indeed one needs one projection per block. Choosing two original lines gives an opposite pair, one gives the displayed triples, and none would require simultaneous contacts to $U,V$ and so a cap: adjacent rung endpoints have a unique cap, and nonmatched endpoints already have both common neighbours inside the prism.

For each pair of chart vertices $i,j$ compute the remaining common-neighbour requirement
$$
              b(i,j)=2-M_{ij}-(M^2)_{ij}
$$
using adjacency $M$ on the 24 chart sites **plus** the three caps with their specified contacts. No cap-cap edge is included: for old pairs that does not affect the requirement, and adding such edges could only make any negative requirement worse. The two-site traces have exact multiplicities $b(i,j)$ for the indicated opposite pairs. For each of the four three-site types there is a binary $3\times3\times3$ table: an exterior site with the specified three neighbours can occur at most once, by the common-neighbour bound. Its three two-dimensional margins are the respective $b(i,j)$, since each pair of those lines belongs to no other remaining trace type.

For each first-coordinate slice choose subsets of third labels of the required sizes at the three second labels, retaining the required third-label sums. Two slices determine the last by subtraction from the remaining margin; check its membership in its own list. Take all four tables independently. There are 251 canonical permutation quadruples; 84 admit the tables. The 1,959 combined records each have 48 triples, 24 two-site traces with multiplicity, and three cap traces. Number sites consecutively in line order $A,B,C,D,U,V,W,X$, starting at zero. Each record gives the 24 internal neighbourhood masks, followed on the next line by 75 exterior masks. The three caps now return to the exterior, with their contacts specified, not their mutual adjacency.

## 3. A putative additional block

By naming the rectangle, it suffices separately to test one further grid through $A$ and one through $U$.

* For $A$, no chart sites except $A$ can belong to the new grid. The known two grids through $A$ are disjoint from any other such grid off $A$, and no remaining chart site sees $A$. Neither does any cap. Here two different grids through the same line cannot share an off-line site: its projection gives a common second line through a point of the shared line, and the two intersecting lines determine their grid by the common-neighbour rule.
* For $U$, the known grid through it is unavailable off $U$. The only other chart points adjacent to $U$ are on $V$. Including one such site forces all three: for any two matched rungs $uv,u'v'$, the common neighbours of $u',v$ are $u,v'$, both forced into the grid containing $U,v$. This contradicts badness of the prism $UV$. Nor can any cap be included since then the triangle on its edge to $U$ would force the corresponding $V$ point.

Hence the six additional sites come from the two-site and three-site traces. For the focus line $A$ or $U$, group them into three pairs by their projection to it. Within a pair the two traces intersect exactly in that projection; between pairs traces are disjoint. Otherwise another chart site would see two grid vertices. In particular the selected six traces are distinct, even if there are two witnesses for one of the two-site traces. The [checker](rect8plus.cpp) chooses such pairs in increasing mask order without repeating identical choices; it fixes the orientation of the first pair and tries both orientations for each other pair. Their induced edges are those of the off-line prism of this new grid. The 30-site chart is now fixed.

## 4. Exact-cover and outside-star tests

Each remaining trace touching the focus line is unchanged, and each one not touching it must add exactly one of the six new sites. A triple or cap mask not already selected must occur exactly once in the resulting cover, using an extra demand per mask. A two-site mask's required multiplicity is already its remaining old pair demand, now computed with the six sites included. If unchanged, its original number of copies suffices, even if one of them was selected. If extended, only one copy per extension is needed since three neighbours cannot be repeated. Two-site masks of the same kind are consecutive in the generator.

On the new chart require the singleton deficits $14-\deg(i)$ and the pair deficits $2-M_{ij}-(M^2)_{ij}$, now using the 30-site adjacency only. Reject negative requirements and masks hitting a zero requirement or meeting any closed chart neighbourhood in more than two sites. Search on a positive demand, trying the first available incident trace in a possible cover. Hide that trace, all traces incident to newly exhausted requirements and all other traces sharing at least three sites with it. An undersupplied requirement rejects a branch. On backtracking, earlier choices for this demand can be skipped; identical copies of an unchanged two-site trace are interchangeable. Demand slack divided by a positive penalty weight is for ordering only.

For completeness the final check uses only necessary constraints on the 69 exterior vertices. For a vertex $y$ with trace $S_y$ its outside row $R_y$ must satisfy
$$
 |R_y|=14-|S_y|,\qquad
 |\{z\in R_y:i\in S_z\}|=2-|S_y\cap N_{\rm chart}[i]|
$$
for each chart site $i$. The size follows also by adding the projection counts over the nine sites of an original grid. The row routine branches on a residual chart coordinate, choosing one candidate or an unordered pair as required, disallowing exhausted coordinates, self-incidence, and adjacent rows or common row neighbours sharing more than their chart quota permits. For any two exterior sites $y,z$ whose rows are chosen, require mutual adjacency agreement and
$$
        |R_y\cap R_z|+|S_y\cap S_z|+[z\in R_y]=2.
$$
Choose a pivot with fewest eligible neighbours. Try its possible rows, and for every neighbour simultaneously choose a row containing the pivot satisfying these exact mutual tests. Every actual graph would have such a star; a surviving star exits the program with a nonzero status.

## 5. Results and replay

| Extra at | Pair selections | Oriented charts | Initial support | With covers | Covers | Cover nodes | No pivot row | No simultaneous star |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $U$ | 62,676 | 250,704 | 61,117 | 14,476 | 524,556 | 9,312,344 | 325,613 | 198,943 |
| $A$ | 67,025 | 268,100 | 180,179 | 44,873 | 842,632 | 43,239,917 | 678,006 | 164,626 |

Both rows are exhausted. In the [terminal receipt](rect8plus-run.txt), the integer fields after the focus are input records, pair selections, oriented charts, initial support, charts with covers, covers, cover nodes, star tests, no pivot row, no simultaneous star, row routine launches and maximum number of pivot witnesses.

Replay with Python 3.10 or later and NumPy, and GNU C++17 with unsigned 128-bit integers. Keep assertions enabled.

```sh
set -eu
sha256sum -c RECT8PLUS-SHA256SUMS
python3 -B rect8gen.py > rect8clean.dat 2> rect8plus.out
sha256sum rect8clean.dat >> rect8plus.out
g++ -std=c++17 -O3 -march=native rect8plus.cpp -o rect8plus
for f in U A; do
  ./rect8plus "$f" < rect8clean.dat >> rect8plus.out 2> "rect8plus$f.log"
done
diff -u rect8plus-run.txt rect8plus.out
```

## 6. Anticomplete line pairs

An anticomplete pair consists of disjoint lines with no crossing edges. If two such lines have two distinct common block partners, the four lines form a rectangle. Hence they each have degree exactly two and have just those two common partners. In particular, for **any** set of lines of degree at least three, the number of anticomplete pairs in the set is at least
$$
       \sum_L\sum_{\{E,F\}}a_{E,L}a_{F,L},
$$
where $L$ runs over all lines, $\{E,F\}$ over pairs of different blocks through $L$, and $a_{E,L}$ counts the chosen lines of $E$ other than $L$. Indeed the off-line parts at such a block pair are anticomplete by unique projection. No chosen pair is counted twice.

If $S$ has degree six, every line meeting it forms a grid with it. Thus any disjoint line having two crossings with $S$ is parallel to $S$ in a grid, by the same two-rung argument as for $U,V$. If $M$ is anticomplete to $S$, each grid through $M$ is disjoint from $S$ and the three sites of $S$ project to three **distinct** sites of its other two parallels. One of the latter lines therefore has at least two crossings with $S$, making it a common block partner of $S,M$. Different grids give different partners. Since $S$ has degree six this forces $d_M\le1$.

In fact the twenty lines anticomplete to $S$ partition its sixty far sites (sites disjoint from $S$ with no neighbour on $S$). Each far site sees six distinct neighbours of $S$, two for each site of $S$. No two of those six contacts can lie on the same line through the far site: that line would have two crossings with $S$ without being parallel to it. The remaining line at the far site is therefore anticomplete to $S$, proving the partition.
