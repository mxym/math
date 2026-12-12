# The three axes outside a clean diamond are independent

In any hypothetical SRG$(99,14,1,2)$, the clean graph at a point cannot contain the following six edges simultaneously:
$$
              01,\quad 02,\quad 03,\quad 12,\quad 13,\quad 45.
$$
Thus when two clean triangles share an edge, the remaining three axes are pairwise dirty. This is a forbidden **subgraph**, not merely an induced-subgraph exclusion. We do not rule out the diamond by itself.

## 1. Exact chart test

Use [the signed-cell description](grid-bound-12.md#1-cell-identities). For convenience, the fourteen neighbours of the root form seven disjoint signed pairs called axes. Every remaining point has exactly two neighbours there, on different axes. Every such signed parent pair occurs once, since it has two common neighbours, one the root. Four matching sign choices give a cell $C_{ij}$ for each pair of axes. A pair is clean when the root, these two axes and the cell span a three-by-three rook grid. In particular, cell adjacencies in this grid flip one sign.

Every exterior point sees each grid exactly once: all internal pairs exhaust their common-neighbour quotas and there are exactly $9(14-4)=90$ outgoing edges. Consequently, the chart on the root, fourteen signed parents and a specified list of clean cells has no edges between cells touching a common axis, and a perfect matching between each two disjoint cells. The latter matchings are arbitrary permutations on four letters for purposes of enumeration.

Number sites starting at 0 with the root, then the parents $1+2i+s$ for axis $i$ and bit $s$, then cells in the specified order, with the smaller axis providing the low sign bit. List every permutation of the axes preserving the set of specified cells and all sign flips; apply the induced relabeling to the matchings. During the lexicographic construction of the matchings keep a prefix unless some image is already strictly smaller, comparing only until the first unassigned image coordinate. A least representative always survives. These operations rename a chart, not a putative whole graph.

Let $M$ be its adjacency matrix. A trace (the chart neighbours of an exterior vertex) has two signed parents in a cell not on the list, and one site in each specified cell disjoint from that parent pair. Try all such traces. Each can occur only once, by uniqueness for its signed parents. The residual requirements are
$$
   b_i=14-\deg_M(i),\qquad b_{ij}=2-M_{ij}-(M^2)_{ij}\quad(i<j).
$$
Discard negative cases, traces using exhausted requirements, and traces meeting any closed chart neighbourhood in more than two sites. For each positive requirement a full solution must select enough incident traces. In the recursive search choose a positive requirement; for each possible first available selection, decrement all its requirements and hide the selected trace, traces hitting exhausted requirements, and traces with at least three shared sites. Reject a shortage of active traces at any requirement. Upon backtracking, leave earlier branches hidden when testing a later first choice. Demand weights affect only the order. There are no repeated masks in these catalogues.

## 2. Small necessary subchart

Use [the prefix generator](tpre.cpp) in mode 3 on the path plus disjoint edge
$$
             Q=(01,12,23,45).
$$
There are four disjoint-cell matchings, taken in lexicographic order of pairs of indices in $Q$. Each of the $24^4$ assignments is indexed in base 24 by the lexicographic ranks of its matching permutations. Of 1,714 canonical charts, 332 have initial support. Search as above but **keep**, rather than reject, every assignment for which a cover is found or the search tries to exceed 500 nodes. The cutoff can only weaken this filter. There are 327 canonical assignments kept; mark all of their images in the raw table, obtaining 51,872 entries set to one.

The [main test](d45.cpp) uses mode 77 and the cell order
$$
             (02,13,01,45,12,03),
$$
with seven disjoint-cell matchings sorted by second index and then first index. For each embedding of $Q$ obtained by permuting the seven axes, identify the four corresponding matching coordinates, retaining the first test per distinct set of coordinates. Any subset of the necessary tests is valid. Undo cell-label reversals by exchanging the sign bits, and invert a matching when reading it in the opposite direction. Apply the filter as soon as the four matching coordinates are determined. This gives one test at depth 4, one at 5, one at 6 and three at 7.

## 3. Exhaustion

There are 39 chart sites, 1,024 naming operations including repetitions, and 12,096 raw traces. The matching enumeration leaves 223,035 canonical charts after filtering; search these **without** a cutoff. The [terminal receipt](d45-run.txt) splits them into two disjoint half-open intervals, numbered from 1:

| Interval | Initially supported | Search nodes | Covers |
|---|---:|---:|---:|
| $[1,5001)$ | 331 | 26,237 | 0 |
| $[5001,223036)$ | 32,206 | 34,204,277 | 0 |

Each main output row gives permutation trials, canonical charts, charts counted before the interval guard, initially supported charts in the interval, charts with covers, covers, five unused outside-test counters, and search nodes. The absence of covers proves the result without using any further test on exterior adjacency. The first output row uses the same fields for the prefix generator; the second is canonical charts kept, entries marked, and table length.

Run with GNU C++17 and unsigned 128-bit integers, assertions enabled:

```sh
set -eu
sha256sum -c D45-SHA256SUMS
g++ -O3 -march=native -std=c++17 tpre.cpp -o tpre
g++ -O3 -march=native -std=c++17 d45.cpp -o d45
./tpre 3 > d45.out 2> tpre3.log
sha256sum star3.bits >> d45.out
./d45 77 1 5001 >> d45.out 2> d45a.log
./d45 77 5001 223036 >> d45.out 2> d45b.log
diff -u d45-run.txt d45.out
```
